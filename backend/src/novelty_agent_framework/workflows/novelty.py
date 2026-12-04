"""基于 LangGraph 的论文查新总分总工作流。"""

from __future__ import annotations

import asyncio
import contextvars
import hashlib
import inspect
import json
import re
import threading
import uuid
from collections.abc import Awaitable
from dataclasses import replace
from pathlib import Path
from typing import Any, Callable, Mapping, TypeVar, cast

from langgraph.graph import END, START, StateGraph
from langgraph.types import Send
from pydantic import ValidationError

from novelty_agent_framework.core.errors import WorkflowExecutionError
from novelty_agent_framework.core.integrity_gates import (
    validate_report_integrity,
    validate_review_integrity,
)
from novelty_agent_framework.core.report_binding import (
    assemble_report,
    bind_point_lifecycle_to_report,
    bind_search_coverage_to_report,
)
from novelty_agent_framework.core.target_paper_identity import identity_from_paper
from novelty_agent_framework.core.publication_timing import publication_scope
from novelty_agent_framework.core.runtime_artifacts import (
    RuntimeDebugConfig,
    RuntimeArtifactManager,
    current_runtime_artifacts,
    provider_request_budget_task,
)
from novelty_agent_framework.persistence import (
    ReferenceStore,
    persist_evidence_cards,
    validator_sources_index,
    persist_novelty_points,
    persist_novelty_reviews,
    persist_reviewer_artifact,
    persist_integrity_audit,
    persist_report,
    persist_retrieval_plans,
    persist_task_research_result,
    persist_task_retrieval_audit,
    persist_workflow_input,
)
from novelty_agent_framework.tools.renderer import render_report
from novelty_agent_framework.report_inputs import report_digest

from ..schemas.domain import parse_card_review

from ..agents import (
    DefaultEvidenceValidator,
    DemoCoordinator,
    DemoPointExtractor,
    DemoSearchPlanner,
    DemoTaskResearcher,
    build_paper_digest,
)
from ..schemas import (
    EvidenceCard,
    InsufficientFinalEvidence,
    IssueSeverity,
    NoveltyBrief,
    NoveltyPoint,
    NoveltyPointReview,
    NoveltyPointReviewRequest,
    ReviewStatus,
    SupplementRequest,
    NoveltyReport,
    NoveltyRunResult,
    PaperInput,
    RejectedEvidence,
    ResearchTask,
    SearchPlan,
    TaskResearchRequest,
    TaskResearchResult,
    TaskResearchStatus,
    WorkflowIssue,
)
from .state import NoveltyState, NoveltyWorkflowConfig, NoveltyWorkflowServices
from .report_publication import publication_step, render_approved_reports, require_approval, uses_standard_role
from ..core.supplement_input import build_supplement_input, persisted_material_index
from ..schemas.supplement_planning import SupplementPlanningResult
from ..core.recovery_policy import plan_recovery
from ..core.recovery_planning import (SUPPLEMENT_ACTIONS, recovery_attempts, decision_key,
    validate_planning_result, validate_supplement_tasks, INITIAL_PLANNING, task_validation_error)
from ..schemas.failures import RecoveryAction, RecoveryDecision, FailureCode, FailureScope, make_failure

T = TypeVar("T")
ProgressCallback = Callable[[str, int | None], None | Awaitable[None]]


def _metadata_startup_detail(exc: Exception) -> str:
    """Expose only known constant configuration diagnostics, never exception text."""
    if type(exc).__name__ == "ProviderConfigurationError":
        known = {
            "timeout must be positive and finite": "timeout_invalid",
            "ip_family must be auto, ipv4, or ipv6": "ip_family_invalid",
            "DOI API base_url must be an HTTPS origin without credentials": "base_url_invalid",
            "user_agent must contain printable ASCII": "user_agent_invalid",
            "request policy delays must be finite": "request_policy_delays_invalid",
            "min_interval_seconds must be non-negative": "min_interval_invalid",
            "max_retries must be non-negative": "max_retries_invalid",
            "retry_backoff_seconds must be non-negative": "retry_backoff_invalid",
            "max_retry_after_seconds must be non-negative": "max_retry_after_invalid",
            "DOI lookup sources do not provide a query adapter": "query_adapter_unsupported",
        }
        return known.get(str(exc), "provider_configuration_invalid")
    return "unspecified"

_progress_callback: contextvars.ContextVar[ProgressCallback | None] = (
    contextvars.ContextVar("novelty_progress_callback", default=None)
)

_STAGE_NAMES = (
    "extract_points",
    "plan",
    "dispatch_planning_tasks",
    "plan_research_task",
    "dispatch_research_tasks",
    "run_research_task",
    "validate_evidence",
    "review_evidence",
    "validate_synthesis_input",
    "check_final_evidence_sufficiency",
    "plan_supplement",
    "synthesize_report",
    "validate_report_integrity",
    "persist_report",
    "render_report",
)


async def _resolve(value: T | Awaitable[T]) -> T:
    """兼容同步实现和异步实现，便于接入不同模型 SDK。"""

    if inspect.isawaitable(value):
        return await cast(Awaitable[T], value)
    return value


def _safe_error(exc: Exception) -> str:
    message = re.sub(
        r"(?i)(api[_-]?key|authorization|cookie)\s*[:=]\s*\S+",
        r"\1=<redacted>",
        str(exc),
    )
    message = re.sub(r"(?:/[\w. -]+){2,}", "<path>", message)
    return f"{type(exc).__name__}: {message}"[:1000]


def _insufficient_point_review(
    point_id: str, reason: str
) -> NoveltyPointReview:
    """Workflow execution fallback; no semantic evidence judgment took place."""
    return NoveltyPointReview(
        novelty_point_id=point_id,
        status=ReviewStatus.INSUFFICIENT_EVIDENCE,
        supplement_request=SupplementRequest(reason=reason),
        incomplete_reason="technical_error",
    )


