"""Invocation-scoped Reader bindings, durable submissions and receipt-only close."""

from __future__ import annotations

from collections.abc import Callable, Sequence
from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import Annotated
import uuid

from pydantic import ConfigDict, Field, model_validator

from ..persistence import paper_workspace
from ..schemas import (
    ArtifactNamespace, EvidenceCardBuilderResult, ReferenceReadResult, ResearcherToolObservation,
    SearchExecution, StrictModel, TaskResearchRequest, TaskResearchResult, TaskResearchStatus,
)
from ..schemas.references import ResearchBundle
from ..schemas.research_tools import ResearchCardAssessment
from ..schemas.failures import FailureCode, make_failure
from ..tools.evidence_card_builder import BoundQuote, EvidenceCardBuilder
from .evidence_bindings import (
    bind_selection, executed_routes, original_spans, retrieved_routes, span_coordinates, work_route_context,
)
from .evidence_log import EvidenceLog, digest
from .evidence_sources import EvidenceSources, location_for_span, target_identity
from .publication_timing import TIME_FIELDS
from .runtime_artifacts import current_runtime_artifacts
from .trajectory import restricted_text


Text = Annotated[str, Field(min_length=1, pattern=r"\S")]
Score = Annotated[float, Field(ge=0, le=1)]


class _Input(StrictModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=False, revalidate_instances="always")


class SpanSelection(_Input):
    span_ref: Text
    interpretation: Text
    confidence: Score


class SubmissionCard(_Input):
    main_contribution: Text
    overlaps: list[Text] = Field(default_factory=list)
    differences: list[Text] = Field(default_factory=list)
    quote_selections: list[SpanSelection] = Field(min_length=1)
    possible_baseline: bool = False
    relevance: Score
    confidence: Score

    def assessment(self) -> ResearchCardAssessment:
        return ResearchCardAssessment(
            **self.model_dump(exclude={"quote_selections"}),
            quote_selections=[{"option_id": s.span_ref, "interpretation": s.interpretation,
                               "confidence": s.confidence} for s in self.quote_selections],
        )


class SubmitEvidence(_Input):
    card: SubmissionCard
    supersedes: Text | None = None


class Withdrawal(_Input):
    receipt_id: Text
    reason: Text


class ResearchClose(_Input):
    keep: list[Text]
    withdraw: list[Withdrawal]
    scope_note: Text
    open_questions: list[Text]
    no_evidence_reason: Text | None

    @model_validator(mode="after")
    def dispositions(self):
        ids = self.keep + [w.receipt_id for w in self.withdraw]
        if len(ids) != len(set(ids)):
            raise ValueError("each receipt must occur exactly once across keep and withdraw")
        if bool(self.keep) == (self.no_evidence_reason is not None):
            raise ValueError("no_evidence_reason is required exactly when keep is empty")
        return self


@dataclass(frozen=True)
class _Entry:
    draft: SubmitEvidence
    receipt: dict
    built: EvidenceCardBuilderResult
    audit: dict


def _scope(request: TaskResearchRequest, invocation_id: str) -> dict:
    return {
        "paper_id": request.subject_paper_id, "run_id": request.run_id,
        "point_id": request.novelty_point.point_id, "task_id": request.research_task.task_id,
        "attempt": request.research_task.attempt, "invocation_id": invocation_id,
    }


def checkpoint_path(builder: EvidenceCardBuilder, request: TaskResearchRequest, invocation_id: str) -> Path:
    """Resolve the private journal location without creating a workspace or trusting IDs as paths."""
    workspace = paper_workspace(
        request.subject_paper_id, output_root=builder.reference_store.output_root, create=False,
    )
    return workspace / "standard-evidence" / f"{digest(_scope(request, invocation_id))}.sqlite3"


def _cutoff(request, supplied):
    if supplied is not None and type(supplied) is not int:
        raise ValueError("publication_cutoff_year must be an integer")
    if supplied is not None and request.publication_cutoff_year not in (None, supplied):
        raise ValueError("publication cutoff differs from the bound task")
    return request.publication_cutoff_year if supplied is None else supplied


