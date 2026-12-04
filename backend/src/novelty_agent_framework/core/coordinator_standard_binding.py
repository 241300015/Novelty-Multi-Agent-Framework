"""Bind model intent to immutable supplement facts and verified reads."""
from __future__ import annotations

from collections import Counter
from typing import Annotated, Literal

from pydantic import Field, TypeAdapter, ValidationError

from ..schemas import ResearchTask, StrictModel
from ..schemas.failures import (
    CodedFailure, FailureCode as C, FailureScope, RecoveryDecision, make_failure,
)
from ..schemas.supplement_planning import CoordinatorRecoveryDraft, SupplementPlanningResult
from .coordinator_harness import bind_coordinator_draft, validate_basis_reads
from .coordinator_policy import work_spec
from .coordinator_standard_reader import verified_reads
from .failure_classification import output_failure_code
from .recovery_planning import validate_planning_result
from .standard_loop import BoundProblem, Completion


class TaskIntent(StrictModel):
    language: Literal["en", "zh"]
    description: str = Field(min_length=1)


class _Decision(StrictModel):
    point_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)
    basis_read_ids: list[str] = Field(default_factory=list)


class Plan(_Decision):
    action: Literal["research_gap", "replan_query"]
    research_tasks: list[TaskIntent] = Field(min_length=1)


class CannotPlan(_Decision):
    action: Literal["cannot_plan"]


Decision = Annotated[Plan | CannotPlan, Field(discriminator="action")]
_DECISION = TypeAdapter(Decision)


class StandardSupplementDraft(StrictModel):
    trigger_code: Literal["evidence.missing", "review.missing_features", "coverage.no_match"]
    decisions: list[Decision] = Field(min_length=1)


def _decline(d, source, request, brief, guidance):
    event = make_failure(
        C.COORDINATOR_UNRESOLVED,
        scope=FailureScope(node="coordinator.plan_supplement", paper_id=request.paper.paper_id,
                           run_id=request.run_id, point_id=d.point_id, attempt=request.attempt),
        message="Coordinator 无法在当前授权范围内提出补检任务。保留未解决的证据缺口。",
        occurrence_id=source.trigger_codes[0],
    )
    stopped = RecoveryDecision.model_validate({
        **source.model_dump(), "action": "stop", "reason": d.reason,
        "coordinator_status": "failed", "max_additional_attempts": 0,
        "cause_event_ids": [*source.cause_event_ids, event.event_id],
        "planning_basis_read_ids": d.basis_read_ids,
        "coordinator_guidance_ids": [guidance["guidance_id"]],
    })
    return SupplementPlanningResult(brief=brief.model_copy(update={"research_tasks": []}),
                                    recovery_decisions=[stopped], failure_events=[event])


def _bind_one(d, source, request, brief, guidance, reads):
    code, spec = work_spec(request)
    try:
        validate_basis_reads(d, reads)
    except ValueError as exc:
        raise CodedFailure(C.MODEL_OUTPUT_REFERENCE, "读取依据须唯一、非空且属于本点或全局。") from exc
    if isinstance(d, CannotPlan):
        return _decline(d, source, request, brief, guidance)
    if d.action != spec.action or d.action != source.action.value:
        raise CodedFailure(C.COORDINATOR_TASK_BINDING, "动作与本次触发不一致。")
    tasks = [
        ResearchTask(task_id=f"proposal-{i}", novelty_point_id=d.point_id, task_type=spec.task_type,
                     language=t.language, description=t.description, attempt=request.attempt)
        for i, t in enumerate(d.research_tasks, 1)
    ]
    if any(t.supplement_context is not None for t in tasks):
        raise CodedFailure(C.COORDINATOR_TASK_BINDING, "任务中不能嵌入运行时补检上下文。")
    draft = CoordinatorRecoveryDraft.model_validate({
        "trigger_code": code, "decisions": [{**d.model_dump(), "research_tasks": tasks}],
    })
    return bind_coordinator_draft(
        draft, request=request.model_copy(update={"recovery_decisions": [source]}),
        brief=brief, reads=reads, guidance=[guidance],
    )


class SupplementVerifier:
    """A repair resubmits the full object, keeping decisions that already passed."""

    def __init__(self, brief, guidance):
        self.brief, self.guidance = brief, guidance
        self.accepted = {}

    def __call__(self, state, draft):
        request = state.scope
        code, spec = work_spec(request)
        points = {s.point_id: s for s in request.recovery_decisions}
        reads = verified_reads(state)
        scope = {"trigger_code": code, "point_ids": list(points), "action": spec.action,
                 "languages": request.research_languages}
        if draft.get("trigger_code") != code:
            return BoundProblem(C.COORDINATOR_TASK_BINDING.value, "触发码须与本次授权一致。",
                           "trigger_code", scope, True)
        # On a malformed draft, keep each independently valid decision locked.
        # Preserve the original index so any later binding issue points to its row.
        issues = []
        try:
            validated = StandardSupplementDraft.model_validate(draft, strict=True)
            parsed = list(enumerate(validated.decisions))
        except ValidationError as exc:
            issue = exc.errors(include_input=False, include_url=False)[0]
            path = issue["loc"][:-1] if issue["type"] == "extra_forbidden" else issue["loc"]
            location = ".".join(map(str, path)) or "completion"
            issues.append((C.MODEL_SCHEMA_INVALID, location[:128], issue["type"]))
            items = draft.get("decisions")
            parsed = []
            for i, item in enumerate(items if isinstance(items, list) else ()):
                try:
                    parsed.append((i, _DECISION.validate_python(item, strict=True)))
                except ValidationError:
                    continue
        counts = Counter(d.point_id for _, d in parsed)
        if counts != Counter(points.keys()):
            issues.append((C.COORDINATOR_TASK_COVERAGE, "decisions", "每个获准点须恰好一项。"))
        bound = []
        for i, d in parsed:
            if d.point_id not in points or counts[d.point_id] != 1:
                continue
            if self.accepted.get(d.point_id, d) != d:
                issues.append((C.COORDINATOR_TASK_BINDING, f"decisions.{i}", "保留已通过的决策。"))
                continue
            try:
                outcome = _bind_one(d, points[d.point_id], request, self.brief, self.guidance, reads)
            except ValueError as exc:
                failure = output_failure_code(exc)
                field = f"decisions.{i}"
                if failure == C.MODEL_OUTPUT_REFERENCE:
                    field += ".basis_read_ids"
                    scope["eligible_reads"] = [k for k, v in reads.items() if v["point_id"] in {None, d.point_id}]
                message = str(exc) if isinstance(exc, CodedFailure) else "决策未通过绑定。"
                issues.append((failure, field, message))
                continue
            self.accepted[d.point_id] = d
            bound.append(outcome)
        if issues:
            failure, field, detail = issues[0]
            scope.update(keep_unchanged=list(self.accepted),
                         missing=[p for p in points if p not in counts])
            return BoundProblem(failure.value, detail + " 仅修正失败项并重新提交完整草稿。",
                           field, scope, True)

        result = SupplementPlanningResult(
            brief=self.brief.model_copy(update={
                "research_tasks": [t for part in bound for t in part.brief.research_tasks],
            }),
            recovery_decisions=[d for part in bound for d in part.recovery_decisions],
            failure_events=[e for part in bound for e in part.failure_events],
        )
        validate_planning_result(result, brief=self.brief, decisions=request.recovery_decisions,
                                 languages=request.research_languages, attempt=request.attempt)
        return Completion(result, partial=bool(result.failure_events))
