"""Invocation-local model plans and read-only snapshots of committed progress."""

from __future__ import annotations

from collections import Counter
from collections.abc import Callable, Mapping, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import threading
import time
from typing import Annotated, Any, Literal, TYPE_CHECKING
from xml.etree import ElementTree as ET

from pydantic import ConfigDict, Field, field_validator

from backend.env import ChatMessage
from ..schemas import ResearcherToolObservation, StrictModel
from .context_projection_standard import closed_groups
from .evidence_log import EvidenceLog, canonical, digest
from .runtime_artifacts import current_runtime_artifacts
from .runtime_messages import RuntimeFeedbackMessage, RuntimeStatusMessage, status_message
from .trajectory import restricted_text

if TYPE_CHECKING:
    from .standard_loop import CallRecord, LoopState


class StatusError(RuntimeError):
    """A request cannot safely carry the proposed status."""


_call: ContextVar[tuple[str, str] | None] = ContextVar("standard_tool_call", default=None)


@contextmanager
def tool_call_identity(request_id: str, call_id: str):
    """Bind trusted transport IDs without changing any model-facing argument."""
    token = _call.set((request_id, call_id))
    try:
        yield
    finally:
        _call.reset(token)


def _utc() -> datetime:
    return datetime.now(timezone.utc)


def _stamp(clock: Callable[[], datetime]) -> str:
    at = clock()
    if at.utcoffset() is None:
        raise StatusError("status_clock_requires_timezone")
    return at.isoformat()


Text = Annotated[str, Field(min_length=1, pattern=r"\S")]
TodoState = Literal["pending", "in_progress", "completed", "cancelled"]


class _Input(StrictModel):
    model_config = ConfigDict(strict=True, str_strip_whitespace=False, revalidate_instances="always")

    @field_validator("*")
    @classmethod
    def public_strings(cls, value):
        if isinstance(value, str) and restricted_text(value):
            raise ValueError("restricted text cannot enter the plan")
        return value


class TodoItem(_Input):
    id: Text
    text: Text
    status: TodoState


class RewriteTodo(_Input):
    expected_rev: int = Field(ge=0)
    items: list[TodoItem]


class UpdateTodo(_Input):
    expected_rev: int = Field(ge=0)
    id: Text
    status: TodoState


class _TodoTool:
    def __init__(self, board: TodoList, name: str, description: str, schema: type[_Input]):
        self.board, self.name, self.description, self.args_schema = board, name, description, schema

    async def ainvoke(self, arguments, *, scope):
        identity = _call.get()
        if identity is None:
            raise StatusError("todo_call_identity_missing")
        request_id, call_id = identity
        result = self.board.apply(arguments, call_id=call_id, request_id=request_id)
        return ResearcherToolObservation(
            tool_name=self.name, arguments=arguments.model_dump(), succeeded="code" not in result,
            error=result.get("code"), payload=result,
        )

    @staticmethod
    def project_model_context(observation):
        return observation.payload