class NoveltyWorkflow:
    """把规划、并行调研、证据门控和汇总组织成可运行闭环。"""

    @classmethod
    def default(
        cls, *, output_root: str | Path | None = None
    ) -> "NoveltyWorkflow":
        """构造默认查新工作流。

        当前项目采用固定 Agent 组合，因此默认装配逻辑直接放在工作流类中。
        """

        config = None
        if output_root is not None:
            config = NoveltyWorkflowConfig(
                runtime_debug=RuntimeDebugConfig(
                    output_root=Path(output_root),
                    archive_root=Path(output_root) / "runtime-archive",
                )
            )
        return cls(
            NoveltyWorkflowServices(
                coordinator=DemoCoordinator(),
                task_researcher=DemoTaskResearcher(),
                search_planner=DemoSearchPlanner(),
                point_extractor=DemoPointExtractor(),
            ),
            config=config,
            output_root=output_root,
        )

    def __init__(
        self,
        services: NoveltyWorkflowServices,
        config: NoveltyWorkflowConfig | None = None,
        *,
        runtime_config: Mapping[str, Any] | None = None,
        output_root: str | Path | None = None,
    ) -> None:
        self.services = services
        self.config = config or NoveltyWorkflowConfig()
        self.output_root = Path(
            output_root
            if output_root is not None
            else self.config.runtime_debug.output_root
        )
        if Path(self.config.runtime_debug.output_root) != self.output_root:
            self.config = replace(
                self.config,
                runtime_debug=replace(
                    self.config.runtime_debug, output_root=self.output_root
                ),
            )
        self.validator = services.validator or DefaultEvidenceValidator()
        # A workflow instance can serve concurrent runs; never share owned clients
        # between run contexts or close one run's service from another run.
        self._run_validator = contextvars.ContextVar(f"validator_{id(self)}", default=None)
        self._run_lock = threading.Lock()
        self.point_extractor = services.point_extractor or DemoPointExtractor()
        evidence_builder = getattr(services.task_researcher, "evidence_builder", None)
        self.reference_store = (
            getattr(evidence_builder, "reference_store", None)
            or getattr(services.task_researcher, "reference_store", None)
            or ReferenceStore(self.output_root)
        )
        self.runtime_config = dict(runtime_config or {})
        # Remember the configured extractor even if a caller supplies precomputed points.
        self._configured_gate_b = uses_standard_role(services)
        self._require_gate_b = self._configured_gate_b
        self.last_runtime_run_id: str | None = None
        self.last_rendered_report_path: str | None = None
        self.last_rendered_report_paths: dict[str, str] = {}
        self.graph = self._build_graph()

    def _build_graph(self) -> Any:
        builder = StateGraph(NoveltyState)
        builder.add_node(
            "extract_points", self._record_stage("extract_points", self._extract_points)
        )
        builder.add_node("plan", self._record_stage("plan", self._plan))
        builder.add_node(
            "dispatch_planning_tasks",
            self._record_stage("dispatch_planning_tasks", self._dispatch_node),
        )
        builder.add_node(
            "plan_research_task",
            self._record_stage("plan_research_task", self._plan_research_task),
        )
        builder.add_node(
            "dispatch_research_tasks",
            self._record_stage("dispatch_research_tasks", self._dispatch_node),
        )
        builder.add_node(
            "run_research_task",
            self._record_stage("run_research_task", self._run_research_task),
        )
        builder.add_node(
            "validate_evidence",
            self._record_stage("validate_evidence", self._validate_evidence),
        )
        builder.add_node(
            "review_evidence",
            self._record_stage("review_evidence", self._review_evidence),
        )
        builder.add_node(
            "validate_synthesis_input",
            self._record_stage(
                "validate_synthesis_input", self._validate_synthesis_input
            ),
        )
        builder.add_node(
            "check_final_evidence_sufficiency",
            self._record_stage(
                "check_final_evidence_sufficiency",
                self._check_final_evidence_sufficiency,
            ),
        )
        builder.add_node(
            "plan_supplement",
            self._record_stage("plan_supplement", self._plan_supplement),
        )
        builder.add_node(
            "synthesize_report",
            self._record_stage("synthesize_report", self._synthesize_report),
        )
        builder.add_node(
            "validate_report_integrity",
            self._record_stage(
                "validate_report_integrity", self._validate_report_integrity
            ),
        )
        builder.add_node(
            "persist_report",
            self._record_stage("persist_report", self._persist_report),
        )
        builder.add_node(
            "render_report",
            self._record_stage("render_report", self._render_report),
        )

        builder.add_edge(START, "extract_points")
        builder.add_edge("extract_points", "plan")
        builder.add_edge("plan", "dispatch_planning_tasks")
        builder.add_conditional_edges(
            "dispatch_planning_tasks",
            self._dispatch_planning_tasks,
            ["plan_research_task", "dispatch_research_tasks"],
        )
        builder.add_edge("plan_research_task", "dispatch_research_tasks")
        builder.add_conditional_edges(
            "dispatch_research_tasks",
            self._dispatch_research_tasks,
            ["run_research_task", "validate_evidence"],
        )
        builder.add_edge("run_research_task", "validate_evidence")
        builder.add_edge("validate_evidence", "review_evidence")
        builder.add_edge("review_evidence", "validate_synthesis_input")
        builder.add_edge(
            "validate_synthesis_input", "check_final_evidence_sufficiency"
        )
        builder.add_conditional_edges(
            "check_final_evidence_sufficiency",
            self._route_after_evidence_sufficiency_check,
            {
                "supplement": "plan_supplement",
                "synthesize": "synthesize_report",
            },
        )
        builder.add_conditional_edges("plan_supplement", self._route_after_supplement_plan,
                                      ["dispatch_planning_tasks", "synthesize_report"])
        builder.add_edge("synthesize_report", "validate_report_integrity")
        builder.add_edge("validate_report_integrity", "persist_report")
        builder.add_edge("persist_report", "render_report")
        builder.add_edge("render_report", END)
        return builder.compile()

    @staticmethod
    def _record_stage(
        stage_name: str,
        function: Callable[[NoveltyState], Awaitable[dict[str, Any]]],
    ) -> Callable[[NoveltyState], Awaitable[dict[str, Any]]]:
        """Instrument a graph node without giving business agents artifact duties."""

        async def recorded(state: NoveltyState) -> dict[str, Any]:
            callback = _progress_callback.get()
            if callback is not None:
                await _resolve(callback(stage_name, state.get("rounds") or None))
            runtime = current_runtime_artifacts()
            if runtime is None:
                return await function(state)
            handle = runtime.start_stage(stage_name, state)
            try:
                output = await function(state)
            except BaseException as exc:
                runtime.fail_stage(handle, exc)
                raise
            runtime.finish_stage(handle, output)
            return output

        recorded.__name__ = f"runtime_recorded_{stage_name}"
        return recorded

    async def _extract_points(self, state: NoveltyState) -> dict[str, Any]:
        from ..core.paper_reading import PaperReader, PaperReadingError
        from ..persistence import _atomic_write_json
        workspace, reference = persist_workflow_input(
            state["paper"],
            output_root=self.output_root,
            run_id=state.get("run_id"),
            with_reading_reference=True,
            require_gate_b=self._require_gate_b,
        )

        def record_trace(trace: dict[str, Any]) -> None:
            _atomic_write_json(workspace / "point_extraction_trace.json", trace)
            _atomic_write_json(workspace / Path(reference.index_path).parent / "point_extraction_trace.json", trace)
            runtime = current_runtime_artifacts()
            if runtime is not None:
                runtime.record_diagnostic_artifact("point_extraction_trace.json", trace)

        extraction_started = False
        try:
            persisted_paper, _ = PaperReader(reference).load()
            digest = build_paper_digest(persisted_paper).model_copy(update={"paper_source": reference})
            try:
                extraction_started = True
                points_value = self.point_extractor.extract(
                    digest,
                    previous_brief=None,
                    attempt=1,
                )
                points = list(await _resolve(points_value))
            finally:
                trace = getattr(self.point_extractor, "last_trace", None)
                if trace:
                    record_trace(trace)
            validated = [
                point
                if isinstance(point, NoveltyPoint)
                else NoveltyPoint.model_validate(point)
                for point in points
            ]
        except (ValidationError, TypeError, ValueError) as exc:
            if not extraction_started and isinstance(exc, PaperReadingError):
                record_trace({"paper_id": state["paper"].paper_id, "execution_status": "failed",
                    "reading": {"reference": reference.model_dump(mode="json"), "status": "failed",
                        "events": [{"code": exc.code.value, "node": "extract_points.load",
                                    "message": str(exc), "action": "stop"}]}})
            raise WorkflowExecutionError(f"查新点提取失败：{exc}") from exc
        if not validated:
            raise WorkflowExecutionError("查新点提取结果为空")
        # 测试版持久化：写入该论文独立工作目录（后续可替换为数据库存储）
        persist_novelty_points(
            state["paper"], validated, output_root=self.output_root, run_id=state.get("run_id")
        )
        missing_english = [
            point.point_id
            for point in validated
            if not point.claim_en or not point.technical_features_en
        ]
        issues: list[WorkflowIssue] = []
        trace = getattr(self.point_extractor, "last_trace", None)
        if trace and trace.get("scope_status") == "pending_coverage":
            issues.append(WorkflowIssue(
                node="extract_points", code="point_coverage_unresolved",
                message="候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。",
                severity=IssueSeverity.WARNING,
            ))
        if missing_english:
            issues.append(
                WorkflowIssue(
                    node="extract_points",
                    code="missing_english_point",
                    message=(
                        "以下查新点缺少完整英文表述；英文检索任务将由 SearchPlanner "
                        "基于中文内容生成英文检索表达："
                        + ", ".join(missing_english)
                    ),
                    severity=IssueSeverity.WARNING,
                )
            )
        coverage = {}
        if trace:
            coverage = {key: trace[key] for key in (
                "coverage_complete", "semantic_completeness_verified", "semantic_review_passed",
                "scope_status", "execution_status", "exit_reason",
            ) if key in trace}
            coverage["unread_segments"] = trace.get("reading", {}).get("unread_segments", [])
            coverage["read_chars"] = trace.get("budgets", {}).get("read_chars", 0)
        return {"novelty_points": validated, "issues": issues, "point_coverage": coverage}

    async def _plan(self, state: NoveltyState) -> dict[str, Any]:
        try:
            brief_value = self.services.coordinator.plan(
                state["paper"],
                points=state.get("novelty_points", []),
                attempt=1,
            )
            brief = NoveltyBrief.model_validate(await _resolve(brief_value))
        except (ValidationError, TypeError, ValueError) as exc:
            raise WorkflowExecutionError(f"Coordinator 未生成合法 NoveltyBrief：{exc}") from exc

        # Initial work is the first planning type of the same task gate used by
        # supplements. Its targets come from extraction, never from task claims.
        points = state.get("novelty_points", [])
        if brief.novelty_points != points:
            raise task_validation_error(FailureCode.COORDINATOR_TASK_BINDING,
                "Coordinator 首轮规划不能修改原始查新点")
        languages = getattr(self.services.coordinator, "research_languages", ("zh", "en"))
        validate_supplement_tasks(brief.research_tasks, brief=brief, decisions=(),
            languages=languages, attempt=1, planning_type=INITIAL_PLANNING)

        return {
            "brief": brief,
            "research_tasks": list(brief.research_tasks),
            "all_research_tasks": list(brief.research_tasks),
            "rounds": 1,
        }

    async def _dispatch_node(self, state: NoveltyState) -> dict[str, Any]:
        """显式 fan-out 汇合点；不把全局状态传入任务 Researcher。"""

        return {}

    async def _dispatch_planning_tasks(self, state: NoveltyState):
        tasks = state.get("research_tasks", [])
        if not tasks:
            return "dispatch_research_tasks"
        points = {item.point_id: item for item in state.get("novelty_points", [])}
        # Defensive boundary for direct dispatch callers; never silently drop a task.
        if len(points) != len(state.get("novelty_points", [])):
            raise task_validation_error(FailureCode.COORDINATOR_POINT_DUPLICATE, "查新点 ID 重复")
        for task in tasks:
            if task.novelty_point_id not in points:
                raise task_validation_error(FailureCode.COORDINATOR_POINT_SCOPE,
                    f"任务引用了未知查新点：{task.novelty_point_id}")
        sends = [
            Send(
                "plan_research_task",
                {
                    "current_point": points[task.novelty_point_id],
                    "current_task": task,
                    "subject_paper_id": state["paper"].paper_id,
                    "recovery_search_plans": state.get("recovery_search_plans", {}),
                },
            )
            for task in tasks
        ]
        return sends or "dispatch_research_tasks"

    async def _plan_research_task(self, state: NoveltyState) -> dict[str, Any]:
        point = state["current_point"]
        task = state["current_task"]
        prior_plan = state.get("recovery_search_plans", {}).get(_recovery_key(point.point_id, task.task_id))
        if prior_plan is not None:
            return {"search_plans": [prior_plan]}
        # Planner owns bounded correction. A terminal failure must propagate to
        # the graph; it is not a completed research result or an evidence gap.
        planner = self.services.search_planner
        async_plan = getattr(planner, "aplan", None)
        if callable(async_plan):
            plan_value = await async_plan(point, task)
        else:
            # Legacy synchronous planners must not block graph fan-out.
            plan_value = await asyncio.to_thread(planner.plan, point, task)
        plan = SearchPlan.model_validate(await _resolve(plan_value))
        if plan.task_id != task.task_id or plan.novelty_point_id != point.point_id:
            raise WorkflowExecutionError(
                f"SearchPlan 与任务绑定不一致：{point.point_id} / {task.task_id}"
            )
        return {"search_plans": [plan]}

    async def _dispatch_research_tasks(self, state: NoveltyState):
        tasks = state.get("research_tasks", [])
        if not tasks:
            return "validate_evidence"
        _require_complete_search_plans(
            state.get("all_research_tasks", tasks), state.get("search_plans", [])
        )
        points = {item.point_id: item for item in state.get("novelty_points", [])}
        plans = {
            (item.novelty_point_id, item.task_id): item
            for item in state.get("search_plans", [])
        }
        persist_retrieval_plans(
            state["paper"],
            state.get("all_research_tasks", []),
            search_plans=state.get("search_plans", []),
            rounds=state.get("rounds", 0),
            point_order=[item.point_id for item in state.get("novelty_points", [])],
            output_root=self.output_root,
            run_id=state.get("run_id"),
        )
        sends = []
        for task in tasks:
            point = points.get(task.novelty_point_id)
            plan = plans.get((task.novelty_point_id, task.task_id))
            if point is None or plan is None:
                continue
            sends.append(
                Send(
                    "run_research_task",
                    {
                        "subject_paper_id": state["paper"].paper_id,
                        "run_id": state["run_id"],
                        "current_point": point,
                        "current_task": task,
                        "current_search_plan": plan,
                        "target_identity": identity_from_paper(state["paper"]),
                        **publication_scope(state["paper"], self.services.task_researcher),
                        "current_recovery": state.get("recovery_directives", {}).get(_recovery_key(point.point_id, task.task_id)),
                    },
                )
            )
        return sends or "validate_evidence"

    async def _run_research_task(self, state: NoveltyState) -> dict[str, Any]:
        task = state["current_task"]
        point = state["current_point"]
        request = TaskResearchRequest(
            subject_paper_id=state["subject_paper_id"],
            run_id=state["run_id"],
            novelty_point=point,
            research_task=task,
            search_plan=state["current_search_plan"],
            target_identity=state.get("target_identity"),
            publication_cutoff_year=state.get("publication_cutoff_year"),
            recovery=state.get("current_recovery"),
        )
        try:
            result = TaskResearchResult.model_validate(
                await self.services.task_researcher.ainvoke(request)
            )
            issues: list[WorkflowIssue] = []
        except Exception as exc:
            safe_error = _safe_error(exc)
            result = TaskResearchResult(
                task_id=task.task_id,
                novelty_point_id=point.point_id,
                status=TaskResearchStatus.FAILED,
                warnings=[f"task researcher failed: {safe_error}"],
                execution_failures=[make_failure(FailureCode.UNKNOWN, scope=FailureScope(
                    paper_id=request.subject_paper_id, run_id=request.run_id, point_id=point.point_id,
                    task_id=task.task_id), message="Research task raised an unclassified execution error.")],
                steps_used=0,
            )
            issues = [
                WorkflowIssue(
                    node="run_research_task",
                    code="research_task_failed",
                    message=(
                        f"调研任务 {point.point_id} / {task.task_id} 执行失败："
                        f"{safe_error}"
                    ),
                    task_id=task.task_id,
                )
            ]
        persist_task_research_result(
            state["subject_paper_id"],
            result,
            attempt=task.attempt,
            output_root=self.output_root,
            run_id=state.get("run_id"),
        )
        return {
            "task_research_results": [result],
            "raw_evidence": result.evidence,
            "raw_evidence_cards": result.evidence_cards,
            "issues": issues,
        }

    async def _validate_evidence(self, state: NoveltyState) -> dict[str, Any]:
        persist_task_retrieval_audit(
            state["paper"],
            state.get("all_research_tasks", []),
            state.get("task_research_results", []),
            search_plans=state.get("search_plans", []),
            rounds=state.get("rounds", 0),
            point_order=[item.point_id for item in state.get("novelty_points", [])],
            output_root=self.output_root,
            run_id=state.get("run_id"),
        )
        validator = self._run_validator.get() or self.validator
        validate = getattr(validator, "avalidate", validator.validate)
        result_value = validate(
            state.get("raw_evidence_cards", []),
            tasks=state.get("all_research_tasks", []),
            evidence=state.get("raw_evidence", []),
            novelty_points=state.get("novelty_points", []),
            paper_id=state["paper"].paper_id,
            reference_store=self.reference_store,
        )
        result = await _resolve(result_value)
        failures = list({event.event_id: event for event in (
            *state.get("failure_events", []), *getattr(result, "failure_events", ()),
        )}.values())
        self._persist_recovery_audit(state, [], failures, phase="validator",
                                     validator_integrity=result.integrity)

        rejected = [
            RejectedEvidence(card_id=card_id, reason=reason)
            for card_id, reason in result.rejected
        ]
        issues = [
            WorkflowIssue(
                node="validate_evidence",
                code=code,
                message=message,
                severity=IssueSeverity(severity),
                task_id=task_id,
            )
            for code, message, severity, task_id in result.issues
        ]
        validator_sources = [*state.get("validator_sources_history", []),
                             validator_sources_index(result.integrity)]
        persist_evidence_cards(
            state["paper"], raw_cards=state.get("raw_evidence_cards", []),
            validator_accepted_cards=result.accepted, accepted_cards=result.accepted,
            rejected_evidence=rejected, validator_sources=validator_sources,
            output_root=self.output_root, run_id=state.get("run_id"),
        )
        return {
            "evidence_integrity": result.integrity,
            "validator_sources_history": validator_sources,
            "failure_events": failures,
            "integrity_rejected_card_ids": result.integrity.get("provenance_rejected_card_ids", []),
            "validator_accepted_cards": list(result.accepted),
            "evidence_cards": list(result.accepted),
            "rejected_evidence": rejected,
            "issues": issues,
        }

    async def _review_evidence(self, state: NoveltyState) -> dict[str, Any]:
        """按 NoveltyPoint 综合证据；Reviewer 不过滤 Validator 放行的卡片。"""

        validator_accepted = state.get("validator_accepted_cards", state.get("evidence_cards", []))
        accepted = list(validator_accepted)
        rejected = list(state.get("rejected_evidence", []))
        reviews: list[NoveltyPointReview] = []
        decisions = []
        issues: list[WorkflowIssue] = []
        audit_decisions = None
        card_reviews = None
        summary_attempts = []

        if self.services.reviewer is None:
            reviews = [
                _insufficient_point_review(
                    point.point_id, "Reviewer 未启用，未执行查新点级信息判定。"
                )
                for point in state.get("novelty_points", [])
            ]
            issues = [
                WorkflowIssue(
                    node="review_evidence",
                    code="reviewer_unavailable",
                    message="Reviewer 未提供或未运行；该结果不是证据不足裁定。",
                    severity=IssueSeverity.ERROR,
                )
            ]
        else:
            try:
                # Detect the legacy signature before scheduling any point reviews.
                # A TypeError inside a modern reviewer must not restart a batch.
                inspect.signature(self.services.reviewer.review).bind(None)
                evidence_by_id = {
                    item.evidence_id: item for item in state.get("raw_evidence", [])
                }
                semaphore = asyncio.Semaphore(self.config.max_concurrency)
                two_stage = callable(getattr(self.services.reviewer, "review_card", None)) and callable(
                    getattr(self.services.reviewer, "summarize_reviews", None)
                )
                if two_stage:
                    card_reviews = [
                        {"index": index, "card_id": card.card_id,
                         "novelty_point_id": card.novelty_point_id,
                         "status": "pending", "review": None}
                        for index, card in enumerate(validator_accepted, 1)
                    ]
                def checkpoint():
                    # Synchronous single-event-loop write; workers never replace
                    # the file with their own partial view.
                    persist_reviewer_artifact(state["paper"], "card-reviews",
                        {"card_reviews": card_reviews, "phase": "card_review"},
                        output_root=self.output_root, run_id=state.get("run_id"))
                if two_stage:
                    checkpoint()

                async def review_point(point):
                    try:
                        with provider_request_budget_task(f"point:{point.point_id}", point_id=point.point_id):
                            return await invoke_point(point), None
                    except Exception as exc:
                        safe_error = _safe_error(exc)
                        return _insufficient_point_review(
                            point.point_id, f"Reviewer 执行失败：{safe_error}"
                        ), WorkflowIssue(
                            node="review_evidence", code="review_failed",
                            message=f"Reviewer {point.point_id} 执行失败：{safe_error}",
                            severity=IssueSeverity.ERROR,
                        )

                async def review_card(request, card):
                    with provider_request_budget_task(f"card:{card.novelty_point_id}:{card.card_id}",
                                                      point_id=card.novelty_point_id, card_id=card.card_id):
                        return await review_card_body(request, card)

                async def review_card_body(request, card):
                    row = next(r for r in card_reviews if r["card_id"] == card.card_id
                               and r["novelty_point_id"] == card.novelty_point_id)
                    async with semaphore:
                        row["status"] = "running"
                        checkpoint()
                        try:
                            single = NoveltyPointReviewRequest(
                                subject_paper_id=request.subject_paper_id,
                                publication_cutoff_year=request.publication_cutoff_year,
                                novelty_point=request.novelty_point, tasks=request.tasks,
                                cards=[card], evidence=[e for e in request.evidence
                                                       if e.evidence_id in card.evidence_ids],
                            )
                            result = parse_card_review(await _resolve(
                                self.services.reviewer.review_card(single)
                            ))
                            if result.novelty_point_id != card.novelty_point_id:
                                raise ValueError("card review returned a different point")
                            row.update(status="completed", review=result.model_dump(mode="json"))
                        except Exception as exc:
                            row.update(status="failed", error=_safe_error(exc))
                        checkpoint()
                    return row

                async def invoke_point(point):
                    point_cards = [
                        card for card in validator_accepted
                        if card.novelty_point_id == point.point_id
                    ]
                    requested_ids = {
                        evidence_id for card in point_cards
                        for evidence_id in card.evidence_ids
                    }
                    request = NoveltyPointReviewRequest(
                        subject_paper_id=state["paper"].paper_id,
                        **publication_scope(state["paper"], self.services.reviewer),
                        novelty_point=point,
                        tasks=[
                            task for task in state.get("all_research_tasks", [])
                            if task.novelty_point_id == point.point_id
                        ],
                        cards=point_cards,
                        evidence=[
                            evidence_by_id[evidence_id]
                            for evidence_id in requested_ids
                            if evidence_id in evidence_by_id
                            and evidence_by_id[evidence_id].novelty_point_id
                            == point.point_id
                        ],
                    )
                    if two_stage and request.cards and request.evidence:
                        rows = await asyncio.gather(*(review_card(request, card) for card in request.cards))
                        if all(row["status"] == "failed" for row in rows):
                            return _insufficient_point_review(point.point_id, "全部单卡评审执行失败。")
                        async with semaphore:
                            save_summary = getattr(self.services.reviewer, "summarize_with_checkpoint", None)
                            if callable(save_summary):
                                attempt = await _resolve(save_summary(request, rows, output_root=self.output_root,
                                    run_id=state.get("run_id", "untracked")))
                                review = attempt.review
                                summary_attempts.append({"point_id":point.point_id,
                                    **attempt.model_dump(mode="json")})
                            else:
                                review = await _resolve(self.services.reviewer.summarize_reviews(request, rows))
                    else:
                        async with semaphore:
                            review = await _resolve(self.services.reviewer.review(request))
                    review = NoveltyPointReview.model_validate(review)
                    if review.novelty_point_id != point.point_id:
                        raise ValueError("Reviewer returned a different novelty_point_id")
                    return review

                # gather preserves point order; persistence happens once after all
                # reviews finish. Each point receives all its cards and evidence.
                outcomes = await asyncio.gather(*(
                    review_point(point) for point in state.get("novelty_points", [])
                ))
                for review, issue in outcomes:
                    reviews.append(review)
                    if issue is not None:
                        issues.append(issue)
            except TypeError:
                # 迁移桥：兼容仍实现旧 cards/points/tasks 接口的外部 Reviewer。
                try:
                    result = await _resolve(
                        self.services.reviewer.review(
                            validator_accepted,
                            points=state.get("novelty_points", []),
                            tasks=state.get("all_research_tasks", []),
                        )
                    )
                except Exception as exc:
                    safe_error = _safe_error(exc)
                    accepted = []
                    reviews = [
                        _insufficient_point_review(
                            point.point_id, f"Reviewer 执行失败：{safe_error}"
                        )
                        for point in state.get("novelty_points", [])
                    ]
                    rejected.extend(
                        RejectedEvidence(card_id=card.card_id, reason="review_failed")
                        for card in validator_accepted
                    )
                    issues = [
                        WorkflowIssue(
                            node="review_evidence",
                            code="review_failed",
                            message=f"Reviewer 执行失败：{safe_error}",
                            severity=IssueSeverity.ERROR,
                        )
                    ]
                    result = None
                if result is None:
                    audit_decisions = decisions
                else:
                    accepted = list(result.accepted)
                    decisions = list(result.decisions)
                    rejected.extend(
                        RejectedEvidence(card_id=card_id, reason=reason)
                        for card_id, reason in result.rejected
                    )
                    issues = [
                        WorkflowIssue(
                            node="review_evidence",
                            code="needs_more_evidence",
                            message=f"证据卡 {card_id} 需要更多证据",
                        )
                        for card_id in result.needs_more
                    ]
                    issues.extend(
                        WorkflowIssue(
                            node="review_evidence",
                            code=decision.issues[0].code,
                            message=(
                                f"证据卡 {decision.card_id} 被审查拒绝："
                                f"{decision.issues[0].message}"
                            ),
                            severity=IssueSeverity(decision.issues[0].severity.value),
                        )
                        for decision in result.decisions
                        if decision.verdict.value == "reject" and decision.issues
                    )
                    audit_decisions = decisions
            except Exception as exc:
                safe_error = _safe_error(exc)
                reviewed_ids = {item.novelty_point_id for item in reviews}
                reviews.extend(
                    _insufficient_point_review(
                        point.point_id, f"Reviewer 执行失败：{safe_error}"
                    )
                    for point in state.get("novelty_points", [])
                    if point.point_id not in reviewed_ids
                )
                issues = [
                    WorkflowIssue(
                        node="review_evidence",
                        code="review_failed",
                        message=f"Reviewer 执行失败：{safe_error}",
                        severity=IssueSeverity.ERROR,
                    )
                ]

        persist_evidence_cards(
            state["paper"],
            raw_cards=state.get("raw_evidence_cards", []),
            validator_accepted_cards=(
                validator_accepted if self.services.reviewer else None
            ),
            review_decisions=audit_decisions,
            validator_sources=state.get("validator_sources_history"),
            validator_integrity=state.get("evidence_integrity"),
            accepted_cards=accepted,
            rejected_evidence=rejected,
            output_root=self.output_root,
            run_id=state.get("run_id"),
        )
        persist_reviewer_artifact(state["paper"], "card-reviews",
            {"card_reviews": card_reviews, "phase": "complete"},
            output_root=self.output_root, run_id=state.get("run_id"))
        persist_reviewer_artifact(state["paper"], "point-reviews",
            {"reviews": [r.model_dump(mode="json") for r in reviews]},
            output_root=self.output_root, run_id=state.get("run_id"))
        return {
            "evidence_cards": accepted,
            "rejected_evidence": rejected,
            "review_decisions": decisions,
            "novelty_reviews": reviews,
            "review_summary_attempts": summary_attempts,
            "review_card_results": card_reviews,
            "issues": issues,
        }

    async def _check_final_evidence_sufficiency(
        self, state: NoveltyState
    ) -> dict[str, Any]:
        """按查新点检查最终有效 EvidenceCard 数量是否达标。

        输入是 Validator 完成合法性和溯源核验后保留的 Card；Reviewer 只产出
        查新点级判断，不参与 Card 过滤。
        数量检查不评价语义质量；独立恢复策略结合技术执行事实和 Reviewer 缺口选择下一步。
        """
        brief = state["brief"]
        counts: dict[str, int] = {point.point_id: 0 for point in brief.novelty_points}
        for card in state.get("evidence_cards", []):
            if card.novelty_point_id in counts:
                counts[card.novelty_point_id] += 1

        configured_cut = self.config.min_final_evidence_cards_per_point
        insufficient = [
            InsufficientFinalEvidence(
                novelty_point_id=point.point_id,
                valid_card_count=counts[point.point_id],
                required_card_count=configured_cut,
            )
            for point in brief.novelty_points
            if counts[point.point_id] < configured_cut
        ]
        decisions, failures = plan_recovery(
            paper_id=state["paper"].paper_id, run_id=state.get("run_id"),
            points=brief.novelty_points, results=state.get("task_research_results", []),
            reviews=state.get("novelty_reviews", []), insufficient=insufficient,
            round_number=state.get("rounds", 1), max_rounds=self.config.max_rounds,
            provider_order=self.config.recovery_provider_order,
            history=state.get("recovery_history", []),
            current_task_keys={_task_key(t) for t in state.get("research_tasks", [])},
        )
        failures = list({event.event_id:event for event in [*state.get("failure_events", []), *failures]}.values())
        self._persist_recovery_audit(state, decisions, failures, phase="gate")
        history = [*state.get("recovery_history", []), *(d for d in state.get("recovery_decisions", [])
            if d.round_number is not None and d.round_number < state.get("rounds", 1))]
        return {"insufficient_final_evidence_points": insufficient,
                "recovery_decisions": decisions, "recovery_history": history, "failure_events": failures}

    async def _validate_synthesis_input(
        self, state: NoveltyState
    ) -> dict[str, Any]:
        """Gate A: validate Reviews; leave Validator's accepted Cards intact."""
        result = validate_review_integrity(
            state.get("novelty_reviews", []),
            evidence_cards=state.get("evidence_cards", []),
            evidence=state.get("raw_evidence", []),
            tasks=state.get("all_research_tasks", []),
            novelty_points=state.get("novelty_points", []),
            paper_id=state["paper"].paper_id,
            reference_store=self.reference_store,
            card_reviews=state.get("review_card_results") or [],
        )
        audit = result.audit()
        from ..core.review_pools import pool_payloads
        candidates, discarded = pool_payloads(result.reviews,
            state.get("evidence_cards", []), state.get("review_card_results"))
        for name, payload in (("candidates", candidates), ("discarded", discarded)):
            persist_reviewer_artifact(state["paper"], name, payload,
                output_root=self.output_root, run_id=state.get("run_id"))
        persist_integrity_audit(state["paper"], "gate-a", audit,
            output_root=self.output_root, run_id=state.get("run_id"))
        persist_novelty_reviews(
            state["paper"], result.reviews, output_root=self.output_root, run_id=state.get("run_id"),
            integrity=audit,
        )
        return {
            "novelty_reviews": list(result.reviews),
            "synthesis_integrity": audit,
            "issues": [WorkflowIssue(
                node="validate_synthesis_input", code="review_integrity",
                message=f"Review {item['novelty_point_id']}: {'; '.join(item['reasons'])}",
                severity=IssueSeverity.ERROR,
            ) for item in result.rejected],
        }

    async def _route_after_evidence_sufficiency_check(self, state: NoveltyState) -> str:
        actionable = any(d.action in SUPPLEMENT_ACTIONS for d in state.get("recovery_decisions", []))
        return "supplement" if actionable and state.get("rounds", 0) < self.config.max_rounds else "synthesize"

    async def _route_after_supplement_plan(self, state: NoveltyState) -> str:
        return "dispatch_planning_tasks" if state.get("research_tasks") else "synthesize_report"

    def _persist_recovery_audit(self, state, decisions, failures, *, phase, tasks=(), harness_audit=None,
                                validator_integrity=None):
        from ..persistence import _atomic_write_json, paper_workspace
        run_id = state.get("run_id") or "unscoped"
        if not re.fullmatch(r"[A-Za-z0-9_-]+", run_id):
            raise ValueError("Invalid recovery audit run ID")
        directory = paper_workspace(state["paper"], output_root=self.output_root) / "recovery" / run_id
        directory.mkdir(parents=True, exist_ok=True)
        _atomic_write_json(
            directory / f"round-{state.get('rounds', 1)}-{phase}.json",
            {"schema_version": 2, "run_id": run_id, "round": state.get("rounds", 1),
             "phase": phase, "failures": [f.model_dump(mode="json") for f in failures],
             "decisions": [d.model_dump(mode="json") for d in decisions],
             "tasks": [t.model_dump(mode="json") for t in tasks],
             **({"harness": harness_audit} if harness_audit is not None else {}),
             **({"validator_integrity": validator_integrity} if validator_integrity is not None else {}),
             "semantic_verdict_created": False},
        )

    async def _plan_supplement(self, state: NoveltyState) -> dict[str, Any]:
        """Every authorized task-level action must pass Coordinator planning."""
        decisions = state.get("recovery_decisions", [])
        active = [d for d in decisions if d.action in SUPPLEMENT_ACTIONS]
        if not active or state.get("rounds", 1) >= self.config.max_rounds:
            return {"research_tasks": [], "recovery_directives": {}, "recovery_search_plans": {}}
        next_round = state.get("rounds", 1) + 1
        old_tasks = state.get("all_research_tasks", state["brief"].research_tasks)
        history = recovery_attempts(old_tasks, state.get("task_research_results", []),
                                    run_id=state.get("run_id"))
        coordinator = self.services.coordinator
        languages = getattr(coordinator, "research_languages", None) or tuple(
            dict.fromkeys(t.language for t in old_tasks)) or ("en",)
        try:
            from ..persistence import paper_workspace, _atomic_write_json
            workspace = paper_workspace(state["paper"], output_root=self.output_root)
            run_id = state.get("run_id") or "unscoped"
            if not re.fullmatch(r"[A-Za-z0-9_-]+", run_id):
                raise ValueError("Invalid supplement input run ID")
            material_index = persisted_material_index(
                output_root=self.output_root, workspace=workspace, paper=state["paper"],
                points=state["brief"].novelty_points, cards=state.get("evidence_cards", []),
                tasks=old_tasks, results=state.get("task_research_results", []),
                reviews=state.get("novelty_reviews", []), decisions=active,
                run_id=run_id, round_number=state.get("rounds", 1),
            )
            planning_input = build_supplement_input(
                paper=state["paper"], brief=state["brief"], decisions=active,
                evidence=state.get("evidence_cards", []),
                gaps=state.get("insufficient_final_evidence_points", []),
                languages=languages, attempt=next_round, history=history,
                run_id=run_id, material_index=material_index,
            )
            directory = workspace / "recovery" / run_id
            directory.mkdir(parents=True, exist_ok=True)
            _atomic_write_json(directory / f"attempt-{next_round}-input.json",
                               planning_input.model_dump(mode="json"))
            kwargs = dict(
                planning_input=planning_input,
                material_root=self.output_root,
                brief=state["brief"],
                existing_evidence=state.get("evidence_cards", []),
                insufficient_final_evidence_points=state.get("insufficient_final_evidence_points", []),
                recovery_decisions=active, research_history=history, attempt=next_round,
            )
            method = coordinator.plan_supplement
            if inspect.iscoroutinefunction(method):
                value = await method(state["paper"], **kwargs)
            else:
                value = await asyncio.to_thread(method, state["paper"], **kwargs)
            outcome = SupplementPlanningResult.model_validate(await _resolve(value))
            brief = outcome.brief
            if brief.model_dump(exclude={"research_tasks"}) != state["brief"].model_dump(exclude={"research_tasks"}):
                raise task_validation_error(FailureCode.COORDINATOR_TASK_BINDING,
                    "Coordinator 补检规划不能修改已有 Brief 或查新点")
            planned_by_key, by_task = validate_planning_result(outcome, brief=state["brief"],
                decisions=active, languages=languages, attempt=next_round)
            tasks = brief.research_tasks
            old_keys = {_task_key(t) for t in old_tasks}
            if any(_task_key(t) in old_keys for t in tasks):
                raise task_validation_error(FailureCode.COORDINATOR_TASK_DUPLICATE, "补检任务 ID 与历史任务冲突")
            # Planner receives the recorded facts as well as the LLM's direction.
            # Keep prior generated context out of history to avoid recursive growth.
            tasks = [t.model_copy(update={"supplement_context": {
                    "decision": by_task[_task_key(t)].model_dump(mode="json"),
                    "count_gaps": [i.model_dump(mode="json") for i in
                        state.get("insufficient_final_evidence_points", [])
                        if i.novelty_point_id == t.novelty_point_id],
                    "previous_attempts": [h.model_dump(mode="json") for h in history
                                         if h.point_id == t.novelty_point_id],
                }}) for t in tasks]
            enriched = [planned_by_key.get(decision_key(d), d) for d in decisions]
            failures = list({f.event_id: f for f in [*state.get("failure_events", []), *outcome.failure_events]}.values())
        except Exception as exc:
            from ..core.failure_classification import model_failure_code, output_failure_code
            code = getattr(exc, "code", None) or (output_failure_code(exc) if isinstance(exc, (ValidationError, TypeError, ValueError)) else model_failure_code(exc))
            event = make_failure(code, scope=FailureScope(node="coordinator.plan_supplement",
                paper_id=state["paper"].paper_id, run_id=state.get("run_id"), attempt=next_round),
                message="Coordinator supplement planning failed; no replacement tasks were dispatched.",
                occurrence_id=f"supplement-round-{next_round}")
            failures = list({f.event_id: f for f in [*state.get("failure_events", []),
                *getattr(exc, "failure_events", []), event]}.values())
            stopped = [RecoveryDecision.model_validate({**d.model_dump(),
                "action": RecoveryAction.STOP, "reason": "Coordinator 补检规划失败；保留未解决缺口和已有结果。",
                "max_additional_attempts": 0, "coordinator_status": "failed", "planned_task_ids": [],
                "cause_event_ids": list(dict.fromkeys([*d.cause_event_ids, event.event_id]))})
                if d.action in SUPPLEMENT_ACTIONS else d for d in decisions]
            self._persist_recovery_audit(state, stopped, failures, phase="coordinator",
                                         harness_audit=getattr(exc, "harness_audit", None))
            return {"research_tasks": [], "recovery_decisions": stopped, "failure_events": failures,
                "recovery_directives": {}, "recovery_search_plans": {},
                "issues": [WorkflowIssue(node="plan_supplement", code=code.value,
                    message=f"Coordinator 补检规划失败：{_safe_error(exc)}", severity=IssueSeverity.ERROR)]}
        self._persist_recovery_audit(state, enriched, failures,
                                     phase="coordinator", tasks=tasks, harness_audit=outcome.harness_audit)
        failed = [d for d in enriched if d.coordinator_status == "failed"]
        by_event = {f.event_id: f for f in failures}
        issues = [WorkflowIssue(node="plan_supplement",
            code=by_event[d.cause_event_ids[-1]].code.value,
            message=f"触发码 {d.trigger_codes} 规划失败，目标 {d.point_id}；其他触发码独立执行。",
            severity=IssueSeverity.ERROR) for d in failed if d.cause_event_ids[-1] in by_event]
        return {
            "brief": state["brief"].model_copy(update={"research_tasks": tasks}),
            "research_tasks": tasks, "all_research_tasks": [*old_tasks, *tasks],
            **({"rounds": next_round} if tasks else {}), "recovery_decisions": enriched,
            "issues": issues,
            "failure_events": failures,
            "recovery_directives": {_recovery_key(t.novelty_point_id, t.task_id):
                                    by_task[_task_key(t)] for t in tasks},
            "recovery_search_plans": {},
        }

    async def _synthesize_report(self, state: NoveltyState) -> dict[str, Any]:
        from backend.env.dispatch_limits import check_materials, guard_materials
        from ..core.report_adoption import report_evidence_cards
        from .report_materials import ReportMaterialStop, report_material_check
        from .report_publication import record_material_stop
        integrity_rejected_ids = set(
            state.get("integrity_rejected_card_ids", [])
        )
        rejected_reasons = [
            f"{item.card_id}: {item.reason}"
            for item in state.get("rejected_evidence", [])
            if item.card_id not in integrity_rejected_ids
        ]
        try:
            synthesize = getattr(self.services.coordinator, "synthesize_draft", None) or self.services.coordinator.synthesize
            researcher = self.services.task_researcher
            standard = any(getattr(owner, "execution_mode", None) == "standard"
                           for owner in (researcher, getattr(researcher, "config", None)))
            check = (report_material_check(state, self.reference_store, standard=standard)
                     if self._require_gate_b else None)
            with guard_materials(check):
                check_materials()
                report_value = synthesize(
                    state["paper"],
                    brief=state["brief"],
                    evidence=report_evidence_cards(state.get("evidence_cards", []),
                                                   state.get("novelty_reviews", [])),
                    novelty_reviews=state.get("novelty_reviews", []),
                    rejected_evidence=rejected_reasons,
                    insufficient_final_evidence_points=state.get(
                        "insufficient_final_evidence_points", []
                    ),
                )
                draft = await _resolve(report_value)
                check_materials()
            with publication_step(state, self.output_root, "bind_report", {},
                                  required=self._require_gate_b, candidate=draft):
                return self._bind_report(state, draft, rejected_reasons)
        except ReportMaterialStop as exc:
            record_material_stop(self.output_root, exc)
            raise WorkflowExecutionError(str(exc)) from None
        except (ValidationError, TypeError, ValueError) as exc:
            raise WorkflowExecutionError(f"Coordinator 未生成合法 NoveltyReport：{exc}") from exc

    @staticmethod
    def _bind_report(state: NoveltyState, draft: Any, rejected_reasons: list[str]) -> dict[str, Any]:
        report = assemble_report(
            draft, paper_id=state["paper"].paper_id,
            evidence=state.get("raw_evidence", []),
            card_reviews=state.get("review_card_results", []),
            rejected_evidence=rejected_reasons,
            novelty_reviews=state.get("novelty_reviews", []),
            novelty_points=state.get("novelty_points", []),
            evidence_cards=state.get("evidence_cards", []),
        )
        if report.paper_id != state["paper"].paper_id:
            raise WorkflowExecutionError("NoveltyReport.paper_id 与输入论文不一致")
        report = bind_search_coverage_to_report(
            report,
            novelty_points=state.get("novelty_points", []),
            task_research_results=state.get("task_research_results", []),
        )
        scope_limitations = [issue.message for issue in state.get("issues", [])
                             if issue.code in {"point_deduplication_unresolved", "point_scope_below_target", "point_coverage_unresolved"}]
        if scope_limitations:
            report = report.model_copy(update={"limitations": list(dict.fromkeys(
                [*report.limitations, *scope_limitations]
            ))})
        partial_reviews = report.partial_card_reviews
        limitations = list(report.limitations)
        if partial_reviews:
            limitations.append("部分单卡核验已保存，但查新点汇总未完成；局部核验不能替代最终裁定。")
        terminal = [d for d in state.get("recovery_decisions", []) if d.action == RecoveryAction.STOP]
        limitations += [f"{d.point_id} 恢复停止：{d.reason}" for d in terminal]
        report = report.model_copy(update={
            "partial_card_reviews": partial_reviews,
            "execution_failures": [
                event.model_copy(update={"message": "本地材料完整性检查失败；具体检查项见 Validator 审计"})
                if event.code == FailureCode.VALIDATOR_METADATA_LOCAL_INTEGRITY else event
                for event in state.get("failure_events", [])
            ],
            "recovery_decisions": [*state.get("recovery_history", []), *state.get("recovery_decisions", [])],
            "point_coverage": state.get("point_coverage", {}),
            "limitations": list(dict.fromkeys(limitations)),
        })
        report = bind_point_lifecycle_to_report(report, state=state)
        return {"report": report}

    async def _validate_report_integrity(
        self, state: NoveltyState
    ) -> dict[str, Any]:
        """Gate B blocks standard publication. Legacy runs retain their audit behavior."""

        audit = {}
        with publication_step(state, self.output_root, "validate_report_integrity", audit,
                              required=self._require_gate_b):
            candidate = state["report"].model_copy(deep=True) if self._require_gate_b else state["report"]
            audit.update(validate_report_integrity(
                candidate,
                target_paper=state["paper"],
                novelty_points=state.get("novelty_points", []),
                evidence_cards=state.get("evidence_cards", []),
                novelty_reviews=state.get("novelty_reviews", []),
                evidence=state.get("raw_evidence", []),
                reference_store=self.reference_store,
                card_reviews=state.get("review_card_results") or [],
            ).audit())
            if self._require_gate_b:
                audit.update(paper_id=state["paper"].paper_id, run_id=state["run_id"],
                             report_sha256=report_digest(candidate.model_dump(mode="json")))
                require_approval(state, audit)
            else:
                audit["report_sha256"] = hashlib.sha256(candidate.model_dump_json().encode()).hexdigest()
            persist_integrity_audit(state["paper"], "gate-b", audit,
                output_root=self.output_root, run_id=state.get("run_id"))
        return {"report_integrity": audit}

    async def _persist_report(self, state: NoveltyState) -> dict[str, Any]:
        audit = state.get("report_integrity", {})
        with publication_step(state, self.output_root, "persist_report", audit,
                              required=self._require_gate_b):
            if self._require_gate_b:
                require_approval(state, audit)
            elif runtime := current_runtime_artifacts():
                runtime.require_settled_budget()
            persist_report(state["paper"], state["report"], output_root=self.output_root,
                           run_id=state.get("run_id"), require_gate_b=self._require_gate_b)
        return {}

    async def _render_report(self, state: NoveltyState) -> dict[str, Any]:
        """从同一份结构化报告生成完整和简洁两份 Markdown 报告。"""

        if self._require_gate_b:
            audit = state.get("report_integrity", {})
            with publication_step(state, self.output_root, "render_report", audit, required=True):
                paths = render_approved_reports(state, self.output_root, audit)
            return {"rendered_report_path": paths["default"], "rendered_report_paths": paths}
        if runtime := current_runtime_artifacts():
            runtime.require_settled_budget()
        paths = {}
        for template in ("default", "concise"):
            try:
                path = render_report(
                    output_format="markdown",
                    paper_name=state["paper"].paper_id,
                    output_root=self.output_root,
                    expected_run_id=state.get("run_id"),
                    template_name=template,
                )
            except (OSError, ValueError, RuntimeError) as exc:
                raise WorkflowExecutionError(f"Markdown 报告渲染失败（{template}）：{exc}") from exc
            paths[template] = str(path)
        return {"rendered_report_path": paths["default"], "rendered_report_paths": paths}

    async def arun(
        self,
        paper: PaperInput | dict[str, Any],
        *,
        run_identity: Mapping[str, Any] | None = None,
        progress_callback: ProgressCallback | None = None,
    ) -> NoveltyRunResult:
        """Execute one run; use separate instances for concurrent workflow runs."""
        if not self._run_lock.acquire(blocking=False):
            raise RuntimeError("该工作流实例已有运行，请为并发运行创建独立实例")
        try:
            return await self._arun_impl(paper, run_identity=run_identity,
                                         progress_callback=progress_callback)
        finally:
            self._run_lock.release()

    async def _arun_impl(
        self,
        paper: PaperInput | dict[str, Any],
        *,
        run_identity: Mapping[str, Any] | None = None,
        progress_callback: ProgressCallback | None = None,
    ) -> NoveltyRunResult:
        """异步执行一次完整查新工作流。"""

        paper_input = PaperInput.model_validate(paper)
        self._require_gate_b = (self._configured_gate_b or uses_standard_role(self.services)
                                or getattr(self.point_extractor, "execution_mode", None) == "standard")
        run_id = f"run-{uuid.uuid4().hex}"
        self.last_runtime_run_id = run_id
        self.last_rendered_report_path = None
        self.last_rendered_report_paths = {}
        initial: NoveltyState = {
            "paper": paper_input,
            "run_id": run_id,
            "research_tasks": [],
            "all_research_tasks": [],
            "task_research_results": [],
            "raw_evidence": [],
            "raw_evidence_cards": [],
            "search_plans": [],
            "validator_accepted_cards": [],
            "evidence_cards": [],
            "rejected_evidence": [],
            "review_decisions": [],
            "novelty_reviews": [],
            "insufficient_final_evidence_points": [],
            "issues": [],
            "integrity_rejected_card_ids": [],
            "rounds": 0,
        }
        model_client = getattr(self.services.task_researcher, "model_client", None)
        profile = getattr(model_client, "profile", None)
        tool_registry = getattr(self.services.task_researcher, "tools", None)
        runtime_config = self.runtime_config
        if not runtime_config:
            from ..config.experiment import redact_config

            runtime_config = {
                "workflow": {
                    "max_rounds": self.config.max_rounds,
                    "max_concurrency": self.config.max_concurrency,
                    "min_final_evidence_cards_per_point": (
                        self.config.min_final_evidence_cards_per_point
                    ),
                    "candidate_limit_per_task": self.config.candidate_limit_per_task,
                    "recovery_provider_order": list(self.config.recovery_provider_order),
                    "metadata_verification_enabled": self.config.metadata_verification_enabled,
                    "metadata_sources": redact_config(self.config.metadata_sources),
                }
            }
        manager = RuntimeArtifactManager(
            paper_input.paper_id,
            config=self.config.runtime_debug,
            run_id=run_id,
            run_identity=run_identity,
            runtime_config=runtime_config,
            model_provider=getattr(profile, "provider", None),
            model_name=getattr(profile, "model", None),
            enabled_tools=getattr(tool_registry, "names", ()),
            stage_names=_STAGE_NAMES,
        )
        manager.activate()
        progress_token = _progress_callback.set(progress_callback)
        owned_metadata = None
        validator_token = None
        metadata_source_ids: list[str] = []
        try:
            run_validator = self.services.validator
            if self.services.validator is None:
                if self.config.metadata_verification_enabled:
                    try:
                        from ..tools.metadata_retrieval import build_metadata_retrieval_service
                        owned_metadata = build_metadata_retrieval_service(self.config.metadata_sources)
                        run_validator = DefaultEvidenceValidator(metadata_retrieval=owned_metadata)
                        metadata_source_ids = [provider.source_id for provider in owned_metadata.providers]
                    except Exception as exc:
                        category = ("invalid_configuration" if isinstance(exc, ValueError)
                                    else "dependency_missing" if isinstance(exc, ImportError)
                                    else "operating_system_error" if isinstance(exc, OSError)
                                    else "initialization_exception")
                        run_validator = DefaultEvidenceValidator(
                            metadata_unavailable_reason="initialization_failed",
                            metadata_startup_error_type=type(exc).__name__,
                            metadata_startup_error_category=category,
                            metadata_startup_error_detail=_metadata_startup_detail(exc),
                        )
                else:
                    run_validator = DefaultEvidenceValidator(metadata_unavailable_reason="configuration_disabled")
            validator_token = self._run_validator.set(run_validator)
            from ..persistence import _atomic_write_json, paper_workspace
            startup_directory = paper_workspace(paper_input, output_root=self.output_root) / "recovery" / run_id
            startup_directory.mkdir(parents=True, exist_ok=True)
            _atomic_write_json(startup_directory / "metadata-service-startup.json", {
                "schema_version": 1, "run_id": run_id,
                "mode": ("provided_validator" if self.services.validator is not None
                         else "external" if metadata_source_ids else "local"),
                "source_ids": metadata_source_ids,
                "unavailable_reason": getattr(run_validator, "metadata_unavailable_reason", None)
                    if not metadata_source_ids and self.services.validator is None else None,
                "error_type": getattr(run_validator, "metadata_startup_error_type", None),
                "error_category": getattr(run_validator, "metadata_startup_error_category", None),
                "error_detail": getattr(run_validator, "metadata_startup_error_detail", None),
            })
            async with manager.time_limit():
                final = await self.graph.ainvoke(
                    initial, config={"max_concurrency": self.config.max_concurrency}
                )
            if "brief" not in final or "report" not in final:
                raise WorkflowExecutionError("工作流结束时缺少 Brief 或 Report")
            result = NoveltyRunResult(
                failure_events=final.get("failure_events", []),
                recovery_decisions=[*final.get("recovery_history", []), *final.get("recovery_decisions", [])],
                brief=final["brief"],
                evidence_cards=final.get("evidence_cards", []),
                rejected_evidence=final.get("rejected_evidence", []),
                novelty_reviews=final.get("novelty_reviews", []),
                insufficient_final_evidence_points=final.get(
                    "insufficient_final_evidence_points", []
                ),
                issues=final.get("issues", []),
                rounds=final.get("rounds", 0),
                report=final["report"],
            )
            self.last_rendered_report_path = final.get("rendered_report_path")
            self.last_rendered_report_paths = final.get("rendered_report_paths", {})
        except (KeyboardInterrupt, asyncio.CancelledError) as exc:
            manager.finish_run("INTERRUPTED", error=exc)
            raise
        except Exception as exc:
            manager.finish_run("FAILED", error=exc)
            raise
        else:
            manager.finish_run("SUCCESS")
            return result
        finally:
            try:
                if owned_metadata is not None:
                    owned_metadata.close()
            finally:
                if validator_token is not None:
                    self._run_validator.reset(validator_token)
                _progress_callback.reset(progress_token)
                manager.deactivate()

    def run(
        self,
        paper: PaperInput | dict[str, Any],
        *,
        run_identity: Mapping[str, Any] | None = None,
    ) -> NoveltyRunResult:
        """同步入口；异步应用应直接调用 arun。"""

        try:
            asyncio.get_running_loop()
        except RuntimeError:
            return asyncio.run(self.arun(paper, run_identity=run_identity))
        raise RuntimeError("检测到正在运行的事件循环，请改用 await workflow.arun(...) ")


def _recovery_key(point_id: str, task_id: str) -> str:
    return json.dumps([point_id, task_id], ensure_ascii=False)


def _task_key(task: ResearchTask) -> tuple[str, str]:
    return task.novelty_point_id, task.task_id


def _require_complete_search_plans(
    tasks: list[ResearchTask], plans: list[SearchPlan]
) -> None:
    """Fail closed when planning fan-in does not exactly cover current tasks."""

    expected = {_task_key(task) for task in tasks}
    actual = {(plan.novelty_point_id, plan.task_id) for plan in plans}
    missing = sorted(expected - actual)
    unexpected = sorted(actual - expected)
    duplicate_count = len(plans) - len(actual)
    if missing or unexpected or duplicate_count:
        detail = {
            "expected_task_count": len(tasks),
            "search_plan_count": len(plans),
            "missing_task_keys": [list(key) for key in missing],
            "unexpected_plan_keys": [list(key) for key in unexpected],
            "duplicate_plan_count": duplicate_count,
        }
        raise WorkflowExecutionError(
            "SearchPlan completeness check failed: "
            + json.dumps(detail, ensure_ascii=False, sort_keys=True)
        )
