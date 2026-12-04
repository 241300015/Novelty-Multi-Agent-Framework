"""One standard Researcher invocation. The graph still owns review and publication."""

from __future__ import annotations

import asyncio
from contextlib import nullcontext
from copy import copy
from dataclasses import asdict
import hashlib
import json
from typing import Literal
from uuid import uuid4

from pydantic import create_model

from backend.env import ChatMessage
from ..core.evidence_bindings import executed_routes, record_search_routes
from ..core.runtime_artifacts import current_runtime_artifacts
from ..core.standard_loop import BoundProblem, Completion, LoopLimits, LoopState, Permit, Problem, Verified, run_standard
from ..core.standard_prompts import LoadSkillTool, Source, freeze_standard_prompt, prompt_root
from ..core.standard_status import StatusBar, TodoList
from ..core.tool_call_harness import ToolCallHarnessEvent
from ..persistence import read_only_references
from ..schemas import ResearchBundle, TaskResearchStatus
from ..schemas.failures import FailureCode as C, RecoveryAction as A, make_failure
from ..tools import ResearcherToolRegistry
from ..tools.standard_reader import ReadAccess, StandardReaderTool
from .candidate_audit import build_candidate_audit
from .research_recovery import ResearchJournal
from .research_task import (
    _failure_scope, _observed_tool_failures, _project_novelty_point,
    _project_search_plan, _search_audit, _trusted_bundles,
)