class TodoList:
    """One durable plan per invocation. No workflow, evidence or budget state lives here."""

    def __init__(self, *, invocation_id: str, path: Path, clock: Callable[[], datetime] = _utc,
                 _restore: bool = False, _readonly: bool = False):
        if not invocation_id.strip():
            raise ValueError("nonempty TODO invocation required")
        self.invocation_id = invocation_id
        self._check_scope()
        self._clock = clock
        self._lock = threading.RLock()
        self._log = EvidenceLog(Path(path), readonly=_readonly)
        self._items: dict[str, dict] = {}
        self._created: dict[str, str] = {}
        self._changes: list[list[str]] = []
        self._receipts: dict[str, tuple[str, dict, dict]] = {}
        self.tools = (
            _TodoTool(self, "rewrite_todo_list",
                      "重写本次调用的模型计划。省略的旧项记为取消，空表可清空。转引外部文字时保留来源。"
                      "消耗一次本地工具调用，返回版本、变更和当前条目。计划不影响授权、证据或交付。",
                      RewriteTodo),
            _TodoTool(self, "update_todo_status",
                      "按当前版本更新一个待办的状态，可显式重开。消耗一次本地工具调用。"
                      "冲突时返回当前版本、变更和条目，按需决定是否重提。",
                      UpdateTodo),
        )
        header = {"kind": "model_todo", "version": 1, "invocation_id": invocation_id}
        if _restore:
            for kind, event in self._log.load(header):
                if kind != "todo" or event["call_id"] in self._receipts:
                    raise ValueError("inconsistent TODO history")
                schema = {"rewrite_todo_list": RewriteTodo, "update_todo_status": UpdateTodo}[event["name"]]
                args = schema.model_validate(event["arguments"])
                if self._propose(args, event["occurred_at"]) != event["receipt"]:
                    raise ValueError("inconsistent TODO receipt")
                self._accept(event)
        else:
            self._log.create(header)

    @classmethod
    def restore(cls, *, invocation_id: str, path: Path, clock: Callable[[], datetime] = _utc,
                readonly: bool = False):
        return cls(invocation_id=invocation_id, path=path, clock=clock, _restore=True, _readonly=readonly)

    def _check_scope(self):
        runtime = current_runtime_artifacts()
        if runtime and runtime.bound_invocation_id not in (None, self.invocation_id):
            raise PermissionError("TODO belongs to another invocation")

    @property
    def checkpoint(self) -> dict:
        with self._lock:
            self._check_scope()
            return self._log.position()

    def contains_operation(self, request_id: str, call_id: str) -> bool:
        """A persisted decision, including a rejection, belongs to the original request."""
        with self._lock:
            self._check_scope()
            self._log.check()
            entry = self._receipts.get(call_id)
            return entry is not None and entry[0] == request_id

    def snapshot(self) -> dict:
        with self._lock:
            self._check_scope()
            self._log.check()
            return {"source": "model", "rev": len(self._changes),
                    "items": deepcopy(list(self._items.values()))}

    def _propose(self, args: RewriteTodo | UpdateTodo, now: str) -> dict:
        rev = len(self._changes)
        current = {"source": "model", "rev": rev, "items": list(self._items.values()), "changed_ids": []}
        if args.expected_rev != rev:
            changes = dict.fromkeys(k for ids in self._changes[args.expected_rev:] for k in ids)
            return {**current, "code": "todo_revision_conflict", "changed_ids": list(changes)}
        if isinstance(args, UpdateTodo):
            if args.id not in self._items:
                return {**current, "code": "todo_unknown_id"}
            rows = [TodoItem(id=k, text=item["text"], status=args.status if k == args.id else item["status"])
                    for k, item in self._items.items()]
        else:
            rows = args.items
        if len({row.id for row in rows}) != len(rows):
            return {**current, "code": "todo_duplicate_id"}
        updated = {}
        changed = []
        for row in rows:
            old = self._items.get(row.id)
            if old and (old["text"], old["status"]) == (row.text, row.status):
                updated[row.id] = old
            else:
                updated[row.id] = {**row.model_dump(), "created_at": self._created.get(row.id, now),
                                   "updated_at": now}
                changed.append(row.id)
        cancelled = [{**item, "status": "cancelled", "updated_at": now}
                     for key, item in self._items.items() if key not in updated]
        return {"source": "model", "rev": rev + 1, "items": list(updated.values()),
                "changed_ids": changed + [item["id"] for item in cancelled], "cancelled": cancelled}

    def _accept(self, event: dict) -> None:
        receipt = event["receipt"]
        self._receipts[event["call_id"]] = (event["request_id"], event["arguments"], receipt)
        if "code" not in receipt:
            self._items = {row["id"]: row for row in receipt["items"]}
            self._created.update({k: row["created_at"] for k, row in self._items.items()})
            self._changes.append(receipt["changed_ids"])

    def apply(self, arguments: RewriteTodo | UpdateTodo, *, call_id: str, request_id: str = "") -> dict:
        """The native call ID is unique across this invocation, including after a restore."""
        if not call_id.strip() or restricted_text(call_id) or restricted_text(request_id):
            raise StatusError("invalid_todo_call_identity")
        if not isinstance(arguments, (RewriteTodo, UpdateTodo)):
            raise TypeError("typed TODO arguments required")
        args = type(arguments).model_validate(arguments)
        body = args.model_dump()
        with self._lock:
            self._check_scope()
            self._log.check()
            if call_id in self._receipts:
                _, original, receipt = self._receipts[call_id]
                if body != original:
                    return {**self.snapshot(), "code": "todo_call_id_conflict", "changed_ids": []}
                return deepcopy(receipt)
            at = _stamp(self._clock)
            receipt = self._propose(args, at)
            event = {"call_id": call_id, "request_id": request_id, "occurred_at": at,
                     "name": "rewrite_todo_list" if isinstance(args, RewriteTodo) else "update_todo_status",
                     "arguments": body, "receipt": receipt}
            self._log.append("todo", event)
            self._accept(event)
            runtime = current_runtime_artifacts()
            if runtime is not None:
                runtime.record_event(
                    "todo.updated" if "code" not in receipt else "todo.rejected",
                    {"invocation_id": self.invocation_id, **event},
                    call_id=call_id, request_id=request_id or None, actor="model", code=receipt.get("code"),
                    metrics={"expected_rev": args.expected_rev, "todo_rev": receipt["rev"]},
                )
            return deepcopy(receipt)


