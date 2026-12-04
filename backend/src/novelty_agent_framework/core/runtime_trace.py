"""Causal links between existing run, stage, model and tool boundaries.

Called under RuntimeArtifactManager's lock. Request IDs belong to the client.
Provider tool IDs are meaningful only inside the originating invocation.
"""

from __future__ import annotations

from typing import Any, Mapping

from backend.env import ModelCallEvent
from .trajectory import Trajectory
from .request_prefix import PrefixTracker, cached_input


def model_call_closed(event: ModelCallEvent, *, dispatched: bool) -> bool:
    """A dispatched transport stays outstanding until its worker has stopped."""
    return event.phase == "COMPLETE" or (
        event.phase == "CANCELLED"
        and (event.details.get("transport_invoked") is False or not dispatched)
    )


class RunTrace:
    def __init__(self, journal: Trajectory, startup: Mapping[str, Any]):
        self.journal = journal
        self.root = journal.append("run.started", scope={}, payload=startup)["event_id"]
        self._init_links()

    def _init_links(self):
        self.stages: dict[str, str] = {}
        self.pending: dict[tuple[str, str], str] = {}
        self.responses: dict[tuple[str, str], str] = {}
        self.dispatched: set[str] = set()
        self.pricing_times = {}
        self.tips = {self.root}
        self.stage_tips: dict[str, set[str]] = {}
        self.usage: dict[str, Mapping[str, Any]] = {}
        self.prefixes = PrefixTracker()

    @classmethod
    def at_checkpoint(cls, journal: Trajectory, events: list[dict]) -> RunTrace:
        """Rebind one fully joined stage. The caller reconciles debits before dispatch."""
        if events[0]["kind"] != "run.started" or events[-1]["kind"] != "research.continuation":
            raise ValueError("invalid continuation boundaries")
        started = [e for e in events if e["kind"] == "stage.started"]
        if len(started) != 1 or any(e["kind"] in {"stage.finished", "run.finished"} for e in events):
            raise ValueError("resume needs exactly one open stage")
        stage = started[0]["stage_id"]
        trace = cls.__new__(cls)
        trace.journal = journal
        trace.root = events[0]["event_id"]
        trace._init_links()
        refused = {e["request_id"] for e in events if e["kind"] == "model.not_dispatched"}
        for event in events[1:]:
            if event.get("stage_id") != stage:
                raise ValueError("unexpected work outside the resumed stage")
            trace.tips.difference_update(event["parents"])
            trace.tips.add(event["event_id"])
            if event["kind"] == "model.transport_invoked" and event["request_id"] not in refused:
                trace.prefixes.restore(event)
        if trace.tips != {events[-1]["event_id"]}:
            raise ValueError("checkpoint does not join the whole stage")
        trace.stages[stage] = events[-1]["event_id"]
        trace.stage_tips[stage] = set(trace.tips)
        return trace

    def append(self, kind, scope, payload, *, parents=(), **fields):
        stage = scope.get("stage_id")
        links = tuple(dict.fromkeys(p for p in parents if p)) or (self.stages.get(stage, self.root),)
        event = self.journal.append(kind, scope=scope, payload=payload, parents=links, **fields)
        eid = event["event_id"]
        self.tips.difference_update(links)
        self.tips.add(eid)
        if stage:
            tips = self.stage_tips.setdefault(stage, set())
            tips.difference_update(links)
            tips.add(eid)
        return eid

    def start_stage(self, scope, parent_stage, value):
        eid = self.append("stage.started", scope, value, parents=[self.stages.get(parent_stage)])
        self.stages[scope["stage_id"]] = eid

    def finish_stage(self, scope, value, status):
        stage = scope["stage_id"]
        self.append("stage.finished", scope, value, status=status,
                    parents=sorted(self.stage_tips[stage]))
        self.stage_tips.pop(stage)
        self.stages.pop(stage)

    def response_parent(self, scope, request_id):
        return self.responses.get((scope["invocation_id"], request_id))

    def start_tool(self, scope, local_id, name, call_id, arguments, resolved, request_id):
        parent = self.response_parent(scope, request_id)
        self.pending["tool", local_id] = self.append(
            "tool.request", scope, {"arguments": arguments, "resolved": resolved},
            actor=name, request_id=request_id, call_id=call_id, operation_id=local_id, parents=[parent])

    def finish_tool(self, scope, handle, result, succeeded, failure_phase):
        key = ("tool", handle.tool_call_id)
        eid = self.append("tool.finished", scope, result, actor=handle.tool_name,
                    call_id=handle.agent_tool_call_id, operation_id=handle.tool_call_id,
                    status="SUCCESS" if succeeded else "FAILED", code=failure_phase,
                    parents=[self.pending[key]])
        if failure_phase == "UNRESOLVED":
            self.pending[key] = eid
        else:
            del self.pending[key]

    def model(self, scope, event: ModelCallEvent, request_id, reserved, limit, accounting, allowance=None):
        phase = event.phase
        key = ("model", request_id)
        response = event.response
        kind = {"START": "request", "COMPLETE": "response"}.get(phase, phase.lower())
        status = "RUNNING"
        metrics = {"reserved": reserved, "limit": limit, "duration_ms": event.duration_ms}
        payload = dict(event.details)
        parent = self.pending.get(key) or self.response_parent(scope, request_id)
        if allowance:
            amount = allowance["cost_rmb"]
            parent = self.append("model.allowance", scope, allowance, parents=[parent],
                                 request_id=request_id, status=allowance["status"],
                                 metrics={"tokens": allowance["tokens"],
                                          "cost_rmb": float(amount) if amount is not None else None})
        if event.details.get("transport_invoked") is False and request_id in self.dispatched:
            # The pre-send marker committed, then the last deadline check refused dispatch.
            parent = self.append("model.not_dispatched", scope, {}, parents=[parent], request_id=request_id)
            self.prefixes.close(request_id, dispatched=False)
            self.dispatched.discard(request_id)
        if phase == "START":
            # Keep the exact Chat object, including ordering. TRANSPORT_INVOKED
            # separately attests dispatch and the digest of the actual bytes.
            payload = event.request_payload
            self.prefixes.start(request_id, [event.provider, event.alias], payload)
            self.pricing_times[request_id] = event.started_at
            parent = self.append("model.options", scope, {"profile": event.alias, "model": event.model,
                                 "provider": event.provider, "options": event.request_options}, request_id=request_id)
        elif phase == "TRANSPORT_INVOKED":
            self.dispatched.add(request_id)
            prefix = self.prefixes.dispatch(scope, request_id, payload.get("request_body_sha256"))
            payload["client_prefix"] = prefix
            metrics["common_messages"] = prefix["common_messages"]
        elif phase == "RESPONSE_PARSED":
            # Never persist the raw response or a private continuation block.
            native = payload.pop("native_state", None)
            payload.update(continuation_policy=native, message=event.wire_message)
        elif phase in {"COMPLETE", "CANCELLED"}:
            status = "CANCELLED" if phase == "CANCELLED" else ("FAILED" if event.error else "SUCCESS")
            payload = {**payload, "error_type": type(event.error).__name__ if event.error else None,
                       "content": response.content if response else None,
                       "tool_calls": response.tool_calls if response else ()}
            if response and not response.tool_calls and (response.native_message or {}).get("tool_calls"):
                payload["deferred_tool_calls"] = {"kind": "model.response_parsed", "request_id": request_id}
        if phase in {"RESPONSE_PARSED", "COMPLETE", "CANCELLED"}:
            # Snapshots are cumulative per request_id. A late terminal event
            # supersedes the earlier usage snapshot, never adds another bill.
            usage = event.provider_usage or (response.usage if response else None)
            if usage:
                self.usage[request_id] = usage
            usage = self.usage.get(request_id, {})
            metrics["cached_input_tokens"] = cached_input(usage)
            metrics["cache_write_input_tokens"] = cached_input(usage, "cache_write_tokens")
            cost = accounting(event.model, usage, self.pricing_times.get(request_id, event.started_at))
            payload["billing"] = cost["billing"]
            metrics["cost"] = cost["billing"]["amount"]
            for label, aliases in {"input_tokens": ("prompt_tokens", "input_tokens"),
                                   "output_tokens": ("completion_tokens", "output_tokens")}.items():
                count = next((usage[k] for k in aliases if k in usage), None)
                metrics[label] = count if type(count) is int and count >= 0 else None
        eid = self.append("model." + kind, scope, payload, parents=[parent],
                          request_id=request_id, actor=event.alias, status=status,
                          code=getattr(event.error, "failure_reason", None),
                          operation_id=event.operation_id or request_id,
                          attempt_number=event.attempt_number, metrics=metrics)
        # Cancelling the caller cannot prove that a dispatched transport
        # stopped. Its eventual COMPLETE must reconcile the original request.
        if model_call_closed(event, dispatched=request_id in self.dispatched):
            self.pending.pop(key, None)
            self.prefixes.close(request_id)
            self.dispatched.discard(request_id)
            self.responses[scope["invocation_id"], request_id] = eid
        else:
            self.pending[key] = eid

    def finish(self, status, outcome, error, metrics, *, publication_pending):
        unresolved = sorted(self.pending.values())
        self.append("run.finished", {}, {"outcome": outcome, "unresolved": unresolved,
                    "publication_pending": publication_pending,
                    "error_type": type(error).__name__ if error else None},
                    parents=sorted(self.tips), status=status,
                    code="reconciliation_required" if publication_pending else None,
                    metrics={**metrics, "unresolved": len(publication_pending),
                             "unresolved_calls": len(unresolved)})
