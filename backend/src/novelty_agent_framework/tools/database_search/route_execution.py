"""Execute a bound three-route FB4 plan using the normal provider transport."""

from __future__ import annotations

from dataclasses import replace
from datetime import datetime, timezone
from itertools import zip_longest
from uuid import uuid4

from ...core.runtime_artifacts import current_runtime_artifacts
from ...schemas import SearchExecution, SearchExecutionStatus
from ...schemas.failures import FailureCode, FailureScope, make_failure
from ...schemas.references import RouteDecision


def round_robin(pending, limit, key):
    """Concatenate each route in request order, then alternate ranks across routes."""
    routes = {}
    for item in pending:
        routes.setdefault(item.variant.base_strategy_id, []).extend(item.hits)
    selected = {}
    for row in zip_longest(*routes.values()):
        for hit in row:
            if hit is not None:
                selected.setdefault(key(hit), hit)
                if len(selected) == limit:
                    return selected
    return selected


class FeedbackSearch:
    """State belongs to one source search. Never share it across tasks or retries."""

    def __init__(self, tool, request, key):
        self.tool = tool
        self.request = request
        self.key = key
        self.request_limit = min(6, tool.max_provider_requests)
        self.query_limit = min(8, tool.per_query_limit)
        self.candidate_limit = min(8, tool.candidate_limit)
        self.batch_id = uuid4().hex
        self.scope = FailureScope(
            paper_id=request.subject_paper_id, run_id=request.run_id, provider=request.source_id,
            point_id=request.novelty_point.point_id, task_id=request.research_task.task_id,
            attempt=request.research_task.attempt,
        )
        self.used = 0
        self.pending = []
        self.failed = []
        self.decisions: list[RouteDecision] = []
        self.failures = []
        self.warnings = []
        self.blocked: tuple[str, str, str] | None = None

    def _failure(self, code, reason):
        issue = make_failure(code, scope=self.scope, message=reason,
                             occurrence_id=f"{self.batch_id}/{len(self.decisions)}")
        self.failures.append(issue)
        self.warnings.append(reason)
        return issue.event_id

    def _record(self, variant, stage, status, reason, *, trigger=None, **fields):
        decision = RouteDecision(
            search_id=self.batch_id, attempt=self.request.research_task.attempt,
            source_id=self.request.source_id, task_id=self.request.research_task.task_id,
            novelty_point_id=self.request.novelty_point.point_id, strategy_id=variant.variant_id,
            base_strategy=variant.base_strategy_id, level=variant.level, expression=variant.expression,
            stage=stage, status=status, reason=reason, requests_used=self.used,
            requests_budget=self.request_limit, per_query_limit=self.query_limit,
            candidate_output_limit=self.candidate_limit,
            trigger_execution_id=trigger.execution_id if trigger else None, **fields,
        )
        self.decisions.append(decision)
        # Preserve a completed step before another route can fail or be cancelled.
        # Candidate increments are attached at selection, once K is known.
        if runtime := current_runtime_artifacts():
            runtime.record_retrieval_event({
                "phase": "fb4_decision",
                **decision.model_dump(mode="json", exclude={"additional_keys", "additional_selected_keys"}),
            })
        return decision

    def _compile(self, variant):
        plan = self.request.search_plan
        queries = self.tool._compile_variant(variant, plan)
        if len(queries) != 1:
            raise ValueError("expected one compiled query")
        query = queries[0]
        if ((query.database, query.task_id, query.novelty_point_id, query.strategy_id, query.level)
                != (self.request.source_id, plan.task_id, plan.novelty_point_id, variant.variant_id, variant.level)
                or not isinstance(query.query, str) or not query.query or query.query.strip() != query.query):
            raise ValueError("invalid compiled query binding")
        return query

    async def _step(self, variant, stage, trigger=None):
        if trigger is not None and trigger.status != "positive":
            return self._record(variant, stage, "not_triggered", f"pair_{trigger.status}",
                                trigger=trigger, failure_event_id=trigger.failure_event_id)
        if self.blocked is None and self.used >= self.request_limit:
            failure = self._failure(FailureCode.RETRIEVAL_BUDGET, "retrieval_incomplete_budget")
            self.blocked = ("budget_blocked", "logical_request_limit", failure)
        if self.blocked is not None:
            status, reason, failure = self.blocked
            return self._record(variant, stage, status, reason, trigger=trigger, failure_event_id=failure)

        try:
            query = self._compile(variant)
        except Exception as exc:
            # A failed compile has no provider query or execution ID. Keep a typed
            # decision and failure without fabricating either one.
            reason = f"FB4 {variant.variant_id} query compilation failed ({type(exc).__name__})"
            failure = self._failure(FailureCode.COVERAGE_NOT_EXECUTED, reason)
            return self._record(variant, stage, "compile_failed", reason, trigger=trigger, failure_event_id=failure)

        self.used += 1
        execution_id = self.tool.adapter.stable_id("sex", self.batch_id, variant.variant_id, query.query)
        result = await self.tool._dispatch_query(
            self.request, variant, query, execution_id=execution_id, started=datetime.now(timezone.utc),
            requests_used=self.used, request_limit=self.request_limit, limit=self.query_limit,
            extra={"route_policy": "fb4", "stage": stage, "expression": variant.expression,
                   "attempt": self.request.research_task.attempt, "search_id": self.batch_id,
                   "trigger_execution_id": trigger.execution_id if trigger else None,
                   "requests_budget": self.request_limit, "candidate_output_limit": self.candidate_limit},
        )
        if isinstance(result, SearchExecution):
            self.failed.append(result)
            failure = result.failure.event_id
            if result.status == SearchExecutionStatus.NOT_RUN:
                self.used -= 1
            if result.failure.code == FailureCode.RETRIEVAL_BUDGET:
                status, reason = "budget_blocked", "physical_provider_request"
                self.blocked = (status, reason, failure)
                self.warnings.append("retrieval_incomplete_budget")
            elif result.status == SearchExecutionStatus.FAILED:
                status, reason = "provider_failed", result.failure.code.value
                self.blocked = ("source_blocked", "provider_failed", failure)
            else:
                status, reason = "replay_miss", "replay_miss"
            result.parameters["requests_used"] = self.used
            return self._record(variant, stage, status, reason, trigger=trigger, query=query.query,
                                execution_id=execution_id, failure_event_id=failure)

        result.parameters["requests_used"] = self.used
        self.pending.append(result)
        return self._record(variant, stage, "positive" if result.hits else "empty",
                            "positive_pair" if trigger else "planned", trigger=trigger,
                            query=query.query, execution_id=execution_id, hit_count=len(result.hits))

    async def run(self, chain):
        plan = self.request.search_plan
        groups = {s.strategy_id: plan.fb4_group_ids(s) for s in plan.strategies}
        for base in chain:
            ids = groups[base.base_strategy_id]
            if len(ids) < 3:
                await self._step(base, "full")
                continue
            pair = replace(base, variant_id=f"{base.variant_id}-fb4-pair",
                           expression=" AND ".join(ids[:2]), drop_reason="fb4_first_two_groups")
            trigger = await self._step(pair, "pair")
            await self._step(base, "deepening", trigger)

        selected = round_robin(self.pending, self.candidate_limit, self.key)
        observed = {item.execution_id: [self.key(hit) for hit in item.hits] for item in self.pending}
        for decision in self.decisions:
            if decision.stage == "deepening" and decision.execution_id in observed:
                previous = set(observed[decision.trigger_execution_id])
                decision.additional_keys = list(dict.fromkeys(
                    key for key in observed[decision.execution_id] if key not in previous
                ))
                decision.additional_selected_keys = [key for key in decision.additional_keys if key in selected]
        return self.pending, self.failed, selected, self.warnings