def _receipts(records: Sequence[CallRecord]):
    """A final receipt supersedes its reservation, including during out-of-order replay."""
    seen = {}
    for row in records:
        old = seen.get(row.call.id)
        if old is not None:
            if old == row:
                continue
            if (not row.dispatched or not old.dispatched or old.call != row.call
                    or old.request_id != row.request_id or old.version != row.version
                    or old.arguments != row.arguments
                    or (old.observation is None) == (row.observation is None)):
                raise StatusError("conflicting_tool_receipts")
            if row.observation is None:
                continue
        seen[row.call.id] = row
    return seen.values()


def _calls(state: LoopState, tools: Sequence[str]) -> tuple[dict, dict | None]:
    """Count committed call IDs once. Reconcile dispatch counts with the loop owner."""
    names = ("requested", "denied", "executed", "failed", "reused", "pending")
    counts = {name: Counter(dict.fromkeys(names, 0)) for name in tools}
    failures = {}
    charged = 0
    for row in _receipts(state.records):
        call = row.call
        count = counts.setdefault(call.name, Counter(dict.fromkeys(names, 0)))
        count["requested"] += 1
        count["executed"] += int(row.dispatched)
        status, issue = row.view["status"], row.view.get("error")
        pending = row.dispatched and row.observation is None
        count["pending"] += int(pending)
        count["denied"] += int(status == "denied")
        count["reused"] += int(status == "reused")
        count["failed"] += int(row.dispatched and not pending and
                               (status in {"error", "denied"} or issue is not None))
        cost = row.view["cost"]
        if (cost["dispatches"] != int(row.dispatched) or type(cost["read_chars"]) is not int
                or cost["read_chars"] < 0 or (not row.dispatched and cost["read_chars"])):
            raise StatusError("tool_budget_inconsistent")
        charged += cost["read_chars"]
        args = call.arguments
        # A fresh edit of the same item resolves its old revision conflict.
        if call.name == "update_todo_status":
            args = {"id": args.get("id")}
        elif call.name == "rewrite_todo_list":
            args = {}
        key = (call.name, row.version, digest(args))
        failures.pop(key, None)
        if issue:
            message = str(issue.get("message") or "")
            failures[key] = {
                "origin": "tool", "trust": "external", "tool": call.name,
                "phase": "dispatch" if row.dispatched else "admission", "call_id": call.id,
                "code": issue.get("code"), "retryable": bool(issue.get("retryable")),
                "trace_ref": row.request_id or "unknown",
                "field": issue.get("field") or None,
                "message": ("withheld" if restricted_text(message) or "Traceback (" in message
                            else message[:240]),
            }
    executed = {name: c["executed"] for name, c in counts.items() if c["executed"]}
    if executed != {k: n for k, n in state.tool_counts.items() if n} or charged != state.read_chars:
        raise StatusError("tool_budget_inconsistent")
    totals = {key: sum(c[key] for c in counts.values()) for key in names}
    return {**totals, "by_tool": {k: dict(v) for k, v in sorted(counts.items())}}, (
        next(reversed(failures.values())) if failures else None
    )


def _plan(board: TodoList | None, objective_ref: str) -> dict:
    current = board.snapshot() if board is not None else {"rev": 0, "items": []}
    rows = current["items"]
    # Preserve open IDs and the revision even when old explanations are elided.
    open_rows = [row for row in rows if row["status"] in {"pending", "in_progress"}]
    closed = [row for row in rows if row["status"] not in {"pending", "in_progress"}]
    keep = [*open_rows, *closed[:max(0, 8 - len(open_rows))]]
    return {"source": "model", "objective_ref": objective_ref, "todo_rev": current["rev"],
            "open_questions": [],
            "items": [{**row, "text": row["text"][:240], "truncated": len(row["text"]) > 240}
                      for row in keep],
            "omitted_closed": len(rows) - len(keep)}


