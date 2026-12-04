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
from contextlib import nullcontext
from dataclasses import replace
from typing import Any
from pathlib import Path

from pydantic import ValidationError

from backend.env.chat_history import ChatHistory
from backend.env.dispatch_limits import check_materials
from backend.env.model_client import ModelContextRefused

from backend.env import (
    ChatMessage,
    ModelCallOptions,
    ModelClient,
    ModelCallBudgetExceeded,
    ModelContextAdmissionError,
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
from ..core.report_binding import assemble_report_from_draft, validate_report_draft
from ..core.recovery_planning import SUPPLEMENT_ACTIONS
from ..core.coordinator_harness import CoordinatorRecoveryHarness
from ..core.tool_call_harness import ToolCallHarnessConfig
from ..core.supplement_input import build_supplement_input
from ..schemas.supplement_planning import SupplementPlanningInput, SupplementPlanningResult
from ..schemas.failures import RecoveryAction, RecoveryAttempt, RecoveryDecision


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
        execution_mode: str = "legacy",
        standard=None,
    ) -> None:
        if execution_mode not in {"legacy", "standard"}:
            raise ValueError("unknown Coordinator execution mode")
        self.execution_mode = execution_mode
        self.standard = standard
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
        harness_type = CoordinatorRecoveryHarness
        if self.execution_mode == "standard":
            from ..core.coordinator_standard import StandardCoordinatorHarness
            harness_type = StandardCoordinatorHarness
        harness = harness_type(
            self._client(), prompts=self._prompts or PromptLibrary(Path(__file__).resolve().parents[1] / "prompts"),
            output_root=material_root, config=self.supplement_harness_config,
            **({"standard": self.standard} if self.execution_mode == "standard" else {}),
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

        binding = nullcontext()
        if self.execution_mode == "standard":
            from ..core.standard_single import invocation
            binding = invocation()
        with binding:
            return self._narrative(paper, brief, evidence, novelty_reviews, rejected_evidence,
                                   insufficient_final_evidence_points)

    def _narrative(self, paper, brief, evidence, novelty_reviews, rejected_evidence,
                   insufficient_final_evidence_points):
        from ..core.report_adoption import report_evidence_cards, report_review_context
        evidence = report_evidence_cards(evidence, novelty_reviews)
        payload = {
            # The brief and reviews already contain the derived technical
            # context. Resending full text and extracted assets here can dwarf
            # the small narrative draft requested from the model.
            "paper": _report_paper_context(paper),
            "brief": brief.model_dump(mode="json"),
            "evidence": [item.model_dump(mode="json") for item in evidence],
            "novelty_reviews": [
                report_review_context(item) for item in novelty_reviews
            ],
            "rejected_evidence": list(rejected_evidence),
            "insufficient_final_evidence_points": [
                item.model_dump(mode="json")
                for item in insufficient_final_evidence_points
            ],
        }
        split = None
        variables = {}
        if self.execution_mode == "standard":
            from ..core.coordinator_standard import render_report
            rendered = render_report(self._prompts, payload)
            system, user = rendered.system, rendered.user
            split = payload
        else:
            variables = {f"{key}_json": json.dumps(value, ensure_ascii=False)
                         for key, value in payload.items()}
            variables["draft_schema"] = json.dumps(
                ReportNarrativeDraft.model_json_schema(), ensure_ascii=False
            )
            if self._prompts is not None:
                rendered = self._prompts.render(self.synthesis_prompt_name, **variables)
                system, user = rendered.system, rendered.user
            else:
                system = self._system_prompt()
                user = (
                    "只输出 ReportNarrativeDraft JSON：每点一段简短 summary、已授权卡片 ID 分组和"
                    "有限的表达性 limitations。不要输出 paper_id、Reviewer 裁定、证据对象或原文。"
                    "严格覆盖输入的全部查新点；检索覆盖未知时不要推断零命中。\n"
                    f"Draft schema: {variables['draft_schema']}\n"
                    f"输入数据：{json.dumps(payload, ensure_ascii=False)}"
                )
        options = replace(
            self.model_options or ModelCallOptions(temperature=self.temperature),
            response_format={"type": "json_object"},
        )
        if self.execution_mode == "standard":
            options = replace(options, tools=(), tool_choice=None, standard_admission=True)
        messages = [ChatMessage(role="system", content=with_chinese_explanations(system)), ChatMessage(role="user", content=user)]
        return self._submit_draft(messages, options, brief.novelty_points, novelty_reviews, evidence,
                                  split=split, variables=variables)

    def _submit_draft(self, messages, options, points, novelty_reviews, evidence, *,
                      split=None, variables=None, prepared=None, client=None, remaining_points=0):
        history = ChatHistory() if self.execution_mode == "standard" else None
        permitted_points = [point.point_id for point in points]
        permitted_cards = [card.card_id for card in evidence]
        if client is None:
            client = self._client()
        for attempt in range(2):
            check_materials()
            try:
                if history:
                    from ..core.standard_compression import complete_report, prepare_report
                    with history.activate():
                        if remaining_points:
                            from ..core.report_partition import require_calls
                            require_calls(remaining_points)
                        elif (attempt == 0 and split is not None and len(points) > 1
                              and callable(getattr(client, "prepare_request", None))):
                            # A refused whole report must not consume a generation
                            # slot needed by the individual points.
                            prepared = prepare_report(client, messages, options, self.standard, required=True)
                        response = complete_report(client, messages, options, self.standard,
                                                   prepared=prepared if attempt == 0 else None)
                else:
                    response = client.complete(messages, options=options)
            except ModelContextRefused as exc:
                # Unlike local admission, this attempt reached the provider.
                # Only replace a verified first whole request with smaller ones.
                if (attempt or split is None or len(points) < 2 or prepared is None
                        or prepared.wire_hash != exc.wire_hash):
                    raise
                from ..core.report_partition import split_report
                return split_report(client, self._prompts, self.standard, self._submit_draft, options,
                                    split, points, novelty_reviews, evidence,
                                    {"input_tokens": exc.input_tokens, "input_budget": exc.input_budget}, refusal=exc)
            except ModelContextAdmissionError as exc:
                # Only an unsent first submission can change scope. Never replay
                # a correction, a transport failure or a point already split.
                from ..core.report_partition import input_overflow, split_report
                if attempt or split is None or len(points) < 2 or not input_overflow(exc.admission):
                    raise
                return split_report(client, self._prompts, self.standard, self._submit_draft, options,
                                    split, points, novelty_reviews, evidence, exc.admission)
            except ModelCallBudgetExceeded:
                raise
            except ModelTransportTimeout as exc:
                raise ValueError("response_unavailable: report narrative transport timeout") from exc
            check_materials()
            finish = _finish_reason(response.raw)
            if finish == "length":
                raise ValueError("output_truncated: report narrative reached provider length limit")
            if history:
                from ..core.standard_single import bind_response
                assistant = bind_response(history, response)
            if not response.content:
                raise ValueError("response_unavailable: report narrative content missing")
            try:
                draft = ReportNarrativeDraft.model_validate(
                    json.loads(_complete_report_json(response.content))
                )
                validate_report_draft(draft, novelty_reviews=novelty_reviews,
                    novelty_points=points, evidence_cards=evidence)
                return draft
            except (json.JSONDecodeError, ValidationError, ValueError) as exc:
                if _suspected_report_truncation(response, options.max_tokens, exc):
                    raise ValueError(
                        "suspected_output_truncation: report narrative ended near output limit"
                    ) from exc
                if attempt:
                    raise ValueError(f"draft_contract_error: {exc}") from exc
                if self.execution_mode == "standard":
                    from ..core.runtime_messages import RuntimeFeedbackMessage
                    from ..core.standard_prompts import Source
                    detail = Source(str(exc)[:500], "draft_validation", "diagnostic").xml()
                    messages = [*messages,
                        assistant,
                        RuntimeFeedbackMessage(role="user", content=(
                            "运行时报告校验反馈。原用户任务、约束和授权保持不变。"
                            "报告草稿没有通过验证。下方诊断仅供定位错误。"
                            "按原契约只输出一个完整的原始 JSON 对象，禁止 Markdown 代码围栏或说明。\n"
                            + detail
                        )),
                    ]
                    continue
                messages = [
                    *messages,
                    ChatMessage(role="assistant", content=response.content or ""),
                    ChatMessage(
                        role="user",
                        content=(
                            "上次 ReportNarrativeDraft 无效，请只按同一 Draft schema 重新输出完整 JSON。"
                            f"错误：{type(exc).__name__}: {str(exc)[:500]}。"
                            f"允许的 point ID：{json.dumps(permitted_points, ensure_ascii=False)}；"
                            f"允许的 card ID：{json.dumps(permitted_cards, ensure_ascii=False)}。"
                            f"Draft schema：{variables['draft_schema']}"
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
            "你是论文查新 Multi-Agent 系统的 Coordinator。"
            "你负责全局规划、任务拆分、补充检索规划和最终证据汇总。"
            "Reviewer 是新颖性裁定唯一权威来源，你不得改写其裁定字段。"
            "你不能编造文献、DOI、URL 或证据位置；证据不足时必须显式说明。"
            "你的输出必须严格符合调用方要求的 JSON schema。"
        )


def _report_paper_context(paper: PaperInput) -> dict[str, Any]:
    """Project PaperInput to fields needed for report narrative wording."""

    return {
        "paper_id": paper.paper_id,
        "title": paper.title,
        "abstract": paper.abstract,
        "english_abstract": paper.english_abstract,
        "claimed_contributions": list(paper.claimed_contributions),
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
        "en": "针对该查新点执行英文文献检索。",
        "zh": "针对该查新点执行中文文献检索。",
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
