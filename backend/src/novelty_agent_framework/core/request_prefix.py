"""Compare ordered public Chat fields. Client equality says nothing about server tokenization."""

from __future__ import annotations

from collections.abc import Mapping
import hashlib
import json

from .trajectory import restricted_payload


def _hash(value):
    raw = json.dumps(value, ensure_ascii=False, allow_nan=False).encode()
    return hashlib.sha256(raw).hexdigest()


def fingerprint(profile, payload):
    """Retain hashes only. A refused or transformed request has no comparable view."""
    if not isinstance(payload, dict) or not isinstance(payload.get("messages"), list):
        return None
    try:
        if restricted_payload(payload):
            return None
        return {
            "view": _hash(payload),
            "deployment": _hash([profile, payload.get("model")]),
            "tools": _hash(payload.get("tools")),
            "options": _hash({k: v for k, v in payload.items() if k not in {"messages", "tools", "model"}}),
            "messages": [_hash(item) for item in payload["messages"]],
        }
    except (ValueError, TypeError, RecursionError):
        return None


def compare(previous, current):
    if previous is None or current is None:
        return {"reason": "initial_or_unknown", "common_messages": None, "first_change": None}
    shared = 0
    for old, new in zip(previous["messages"], current["messages"]):
        if old != new:
            break
        shared += 1
    changed = next((key for key in ("deployment", "tools", "options") if previous[key] != current[key]), None)
    if changed:
        return {"reason": changed, "common_messages": shared, "first_change": changed}
    if shared < len(previous["messages"]):
        reason = "history_changed"
    elif shared < len(current["messages"]):
        reason = "append"
    elif previous["view"] != current["view"]:
        return {"reason": "field_order", "common_messages": shared, "first_change": "request"}
    else:
        return {"reason": "identical", "common_messages": shared, "first_change": None}
    return {"reason": reason, "common_messages": shared, "first_change": f"messages[{shared}]"}


def cached_input(usage, key="cached_tokens"):
    for field in ("prompt_tokens_details", "input_tokens_details"):
        details = usage.get(field)
        count = details.get(key) if isinstance(details, Mapping) else None
        if type(count) is int and count >= 0:
            return count
    return None


def _scope(row):
    return tuple(row.get(k) for k in ("stage_id", "point_id", "task_id", "attempt", "invocation_id", "card_id"))


class PrefixTracker:
    def __init__(self):
        self.pending = {}
        self.last = {}
        self.provisional = {}

    def start(self, request_id, profile, payload):
        self.pending[request_id] = fingerprint(profile, payload)

    def dispatch(self, scope, request_id, wire_sha256):
        view = self.pending.pop(request_id, None)
        if view and view["view"] != wire_sha256:
            view = None
        key = _scope(scope)
        previous_id, previous = self.last.get(key, (None, None))
        self.provisional[request_id] = (key, (previous_id, previous))
        self.last[key] = (request_id, view)
        return {"previous_request": previous_id, "previous_view": previous and previous["view"],
                "current": view, **compare(previous, view)}

    def close(self, request_id, *, dispatched=True):
        self.pending.pop(request_id, None)
        undo = self.provisional.pop(request_id, None)
        if dispatched or undo is None:
            return
        key, previous = undo
        if self.last.get(key, (None,))[0] == request_id:
            self.last[key] = previous
        for child, (scope, link) in self.provisional.items():
            if scope == key and link[0] == request_id:
                self.provisional[child] = (scope, previous)

    def restore(self, row):
        detail = (row.get("payload") or {}).get("client_prefix", {})
        self.last[_scope(row)] = (row["request_id"], detail.get("current"))


def summarize(events):
    """One sample per physical call. Late usage replaces earlier snapshots."""
    rows = {}
    for event in events:
        kind, key = event["kind"], event.get("request_id")
        metrics = event["metrics"]
        if kind == "model.transport_invoked":
            detail = (event.get("payload") or {}).get("client_prefix", {})
            rows[key] = {
                "request_id": key, "previous_request": detail.get("previous_request"),
                "reason": detail.get("reason"), "first_change": detail.get("first_change"),
                "common_messages": metrics.get("common_messages"), "server_prefix_tokens": None,
                "input_tokens": None, "cached_input_tokens": None, "duration_ms": None,
                "first_token_ms": None, "cost": None,
            }
        elif kind == "model.not_dispatched":
            rows.pop(key, None)
        elif key in rows and kind in {"model.response_parsed", "model.response", "model.cancelled"}:
            for name in ("input_tokens", "cached_input_tokens", "cost"):
                if metrics.get(name) is not None:
                    rows[key][name] = metrics[name]
            if kind == "model.response":
                rows[key]["duration_ms"] = metrics.get("duration_ms")
    for row in rows.values():
        # An overlapping pre-send marker can be retracted after the comparison.
        if row["previous_request"] is not None and row["previous_request"] not in rows:
            row.update(previous_request=None, reason="initial_or_unknown", first_change=None, common_messages=None)
    known = [r for r in rows.values() if r["cached_input_tokens"] is not None
             and r["input_tokens"] is not None and r["input_tokens"] >= r["cached_input_tokens"]]
    inputs = sum(r["input_tokens"] for r in known)
    return {
        "dispatches": len(rows), "cache_samples": len(known), "cache_unknown": len(rows) - len(known),
        "cache_positive_fraction_of_known": sum(r["cached_input_tokens"] > 0 for r in known) / len(known) if known else None,
        "cached_fraction_of_known_input": sum(r["cached_input_tokens"] for r in known) / inputs if inputs else None,
        "requests": list(rows.values()),
    }