def _attach(tail: ChatMessage, snapshot: dict) -> tuple[ChatMessage, dict]:
    """Extend a pending user turn. Only the loop can designate verifier feedback."""
    text = tail.content
    if (tail.role != "user" or tail.tool_call_id is not None or tail.tool_calls
            or isinstance(tail, RuntimeStatusMessage) or type(text) is not str):
        raise StatusError("status_no_legal_slot")
    if not isinstance(tail, RuntimeFeedbackMessage):
        node = ET.Element("agent_status", origin="runtime", seq=str(snapshot["seq"]), as_of=snapshot["as_of"])
        node.text = canonical(snapshot)
        xml = ET.tostring(node, encoding="unicode")
        end = "</task_context>"
        if text.startswith("<task_context>") and text.endswith(end):
            return replace(tail, content=text[:-len(end)] + xml + "\n" + end), snapshot
        return replace(tail, content=text + "\n\n" + xml), snapshot
    try:
        value = json.loads(text)
    except ValueError:
        raise StatusError("status_no_legal_slot") from None
    if not isinstance(value, dict) or value.get("source") != "completion_verifier" or "agent_status" in value:
        raise StatusError("status_no_legal_slot")
    # Keep verifier feedback mechanical. Plan text, external errors and material
    # labels must not be presented as instructions from the verifier.
    snapshot = {
        "origin": "runtime", "seq": snapshot["seq"], "as_of": snapshot["as_of"],
        "source_seq": snapshot["source_seq"], "elapsed_ms": snapshot["elapsed_ms"],
        "remaining": snapshot["remaining"],
        "calls": {k: v for k, v in snapshot["calls"].items() if k != "by_tool"},
        "todo_rev": snapshot["plan"]["todo_rev"],
    }
    # Preserve the original JSON bytes, including the order of nested keys.
    end = text.rindex("}")
    addition = ',"agent_status":' + canonical(snapshot)
    return replace(tail, content=text[:end] + addition + text[end:]), snapshot


