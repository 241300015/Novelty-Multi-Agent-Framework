"""Native tool-calling workflow for one formal ResearchTask."""

from __future__ import annotations

from ..response_language import with_chinese_explanations
from ..schemas.failures import CodedFailure, failure_family
from ..core.failure_classification import output_failure_code, model_failure_code

import json
import re
from pathlib import Path
from dataclasses import dataclass, field, replace

from backend.env import ChatMessage, ModelCallOptions, ModelClient, PromptLibrary
from pydantic import ValidationError

from ..core.format_repair import repair_json
from ..core import ToolCallHarness, ToolCallHarnessConfig, ToolCallHarnessError
from ..core.research_card_harness import ResearchCardHarness, project_search_route
from ..schemas import (
    ReferenceReadResult,
    SearchPlan,
    ResearchBundle,
    ResearchFinishDraft,
    TaskResearchRequest,
)
from ..schemas import TaskResearchResult, TaskResearchStatus
from ..schemas.references import SearchExecution
from ..tools import EvidenceCardBuilder, ResearcherToolRegistry
from ..tools.evidence_checkpoint import EvidenceCheckpointSession, EvidenceCheckpointRegistry
from .candidate_audit import build_candidate_audit
from .card_full_text import acquire_card_full_texts
from .research_reading_policy import ResearchReadingPolicy
from ..tools.recovery_registry import RecoveryToolRegistry
from ..schemas.failures import FailureEvent, FailureScope, FailureCode, make_failure


CARD_SELECTION_PROMPT = "research/card_selection"
GUIDED_EXPLORATION_PROMPT = "research/guided_exploration"


def researcher_exploration_prompt(name: str, *, guided_reading: bool) -> str:
    if guided_reading and name in {"research/native_tool_loop", "research/choice_only"}:
        return GUIDED_EXPLORATION_PROMPT
    return name


def _extract_finish_json(content: str | None) -> str:
    """从模型收尾文本中稳健提取 ResearchFinishDraft JSON 片段。

    DeepSeek-V4-Flash 等模型常把收尾 JSON 包在 ```json ... ``` 代码块里或
    夹带叙述文字；pydantic 的 model_validate_json 要求纯 JSON，这里先剥离
    Markdown 围栏，再截取首个 '{' 到末尾 '}' 之间的内容。
    """

    text = (content or "").strip()
    fence = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL)
    if fence:
        text = fence.group(1).strip()
    start, end = text.find("{"), text.rfind("}")
    if start != -1 and end > start:
        text = text[start : end + 1]
    return text


@dataclass(frozen=True)
class TaskResearcherConfig:
    """Formal harness budgets plus temporarily retained legacy settings."""

    max_steps: int = 12
    max_tool_calls: int = 10
    max_chars_per_read: int = 8_000
    max_total_read_chars: int = 48_000
    per_tool_limits: dict[str, int] = field(
        default_factory=lambda: {
            "database_search": 2,
            "web_search": 3,
            "browser": 3,
            "reader": 8,
        }
    )
    model_options: ModelCallOptions = field(
        default_factory=lambda: ModelCallOptions(temperature=0.0, tool_choice="auto")
    )
    prompt_name: str = "research/native_tool_loop"
    reuse_reader_results: bool = False
    enable_evidence_checkpoint: bool = False
    runtime_state_projection: bool = False
    guided_reading: bool = False
    text_choices: bool = False
    execution_mode: str = "legacy"
    standard: object | None = None

    def __post_init__(self) -> None:
        if self.execution_mode not in {"legacy", "standard"}:
            raise ValueError("unknown researcher execution mode")
        if self.execution_mode == "legacy" and self.standard is not None:
            raise ValueError("standard researcher options require standard execution mode")
        if self.execution_mode == "standard":
            from ..config.agent_modes import StandardOptions
            options = StandardOptions.model_validate({} if self.standard is None else self.standard)
            object.__setattr__(self, "standard", options)
        if self.execution_mode == "standard" and (
            self.guided_reading or self.text_choices or self.enable_evidence_checkpoint
            or self.runtime_state_projection or self.reuse_reader_results
            or self.prompt_name != "standard/researcher"
        ):
            raise ValueError("standard researcher cannot use legacy menus, templates or checkpoints")
        if self.text_choices and not self.guided_reading:
            raise ValueError("text_choices requires guided_reading=true")
        if self.guided_reading and self.enable_evidence_checkpoint:
            raise ValueError("guided_reading currently requires enable_evidence_checkpoint=false")
        if min(self.max_steps, self.max_tool_calls, self.max_chars_per_read,
               self.max_total_read_chars) < 1:
            raise ValueError("researcher budgets must be positive")


