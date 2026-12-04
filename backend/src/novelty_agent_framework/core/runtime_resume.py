"""Cold continuation of one approved public Researcher task at a committed group.

The caller must bring a trusted head and the original runtime settings. Consume
the boundary under the trajectory writer lock before exposing it to the role.
Business authorization and receipt verification remain with the Researcher.
"""

from __future__ import annotations

from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import time

from .runtime_trace import RunTrace
from .trajectory import Trajectory, _encode, replay


def _hash(value):
    return hashlib.sha256(_encode(value)).hexdigest()


def _binding(manager):
    pricing = Path(manager.config.llm_pricing_path)
    return _hash({
        "directory": manager.run_dir.resolve(), "debug": manager.config,
        "identity": manager.run_identity, "settings": manager.runtime_config,
        "model": [manager.model_provider, manager.model_name],
        "tools": manager.enabled_tools, "stages": manager.stage_names,
        "pricing": hashlib.sha256(pricing.read_bytes()).hexdigest() if pricing.is_file() else None,
    })


def _live(manager):
    ttl = manager.config.public_resume_ttl_seconds
    age = (datetime.now(timezone.utc) - manager.started_at).total_seconds()
    return bool(ttl and manager.config.enabled and manager.config.trajectory == "approved" and 0 <= age < ttl)


def eligible(manager):
    if manager.needs_live_budget:
        return False
    if not (_live(manager) and manager._trace and manager.bound_invocation_id
            and len(manager._stage_records) == 1 and not manager._trace.pending
            and not manager._correction_events and not manager._paper_reading_indexes):
        return False
    stage = manager._stage_records[0]
    scope = manager._event_scope()
    return (stage["stage_name"] == "run_research_task" and stage["status"] == "RUNNING"
            and stage["stage_id"] == scope.get("stage_id") and manager._provider_budget()["task_id"] is None
            and all(scope.get(k) is not None for k in ("point_id", "task_id", "attempt")))


