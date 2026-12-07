"""查新主 Agent。

该文件只描述主 Agent 如何组织论文理解、查新点拆解、补充检索规划和
最终查新结论汇总。真实模型、模型供应商和 API 调用方式由 `backend.env`
统一提供，避免不同开发者在 Agent 内部各写一套模型调用代码。
"""

from __future__ import annotations

import asyncio
import json
import re
from collections.abc import Sequence
from dataclasses import replace
from typing import Any
from pathlib import Path

from pydantic import ValidationError

from backend.env import (
    ChatMessage,
    ModelCallOptions,
    ModelClient,
    ModelClientError,
    ModelCallBudgetExceeded,
    ModelTransportTimeout,
    ModelRegistry,
    PromptLibrary,
)
from ..response_language import with_chinese_explanations
from ..schemas import (
    EvidenceCard,
    InsufficientFinalEvidence,
    NoveltyBrief,
    NoveltyPoint,
    NoveltyPointReview,
    NoveltyReport,
    ReportNarrativeDraft,
    PaperInput,
    ResearchTask,
)
from ..ports import NoveltyCoordinator
from ..core.report_partition import estimate_report_input, is_context_overflow, point_inputs
from ..core.runtime_artifacts import current_runtime_artifacts
from ..core.report_binding import assemble_report_from_draft, validate_report_draft
from ..core.recovery_planning import SUPPLEMENT_ACTIONS
from ..core.coordinator_harness import CoordinatorRecoveryHarness
from ..core.tool_call_harness import ToolCallHarnessConfig
from ..core.supplement_input import build_supplement_input
from ..schemas.supplement_planning import SupplementPlanningInput, SupplementPlanningResult
from ..schemas.failures import RecoveryAction, RecoveryAttempt, RecoveryDecision


REPORT_INPUT_TOKEN_LIMIT = 32_000