def _json(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def _discovery_names(request, available):
    names = set(available) & {"reference_search", "database_search", "web_search", "browser"}
    recovery = request.recovery
    if recovery is None:
        return names
    if not recovery.max_additional_attempts or (
        recovery.planned_task_ids and request.research_task.task_id not in recovery.planned_task_ids
    ):
        raise PermissionError("task not authorized by recovery")
    if recovery.action in {A.RESEARCH_GAP, A.REPLAN_QUERY}:
        return names
    if recovery.action == A.READ_ARTIFACT:
        return set()
    if recovery.action in {A.FETCH_FULLTEXT, A.RETRY_REQUEST, A.CHANGE_PROVIDER} and recovery.source_id:
        return names & {"database_search"}
    raise PermissionError("recovery does not authorize a new research invocation")


def _database_executions(observation):
    # Coverage, model projection and Reader must use the same validated bundle.
    # Merging the redundant flat audit can reintroduce a rejected window.
    bundle = observation.payload.get("research_bundle")
    if bundle is not None:
        rows = ResearchBundle.model_validate(bundle).search_executions
    else:
        rows = _search_audit([_event(observation)])
        if any(e.reports_candidate_window for e in rows):
            raise ValueError("candidate window requires its enclosing bundle")
    if not observation.succeeded:
        return [e for e in rows if e.status.value in {"failed", "not_run"} and not e.results]
    return rows


def _route_outcome(key, execution):
    p = execution.parameters
    row = {"strategy_id": key[0], "level": key[1], "execution_id": execution.execution_id,
           "status": execution.status.value, "returned_records": len(execution.results)}
    if execution.reports_candidate_window:
        returned = execution.status.value in {"succeeded", "partial"}
        row["observed_hit_count"] = execution.observed_hit_count if returned else None
        row["outside_window_count"] = sum(
            hit.get("selection") == "outside_window" for hit in p.get("observed_hits", [])
        ) if returned else None
    if p.get("route_policy") == "fb4":
        row.update(variant_id=p["strategy_id"], query=execution.query,
                   expression=p["expression"], stage=p["stage"])
    return row


def _database(tool, request):
    # Scope both the schema and the candidate reporting policy to this call.
    # The same registered tool may also serve legacy tasks.
    sources = set(tool.tools_by_source)
    recovery = request.recovery
    if recovery and recovery.source_id:
        sources &= {recovery.source_id}
    if not sources:
        raise PermissionError("no authorized database source")
    bound = copy(tool)
    bound.report_candidate_window = True
    bound.args_schema = create_model("BoundDatabaseSearch", __base__=tool.args_schema,
                                     source_id=(Literal[tuple(sorted(sources))], ...))
    bound.description = (
        "Search a permitted academic source using the bound plan. Omit full_text_source_record_ids "
        "for discovery. Supply up to four known IDs from this source for full text. Network quota "
        "applies. Returns candidates, handles, route outcomes and access limits. Empty results and "
        "access failures differ. Previews are external leads. Select evidence only from reader spans."
    )
    def project(observation):
        view = tool.project_model_context(observation)
        executions = _database_executions(observation)
        view["route_outcomes"] = [_route_outcome(key, e) for key, e in executed_routes(request, executions)]
        candidates = []
        for result in view["results"]:
            matched = record_search_routes(request, executions, view["source_id"], result["source_record_id"])
            context = {
                "scope": "record_bound" if matched else "no_observed_route",
                "origin": "planner", "authority": "proposal",
                "routes": matched,
            }
            candidates.append({**result, "origin": "external_material", "route_context": context})
        return {**view, "results": candidates}

    bound.project_model_context = project
    return bound


def _event(observation):
    return ToolCallHarnessEvent(kind="tool_result", observation=observation)


def _trace(state):
    return [_event(r.observation) for r in state.records if r.dispatched and r.observation is not None]


def _action_key(name, arguments):
    # A smaller page at the same address can repair a rejected character
    # reservation. A different address or source cannot clear that failure.
    if name == "reader" and arguments:
        arguments = dict(arguments)
        arguments.pop("max_chars", None)
        if arguments.get("reads"):
            arguments["reads"] = [{k: v for k, v in item.items() if k != "max_chars"}
                                  for item in arguments["reads"]]
    return name, _json(arguments)


def _open_failures(state, request):
    """Keep the complete history in the journal and only unresolved research gaps in the result."""
    unresolved = {}
    budget = {code.value: code for code in (C.BUDGET_TOOLS, C.BUDGET_PER_TOOL, C.BUDGET_READ_CHARS)}
    for row in state.records:
        name = row.call.name
        if name in {"load_skill", "rewrite_todo_list", "update_todo_status"}:
            continue
        key = _action_key(name, row.arguments)
        code = (row.view.get("error") or {}).get("code")
        if code in budget:
            unresolved[key] = [make_failure(
                budget[code], scope=_failure_scope(request), occurrence_id=f"{row.request_id}/{row.call.id}",
                message=f"Budget denied {name}. No result was observed for this call.",
            )]
            continue
        if not row.dispatched or row.observation is None:
            continue
        if name == "submit_evidence" and row.observation.payload.get("committed") is False:
            # The model still has to account for every actual receipt or explain
            # an empty close. Rejected draft selections are recorded separately.
            continue
        trace = [_event(row.observation)]
        problems = _observed_tool_failures(trace, request)
        bundles, _ = _trusted_bundles(trace)
        problems.extend(f for bundle in bundles for f in bundle.execution_failures)
        if not problems and row.view["status"] in {"partial", "error"}:
            problems.append(make_failure(
                C.MATERIAL_UNAVAILABLE if name == "reader" else C.PROVIDER_UNKNOWN,
                scope=_failure_scope(request), occurrence_id=f"{row.request_id}/{row.call.id}",
                message=f"{name} did not complete in full. Check the original observation.",
            ))
        if problems:
            unresolved[key] = problems
        elif row.view["status"] in {"ok", "empty"}:
            unresolved.pop(key, None)
    return list({f.event_id: f for group in unresolved.values() for f in group}.values())


def _terminal_failure(request, reason):
    aliases = {"model_call_budget_exhausted": C.MODEL_CALL_BUDGET, "deadline_exhausted": C.MODEL_TIMEOUT,
               "invalid_native_envelope": C.MODEL_RESPONSE_SHAPE, "invalid_completion": C.MODEL_OUTPUT_SCHEMA,
               "http_status": C.MODEL_TRANSPORT}
    try:
        code = C(reason)
    except ValueError:
        code = aliases.get(reason, C.UNKNOWN)
    return make_failure(code, scope=_failure_scope(request), occurrence_id=reason,
                        message=f"Standard research stopped ({reason}). Unresolved claims remain open.")


class ResearchSession:
    """Material grants, Reader handles and evidence receipts are private to this task."""

    def __init__(self, workflow, request, invocation_id, *, readonly=False):
        from ..core.standard_compression import build_archive
        from ..core.standard_evidence import EvidenceLedger, ResearchClose, SubmitEvidenceTool, checkpoint_path

        self.request = request
        self.publication_cutoff_year = request.publication_cutoff_year
        self.invocation_id = invocation_id
        self.web_records = set()
        self.history_invalid = False
        self.limits = LoopLimits(workflow.config.max_steps, workflow.config.max_tool_calls,
                                 dict(workflow.config.per_tool_limits), workflow.config.max_total_read_chars)
        original = workflow.tools.get("reader")
        self.access = ReadAccess(original.reader, scope=request, invocation_id=invocation_id)
        self.reader = StandardReaderTool(original.reader, scope=request, authorize=self.access,
                                         invocation_id=invocation_id,
                                         archive=build_archive(workflow.config.standard,
                                                               invocation_id=invocation_id, scope=request),
                                         default_chars_per_read=original.default_chars_per_read)
        tools = []
        for name in sorted(_discovery_names(request, workflow.tools.names)):
            tool = workflow.tools.get(name)
            tools.append(_database(tool, request) if name == "database_search" else tool)
        # Freeze the catalog before binding a writable ledger. Recovery uses the
        # same definitions to recheck scope without creating a new invocation.
        submission = SubmitEvidenceTool()
        options = workflow.config.standard
        helpers = (options.recovery_auxiliary_tools.get(request.recovery.action.value, [])
                   if request.recovery else ["load_skill", "todos"])
        if "load_skill" in helpers:
            tools.append(LoadSkillTool())
        self.todos = None
        if options.todos_enabled and "todos" in helpers:
            path = checkpoint_path(workflow.evidence_builder, request, invocation_id).with_suffix(".todo.sqlite3")
            self.todos = (TodoList.restore(invocation_id=invocation_id, path=path, readonly=True)
                          if readonly else TodoList(invocation_id=invocation_id, path=path))
            tools.extend(self.todos.tools)
        self.status = StatusBar(mode=options.status_mode, allow_replace=options.allow_status_replace,
                                objective_ref=request.research_task.task_id, invocation_id=invocation_id,
                                todos=self.todos, facts=self.progress)
        self.registry = ResearcherToolRegistry([*tools, self.reader, submission])
        self.prompt = freeze_standard_prompt("researcher", self.registry, ResearchClose,
                                             root=prompt_root(workflow.prompts))
        self.version = hashlib.sha256(_json([request.model_dump(mode="json"), self.prompt.manifest_ref,
                                             asdict(self.limits), options.model_dump(mode="json")]).encode()).hexdigest()
        if not readonly:
            self.ledger = EvidenceLedger(
                workflow.evidence_builder, request, invocation_id=invocation_id,
                publication_cutoff_year=self.publication_cutoff_year,
                permission_version=self.version, revalidate=self.reader.revalidate,
            )
            submission.ledger = self.ledger
            self.reader.issue_spans = self.ledger.issue_spans
            self.journal = ResearchJournal(self)

    def revalidate_history(self, state: LoopState) -> None:
        """Check the whole invocation, including material omitted from a compressed view."""
        self._check_history(state, archives=True)

    def _check_history(self, state, *, archives):
        if self.history_invalid:
            raise PermissionError("Researcher history is no longer available")
        try:
            with read_only_references():
                self.ledger.assert_scope(state.scope)
                if (self.access.scope != self.request or self.reader.scope != self.request
                        or self.reader.authorize is not self.access or self.registry.get("reader") is not self.reader
                        or self.registry.get("submit_evidence").ledger is not self.ledger):
                    raise PermissionError("Researcher authority changed")
                observations = [row.observation for row in state.records
                                if row.dispatched and row.observation is not None]
                if any(obs.tool_name not in self.registry.names for obs in observations):
                    raise PermissionError("historical tool no longer authorized")
                self.access.revalidate_history(observations, web_records=self.web_records)
                self.reader.revalidate_history(
                    page for obs in observations if obs.tool_name == "reader" for page in obs.payload.get("pages", ())
                )
                self.ledger.revalidate_history(
                    obs.payload for obs in observations if obs.tool_name == "submit_evidence" and obs.succeeded
                )
                if archives:
                    for obs in observations:
                        if obs.tool_name == "reader" and obs.succeeded and obs.arguments.get("archive_ref"):
                            self.reader.revalidate_archive(obs)
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
            # A transport or cancellation error may mask the original refusal.
            # Never export this history, even if a later check could reopen it.
            self.history_invalid = True
            if isinstance(exc, (PermissionError, ValueError)):
                raise
            raise ValueError("Researcher history could not be verified") from exc

    def progress(self, state):
        pages = [page for row in state.records if row.dispatched and row.call.name == "reader"
                 and row.observation is not None for page in row.observation.payload.get("pages", ())]
        return {
            "active_receipts": self.ledger.active_receipts,
            "pages_read": len(pages),
            "recent_pages": [
                {**{k: page["read"][k] for k in ("namespace", "artifact_id", "char_start", "char_end")},
                 "next_ref": page["next_ref"]} for page in pages[-4:]
            ],
            "recovery": self.request.recovery.action.value if self.request.recovery else None,
        }

    def messages(self):
        req = self.request
        task = req.research_task
        scope = {"paper_id": req.subject_paper_id, "run_id": req.run_id,
                 "publication_cutoff_year": self.publication_cutoff_year,
                 "point_id": task.novelty_point_id, "task_id": task.task_id, "attempt": task.attempt,
                 "invocation_id": self.invocation_id,
                 "recovery": req.recovery.model_dump(mode="json") if req.recovery else None}
        prompt = self.prompt.render(
            objective=Source(_json({"point": _project_novelty_point(req.novelty_point),
                                    "task": task.model_dump(mode="json")}), "workflow", task.task_id, "proposal"),
            scope=Source(_json(scope), "workflow", self.invocation_id, "runtime"),
            constraints=Source(_json(asdict(self.limits)), "budget", self.invocation_id, "runtime"),
            plan=Source(_json(_project_search_plan(req.search_plan, guided_reading=True)),
                        "planner", task.task_id, "proposal"),
            materials=[],
        )
        return [ChatMessage("system", prompt.system), ChatMessage("user", prompt.user)]

    def authorize(self, state, name, args):
        if self.ledger.blocked:
            return Problem("reconciliation_required", "Check the last receipt before further writes.")
        if name == "reader":
            issue = self.reader.preflight(args)
            if issue:
                return Problem(**issue, retryable=True)
            return Permit(read_chars=self.reader.requested_chars(args), version=self.version)
        if name == "browser" and args.source_record_id not in self.web_records:
            return Problem(C.TOOL_SCOPE_DENIED.value, "Use a web result from this invocation.")
        if name != "database_search":
            return Permit(version=self.version)
        ids = args.full_text_source_record_ids
        recovery = self.request.recovery
        if len(set(ids)) != len(ids) or any(not self.access.known_record(args.source_id, rid) for rid in ids):
            return Problem(C.TOOL_SCOPE_DENIED.value, "Use distinct known records from the selected source.")
        if recovery and recovery.action in {A.FETCH_FULLTEXT, A.CHANGE_PROVIDER, A.RETRY_REQUEST}:
            if (bool(ids) != (recovery.action == A.FETCH_FULLTEXT) or state.tool_counts.get(name, 0)
                    or (ids and not set(ids).issubset(recovery.source_record_ids))):
                return Problem(C.RECOVERY_SCOPE_CHANGED.value, "Only the authorized recovery attempt is available.")
        # Reuse only complete discovery, never an acquisition or a failed search.
        for row in state.records:
            if (not ids and row.call.name == name and row.dispatched
                    and row.arguments == args.model_dump(mode="json") and row.view["status"] in {"ok", "empty"}):
                try:
                    self.access.verify_snapshot(self.access.snapshot())
                except (PermissionError, ValueError, OSError):
                    return Problem(C.TOOL_SCOPE_DENIED.value, "Material permissions or versions changed.")
                return Permit(version=self.version, reuse_call_id=row.call.id)
        return Permit(version=self.version)

    def verify(self, state, name, args, observation):
        payload = observation.payload
        if self.ledger.blocked:
            return Verified("error", stop_reason="reconciliation_required")
        if name == "reader" and "read_chars" in payload:
            error = payload.get("error")
            return Verified(payload["status"], read_chars=payload["read_chars"],
                            error=Problem(error["code"], error["message"], retryable=True) if error else None)
        if name == "database_search":
            try:
                executions = _database_executions(observation)
            except (ValueError, TypeError):
                return Problem("search.failed", "The database result bundle could not be verified.", retryable=True)
            self.ledger.observe_search(executions)
            if not observation.succeeded and "database_search_result" in payload:
                return Verified("error", error=Problem("search.failed", "Check the failed routes.", retryable=True))
        if name in {"rewrite_todo_list", "update_todo_status"} and not observation.succeeded:
            return Verified("error", error=Problem(payload["code"], "Check the current TODO revision.", retryable=True))
        if name == "submit_evidence" and payload.get("committed") is False:
            return Verified("error", error=Problem(payload["code"], observation.error or "Check selected spans.",
                                                   retryable=True))
        if not observation.succeeded:
            return Problem("tool.failed", observation.error or observation.summary or "No verified result.",
                           retryable=True)
        if name == "web_search":
            self.web_records.update(r["source_record_id"] for r in payload.get("source_records", ()))
            if not payload["search_result"]["results"]:
                return Verified("empty")
        if name in {"database_search", "reference_search", "browser"}:
            self.access.observe(observation, scope=self.request)
        if name == "database_search":
            summary = payload["execution_summary"]
            if (any(summary.get(k) for k in ("degraded", "provider_failed", "partial", "requires_human",
                                             "retrieval_incomplete_budget")) or payload.get("execution_issues")):
                return Verified("partial", warnings=("Some routes or materials were unavailable.",))
            if not payload["database_search_result"]["results"]:
                return Verified("empty")
        if name == "reference_search" and not payload["reference_search_result"]["results"]:
            return Verified("empty")
        return Verified()

    def facts(self, state):
        trace = _trace(state)
        bundles, warnings = _trusted_bundles(trace)
        return dict(steps_used=state.turns_used, research_bundles=bundles,
                    execution_failures=_open_failures(state, self.request), warnings=warnings)

    def close(self, state, draft):
        if self.ledger.blocked:
            return Problem("reconciliation_required", "The last evidence write is unresolved.")
        try:
            value = self.ledger.close(draft, **self.facts(state))
        except (ValueError, PermissionError):
            return BoundProblem("invalid_completion", "Use the closing schema. Account for each active receipt "
                                "once and explain an empty selection.", field="completion",
                                allowed={"active_receipts": [r["receipt_id"] for r in self.ledger.active_receipts]},
                                retryable=True)
        return Completion(value, partial=value.status != TaskResearchStatus.COMPLETED)


async def run_research(workflow, request):
    request = request.model_copy(deep=True)
    invocation_id = uuid4().hex
    runtime = current_runtime_artifacts()
    task = request.research_task
    binding = runtime.invocation(invocation_id, point_id=task.novelty_point_id, task_id=task.task_id,
                                 attempt=task.attempt) if runtime else nullcontext()
    with binding:
        session = ResearchSession(workflow, request, invocation_id)
        return await drive_research(workflow, session, messages=session.messages())


async def drive_research(workflow, session, *, messages, resume_state=None):
    from .research_continuation import boundary_callback

    request = session.request
    outcome = await run_standard(
        client=workflow.model_client, registry=session.registry, scope=request, messages=messages,
        limits=session.limits, options=workflow.config.model_options, expected_tools=session.prompt.tools,
        authorize=session.authorize, verify_result=session.verify, verify_completion=session.close,
        revalidate_history=session.revalidate_history,
        status=session.status, standard=workflow.config.standard,
        cancelled=lambda: session.ledger.blocked or session.journal.blocked,
        checkpoint=session.journal.checkpoint, resume_state=resume_state,
        at_boundary=boundary_callback(workflow, session),
    )
    # A final tool group can exhaust its budget or be cancelled without another
    # request. Check its sources before exporting any bundles, audits or receipts.
    # The loop has already disposed of the invocation-only observation archive.
    if not session.ledger.restricted and not session.history_invalid:
        try:
            await asyncio.to_thread(session._check_history, outcome.state, archives=False)
        except (PermissionError, ValueError):
            session.history_invalid = True
    if session.history_invalid or outcome.reason == C.READER_VERIFICATION_FAILED.value:
        result = session.journal.withhold(outcome)
        if outcome.reason == "cancelled":
            raise asyncio.CancelledError
        return result
    result = outcome.value
    if result is None:
        facts = session.facts(outcome.state)
        facts["execution_failures"].append(_terminal_failure(request, outcome.reason))
        result = session.ledger.interrupted(outcome.reason, **facts)
    if not session.ledger.blocked and not session.journal.blocked:
        # Web and metadata reads remain useful leads even when they cannot
        # issue citations. Keep only receipts that still reopen in this scope.
        reads = {(r.namespace, r.read_id): r for r in result.read_results}
        for read in session.reader.trusted_reads:
            key = (read.namespace, read.read_id)
            if key not in reads:
                try:
                    session.reader.revalidate(read)
                except (ValueError, OSError):
                    continue
                reads[key] = read
        result = result.model_copy(update={"read_results": list(reads.values())})
    audit = build_candidate_audit(_trace(outcome.state), result.read_results, result.evidence,
                                  result.evidence_cards, interrupted=result.status != TaskResearchStatus.COMPLETED)
    result = session.journal.finish(outcome, result.model_copy(update={"candidate_audit": audit}))
    if outcome.reason == "cancelled" and not (session.ledger.blocked or session.journal.blocked):
        raise asyncio.CancelledError
    return result