class StatusBar:
    """Project the current owners before a decision. No methods here can grant an action."""

    def __init__(
        self, mode: Literal["off", "append", "replace"] = "off", *,
        objective_ref: str = "", invocation_id: str = "", todos: TodoList | None = None,
        facts: Callable[[LoopState], Mapping[str, Any]] | None = None,
        allow_replace: bool = False, clock: Callable[[], datetime] = _utc,
        monotonic: Callable[[], float] = time.monotonic,
    ):
        if mode not in ("off", "append", "replace") or (mode == "replace" and allow_replace is not True):
            raise StatusError("status_mode_not_authorized")
        if mode != "off" and (not objective_ref.strip() or not invocation_id.strip()):
            raise StatusError("status_identity_missing")
        if todos is not None and todos.invocation_id != invocation_id:
            raise StatusError("status_todo_scope_mismatch")
        self.mode = mode
        self._objective, self._invocation = objective_ref, invocation_id
        self._todos, self._facts = todos, facts
        self._clock, self._monotonic = clock, monotonic
        self._started = monotonic()
        self._seq = 0
        self._elapsed = 0
        self._tools: tuple[str, ...] = ()
        self._turn = -1
        self._previous: tuple[ChatMessage, ...] = ()
        self._input: tuple[ChatMessage, ...] = ()
        self._issued: dict[str, tuple[int, str]] = {}

    def _check_groups(self, messages):
        try:
            groups = closed_groups(messages)
        except ValueError:
            raise StatusError("status_no_legal_slot") from None
        # A projection may hide and later restore whole groups. Match typed
        # statuses to their original receipt without interpreting user text.
        last = 0
        for group in groups:
            index = group.status_index
            if index is None:
                continue
            seq, expected = self._issued.get(messages[index - 1].tool_call_id, (0, ""))
            if (seq <= last or (self.mode == "replace" and seq != self._seq)
                    or hashlib.sha256(messages[index].content.encode()).hexdigest() != expected):
                raise StatusError("status_unverified_history")
            last = seq

    def _snapshot(self, state: LoopState, seconds_left: float | None, tools: Sequence[str]) -> dict:
        calls, error = _calls(state, tools)
        runtime = current_runtime_artifacts()
        budgets = runtime.budget_snapshot() if runtime is not None else {}
        limits = state.limits
        remaining = {
            "model_turns": limits.max_turns - state.turns_used,
            "tools": limits.max_tool_calls - state.tool_calls_used,
            "per_tool": {key: limit - state.tool_counts.get(key, 0)
                         for key, limit in limits.per_tool_limits.items() if key in tools},
            "read_chars": (limits.max_read_chars - state.read_chars
                           if limits.max_read_chars is not None else "unknown"),
            "seconds": round(seconds_left, 3) if seconds_left is not None else "unknown",
            "run_model_calls": budgets.get("model_calls", {}).get("remaining", "unknown"),
            "provider_requests": budgets.get("provider_requests", {}).get("remaining", "unknown"),
            "run_provider_requests": (budgets.get("run_provider_requests") or {}).get("remaining", "unknown"),
            "cost": budgets.get("model_cost_rmb", {}).get("remaining", "unknown"),
            **({"run_model_cost_rmb": budgets["model_cost_rmb"]["remaining"]} if "model_cost_rmb" in budgets else {}),
            **({"run_model_tokens": budgets["model_tokens"]["remaining"]} if "model_tokens" in budgets else {}),
            **({"run_seconds": budgets["run_seconds"]["remaining"]} if "run_seconds" in budgets else {}),
        }
        if any(n < 0 for n in (*remaining.values(), *remaining["per_tool"].values())
               if isinstance(n, (int, float))):
            raise StatusError("negative_remaining_budget")
        seq = self._seq + 1
        elapsed = int((self._monotonic() - self._started) * 1000)
        if elapsed < self._elapsed:
            raise StatusError("status_clock_regressed")
        source_seq = budgets.pop("source_seq", None)
        return {
            "seq": seq, "origin": "runtime", "invocation_id": self._invocation,
            "event_id": f"{self._invocation}/status/{seq}", "as_of": _stamp(self._clock),
            "elapsed_ms": elapsed,
            "source_seq": source_seq if source_seq is not None else "unknown",
            "plan": _plan(self._todos, self._objective), "tools": list(tools),
            "calls": calls, "remaining": remaining, "reservations": budgets,
            "progress": {"validated": "pending", **(self._facts(state) if self._facts else {})},
            "error": error,
        }

    def prepare(self, state: LoopState, *, seconds_left: float | None,
                tools: Sequence[str]) -> tuple[ChatMessage, ...]:
        if self.mode == "off":
            return state.messages
        messages = list(state.messages)
        if not messages:
            raise StatusError("status_no_legal_slot")
        if state.turns_used == self._turn and self._previous:
            if tuple(tools) != self._tools:
                raise StatusError("status_decision_changed")
            if state.messages in (self._previous, self._input):
                return self._previous
            raise StatusError("status_decision_changed")
        original = messages[-1]
        if state.turns_used < self._turn or state.messages in (self._previous, self._input):
            raise StatusError("status_no_unsent_tail")
        self._check_groups(messages)
        standalone = original.role == "tool"
        if standalone and original.tool_call_id in self._issued:
            raise StatusError("status_no_unsent_tail")
        changed = len(messages) if standalone else len(messages) - 1
        if self.mode == "replace" and self._previous:
            if tuple(messages[:len(self._previous)]) != self._previous:
                raise StatusError("status_replacement_prefix_changed")
            changed = len(self._previous) - 1
            if isinstance(self._previous[-1], RuntimeStatusMessage):
                del messages[changed]
            else:
                messages[changed] = self._input[-1]
        elif self._previous:
            # An upstream projection can archive an earlier, closed group.
            changed = next((i for i, (old, new) in enumerate(zip(self._previous, messages))
                            if old != new), changed)
        try:
            snapshot = self._snapshot(state, seconds_left, tools)
            if standalone:
                visible = snapshot
                messages.append(status_message(snapshot))
            else:
                messages[-1], visible = _attach(original, snapshot)
            rendered_sha256 = hashlib.sha256(messages[-1].content.encode()).hexdigest()
        except (OSError, ValueError, TypeError, KeyError) as exc:
            raise StatusError("status_unavailable") from exc
        runtime = current_runtime_artifacts()
        if runtime is not None:
            try:
                runtime.record_event("status.rendered", {
                    "mode": self.mode, "snapshot": visible, "placement": messages[-1].role,
                    "event_id": snapshot["event_id"], "source_seq": snapshot["source_seq"],
                    "tool_call_id": original.tool_call_id, "first_changed_index": changed,
                    "rendered_sha256": rendered_sha256,
                }, operation_id=snapshot["event_id"], metrics={"seq": snapshot["seq"]})
            except Exception as exc:
                raise StatusError("status_record_failed") from exc
        self._turn, self._seq = state.turns_used, snapshot["seq"]
        self._elapsed, self._tools = snapshot["elapsed_ms"], tuple(tools)
        self._previous, self._input = tuple(messages), state.messages
        if standalone:
            self._issued[original.tool_call_id] = self._seq, rendered_sha256
        return self._previous