def _header(request, invocation_id, permission_version, target, cutoff, requires_authorization):
    return {
        "schema_version": 1, "scope": _scope(request, invocation_id),
        "permission_version": permission_version, "reader_grant_required": requires_authorization,
        "request_sha256": digest(request.model_dump(mode="json")),
        "target_sha256": digest(target.model_dump(mode="json") if target else None),
        "publication_cutoff_year": cutoff,
    }


class EvidenceLedger:
    """One serial writer. Recovery restores evidence only, never model or tool allowances."""

    def __init__(self, builder: EvidenceCardBuilder, request: TaskResearchRequest, *,
                 invocation_id: str | None = None, permission_version: str = "1",
                 revalidate: Callable[[ReferenceReadResult], None] | None = None,
                 publication_cutoff_year: int | None = None, _restore: bool = False,
                 _readonly: bool = False, _expected_checkpoint: dict | None = None,
                 reopen: Callable[[dict], ReferenceReadResult] | None = None, _resume: bool = False):
        self._request = TaskResearchRequest.model_validate(request.model_dump(mode="python"))
        self.invocation_id = uuid.uuid4().hex if invocation_id is None else invocation_id
        if not self.invocation_id.strip() or not permission_version.strip():
            raise ValueError("nonempty invocation and permission version required")
        publication_cutoff_year = _cutoff(self._request, publication_cutoff_year)
        self._sources = EvidenceSources(builder, self._request, revalidate, publication_cutoff_year)
        header = _header(self._request, self.invocation_id, permission_version, self._sources.target,
                         publication_cutoff_year, revalidate is not None)
        self._identity = digest(header)
        self.path = checkpoint_path(builder, request, self.invocation_id)
        self._log = EvidenceLog(self.path, readonly=_readonly)
        self._reads: dict[str, tuple[ReferenceReadResult, dict]] = {}
        self._spans: dict[str, tuple[str, BoundQuote]] = {}
        self._searches: dict[tuple[str, datetime], SearchExecution] = {}
        self._entries: dict[str, _Entry] = {}
        self._operations: dict[str, str] = {}
        self._active: dict[str, str] = {}  # Stable card ID -> latest retained receipt.
        self._closed: ResearchClose | None = None
        self._confirmed_owner = True
        self._expected = None
        if _restore:
            events = self._log.load(header)
            if _expected_checkpoint is not None and self.checkpoint != _expected_checkpoint:
                raise ValueError("evidence checkpoint differs from the supplied recovery position")
            if any(kind == "progress" for kind, _ in events):
                if not _readonly and (not _resume or _expected_checkpoint is None):
                    raise PermissionError("a managed checkpoint requires verified workflow continuation")
                last_kind, last = events[-1]
                self._confirmed_owner = (last_kind == "progress" and last.get("phase") == "result"
                                         and last.get("detail", {}).get("accepted") is True)
            self._restore_events(events, reopen)
        else:
            self._log.create(header)

    @classmethod
    def restore(cls, builder, request, *, invocation_id, **options):
        return cls(builder, request, invocation_id=invocation_id, _restore=True, **options)

    @classmethod
    def reconcile(cls, builder, request, *, invocation_id, permission_version="1", revalidate=None,
                  publication_cutoff_year=None, expected_checkpoint=None, reopen=None, interrupted=False,
                  reason="Recovered before a verified close.", steps_used=0, research_bundles=(),
                  execution_failures=(), warnings=()) -> TaskResearchResult:
        """Return verified business output only. Never resume a loop or acquire new allowances."""
        ledger = cls(builder, request, invocation_id=invocation_id, permission_version=permission_version,
                     revalidate=revalidate, reopen=reopen, publication_cutoff_year=publication_cutoff_year,
                     _restore=True, _readonly=True, _expected_checkpoint=expected_checkpoint)
        if ledger._closed is not None and ledger._confirmed_owner and not interrupted:
            result = ledger.close(ledger._closed)
        else:
            result = ledger.interrupted(reason, steps_used=steps_used, research_bundles=research_bundles,
                                        execution_failures=execution_failures, warnings=warnings)
        ledger._log.check()
        return result

    @property
    def checkpoint(self) -> dict:
        return {"schema_version": 1, "invocation_id": self.invocation_id, **self._log.position()}

    def record_progress(self, payload: dict):
        """Share the evidence transaction sequence with the owning loop, including its final outcome."""
        self._log.append("progress", payload)

    @staticmethod
    def read_progress(builder, request, *, invocation_id, permission_version, publication_cutoff_year=None):
        """Verify the chain before restoring grants. No source text is reopened in this pass."""
        log = EvidenceLog(checkpoint_path(builder, request, invocation_id), readonly=True)
        publication_cutoff_year = _cutoff(request, publication_cutoff_year)
        header = _header(request, invocation_id, permission_version, target_identity(builder, request),
                         publication_cutoff_year, True)
        events = log.load(header)
        position = {"schema_version": 1, "invocation_id": invocation_id, **log.position()}
        return position, [(kind, row if kind == "progress" else None) for kind, row in events]

    @property
    def blocked(self):
        return self._log.blocked

    @property
    def restricted(self):
        return self._log.restricted

    @property
    def active_receipts(self):
        self._log.check()
        return [deepcopy(self._entries[key].receipt) for key in self._active.values()]

    def assert_scope(self, request):
        if request != self._request:
            raise PermissionError("submission belongs to another research scope")

    def revalidate_history(self, receipts):
        """Recheck issued spans and historical submissions without committing or issuing anything."""
        self._log.check_receipts()
        active = {entry.receipt["card_id"]: key for key, entry in self._entries.items()
                  if self._closed is None or key in self._closed.keep}
        if active != self._active:
            raise PermissionError("active evidence receipts changed")
        for receipt in receipts:
            entry = self._entries.get(receipt["receipt_id"])
            if entry is None or receipt not in (entry.receipt, {**entry.receipt, "state": "superseded"}):
                raise PermissionError("historical evidence receipt changed")
        # Superseded submissions can still be visible in older tool groups.
        # Verify each distinct source binding only once in this pass.
        reads = {key: self._verify_read(key) for key in self._reads}
        for entry in self._entries.values():
            self._recheck(entry, verified=reads)

    def _ready(self):
        if self._expected is None:
            self._log.check()
        if self._closed is not None:
            raise ValueError("this invocation has already closed")

    def _commit(self, kind, payload, **summary):
        if self._expected is not None:
            if (kind, payload) != self._expected:
                raise ValueError(f"{kind} no longer matches the verified checkpoint")
            self._expected = None
            return
        self._log.append(kind, payload)
        runtime = current_runtime_artifacts()
        if runtime is not None:
            try:
                runtime.record_event(f"evidence.{kind}", {
                    "invocation_id": self.invocation_id, "checkpoint_seq": self._log.last_seq, **summary,
                }, status="SUCCESS")
            except Exception as exc:
                self._log.blocked = True
                raise OSError("checkpoint committed but event missing, reconcile before continuing") from exc

    def _restore_events(self, events, reopen):
        # Replay against the current originals, through the same checks as a
        # fresh invocation. Each transition must reproduce its committed payload.
        for kind, row in events:
            if kind == "progress":
                continue
            self._expected = (kind, row)
            if kind == "search":
                self.observe_search(row["executions"])
            elif kind == "read":
                facts = row["facts"]
                if self._sources.revalidate is not None and reopen is None:
                    raise PermissionError("recovery requires the current authorized Reader to reopen slices")
                read = (reopen or self._sources.reopen)(deepcopy(facts["read"]))
                self.issue_spans(read, source_record_id=facts["source_record_id"],
                                 candidate_page=facts["candidate_page"])
            elif kind == "submit":
                self.submit(row["draft"], operation_id=row["operation"])
            elif kind == "close":
                self.close(row["draft"], **row["context"])
            if self._expected is not None:
                raise ValueError(f"invalid or obsolete evidence checkpoint transition {kind!r}")
        self._log.check()

    def observe_search(self, executions: Sequence[SearchExecution]):
        self._ready()
        fresh = {}
        task = self._request.research_task
        for item in executions:
            execution = SearchExecution.model_validate(item).model_copy(deep=True)
            params = execution.parameters
            if (execution.run_id != self._request.run_id
                    or params.get("task_id", task.task_id) != task.task_id
                    or params.get("novelty_point_id", task.novelty_point_id) != task.novelty_point_id
                    or params.get("attempt", task.attempt) != task.attempt):
                raise ValueError("search belongs to another task")
            # Providers can use the same route execution ID for later attempts.
            key = (execution.execution_id, execution.started_at)
            previous = fresh.get(key, self._searches.get(key))
            if previous is not None and previous != execution:
                raise ValueError("conflicting search execution ID")
            if previous is None:
                fresh[key] = execution
        if fresh:
            self._commit("search", {"executions": [e.model_dump(mode="json") for e in fresh.values()]},
                         execution_ids=[e.execution_id for e in fresh.values()])
            self._searches.update(fresh)

    def route_context(self, namespace, work_id):
        records = ()
        if ArtifactNamespace(namespace) == ArtifactNamespace.RESEARCH_REFERENCE:
            records = self._sources.store(namespace).load_manifest(self._request.subject_paper_id).source_records
        bound = retrieved_routes(self._request, self._searches.values())
        return work_route_context(self._request.search_plan, records, work_id, bound)

    def issue_spans(self, read: ReferenceReadResult, *, source_record_id=None, candidate_page=None):
        """Trusted Reader callback only. There is no model-facing span creation API."""
        self._ready()
        read = read.model_copy(deep=True)
        facts = self._sources.verify(read, source_record_id, deepcopy(candidate_page))
        if facts is None:
            return []
        key = digest(facts)
        spans = {}
        projection = []
        for start, end in original_spans(read.text):
            ref = "Q" + digest([self._identity, key, start, end])[:24]
            spans[ref] = (key, BoundQuote(read, start, end))
            projection.append({"span_ref": ref, "start": start, "end": end})
        if key not in self._reads:
            self._commit("read", {"facts": facts, "spans": projection}, read_id=read.read_id,
                         span_refs=list(spans))
            self._reads[key] = read, facts
            self._spans.update(spans)
        return projection

    def _verify_read(self, key):
        read, facts = self._reads[key]
        if self._sources.verify(read, facts["source_record_id"], facts["candidate_page"]) != facts:
            raise ValueError("registered source or locator changed")
        return read

    def _compile(self, draft: SubmitEvidence, receipt_id: str, *, verified=None):
        selected = [s.span_ref for s in draft.card.quote_selections]
        if len(set(selected)) != len(selected):
            raise ValueError("duplicate span_ref")
        options, bindings, reads = {}, {}, {}
        for index, ref in enumerate(selected):
            if ref not in self._spans:
                raise ValueError(f"unknown span_ref at quote_selections[{index}] in this invocation")
            key, span = self._spans[ref]
            if key not in reads:
                reads[key] = self._verify_read(key) if verified is None else verified[key]
            facts = self._reads[key][1]
            options[ref] = span
            coordinates = span_coordinates(span, facts["source_record_id"])
            bindings[ref] = {
                **coordinates, "start": span.start, "end": span.end,
                "source_field": facts["source_field"], "version_label": facts["version_label"],
                "artifact_version_sha256": facts["artifact_version_sha256"],
                "source_identity_sha256": facts["source_identity_sha256"],
                **{field: facts[field] for field in TIME_FIELDS},
                "location": location_for_span(facts, coordinates["char_start"], coordinates["char_end"]),
            }
        finish, spans = bind_selection(draft.card.assessment(), options)
        built = self._sources.builder.build(finish, scope=self._request, read_results=list(reads.values()),
                                           selected_quotes=spans)
        if built.rejections:
            raise ValueError(built.rejections[0].reason)
        card, = built.evidence_cards
        if len(set(card.evidence_ids)) != len(selected):
            raise ValueError("duplicate evidence interval from overlapping reads")
        for ref, item in zip(selected, built.evidence, strict=True):
            item.provenance.update(span_ref=ref, quotation_option_id=ref, receipt_id=receipt_id,
                                   invocation_id=self.invocation_id, **bindings[ref])
        if any(row["time_relation"] == "unverified" for row in bindings.values()):
            built.warnings.append("Publication precedence remains unverified for this source.")
        return built, bindings

    def _recheck(self, entry, *, verified=None):
        current, _ = self._compile(entry.draft, entry.receipt["receipt_id"], verified=verified)
        if current != entry.built:
            raise ValueError("receipt no longer matches its original compiled evidence")

    def submit(self, arguments, *, operation_id: str | None = None):
        self._ready()
        draft = SubmitEvidence.model_validate(arguments)
        payload = draft.model_dump(mode="json")
        operation = digest(payload) if operation_id is None else operation_id
        if not isinstance(operation, str) or not operation.strip():
            raise ValueError("operation ID must be nonempty")
        if operation in self._operations:
            previous = self._entries[self._operations[operation]]
            if draft != previous.draft:
                raise ValueError("same operation ID with different content")
            self._recheck(previous)
            receipt = deepcopy(previous.receipt)
            if self._active.get(receipt["card_id"]) != receipt["receipt_id"]:
                receipt["state"] = "superseded"
            return receipt
        receipt_id = "C" + digest([self._identity, operation, payload])[:24]
        built, bindings = self._compile(draft, receipt_id)
        card, = built.evidence_cards
        prior = self._active.get(card.card_id)
        if draft.supersedes != prior:
            raise ValueError(f"revision must supersede the active receipt for this Work: {prior!r}")
        first = built.evidence[0]
        namespace = first.provenance["artifact_namespace"]
        receipt = {"receipt_id": receipt_id, "card_id": card.card_id, "namespace": namespace,
                   "publication_timing": {e.evidence_id: {field: e.provenance[field] for field in TIME_FIELDS}
                                          for e in built.evidence},
                   "work_id": first.work_id, "evidence_ids": list(card.evidence_ids), "state": "staged"}
        audit = {
            "namespace": namespace, "work_id": first.work_id, "status": "completed",
            "validation": "pending", "invocation_id": self.invocation_id,
            "options": bindings, "selected_options": list(bindings), "card_ids": [card.card_id],
            "route_context": self.route_context(namespace, first.work_id),
            "receipt_id": receipt_id, "supersedes": prior,
        }
        self._commit("submit", {
            "operation": operation, "draft": payload, "receipt": receipt,
            "compiled": built.model_dump(mode="json"), "audit": audit,
        }, receipt=receipt, supersedes=prior)
        self._entries[receipt_id] = _Entry(draft, receipt, built, audit)
        self._operations[operation] = receipt_id
        self._active[card.card_id] = receipt_id
        return deepcopy(receipt)

    def _coverage(self, bundles=()):
        """Describe actual attempts independently of the model's scope statement."""
        plan = self._request.search_plan
        routes = list(executed_routes(self._request, self._searches.values()))
        attempted = {key for key, e in routes if e.status.value != "not_run"}
        covered = {key for key, e in routes if e.status.value == "succeeded"}
        if getattr(plan, "route_policy", None) == "fb4":
            # A successful broad query with hits requires a second successful
            # query on the same source and route. An empty broad result is final.
            completed = {(e.source_id, e.parameters.get("search_id"), key, e.execution_id, e.parameters["stage"]): e
                         for key, e in routes if e.status.value == "succeeded"}
            covered = {key for (_, _, key, _, stage), e in completed.items()
                       if stage == "full" or (stage == "pair" and not e.observed_hit_count)}
            for bundle in bundles:
                for d in bundle.route_decisions:
                    key = d.base_strategy, d.level
                    pair = completed.get((d.source_id, d.search_id, key, d.trigger_execution_id, "pair"))
                    deep = completed.get((d.source_id, d.search_id, key, d.execution_id, "deepening"))
                    if (d.stage == "deepening" and d.status in {"positive", "empty"}
                            and d.task_id == self._request.research_task.task_id
                            and d.novelty_point_id == self._request.novelty_point.point_id
                            and d.attempt == self._request.research_task.attempt
                            and pair and pair.observed_hit_count and deep
                            and d.strategy_id == deep.parameters["strategy_id"]
                            and d.expression == deep.parameters["expression"] and d.query == deep.query
                            and d.hit_count == deep.observed_hit_count
                            and d.status == ("positive" if deep.observed_hit_count else "empty")
                            and deep.parameters.get("trigger_execution_id") == pair.execution_id):
                        covered.add(key)
        absent, incomplete = [], []
        for strategy in plan.strategies:
            key = (strategy.strategy_id, strategy.level)
            route = {"strategy_id": key[0], "level": key[1]}
            if key not in attempted:
                absent.append(route)
            elif key not in covered:
                incomplete.append(route)
        return {
            "execution_statuses": [e.model_dump(mode="json", include={
                "source_id", "execution_id", "started_at", "status",
            }) for e in self._searches.values()],
            "unobserved_plan_routes": absent, "incomplete_plan_routes": incomplete,
        }

    def _result(self, ids, close, *, steps_used, research_bundles, execution_failures, warnings,
                interruption=None):
        """Derive report inputs from checked receipts. Authoritative counts come from observations."""
        entries = [self._entries[key] for key in ids]
        notes = list(warnings)
        reads = {}
        required = {self._spans[s.span_ref][0] for e in entries for s in e.draft.card.quote_selections}
        for key in self._reads:
            try:
                read = self._verify_read(key)
            except (ValueError, OSError) as exc:
                if key in required:
                    raise
                notes.append(f"Excluded an unavailable Reader slice ({type(exc).__name__}).")
            else:
                reads[read.namespace, read.read_id] = read
        for entry in entries:
            notes.extend(entry.built.warnings)
        searches = list(self._searches.values())
        # Replayed close receipts and interrupted checkpoints hold JSON data.
        research_bundles = [ResearchBundle.model_validate(b) for b in research_bundles]
        audit = {
            "kind": "research_close", **_scope(self._request, self.invocation_id),
            "close_verified": close is not None and interruption is None,
            "draft": close.model_dump(mode="json") if close else None,
            "interruption": interruption, "retained_receipts": list(ids),
            **self._coverage(research_bundles),
            "failure_ids": [], "verified_read_count": len(reads),
        }
        if audit["close_verified"]:
            notes.append(f"Researcher scope statement (self-reported): {close.scope_note}")
            notes.extend(f"Open question: {q}" for q in close.open_questions)
            notes.extend(f"Withdrawn {w.receipt_id}: {w.reason}" for w in close.withdraw)
            if close.no_evidence_reason:
                notes.append(f"No evidence retained: {close.no_evidence_reason}")
        if not searches:
            notes.append("No database search execution was recorded in this invocation.")
        for field, description in (
            ("unobserved_plan_routes", "No observed database attempt"),
            ("incomplete_plan_routes", "No successful database attempt"),
        ):
            if audit[field]:
                labels = [f"{r['strategy_id']}/{r['level']}" for r in audit[field]]
                notes.append(f"{description} for planned routes: {', '.join(labels)}.")
        if interruption:
            notes.append(f"Research interrupted. Retained candidates require review. {interruption}")
        status = TaskResearchStatus.COMPLETED
        if interruption or execution_failures:
            progress = entries or reads or any(e.status.value in {"succeeded", "partial"} for e in searches)
            status = TaskResearchStatus.PARTIAL if progress else TaskResearchStatus.FAILED
        task = self._request.research_task
        result = TaskResearchResult(
            task_id=task.task_id, novelty_point_id=task.novelty_point_id, status=status,
            steps_used=steps_used, research_bundles=research_bundles, read_results=list(reads.values()),
            search_executions=searches, execution_failures=list(execution_failures),
            warnings=list(dict.fromkeys(notes)),
            evidence=[item for e in entries for item in e.built.evidence],
            evidence_cards=[card for e in entries for card in e.built.evidence_cards],
            card_generation_audit=[*(e.audit for e in entries), audit],
        )
        result.card_generation_audit[-1]["failure_ids"] = [f.event_id for f in result.execution_failures]
        return result.model_copy(deep=True)

    def close(self, draft: dict | ResearchClose, *, steps_used=0, research_bundles=(),
              execution_failures=(), warnings=()) -> TaskResearchResult:
        """Commit a complete disposition. A repeat only reconstructs the accepted close."""
        close = ResearchClose.model_validate(draft)
        if self._closed is not None:
            self._log.check()
            if self._closed != close:
                raise ValueError("another close was already committed")
            context = self._closed_context
        else:
            self._ready()
            covered = set(close.keep) | {w.receipt_id for w in close.withdraw}
            active = set(self._active.values())
            if covered != active:
                raise ValueError(f"missing active receipts {sorted(active-covered)}, "
                                 f"unknown or inactive receipts {sorted(covered-active)}")
            context = dict(steps_used=steps_used, research_bundles=research_bundles,
                           execution_failures=execution_failures, warnings=warnings)
        for key in close.keep:
            self._recheck(self._entries[key])
        result = self._result(close.keep, close, **context)
        if self._closed is None:
            committed = result.model_dump(mode="json", include={
                "steps_used", "research_bundles", "execution_failures",
            })
            committed["warnings"] = list(warnings)
            self._commit("close", {
                "draft": close.model_dump(mode="json"), "context": committed,
                "result_sha256": digest(result.model_dump(mode="json")),
            },
                         keep=close.keep, withdraw=[w.receipt_id for w in close.withdraw])
            self._active = {self._entries[key].receipt["card_id"]: key for key in close.keep}
            self._closed = close
            self._closed_context = committed
        return result

    def interrupted(self, reason: str, *, steps_used=0, research_bundles=(), execution_failures=(),
                    warnings=()) -> TaskResearchResult:
        """Never infer a successful close. Suppress ambiguous receipts until reconciliation."""
        if not reason.strip():
            raise ValueError("interruption reason required")
        if self._log.restricted:
            # Caller-supplied bundles and warnings may contain the same material.
            # Keep only the fact that the operation stopped and cannot be replayed.
            task = self._request.research_task
            message = "Restricted content was withheld. This Researcher checkpoint cannot be recovered."
            scope = _scope(self._request, self.invocation_id)
            failure = make_failure(FailureCode.UNKNOWN, scope={
                k: v for k, v in scope.items() if k != "invocation_id"
            }, message=message)
            return TaskResearchResult(
                task_id=task.task_id, novelty_point_id=task.novelty_point_id,
                status=TaskResearchStatus.FAILED, steps_used=steps_used,
                warnings=[message], execution_failures=[failure],
                card_generation_audit=[{"kind": "research_close", **scope, "draft": None,
                                        "close_verified": False, "retained_receipts": [],
                                        "interruption": "restricted_payload", "recoverable": False}],
            )
        retain, notes = [], list(warnings)
        try:
            self._log.check()
        except OSError:
            notes.append("Uncertain evidence checkpoint. Restore and reconcile before retaining receipts.")
        else:
            for key in self._active.values():
                try:
                    self._recheck(self._entries[key])
                except (ValueError, OSError) as exc:
                    notes.append(f"Excluded unverifiable receipt {key} ({type(exc).__name__}).")
                else:
                    retain.append(key)
            self._log.check()
        return self._result(retain, self._closed, interruption=reason, steps_used=steps_used,
                            research_bundles=research_bundles, execution_failures=execution_failures,
                            warnings=notes)