class TaskResearcherWorkflow:
    """Drive a model through native tools, then compile trusted observations."""

    def __init__(
        self,
        model_client: ModelClient,
        tool_registry: ResearcherToolRegistry,
        evidence_builder: EvidenceCardBuilder,
        *,
        prompts: PromptLibrary | None = None,
        config: TaskResearcherConfig | None = None,
    ) -> None:
        self.model_client = model_client
        self.tools = tool_registry
        self.evidence_builder = evidence_builder
        self.prompts = prompts
        self.config = config or TaskResearcherConfig()
        if self.config.execution_mode == "standard":
            return
        self.harness = ToolCallHarness(
            model_client,
            tool_registry,
            action_policy_factory=(lambda registry, scope: ResearchReadingPolicy(
                registry, scope, max_chars=min(self.config.max_chars_per_read, 16000)))
                if self.config.guided_reading else None,
            config=ToolCallHarnessConfig(
                round_budgets=self.config.guided_reading,
                text_choices=self.config.text_choices,
                finalize_on_budget=not self.config.guided_reading,
                defer_final_output=self.config.guided_reading,
                report_budget=self.config.guided_reading,
                reuse_database_results=True,
                reuse_reader_results=self.config.reuse_reader_results,
                runtime_state_projection=self.config.runtime_state_projection,
                max_turns=self.config.max_steps,
                max_tool_calls=self.config.max_tool_calls,
                per_tool_limits=dict(self.config.per_tool_limits),
                max_total_read_chars=self.config.max_total_read_chars,
            ),
        )

    async def ainvoke(self, request: TaskResearchRequest) -> TaskResearchResult:
        request = TaskResearchRequest.model_validate(request)
        if self.config.execution_mode == "standard":
            from .standard_research import run_research
            return await run_research(self, request)
        checkpoint = (EvidenceCheckpointSession(self.evidence_builder, request)
                      if self.config.enable_evidence_checkpoint else None)
        registry = EvidenceCheckpointRegistry(self.tools, checkpoint) if checkpoint else self.tools
        if request.recovery is not None:
            registry = RecoveryToolRegistry(registry, request)
        harness = (ToolCallHarness(self.model_client, registry, config=self.harness.config,
                                   action_policy_factory=self.harness.action_policy_factory)
                   if checkpoint or request.recovery is not None else self.harness)
        result, trace = await self._research(request, harness=harness)
        if checkpoint is not None:
            result = checkpoint.merge_into(result)
        acquisition_trace, acquisition_warnings = await acquire_card_full_texts(registry, request, result)
        if acquisition_trace or acquisition_warnings:
            bundles, warnings = _trusted_bundles(acquisition_trace)
            result = result.model_copy(update={
                "research_bundles": [*result.research_bundles, *bundles],
                "warnings": [*result.warnings, *acquisition_warnings, *warnings],
            })
            trace = (*trace, *acquisition_trace)
        failures = [*result.execution_failures, *(failure for bundle in result.research_bundles for failure in bundle.execution_failures),
                    *_observed_tool_failures(trace, request)]
        return result.model_copy(update={"harness_diagnostics": _harness_diagnostics(trace, request),
                                        "execution_failures": list({f.event_id:f for f in failures}.values()),
                                        "search_executions": _search_audit(trace), "candidate_audit": build_candidate_audit(
            trace, result.read_results, result.evidence, result.evidence_cards,
            interrupted=result.status == TaskResearchStatus.PARTIAL,
        )})

    def recover_checkpoint(self, request: TaskResearchRequest, *, invocation_id: str) -> TaskResearchResult:
        """Explicit recovery only; no task is restarted and no verdict is promoted."""
        if self.config.execution_mode == "standard":
            from .research_recovery import recover
            return recover(self, TaskResearchRequest.model_validate(request), invocation_id)
        return EvidenceCheckpointSession.recover(self.evidence_builder, request,
                                                invocation_id=invocation_id)

    async def aresume_checkpoint(self, request: TaskResearchRequest, *, invocation_id: str) -> TaskResearchResult:
        """Continue only a verified public single-task boundary with its original remaining budget."""
        if self.config.execution_mode != "standard":
            raise ValueError("active continuation requires the standard Researcher")
        from .research_continuation import resume
        return await resume(self, TaskResearchRequest.model_validate(request), invocation_id)

    async def _research(self, request: TaskResearchRequest, *, harness=None):
        request = TaskResearchRequest.model_validate(request)
        system_prompt, user_message = self._render_prompt(request, tool_names=(harness or self.harness).registry.names)
        try:
            harness_result = await (harness or self.harness).run(
                system_prompt=with_chinese_explanations(system_prompt),
                initial_user_message=user_message,
                scope=request,
                options=self.config.model_options,
            )
        except ToolCallHarnessError as exc:
            reads, read_warnings = _trusted_reads(exc.trace)
            bundles, bundle_warnings = _trusted_bundles(exc.trace)
            if self.config.guided_reading:
                result = await self._selected_result(
                    request, reads, bundles, read_warnings, bundle_warnings,
                    trace=exc.trace, steps=_turns_in_trace(exc.trace),
                    stop_reason=str(exc),
                    exploration_failure=_execution_failure(request, exc),
                )
                return result, exc.trace
            return _partial(
                request,
                reads=reads,
                bundles=bundles,
                warnings=[
                    f"native tool harness failed: {_safe_error(exc)}",
                    *read_warnings,
                    *bundle_warnings,
                ],
                steps=_turns_in_trace(exc.trace),
                failures=[_execution_failure(request, exc)],
            ), exc.trace
        except Exception as exc:
            return _partial(
                request,
                warnings=[f"native tool harness failed: {_safe_error(exc)}"],
                failures=[_execution_failure(request, exc)],
            ), ()

        reads, read_warnings = _trusted_reads(harness_result.trace)
        bundles, bundle_warnings = _trusted_bundles(harness_result.trace)
        if self.config.guided_reading:
            stop_reason = harness_result.stop_reason
            exploration_failure = (make_failure(
                _budget_code(harness_result.trace),
                scope=_failure_scope(request).model_copy(update={"node": "harness.finalize"}),
                message="Research exploration budget exhausted; trusted reads remain available for card selection.",
                occurrence_id="exploration-finalization",
            ) if stop_reason else None)
            result = await self._selected_result(
                request, reads, bundles, read_warnings, bundle_warnings,
                trace=harness_result.trace, steps=harness_result.turns_used, stop_reason=stop_reason,
                exploration_failure=exploration_failure,
            )
            return result, harness_result.trace
        format_turns = 0
        format_warnings = []
        try:
            try:
                draft, format_warnings = _parse_finish(harness_result.final_content)
            except (ValidationError, ValueError):
                format_turns = 1
                repaired = await repair_json(self.model_client, harness_result.final_content,
                                             ResearchFinishDraft.model_json_schema(), self.config.model_options)
                draft, format_warnings = _parse_finish(repaired)
                format_warnings.append("single format repair recovered ResearchFinishDraft")
        except Exception as exc:
            return _partial(
                request, reads=reads, bundles=bundles,
                warnings=[*read_warnings, *bundle_warnings,
                          f"invalid ResearchFinishDraft after bounded recovery: {_safe_error(exc)}"],
                steps=harness_result.turns_used + format_turns,
                failures=[_execution_failure(request, exc, default=FailureCode.MODEL_OUTPUT_SCHEMA)],
            ), harness_result.trace

        try:
            built = self.evidence_builder.build(
                draft, scope=request, read_results=reads
            )
        except Exception as exc:
            return _partial(
                request,
                reads=reads,
                bundles=bundles,
                warnings=[*read_warnings, *bundle_warnings,
                          f"evidence builder failed: {_safe_error(exc)}"],
                steps=harness_result.turns_used + format_turns,
                failures=[_execution_failure(request, exc, default=FailureCode.MODEL_OUTPUT_REFERENCE)],
            ), harness_result.trace

        initial_rejections = list(built.rejections)
        correction_turns = 0
        repairable = [item for item in built.rejections
                      if item.code != FailureCode.BUILDER_WEB_SUPPLEMENT]
        if repairable:
            correction_turns = 1
            built = await self._correct_rejected_cards(
                draft, built.model_copy(update={"rejections": repairable}), reads, request,
            )
        stop_warnings = ([f"research stopped; finalization completed: {harness_result.stop_reason}"]
                         if harness_result.stop_reason else [])
        return TaskResearchResult(
            task_id=request.research_task.task_id,
            novelty_point_id=request.novelty_point.point_id,
            status=(TaskResearchStatus.PARTIAL if harness_result.stop_reason else TaskResearchStatus.COMPLETED),
            read_results=reads,
            research_bundles=bundles,
            evidence=built.evidence,
            evidence_cards=built.evidence_cards,
            card_build_rejections=initial_rejections,
            card_correction_rejections=built.correction_rejections,
            card_correction_failure=built.correction_failure,
            warnings=[*stop_warnings, *read_warnings, *bundle_warnings, *format_warnings, *built.warnings],
            steps_used=harness_result.turns_used + format_turns + correction_turns,
            execution_failures=([make_failure(_budget_code(harness_result.trace), scope=_failure_scope(request).model_copy(update={"node": "harness.finalize"}),
                message="Research exploration budget exhausted; bounded finalization retained available evidence.",
                occurrence_id="exploration-finalization")] if harness_result.stop_reason else []),
        ), harness_result.trace

    async def _selected_result(self, request, reads, bundles, read_warnings, bundle_warnings,
                               *, trace, steps, stop_reason, exploration_failure):
        warnings = [*read_warnings, *bundle_warnings]
        if stop_reason:
            warnings.append(f"Research exploration stopped; retained trusted reads: {stop_reason}")
        failures = [exploration_failure] if exploration_failure else []
        if read_warnings:
            failures.append(make_failure(
                FailureCode.READER_VERIFICATION_FAILED,
                scope=_failure_scope(request).model_copy(update={"node": "researcher.card_generation"}),
                message="Malformed Reader observations were excluded from quotation options.",
                occurrence_id="malformed-reads",
            ))
        try:
            library = self.prompts or PromptLibrary(Path(__file__).resolve().parents[1] / "prompts")
            generated = await ResearchCardHarness(
                self.model_client,
                self.evidence_builder,
                system_prompt=library.render(CARD_SELECTION_PROMPT).system,
                options=self.config.model_options,
            ).run(
                request, reads, search_executions=_search_audit(trace, successful_only=True),
                stop_reason=stop_reason,
                model_budget_exhausted=bool(
                    exploration_failure and exploration_failure.code == FailureCode.MODEL_CALL_BUDGET
                ),
            )
        except Exception as exc:
            return _partial(
                request, reads=reads, bundles=bundles, steps=steps,
                warnings=[*warnings, f"Research card selection failed: {_safe_error(exc)}"],
                failures=[*failures, _execution_failure(request, exc, node="researcher.card_generation")],
            )
        failures.extend(generated.failures)
        return TaskResearchResult(
            task_id=request.research_task.task_id,
            novelty_point_id=request.novelty_point.point_id,
            status=TaskResearchStatus.PARTIAL if failures else TaskResearchStatus.COMPLETED,
            read_results=reads,
            research_bundles=bundles,
            evidence=generated.built.evidence,
            evidence_cards=generated.built.evidence_cards,
            card_generation_audit=generated.audit,
            warnings=[*warnings, *generated.built.warnings],
            steps_used=steps + generated.steps,
            execution_failures=failures,
        )

    async def _correct_rejected_cards(self, draft, built, reads, request):
        payload = {
            "novelty_point": _project_novelty_point(request.novelty_point),
            "rejected_cards": [
                {"card": draft.cards[item.card_index].model_dump(mode="json"), "error": item.reason, "error_code": item.code.value}
                for item in built.rejections
            ],
            "reader_results": [read.model_dump(mode="json") for read in reads],
            "finish_schema": ResearchFinishDraft.model_json_schema(),
        }
        try:
            response = await self.model_client.acomplete([
                ChatMessage(role="system", content=with_chinese_explanations(
                    "Correct only the rejected evidence drafts. No tools are available. "
                    "Copy quotes verbatim from reader_results[].text, preserving LaTeX and punctuation. Group each card by source work. "
                    "Do not invent provenance IDs. Return ResearchFinishDraft JSON, or "
                    "cards=[] and a no_evidence_reason if the drafts cannot be grounded."
                )),
                ChatMessage(role="user", content=json.dumps(payload, ensure_ascii=False)),
            ], options=replace(self.config.model_options, tools=(), tool_choice="none"))
            if response.tool_calls:
                raise CodedFailure(FailureCode.CORRECTION_NATIVE_CALL, "quote correction attempted a tool call")
            corrected = ResearchFinishDraft.model_validate_json(_extract_finish_json(response.content))
            if len(corrected.cards) > len({(r.namespace, r.work_id) for r in reads}):
                raise CodedFailure(FailureCode.CORRECTION_CARD_COUNT, "correction returned more cards than observed source works")
            repaired = self.evidence_builder.build(corrected, scope=request, read_results=reads)
            existing = {card.card_id for card in built.evidence_cards}
            new_cards = [card for card in repaired.evidence_cards if card.card_id not in existing]
            needed_ids = {eid for card in new_cards for eid in card.evidence_ids}
            evidence_by_id = {item.evidence_id: item for item in built.evidence}
            evidence_by_id.update({item.evidence_id: item for item in repaired.evidence if item.evidence_id in needed_ids})
            return built.model_copy(update={
                "evidence": list(evidence_by_id.values()),
                "evidence_cards": [*built.evidence_cards, *new_cards],
                "correction_rejections": [item.model_copy(update={"node": "builder.correction"})
                                          for item in repaired.rejections],
                "warnings": [*built.warnings, *repaired.warnings,
                             f"single quote correction recovered {len(new_cards)} card(s)"],
            })
        except Exception as exc:
            return built.model_copy(update={"warnings": [
                *built.warnings, f"single quote correction failed: {_safe_error(exc)}",
            ], "correction_failure": _execution_failure(request, exc, node="builder.correction")})

    def _render_prompt(self, request: TaskResearchRequest, *, tool_names=None) -> tuple[str, str]:
        variables = {
            "novelty_point_json": json.dumps(
                _project_novelty_point(request.novelty_point), ensure_ascii=False
            ),
            "research_task_json": json.dumps(
                request.research_task.model_dump(mode="json"), ensure_ascii=False
            ),
            "search_plan_json": json.dumps(
                _project_search_plan(request.search_plan, guided_reading=self.config.guided_reading),
                ensure_ascii=False,
            ),
        }
        if self.config.guided_reading:
            library = self.prompts or PromptLibrary(Path(__file__).resolve().parents[1] / "prompts")
            name = researcher_exploration_prompt(self.config.prompt_name, guided_reading=True)
            decision = self._capability_note(tool_names)
            # Custom templates may still have the legacy placeholder. It now
            # describes the exploration-only contract without advertising cards.
            variables.update(
                decision_instruction=decision,
                finish_schema_json=json.dumps({"phase": "exploration", "decision": decision}, ensure_ascii=False),
            )
            rendered = library.render(name, **variables)
            if name == GUIDED_EXPLORATION_PROMPT:
                return rendered.system, rendered.user
            return (
                rendered.system + "\n\nCurrent phase: exploration only. " + decision
                + " The Harness generates cards separately after the action menu ends.",
                rendered.user,
            )
        variables["finish_schema_json"] = json.dumps(
            ResearchFinishDraft.model_json_schema(), ensure_ascii=False,
        )
        recovery_note = ("\nRuntime-owned recovery directive (tool permissions are enforced): " +
                         request.recovery.model_dump_json() if request.recovery else "")
        if self.prompts is not None:
            rendered = self.prompts.render(self.config.prompt_name, **variables)
            return rendered.system + self._research_skills(), rendered.user + "\n\n" + self._capability_note(tool_names) + recovery_note
        return (
            "Use only registered tools. Finish with strict ResearchFinishDraft JSON. "
            "Never invent provenance handles." + self._research_skills(),
            "\n".join(f"{key}: {value}" for key, value in variables.items()) + "\n" + self._capability_note(tool_names) + recovery_note,
        )

    @staticmethod
    def _research_skills() -> str:
        root = Path(__file__).resolve().parents[1] / "skills"
        return "\n\n" + "\n\n".join(
            (root / name / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[-1].strip()
            for name in ("database_research", "web_supplement")
        )

    def _capability_note(self, tool_names=None):
        if self.config.guided_reading:
            if self.config.text_choices:
                return "Return one JSON object with only option_id. The Harness executes the selected action."
            return (
                "Available tools: choose_research_action only. "
                "Call it with one current option_id. The Harness executes the selected action."
            )
        names = (tuple(tool_names) if tool_names is not None else
                 self.tools.names + (("submit_evidence",) if self.config.enable_evidence_checkpoint else ()))
        note = "Available tools: " + ", ".join(names) + ". "
        if "browser" not in names:
            note += (
                "browser is unavailable. Web search is discovery only: do not attempt "
                "browser for web snippets. Use source_record_id only for a database candidate "
                "returned by the database tool. For other materials use actual artifact IDs "
                "from available tools. Do not repeat "
                "web searches when there is no acquisition path. Finish with available evidence "
                "or explain the acquisition limitation."
            )
        if self.config.enable_evidence_checkpoint:
            note += (" After a useful Reader result, submit grounded partial cards with submit_evidence "
                     "before further exploration; accepted cards survive later execution failure. "
                     "This shares the existing tool-call budget and does not imply final Validator/Reviewer approval. "
                     "The original ResearchFinishDraft final response is still required.")
        return note


def _parse_finish(content):
    payload = json.loads(_extract_finish_json(content))
    warnings = []
    if isinstance(payload, dict) and isinstance(payload.get("cards"), list) and payload["cards"]:
        if payload.get("no_evidence_reason") is not None:
            warnings.append("moved conflicting no_evidence_reason to warnings: " + str(payload["no_evidence_reason"]))
            payload = {**payload, "no_evidence_reason": None}
    return ResearchFinishDraft.model_validate(payload), warnings


def _trusted_reads(trace) -> tuple[list[ReferenceReadResult], list[str]]:
    reads: list[ReferenceReadResult] = []
    warnings: list[str] = []
    for event in trace:
        observation = event.observation
        if (event.kind != "tool_result" or observation is None
                or observation.tool_name != "reader" or not observation.succeeded):
            continue
        if "record_result" in observation.payload:
            continue  # Record citations are replayed by handle and locator.
        rows = observation.payload.get("read_results", [observation.payload.get("read_result")])
        for row in rows:
            try:
                reads.append(ReferenceReadResult.model_validate(row))
            except (ValidationError, ValueError, TypeError) as exc:
                warnings.append(f"ignored malformed reader observation: {_safe_error(exc)}")
    return reads, warnings


def _search_audit(trace, *, successful_only: bool = False) -> list[SearchExecution]:
    executions = {}
    for event in trace:
        observation = event.observation
        if event.kind != "tool_result" or observation is None:
            continue
        if successful_only and not observation.succeeded:
            continue
        if observation.tool_name not in {"database_search", "structured_source_retrieval"}:
            continue
        payload = observation.payload
        bundle = payload.get("research_bundle") or payload.get("bundle") or {}
        rows = payload.get("search_executions", [])
        rows = rows if isinstance(rows, list) else []
        if isinstance(bundle, dict):
            nested = bundle.get("search_executions", [])
            rows = [*rows, *(nested if isinstance(nested, list) else [])]
        for row in rows:
            try:
                execution = SearchExecution.model_validate(row)
                executions[(execution.execution_id, execution.started_at)] = execution
            except (ValidationError, ValueError, TypeError):
                continue  # Malformed audit metadata must never discard evidence.
    return list(executions.values())


def _trusted_bundles(trace) -> tuple[list[ResearchBundle], list[str]]:
    bundles: list[ResearchBundle] = []
    warnings: list[str] = []
    for event in trace:
        observation = event.observation
        if event.kind != "tool_result" or observation is None:
            continue
        payload = observation.payload.get("research_bundle")
        if not observation.succeeded:
            if (observation.tool_name != "database_search" or not isinstance(payload, dict)
                    or not payload.get("route_decisions")):
                continue
            # A failed FB4 search may have no actual query (e.g. compilation failed).
            # Preserve its decisions and errors without admitting any materials.
            failed_rows = [row for row in payload.get("search_executions", []) if isinstance(row, dict)
                           and row.get("status") in {"failed", "not_run"} and not row.get("results")]
            payload = {key: payload[key] for key in (
                "bundle_id", "producer", "route_decisions", "execution_failures", "warnings",
            ) if key in payload}
            payload["search_executions"] = failed_rows
        if payload is None and observation.tool_name == "structured_source_retrieval":
            payload = observation.payload.get("bundle")
        if payload is None:
            continue
        try:
            bundles.append(ResearchBundle.model_validate(payload))
        except (ValidationError, ValueError, TypeError) as exc:
            warnings.append(f"ignored malformed research bundle: {_safe_error(exc)}")
    return bundles, warnings


def _turns_in_trace(trace) -> int:
    return sum(event.kind == "assistant_response" for event in trace)


def _partial(
    request, *, reads=None, bundles=None, warnings=None, steps=0, failures=None
) -> TaskResearchResult:
    return TaskResearchResult(
        task_id=request.research_task.task_id,
        novelty_point_id=request.novelty_point.point_id,
        status=TaskResearchStatus.PARTIAL,
        read_results=reads or [],
        research_bundles=bundles or [],
        warnings=warnings or [],
        steps_used=steps,
        execution_failures=failures or [],
    )


def _safe_error(exc: Exception) -> str:
    detail = f"{type(exc).__name__}: {exc}"
    if exc.__cause__ is not None:
        detail += f"; caused by {type(exc.__cause__).__name__}: {exc.__cause__}"
    return detail[:500]

def _project_novelty_point(point: Any) -> dict:
    """模型上下文投影：剔除 ``source_locations``。

    ``source_locations`` 是 PointExtractor 生成的、给人看的定位提示，**不保证
    逐字**——它会顺手清理 PDF 抽取残留（例如把 ``(model F _ { 2 } ) ) )`` 去掉）。
    但字符串本身带引号、还标着章节，模型会把它当成现成的引文直接写进 finish
    draft，随后必然被 EvidenceCardBuilder 判为 ungrounded，白白作废整轮检索。
    引文只应来自成功的 Reader 观测，因此这里不把它暴露给模型。
    """

    payload = point.model_dump(mode="json")
    payload.pop("source_locations", None)
    return payload


def _project_search_plan(plan: SearchPlan, *, guided_reading: bool = False) -> dict:
    """Project the route semantics needed for guided exploration."""

    return {
        "concepts": [
            {
                "terms": list(concept.terms),
                "role": concept.role,
                "alias": list(concept.alias),
            }
            for concept in plan.concepts
        ],
        "strategies": [
            project_search_route(strategy) if guided_reading else {"expression": strategy.expression}
            for strategy in plan.strategies
        ],
    }


def _failure_scope(request):
    return FailureScope(paper_id=request.subject_paper_id, run_id=request.run_id,
        point_id=request.novelty_point.point_id, task_id=request.research_task.task_id)


def _execution_failure(request, exc, *, default=FailureCode.UNKNOWN, node="researcher.execute"):
    """Classify explicit exception facts, never infer a scientific negative."""
    from backend.env.model_client import (ModelCallBudgetExceeded, ModelContextAdmissionError,
        ModelTransportTimeout, ModelClientError)
    from ..core.tool_call_harness import ToolCallBudgetExhausted
    chain, seen = [], set()
    current = exc
    while current is not None and id(current) not in seen:
        seen.add(id(current))
        chain.append(current)
        current = current.__cause__
    code = default
    for error in reversed(chain):
        if isinstance(error, CodedFailure):
            code = error.code
        elif isinstance(error, ModelCallBudgetExceeded):
            code = FailureCode.MODEL_CALL_BUDGET
        elif isinstance(error, ToolCallBudgetExhausted):
            code = _budget_code(error.trace)
        elif isinstance(error, ModelContextAdmissionError):
            code = (FailureCode.MODEL_CONTEXT_LIMIT if error.code == 'CONTEXT_LIMIT_EXCEEDED'
                    else FailureCode.MODEL_CONTEXT_UNAVAILABLE)
        elif isinstance(error, (ModelTransportTimeout, TimeoutError)):
            code = FailureCode.MODEL_TIMEOUT
        elif isinstance(error, ModelClientError):
            code = model_failure_code(error)
        elif isinstance(error, (ValidationError, json.JSONDecodeError)):
            code = output_failure_code(error)
    return make_failure(code, scope=_failure_scope(request).model_copy(update={"node": node}),
        message='Task execution did not complete; preserved observations do not establish a scientific conclusion.',
        occurrence_id=type(exc).__name__)


def _observed_tool_failures(trace, request):
    failures = []
    for index, event in enumerate(trace):
        observation = event.observation
        if event.kind != 'tool_result' or observation is None:
            continue
        payload = observation.payload
        declared = [*payload.get('execution_issues', [])]
        if payload.get('failure'):
            declared.append(payload['failure'])
        for value in declared:
            try:
                failures.append(FailureEvent.model_validate(value))
            except (ValueError, TypeError):
                failures.append(make_failure(FailureCode.UNKNOWN, scope=_failure_scope(request),
                    message='Tool failure metadata did not satisfy the failure contract; observations are retained.',
                    occurrence_id=f'{index}-invalid-audit'))
        errors = list(payload.get('read_errors', []))
        if not observation.succeeded and not declared and not errors:
            errors = [{'error_type':payload.get('error_type')}]
        for error_index, error in enumerate(errors):
            if error.get('error_type') == 'ReaderUnavailable' and declared:
                continue
            code = {'PermissionError':FailureCode.TOOL_SCOPE,
                    'ValidationError':FailureCode.TOOL_ARGUMENTS}.get(error.get('error_type'),FailureCode.UNKNOWN)
            if observation.tool_name == 'reader' and error.get('error_type') in {'OSError','FileNotFoundError'}:
                code = FailureCode.MATERIAL_UNAVAILABLE
            failures.append(make_failure(code, scope=_failure_scope(request).model_copy(update={
                'artifact_id':error.get('artifact_id')}),
                message='A tool operation failed; successful observations from this task remain available.',
                occurrence_id=f'{index}-{error_index}-{observation.tool_name}'))
    return failures


def _budget_code(trace):
    return next((event.failure_code for event in reversed(trace)
                 if event.failure_code is not None and failure_family(event.failure_code) == FailureCode.BUDGET_EXHAUSTED),
                FailureCode.BUDGET_EXHAUSTED)


def _harness_diagnostics(trace, request):
    # Historical observations, not unresolved blockers: a later choice may succeed.
    return [make_failure(event.failure_code,
                scope=_failure_scope(request).model_copy(update={"node": "harness.execute"}),
                message="Harness recorded a rejected decision or execution boundary.",
                occurrence_id=f"trace-{index}")
            for index, event in enumerate(trace) if event.kind == "error" and event.failure_code is not None]