class NoveltyCoordinatorAgent(NoveltyCoordinator):
    """负责查新任务中的全局判断和信息汇总。

    它是查新 Multi-Agent 的主 Agent，但不直接检索文献，也不直接校验证据。
    它的职责是：

    1. 读取论文输入，拆出需要被查证的创新点；
    2. 把创新点转化为可并行执行的文献调研任务；
    3. 根据证据缺口安排补充检索；
    4. 汇总 Research Agent 和 Evidence Validator 的结果，形成报告。
    """

    def __init__(
        self,
        model_client: ModelClient | None = None,
        *,
        prompts: PromptLibrary | None = None,
        models: ModelRegistry | None = None,
        model_alias: str | None = None,
        temperature: float = 0.2,
        model_options: ModelCallOptions | None = None,
        research_languages: Sequence[str] = ("en",),
        supplement_prompt_name: str = "coordinator/supplement",
        synthesis_prompt_name: str = "coordinator/synthesize",
        supplement_harness_config: ToolCallHarnessConfig | None = None,
    ) -> None:
        self.model_client = model_client
        self._prompts = prompts
        self._models = models
        self._model_alias = model_alias
        self.temperature = temperature
        self.model_options = model_options
        self.supplement_prompt_name = supplement_prompt_name
        self.synthesis_prompt_name = synthesis_prompt_name
        self.supplement_harness_config = supplement_harness_config
        languages = tuple(dict.fromkeys(research_languages))
        if not languages or any(item not in {"en", "zh"} for item in languages):
            raise ValueError("research_languages must contain en and/or zh")
        self.research_languages = languages

    def plan(
        self,
        paper: PaperInput,
        *,
        points: Sequence[NoveltyPoint],
        attempt: int,
    ) -> NoveltyBrief:
        """按配置的检索语言分配首轮任务并组装查新规划。

        首轮分工是确定性的，不调用模型，也不生成检索词或 SearchPlan。
        """

        tasks = [
            task
            for point in points
            for task in _initial_tasks_for_point(
                point, attempt=attempt, languages=self.research_languages
            )
        ]
        return NoveltyBrief(
            paper_summary=paper.abstract or paper.title,
            research_problem=paper.title,
            novelty_points=list(points),
            keywords_zh=list(paper.keywords_zh)
            or ([paper.title] if paper.title else []),
            keywords_en=list(paper.keywords_en),
            research_tasks=tasks,
        )

    def plan_supplement(
        self,
        paper: PaperInput,
        *,
        brief: NoveltyBrief,
        existing_evidence: Sequence[EvidenceCard],
        insufficient_final_evidence_points: Sequence[InsufficientFinalEvidence],
        attempt: int,
        recovery_decisions: Sequence[RecoveryDecision] | None = None,
        research_history: Sequence[RecoveryAttempt] = (),
        planning_input: SupplementPlanningInput | None = None,
        material_root: str | Path = "outputs",
    ) -> SupplementPlanningResult:
        """Use the LLM to plan complete tasks for runtime-authorized recovery needs."""
        # Compatibility for direct count-only callers; the workflow always
        # supplies explicit decisions for all three trigger types.
        decisions = list(recovery_decisions) if recovery_decisions is not None else [
            RecoveryDecision(point_id=item.novelty_point_id, action=RecoveryAction.RESEARCH_GAP,
                reason="Final valid evidence count is below the configured threshold.",
                trigger_codes=["evidence.missing"], round_number=max(1, attempt - 1))
            for item in insufficient_final_evidence_points
        ]
        active = [d for d in decisions if d.action in SUPPLEMENT_ACTIONS]
        expected = build_supplement_input(
            paper=paper, brief=brief, decisions=active, evidence=existing_evidence,
            gaps=insufficient_final_evidence_points, languages=self.research_languages,
            attempt=attempt, history=research_history,
        )
        if planning_input is not None:
            planning_input = SupplementPlanningInput.model_validate(planning_input)
            if planning_input.model_dump(exclude={"run_id", "material_index"}) != expected.model_dump(
                exclude={"run_id", "material_index"}
            ):
                raise ValueError("SupplementPlanningInput 与本次运行输入不一致")
        else:
            planning_input = expected
        harness = CoordinatorRecoveryHarness(
            self._client(), prompts=self._prompts or PromptLibrary(Path(__file__).resolve().parents[1] / "prompts"),
            output_root=material_root, config=self.supplement_harness_config,
        )
        return asyncio.run(harness.run(request=planning_input, brief=brief,
            prompt_name=self.supplement_prompt_name,
            options=self.model_options or ModelCallOptions(temperature=self.temperature)))

    def synthesize(self, paper, **kwargs) -> NoveltyReport:
        """Compatibility API for standalone callers; workflow uses the narrative API."""
        draft = self.synthesize_draft(paper, **kwargs)
        return assemble_report_from_draft(draft, paper_id=paper.paper_id,
            novelty_points=kwargs["brief"].novelty_points,
            novelty_reviews=kwargs["novelty_reviews"], evidence_cards=kwargs["evidence"],
            rejected_evidence=kwargs["rejected_evidence"])

    def synthesize_draft(
        self,
        paper: PaperInput,
        *,
        brief: NoveltyBrief,
        evidence: Sequence[EvidenceCard],
        novelty_reviews: Sequence[NoveltyPointReview],
        rejected_evidence: Sequence[str],
        insufficient_final_evidence_points: Sequence[InsufficientFinalEvidence],
    ) -> ReportNarrativeDraft:
        """只生成并校验报告叙述草稿；权威字段及来源由统一组装入口绑定。"""

        from ..core.report_adoption import (
            report_card_context, report_evidence_cards, report_point_context, report_review_context,
        )

        evidence = report_evidence_cards(evidence, novelty_reviews)
        points = brief.novelty_points
        payload = {
            "paper": _report_paper_context(paper),
            "brief": {"paper_summary": brief.paper_summary[:800],
                      "research_problem": brief.research_problem[:500],
                      "novelty_points": [report_point_context(point) for point in points]},
            "evidence": [report_card_context(item) for item in evidence],
            "novelty_reviews": [report_review_context(item) for item in novelty_reviews],
            "rejected_evidence": [reason[:250] for reason in rejected_evidence[:24]],
            "insufficient_final_evidence_points": [
                item.model_dump(mode="json") for item in insufficient_final_evidence_points],
        }
        draft_schema = ReportNarrativeDraft.model_json_schema()
        schema_json = json.dumps(draft_schema, ensure_ascii=False)
        model_options = self.model_options or ModelCallOptions(temperature=self.temperature)
        options = replace(model_options, response_format={"type": "json_object"},
                          extra_body={**model_options.extra_body, "json_schema": draft_schema})
        client = self._client()
        messages = self._render_report_messages(payload, schema_json)
        profile = getattr(client, "profile", None)
        limit = REPORT_INPUT_TOKEN_LIMIT
        if profile is not None and profile.context_window:
            reserved = options.max_tokens or profile.defaults.get("max_tokens") or 4096
            limit = min(limit, max(1, profile.context_window - reserved))
        estimated = estimate_report_input(messages, schema_json)
        reason = "estimated_input_limit"
        if len(points) == 1 or estimated <= limit:
            try:
                return self._submit_report_draft(client, messages, options, schema_json,
                    points=points, reviews=novelty_reviews, cards=evidence)
            except ModelClientError as exc:
                if len(points) == 1 or not is_context_overflow(exc):
                    raise
                reason = "provider_context_limit"

        runtime = current_runtime_artifacts()
        if runtime is not None:
            runtime.record_report_partition(
                point_ids=[point.point_id for point in points], reason=reason,
                estimated_input_tokens=estimated, input_token_limit=limit)
            if runtime.config.enabled and runtime.remaining_report_calls() < len(points):
                raise ModelCallBudgetExceeded("model_call_budget_exhausted: report partitions")
        all_conclusions, all_limitations = [], []
        for index, (pid, part) in enumerate(point_inputs(payload)):
            draft = self._submit_report_draft(client, self._render_report_messages(part, schema_json),
                options, schema_json, points=[point for point in points if point.point_id == pid],
                reviews=[review for review in novelty_reviews if review.novelty_point_id == pid],
                cards=[card for card in evidence if card.novelty_point_id == pid],
                remaining_points=len(points) - index - 1)
            all_conclusions.extend(draft.conclusions)
            all_limitations.extend(draft.limitations)
        merged = ReportNarrativeDraft(conclusions=all_conclusions,
                                     limitations=list(dict.fromkeys(all_limitations))[:12])
        validate_report_draft(merged, novelty_reviews=novelty_reviews, novelty_points=points,
                              evidence_cards=evidence)
        return merged

    def _render_report_messages(self, payload, schema_json):
        variables = {
                "paper_json": json.dumps(payload["paper"], ensure_ascii=False),
                "brief_json": json.dumps(payload["brief"], ensure_ascii=False),
                "evidence_json": json.dumps(payload["evidence"], ensure_ascii=False),
                "novelty_reviews_json": json.dumps(
                    payload["novelty_reviews"], ensure_ascii=False
                ),
                "rejected_evidence_json": json.dumps(
                    payload["rejected_evidence"], ensure_ascii=False
                ),
                "insufficient_final_evidence_points_json": json.dumps(
                    payload["insufficient_final_evidence_points"], ensure_ascii=False
                ),
                "draft_schema": schema_json,
            }
        if self._prompts is not None:
            rendered = self._prompts.render(self.synthesis_prompt_name, **variables)
            system, user = rendered.system, rendered.user
        else:
            system = self._system_prompt()
            user = (
                "<task>\n"
                "Return ONLY ReportNarrativeDraft JSON: a short summary per Novelty Point, grouped "
                "authorized EvidenceCard IDs, and limited wording-level limitations. MUST NOT output "
                "paper_id, Reviewer verdicts, Evidence objects, or source text. Cover every supplied "
                "Novelty Point. MUST NOT infer zero hits when search coverage is unknown.\n"
                "</task>\n"
                f"<output_schema>\n{variables['draft_schema']}\n</output_schema>\n"
                f"<input_data>\n{json.dumps(payload, ensure_ascii=False)}\n</input_data>"
            )
        return [ChatMessage(role="system", content=with_chinese_explanations(system)),
                ChatMessage(role="user", content=user)]

    def _submit_report_draft(self, client, messages, options, schema_json, *, points, reviews, cards,
                             remaining_points=0):
        permitted_points = [point.point_id for point in points]
        permitted_cards = [card.card_id for card in cards]
        for attempt in range(2):
            try:
                response = client.complete(messages, options=options)
            except ModelCallBudgetExceeded:
                raise
            except ModelTransportTimeout as exc:
                raise ValueError("response_unavailable: report narrative transport timeout") from exc
            finish = _finish_reason(response.raw)
            if finish == "length":
                raise ValueError("output_truncated: report narrative reached provider length limit")
            if not response.content:
                raise ValueError("response_unavailable: report narrative content missing")
            try:
                draft = ReportNarrativeDraft.model_validate(
                    json.loads(_complete_report_json(response.content))
                )
                validate_report_draft(draft, novelty_reviews=reviews, novelty_points=points, evidence_cards=cards)
                return draft
            except (json.JSONDecodeError, ValidationError, ValueError) as exc:
                if _suspected_report_truncation(response, options.max_tokens, exc):
                    raise ValueError(
                        "suspected_output_truncation: report narrative ended near output limit"
                    ) from exc
                runtime = current_runtime_artifacts()
                if attempt or (runtime is not None and runtime.config.enabled
                               and runtime.remaining_report_calls() <= remaining_points):
                    raise ValueError(f"draft_contract_error: {exc}") from exc
                messages = [
                    *messages,
                    ChatMessage(role="assistant", content=response.content or ""),
                    ChatMessage(
                        role="user",
                        content=(
                            "<repair>\nThe previous ReportNarrativeDraft was invalid. Return ONLY complete "
                            "JSON using the same draft schema.\n</repair>\n"
                            f"<error>\n{type(exc).__name__}: {str(exc)[:500]}\n</error>\n"
                            f"<allowed_points>{json.dumps(permitted_points, ensure_ascii=False)}</allowed_points>\n"
                            f"<allowed_cards>{json.dumps(permitted_cards, ensure_ascii=False)}</allowed_cards>\n"
                            f"<output_schema>\n{schema_json}\n</output_schema>"
                        ),
                    ),
                ]
        raise AssertionError("unreachable report draft loop")

    def _client(self) -> ModelClient:
        if self.model_client is not None:
            return self.model_client
        if self._models is not None:
            return self._models.client_for(self._model_alias or "coordinator")
        raise NotImplementedError(
            "NoveltyCoordinatorAgent 需要注入 ModelClient 或 ModelRegistry"
        )

    @staticmethod
    def _validate_brief(data: dict[str, Any], *, action: str) -> NoveltyBrief:
        """把模型 JSON 校验为 `NoveltyBrief`，防止自由文本进入工作流。"""

        try:
            return NoveltyBrief.model_validate(data)
        except ValidationError as exc:
            raise ValueError(f"NoveltyCoordinatorAgent {action}输出不符合 NoveltyBrief") from exc

    @staticmethod
    def _validate_report(data: dict[str, Any], *, paper_id: str) -> NoveltyReport:
        """校验最终报告，并检查 paper_id 没有被模型改写。"""

        try:
            report = NoveltyReport.model_validate(data)
        except ValidationError as exc:
            raise ValueError("NoveltyCoordinatorAgent 输出不符合 NoveltyReport") from exc
        if report.paper_id != paper_id:
            raise ValueError("NoveltyReport.paper_id 与输入论文不一致")
        return report

    @staticmethod
    def _system_prompt() -> str:
        """主 Agent 的稳定系统职责说明。

        具体可调 Prompt 后续可以迁移到 `prompts/coordinator/`，这里先保留
        最小版本，方便开发者理解主 Agent 的边界。
        """

        return (
            "<role>\nYou are the Coordinator for a literature-based novelty assessment. "
            "You plan the overall assessment, divide work into Research Tasks, plan follow-up searches, "
            "and synthesize final Evidence.\n</role>\n"
            "<constraints>\nThe Reviewer is the ONLY authority for novelty adjudication. MUST NOT "
            "rewrite its verdict fields or invent papers, DOI values, URLs, or Evidence locations. "
            "MUST explicitly report insufficient Evidence. Follow the supplied JSON Schema exactly.\n"
            "</constraints>"
        )