class SubmitEvidenceTool:
    name = "submit_evidence"
    description = (
        "Stage one evidence card using previously issued span_ref values from a single Work. "
        "For revisions, supersedes must identify that Work's current receipt. "
        "Keep or withdraw each active receipt in your closing response."
    )
    args_schema = SubmitEvidence

    def __init__(self, ledger: EvidenceLedger | None = None):
        self.ledger = ledger

    async def ainvoke(self, arguments: SubmitEvidence, *, scope):
        if self.ledger is None:
            raise PermissionError("no writable evidence invocation is bound")
        try:
            self.ledger.assert_scope(scope)
            receipt = self.ledger.submit(arguments)
        except (ValueError, PermissionError) as exc:
            # Deterministic admission refusals have no write to reconcile. An
            # uncertain commit must still halt the loop before any retry.
            if self.ledger.blocked:
                raise
            error = str(exc)
            if restricted_text(error):
                error = "Evidence selection rejected. Restricted diagnostic withheld."
            return ResearcherToolObservation(
                tool_name=self.name, arguments=arguments.model_dump(mode="json"), succeeded=False,
                error=error, summary="No receipt was written. Correct the indicated evidence selection.",
                payload={"code": "evidence.invalid_selection", "committed": False,
                         "error_type": "PermissionError" if isinstance(exc, PermissionError) else "ValidationError"},
            )
        return ResearcherToolObservation(
            tool_name=self.name, arguments=arguments.model_dump(mode="json"), succeeded=True,
            summary="Evidence receipt verified.", payload=receipt,
        )

    @staticmethod
    def project_model_context(observation):
        return deepcopy(observation.payload)
