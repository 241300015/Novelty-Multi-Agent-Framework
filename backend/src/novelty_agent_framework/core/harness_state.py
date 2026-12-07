"""Scoped, runtime-owned facts shared by Harness decisions and handoffs."""

from __future__ import annotations

from collections import Counter, defaultdict
from collections.abc import Iterable
from contextvars import ContextVar
from dataclasses import dataclass, field
from hashlib import sha256
from threading import RLock
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from ..schemas.domain import ResearchTask, SearchPlan
from ..schemas.materials import canonical_material_json

AgentRole = Literal["planner", "researcher"]
Sender = Literal["coordinator", "planner"]
Outcome = Literal["unknown", "not_run", "failed", "requires_human", "partial", "succeeded", "succeeded_empty"]
CardStage = Literal["builder_provenance_only", "built", "validator_accepted", "validator_rejected"]


class StateRecord(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class StateScope(StateRecord):
    run_id: str | None
    point_id: str | None = None
    task_id: str | None = None
    attempt: int | None = Field(default=None, ge=1)
    invocation_id: str | None = None

    @model_validator(mode="after")
    def binding(self) -> StateScope:
        if self.task_id is not None and self.point_id is None:
            raise ValueError("task scope requires a point")
        if (self.task_id is None) != (self.attempt is None):
            raise ValueError("task and attempt must be bound together")
        if self.invocation_id is not None and self.task_id is None:
            raise ValueError("invocation scope requires a task")
        if any(value == "" for value in (self.run_id, self.point_id, self.task_id, self.invocation_id)):
            raise ValueError("scope identities must be non-empty when available")
        return self

    def task(self) -> StateScope:
        return self.model_copy(update={"invocation_id": None})


class BudgetState(StateRecord):
    """Remaining permissions from the owning Harness or model ledger."""

    scope: StateScope
    exploration_turns: int | None = Field(default=None, ge=0)
    tool_calls: int | None = Field(default=None, ge=0)
    read_chars: int | None = Field(default=None, ge=0)
    per_tool: tuple[tuple[str, int], ...] = ()
    per_tool_by_round: tuple[tuple[str, tuple[tuple[str, int], ...]], ...] = ()
    tool_execution_allowed: bool | None = None
    remaining_model_reservations: int | None = Field(default=None, ge=0)


class QueryState(StateRecord):
    execution_id: str
    source_id: str
    query: str
    route: str | None = None
    round_index: int = Field(default=1, ge=1)
    outcome: Outcome
    # These are bounded logical Provider-returned documents, before candidate selection.
    raw_document_ids: tuple[str, ...] | None = None
    error_code: str | None = None


class CandidateState(StateRecord):
    namespace: str
    work_id: str
    source_record_id: str
    artifact_ids: tuple[str, ...] = ()
    full_text_artifact_ids: tuple[str, ...] = ()
    access_status: str | None = None
    source: str


class SubjectReferenceState(StateRecord):
    reference_id: str
    work_id: str
    artifact_ids: tuple[str, ...] = ()


class ReadState(StateRecord):
    namespace: str
    artifact_id: str | None = None
    source_record_id: str | None = None
    artifact_sha256: str | None
    work_id: str | None
    read_id: str
    role: str
    extent: str | None = None
    start: int = Field(ge=0)
    end: int = Field(ge=0)
    has_more: bool | None = None

    @model_validator(mode="after")
    def valid_range(self) -> ReadState:
        if self.artifact_id is None and self.source_record_id is None:
            raise ValueError("read requires a material or record address")
        if self.end < self.start:
            raise ValueError("read range ends before its start")
        return self


class EvidenceState(StateRecord):
    card_id: str
    stage: CardStage
    source: str
    work_ids: tuple[str, ...] = ()


class SemanticState(StateRecord):
    """Semantics remain tied to the producer and explicit verification."""

    item_id: str
    summary: str
    source: str
    verification: Literal["proposed", "verified", "rejected"]
    verification_source: str | None = None

    @model_validator(mode="after")
    def verification_binding(self) -> SemanticState:
        if self.verification != "proposed" and not self.verification_source:
            raise ValueError("verified or rejected semantics require independent provenance")
        return self


class ToolState(StateRecord):
    receipt_id: str
    tool: str
    reused: bool
    succeeded: bool


class ModelDispatch(StateRecord):
    call_id: str


class FailureState(StateRecord):
    occurrence_id: str
    code: str
    retried: bool = False


class ProgressState(StateRecord):
    phase: str
    budget: BudgetState | None = None
    required_reader_artifact_ids: tuple[str, ...] = ()


class StateRef(StateRecord):
    scope: StateScope
    kind: Literal["task", "plan"]
    sha256: str


class HandoffReceipt(StateRecord):
    handoff_id: str
    scope: StateScope
    sender: Sender
    recipient: AgentRole
    task_ref: StateRef
    plan_ref: StateRef | None = None
    remaining_budget: BudgetState | None = None
    state_version: int = Field(ge=1)
    handoff_count: int = Field(ge=1)


_FACT_KEYS = {
    ProgressState: lambda fact: "current",
    QueryState: lambda fact: fact.execution_id,
    CandidateState: lambda fact: (fact.namespace, fact.work_id, fact.source_record_id),
    SubjectReferenceState: lambda fact: fact.reference_id,
    ReadState: lambda fact: (fact.namespace, fact.artifact_id, fact.source_record_id, fact.artifact_sha256, fact.read_id),
    EvidenceState: lambda fact: fact.card_id,
    SemanticState: lambda fact: fact.item_id,
    ToolState: lambda fact: fact.receipt_id,
    ModelDispatch: lambda fact: fact.call_id,
    FailureState: lambda fact: fact.occurrence_id,
    HandoffReceipt: lambda fact: fact.handoff_id,
}


def _counts(fact: StateRecord) -> tuple[str, ...]:
    if isinstance(fact, ModelDispatch):
        return ("model_call_count",)
    if isinstance(fact, ToolState) and not fact.reused:
        return ("observed_tool_executions",)
    if isinstance(fact, FailureState) and fact.retried:
        return ("retry_count",)
    if isinstance(fact, QueryState) and fact.outcome not in {"unknown", "not_run"}:
        return ("observed_executed_logical_queries",)
    return ()


@dataclass
class _ScopedState:
    version: int = 0
    events: dict[str, tuple[StateRecord, ...]] = field(default_factory=dict)
    latest: dict[type[StateRecord], dict] = field(default_factory=lambda: defaultdict(dict))
    counts: Counter[str] = field(default_factory=Counter)


class HarnessRunState:
    """One workflow registry. Each event is reduced once into its owner's scope."""

    def __init__(self, run_id: str | None) -> None:
        self.workflow = StateScope(run_id=run_id)
        self._scopes = {self.workflow: _ScopedState()}
        self._refs: dict[StateRef, ResearchTask | SearchPlan] = {}
        self._card_scopes: dict[str, set[StateScope]] = defaultdict(set)
        self._lock = RLock()

    def register_task(self, task: ResearchTask, *, run_id: str | None) -> StateScope:
        if run_id != self.workflow.run_id:
            raise ValueError("task belongs to a different workflow run")
        point = StateScope(run_id=run_id, point_id=task.novelty_point_id)
        scope = StateScope(run_id=run_id, point_id=task.novelty_point_id,
                           task_id=task.task_id, attempt=task.attempt)
        with self._lock:
            self._scopes.setdefault(point, _ScopedState())
            self._scopes.setdefault(scope, _ScopedState())
        return scope

    def register_invocation(self, task_scope: StateScope, invocation_id: str) -> StateScope:
        if task_scope.task_id is None or task_scope.invocation_id is not None or not invocation_id:
            raise ValueError("invocation requires a registered task scope and invocation ID")
        scope = task_scope.model_copy(update={"invocation_id": invocation_id})
        with self._lock:
            self._scopes[task_scope]
            self._scopes.setdefault(scope, _ScopedState())
        return scope

    def apply(self, scope: StateScope, event_id: str, facts: Iterable[StateRecord]) -> bool:
        """Atomically apply one trusted event. Re-delivery is a no-op."""
        items = tuple(facts)
        if not event_id or not items:
            raise ValueError("a state event requires identity and facts")
        keyed = [(type(fact), _FACT_KEYS[type(fact)](fact), fact) for fact in items]
        with self._lock:
            cell = self._scopes[scope]
            existing = cell.events.get(event_id)
            if existing is not None:
                if existing != items:
                    raise ValueError("state event ID reused for different facts")
                return False
            cell.events[event_id] = items
            for kind, key, fact in keyed:
                previous = cell.latest[kind].get(key)
                if previous is not None:
                    cell.counts.subtract(_counts(previous))
                cell.latest[kind][key] = fact
                cell.counts.update(_counts(fact))
                if isinstance(fact, EvidenceState):
                    self._card_scopes[fact.card_id].add(scope)
            cell.version += 1
            return True

    def view(self, scope: StateScope) -> tuple[int, dict[type[StateRecord], tuple[StateRecord, ...]]]:
        with self._lock:
            cell = self._scopes[scope]
            return cell.version, {kind: tuple(values.values()) for kind, values in cell.latest.items()}

    def counts(self, scope: StateScope) -> Counter[str]:
        with self._lock:
            return self._scopes[scope].counts.copy()

    def prior_queries(self, scope: StateScope) -> tuple[tuple[StateScope, QueryState], ...]:
        """Read observed earlier attempts for this point, with their original scopes."""
        if scope.attempt is None or scope.invocation_id is not None:
            raise ValueError("prior queries require a task scope")
        with self._lock:
            self._scopes[scope]
            earlier = sorted(
                (item for item in self._scopes
                 if item.point_id == scope.point_id and item.invocation_id is not None
                 and item.attempt < scope.attempt),
                key=lambda item: (item.attempt, item.task_id, item.invocation_id),
            )
            return tuple((item, query) for item in earlier
                         for query in self._scopes[item].latest.get(QueryState, {}).values())

    def handoff(
        self,
        *,
        run_id: str,
        task: ResearchTask,
        recipient: AgentRole,
        plan: SearchPlan | None = None,
        budget: BudgetState | None = None,
    ) -> tuple[HandoffReceipt, bool]:
        if (recipient == "researcher") != (plan is not None):
            raise ValueError("only the Researcher handoff carries a required SearchPlan")
        if plan is not None and (plan.task_id, plan.novelty_point_id) != (
            task.task_id, task.novelty_point_id,
        ):
            raise ValueError("handoff plan has the wrong task scope")
        scope = self.register_task(task, run_id=run_id)
        if budget is not None and budget.scope not in {scope, self.workflow}:
            raise ValueError("handoff budget belongs to another scope")
        with self._lock:
            cell = self._scopes[scope]
            previous = cell.latest[HandoffReceipt]
            # A reused recovery plan skips the Planner invocation.
            sender: Sender = "planner" if recipient == "researcher" and any(
                receipt.recipient == "planner" for receipt in previous.values()
            ) else "coordinator"
            task_ref = self._register_ref(scope, "task", task)
            plan_ref = self._register_ref(scope, "plan", plan) if plan is not None else None
            identity = f"{scope.model_dump_json()}:{sender}:{recipient}:{task_ref.sha256}:"
            identity += plan_ref.sha256 if plan_ref else ""
            handoff_id = sha256(identity.encode()).hexdigest()
            if handoff_id in previous:
                return previous[handoff_id], False
            receipt = HandoffReceipt(
                handoff_id=handoff_id, scope=scope, sender=sender, recipient=recipient,
                task_ref=task_ref, plan_ref=plan_ref, remaining_budget=budget,
                state_version=cell.version + 1, handoff_count=len(previous) + 1,
            )
            self.apply(scope, handoff_id, (receipt,))
            return receipt, True

    def _register_ref(self, scope, kind, record):
        ref = StateRef(scope=scope, kind=kind,
                       sha256=sha256(canonical_material_json(record.model_dump(mode="json"))).hexdigest())
        self._refs.setdefault(ref, record.model_copy(deep=True))
        return ref

    def resolve(self, ref: StateRef, *, scope: StateScope) -> ResearchTask | SearchPlan:
        with self._lock:
            if scope.task() != ref.scope or scope not in self._scopes:
                raise ValueError("handoff reference belongs to a different task scope")
            return self._refs[ref].model_copy(deep=True)

    def record_validator(self, card_id: str, *, accepted: bool) -> list:
        changes = []
        with self._lock:
            for scope in self._card_scopes.get(card_id, ()):
                prior = self._scopes[scope].latest[EvidenceState][card_id]
                stage = "validator_accepted" if accepted else "validator_rejected"
                fact = EvidenceState(card_id=card_id, stage=stage,
                                     source="Validator", work_ids=prior.work_ids)
                if fact != prior:
                    version = self._scopes[scope].version + 1
                    self.apply(scope, f"validator:{card_id}:{version}", (fact,))
                    changes.append((scope, fact, version))
        return changes


current_harness_run: ContextVar[HarnessRunState | None] = ContextVar(
    "current_harness_run", default=None,
)