def _report_paper_context(paper: PaperInput) -> dict[str, Any]:
    """Project PaperInput to fields needed for report narrative wording."""

    return {
        "paper_id": paper.paper_id,
        "title": paper.title,
        "abstract": (paper.abstract or "")[:1600],
        "english_abstract": (paper.english_abstract or "")[:1600],
        "claimed_contributions": [text[:240] for text in paper.claimed_contributions[:8]],
        "keywords_zh": list(paper.keywords_zh),
        "keywords_en": list(paper.keywords_en),
    }



def _complete_report_json(content: str | None) -> str:
    """Accept a whole JSON object (or one complete fence), never a prefix."""

    text = (content or "").strip()
    fence = re.fullmatch(r"```(?:json)?\s*(.*?)\s*```", text, re.DOTALL)
    return fence.group(1).strip() if fence else text


def _finish_reason(raw: Any) -> str | None:
    if not isinstance(raw, dict):
        return None
    choices = raw.get("choices")
    if isinstance(choices, list) and choices and isinstance(choices[0], dict):
        value = choices[0].get("finish_reason")
        return value if isinstance(value, str) else None
    return None


def _suspected_report_truncation(response, max_tokens: int | None, error: Exception) -> bool:
    """A local hint, not a cross-provider definition of billable output tokens."""

    if not isinstance(error, json.JSONDecodeError):
        return False
    if error.pos < len(error.doc) - 64:
        return False
    if error.msg.startswith("Unterminated string"):
        return True
    if not max_tokens:
        return False
    usage = response.usage if isinstance(response.usage, dict) else {}
    details = usage.get("completion_tokens_details") or {}
    completion = usage.get("completion_tokens")
    reasoning = details.get("reasoning_tokens", 0)
    return (
        isinstance(completion, int)
        and isinstance(reasoning, int)
        and completion - reasoning >= max_tokens
    )

def _initial_tasks_for_point(
    point: NoveltyPoint,
    *,
    attempt: int,
    languages: Sequence[str],
) -> tuple[ResearchTask, ...]:
    """为单个查新点按启用语言创建首轮任务。"""

    descriptions = {
        "en": "Search English-language literature for this Novelty Point.",
        "zh": "Search Chinese-language literature for this Novelty Point.",
    }
    return tuple(
        ResearchTask(
            task_id=f"T-{index}",
            novelty_point_id=point.point_id,
            task_type="literature_search",
            language=language,
            description=descriptions[language],
            attempt=attempt,
        )
        for index, language in enumerate(languages, 1)
    )