def _inventory(root):
    # Hash every file that contributes to the resumed debug summary. The index
    # and immutable objects have their own independent verification in replay.
    files = {}
    for name in ("stages", "tools", "llm_calls", "errors", "provider_requests", "provider_budget",
                 "planner_events", "retrieval_events", "config", "blobs", "corrections"):
        for path in sorted((root / name).rglob("*")):
            if path.is_symlink() or not path.resolve().is_relative_to(root.resolve()):
                raise ValueError("unexpected runtime file location")
            if path.is_file():
                files[path.relative_to(root).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return files


def save(manager, payload):
    if not eligible(manager):
        return False
    scope = manager._event_scope()
    trace = manager._trace
    checkpoint = {
        "v": 1, "binding": _binding(manager), "started": manager.started_at.isoformat(),
        "inventory": _inventory(manager.run_dir), "model_calls": sorted(manager._model_reservations),
        "provider_dispatches": manager._provider_dispatch_count, "role": payload,
    }
    start = manager.started_at.timestamp()
    event = trace.append("research.continuation", scope, checkpoint, parents=sorted(trace.tips),
                         operation_id=checkpoint["binding"], metrics={
                             "authorized_at": start, "expires_at": start + manager.config.public_resume_ttl_seconds,
                         })
    # A restricted snapshot leaves only a documented gap. It cannot reopen.
    row, = replay(manager.run_dir, run_id=manager.run_id, paper_id=manager.paper_id, event_id=event,
                  continuation_binding=checkpoint["binding"])
    return row["replayable"]


def _rows(root, name):
    return [(path, json.loads(path.read_bytes())) for path in sorted((root / name).glob("*.json"))]


def _account(manager, events, saved):
    """Recompute reservations from dispatch owners and cross-check against the committed snapshot."""
    requests, complete, tools, finished = [], [], [], []
    provider_events = []
    for event in events:
        kind = event["kind"]
        if kind == "model.request":
            requests.append(event["request_id"])
            if (event["metrics"]["reserved"] != len(requests)
                    or event["metrics"]["limit"] != manager.config.max_model_calls):
                raise ValueError("model budget changed")
        elif kind == "model.response":
            complete.append(event["request_id"])
        elif kind == "tool.request":
            tools.append(event["operation_id"])
        elif kind == "tool.finished" and event["code"] != "UNRESOLVED":
            finished.append(event["operation_id"])
        elif kind == "provider.reserved":
            provider_events.append(event)
    if (len(requests) > manager.config.max_model_calls or len(set(requests)) != len(requests)
            or sorted(requests) != saved["model_calls"] or sorted(complete) != sorted(requests)
            or len(set(tools)) != len(tools) or sorted(tools) != sorted(finished)):
        raise ValueError("unreconciled model or tool reservation")

    manager._model_reservations = set(requests)
    for path, row in _rows(manager.run_dir, "llm_calls"):
        manager._llm_call_records.append(row)
        manager._llm_call_paths[row["client_call_id"]] = path
    manager._llm_call_counter = len(manager._llm_call_records)
    manager._tool_records = [dict(row, path=path) for path, row in _rows(manager.run_dir, "tools")]
    manager._tool_counter = len(manager._tool_records)
    if (set(manager._llm_call_paths) != set(requests) or manager._llm_call_counter != len(requests)
            or sorted(row["tool_call_id"] for row in manager._tool_records) != sorted(tools)):
        raise ValueError("debug records do not match committed dispatches")

    charges = _rows(manager.run_dir, "provider_budget")
    if len(charges) != saved["provider_dispatches"] or len(charges) != len(provider_events):
        raise ValueError("missing physical provider reservations")
    stage = manager._stage_records[0]
    limit = manager.config.provider_request_limits_by_stage.get(
        stage["stage_name"], manager.config.max_physical_provider_requests)
    key = json.dumps([stage["stage_id"], None], separators=(",", ":"))
    for index, ((_, row), event) in enumerate(zip(charges, provider_events), 1):
        if (event["metrics"] != {"used": index, "limit": limit, "dispatch_index": index} or row["budget_id"] != key
                or row["dispatch_index"] != index or row["scope_dispatch_index"] != index
                or row["max_physical_provider_requests"] != limit or index > limit):
            raise ValueError("physical provider budget changed")
        if row["provider"] != event["actor"] or any(
            cap is not None and used >= cap
            for _, used, cap in manager._provider_totals(stage["stage_name"], row["provider"])
        ):
            raise ValueError("provider totals exceeded or source changed")
        manager._count_provider(stage["stage_name"], row["provider"])
        manager._provider_budget_scopes[key] = {
            "budget_id": key, "stage_id": stage["stage_id"], "stage_name": stage["stage_name"],
            "task_id": None, "scope": row["scope"], "limit": limit, "used": index,
        }


def reopen(manager, expected_head):
    if manager.needs_live_budget:
        raise ValueError("cannot prove remaining model or time budget after restart")
    if not manager.config.public_resume_ttl_seconds:
        raise ValueError("public continuation was not enabled")
    binding = _binding(manager)
    journal = Trajectory.reopen(manager.run_dir, run_id=manager.run_id, paper_id=manager.paper_id,
                                expected_head=expected_head, continuation_binding=binding)
    try:
        events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id=manager.paper_id,
                             continuation_binding=binding))
        tail = events[-1]
        saved = tail["payload"]
        if not tail["replayable"] or not isinstance(saved, dict):
            raise ValueError("continuation expired or revoked")
        if saved["v"] != 1 or _binding(manager) != saved["binding"]:
            raise ValueError("runtime configuration or authorization changed")
        manager.started_at = datetime.fromisoformat(saved["started"])
        if not _live(manager):
            raise ValueError("continuation expired or revoked")
        if _inventory(manager.run_dir) != saved["inventory"]:
            raise ValueError("runtime snapshot changed")
        manager._monotonic_started = time.monotonic() - (
            datetime.now(timezone.utc) - manager.started_at).total_seconds()
        trace = RunTrace.at_checkpoint(journal, events)
        stage_event, = [e for e in events if e["kind"] == "stage.started"]
        directory = manager.run_dir / "stages" / "0001_run_research_task"
        stage = json.loads((directory / "meta.json").read_bytes())
        if (stage["status"] != "RUNNING" or stage["stage_name"] != "run_research_task"
                or stage["stage_id"] != tail["stage_id"] or not stage_event["replayable"]):
            raise ValueError("original single task stage is unavailable")
        manager._stage_records.append(dict(stage, directory=directory))
        manager._stage_counter = 1
        _account(manager, events, saved)
        root = manager.run_dir
        manager._provider_request_records = [r for _, r in _rows(root, "provider_requests")]
        manager._provider_request_counter = len(manager._provider_request_records)
        manager._error_records = [r for _, r in _rows(root, "errors")]
        manager._error_counter = len(manager._error_records)
        manager._planner_event_counter = len(_rows(root, "planner_events"))
        manager._retrieval_event_counter = len(_rows(root, "retrieval_events"))
        scope = {k: tail[k] for k in ("stage_id", "stage_name", "point_id", "task_id", "attempt", "invocation_id")}
        eid = trace.append("research.restore_started", scope, {"checkpoint": tail["event_id"]},
                           parents=[tail["event_id"]])
        trace.stages[stage["stage_id"]] = eid
        manager._trace = trace
        manager._continuation = {"scope": scope, "request": stage_event["payload_sha256"],
                                 "role": saved["role"], "seq": journal.last_seq, "binding": saved["binding"]}
    except BaseException:
        journal.close()
        raise


def check_stage(manager, request):
    checkpoint = manager._continuation
    if not checkpoint or not _live(manager) or _hash(request) != checkpoint["request"]:
        raise ValueError("original task input is required")
    stage = manager._stage_records[0]
    stage["_stage_input"] = request
    return stage


def take(manager, invocation_id):
    checkpoint = manager._continuation
    if (not checkpoint or not manager._stage_rebound or not eligible(manager)
            or manager.bound_invocation_id != invocation_id
            or manager.trajectory_last_seq != checkpoint["seq"] or _binding(manager) != checkpoint["binding"]
            or any(manager._event_scope().get(k) != v for k, v in checkpoint["scope"].items())):
        raise ValueError("no matching single-use public continuation")
    manager._continuation = None
    return checkpoint["role"]
