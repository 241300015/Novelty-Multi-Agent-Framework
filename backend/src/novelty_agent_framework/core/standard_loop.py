"""One serial native tool loop per invocation.

The caller supplies the scoped registry and the domain checks. Shared model and
physical dispatch limits remain at the transport. Only role-local decisions,
dispatches and reading charges are counted here. History always closes a whole
assistant/tool group before another request or a terminal result is exposed.
"""

from __future__ import annotations

import asyncio
from collections.abc import Awaitable, Callable, Collection, Mapping, Sequence
from contextlib import nullcontext
from copy import deepcopy
from dataclasses import asdict, dataclass, field, replace
import json
import math
import re
import time
from typing import Any, Literal

from pydantic import BaseModel, ValidationError

from backend.env import (
    ChatMessage, ModelCallBudgetExceeded, ModelCallOptions, ModelClient, ModelClientError,
    ModelResponse, ModelToolCall, ToolDefinition,
)
from backend.env.chat_history import ChatHistory, HandoffRequired
from backend.env.dispatch_limits import DispatchStopped, guard_materials
from backend.env.model_client import ModelContextRefused
from backend.env.model_client import PreparedRequest
from ..schemas import ResearcherToolObservation, StrictModel
from ..schemas.failures import FailureCode as C
from ..tools.researcher_registry import ResearcherToolRegistry
from .failure_classification import model_failure_code
from .runtime_artifacts import current_runtime_artifacts
from .runtime_messages import RuntimeFeedbackMessage, RuntimeStatusMessage, status_snapshot
from .standard_status import StatusBar, StatusError, tool_call_identity


@dataclass(frozen=True)
class LoopLimits:
    max_turns: int
    max_tool_calls: int
    per_tool_limits: Mapping[str, int] = field(default_factory=dict)
    max_read_chars: int | None = None
    timeout_seconds: float | None = None

    def __post_init__(self):
        counts = [self.max_turns, self.max_tool_calls, *self.per_tool_limits.values()]
        if self.max_read_chars is not None:
            counts.append(self.max_read_chars)
        if any(type(n) is not int or n < 0 for n in counts):
            raise ValueError("invocation limits must be nonnegative integers")
        if self.timeout_seconds is not None and (
            not math.isfinite(self.timeout_seconds) or self.timeout_seconds < 0
        ):
            raise ValueError("invalid invocation timeout")


@dataclass(frozen=True)
class Problem:
    code: str
    message: str
    field: str = ""
    allowed: Any = None
    retryable: bool = False


class BoundProblem(Problem):
    """Repair fields from the published contract and IDs from the current grant.

    Only the role that verified both sources may mark a problem as bound.
    Validation messages, unknown keys and rejected values remain diagnostic data.
    """


def _repair_feedback(problem: Problem) -> RuntimeFeedbackMessage:
    """Only fixed instructions and contract-bound identifiers may reach the feedback slot."""
    code = problem.code if problem.code in {c.value for c in C} else "invalid_completion"
    detail = {
        "code": code, "field": "completion", "retryable": True,
        "message": "Check the published contract and verified receipts. Resubmit the complete object.",
    }
    if code == C.MODEL_JSON_INVALID.value:
        detail["message"] = (
            "只输出一个完整的原始 JSON 对象，遵守原有结果契约。"
            "禁止 Markdown 代码围栏、前后说明或其他文字。"
        )
    if isinstance(problem, BoundProblem):
        if len(problem.field) <= 128 and re.fullmatch(
            r"[a-z][a-z0-9_]*(?:\.(?:[a-z][a-z0-9_]*|[0-9]+))*", problem.field
        ):
            detail["field"] = problem.field
        if isinstance(problem.allowed, dict):
            def identifier(value):
                return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_./:@-]{1,160}", value)

            detail["allowed"] = {
                key: value for key, value in problem.allowed.items()
                if re.fullmatch("[a-z][a-z_]{0,47}", key)
                and (identifier(value) or isinstance(value, (list, tuple)) and all(map(identifier, value)))
            }
    return RuntimeFeedbackMessage("user", _json({
        "source": "completion_verifier", "error": detail,
        "origin": "runtime", "user_amendment": False, "grants_authority": False,
        "notice": "运行时结果校验反馈。原用户任务、约束和授权保持不变。",
    }))


@dataclass(frozen=True)
class Permit:
    """Maximum characters for this dispatch and the authorized material version."""

    read_chars: int = 0
    version: str = ""
    reuse_call_id: str | None = None


@dataclass(frozen=True)
class Verified:
    """A publishable tool projection. Return Problem instead to withhold the data."""

    status: Literal["ok", "empty", "partial", "denied", "error"] = "ok"
    read_chars: int = 0
    refs: Sequence[Any] = ()
    warnings: Sequence[str] = ()
    error: Problem | None = None
    stop_reason: str | None = None


@dataclass(frozen=True)
class Completion:
    value: Any
    partial: bool = False


@dataclass(frozen=True)
class CallRecord:
    call: ModelToolCall
    arguments: dict | None
    observation: ResearcherToolObservation | None
    view: dict
    dispatched: bool
    version: str = ""
    request_id: str = ""


@dataclass(frozen=True)
class LoopState:
    scope: Any
    messages: tuple[ChatMessage, ...]
    limits: LoopLimits
    records: tuple[CallRecord, ...] = ()
    turns_used: int = 0
    tool_counts: Mapping[str, int] = field(default_factory=dict)
    read_chars: int = 0
    history_binding: tuple[str, str] | None = None

    @property
    def tool_calls_used(self) -> int:
        return sum(self.tool_counts.values())

    @property
    def reused(self) -> int:
        return sum(r.view["status"] == "reused" for r in self.records)


@dataclass(frozen=True)
class LoopResult:
    status: Literal["completed", "partial", "failed", "cancelled"]
    reason: str
    value: Any
    state: LoopState


def _json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, allow_nan=False, sort_keys=True)


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def _object(text: str) -> dict:
    value = json.loads(text, object_pairs_hook=_unique)
    if not isinstance(value, dict):
        raise ValueError("object required")
    _json(value).encode("utf-8")  # Reject non-finite numbers and isolated surrogates.
    return value


def _check_projected_feedback(source: Sequence[ChatMessage], projected: Sequence[ChatMessage],
                              projector=None) -> None:
    if source is projected or not any(isinstance(m, RuntimeFeedbackMessage) for m in (*source, *projected)):
        return
    if projector is not None:
        from .standard_compression import Compressor

        # Only the committed, verified handoff may have rewritten the original
        # task. Reconstruct it locally. Every correction must still be outside
        # that prefix, with its rejected answer, and survive in the next view.
        if isinstance(projector, Compressor) and projector.views.handoff is not None:
            end = projector.views.handoff["end"]
            if any(isinstance(m, RuntimeFeedbackMessage) for m in source[:end]):
                raise _Stop("feedback_history_mismatch")
            source = projector.views.project(source)
    # A projection may archive complete tool groups or shorten observations.
    # Preserve the rejected answer, its correction and their position relative
    # to the task, actual amendments and every retained assistant turn.
    retained = {m.tool_calls[0].id for m in projected if m.tool_calls}

    def fixed(messages):
        return [m for m in messages if m.role != "tool" and not isinstance(m, RuntimeStatusMessage)
                and (not m.tool_calls or m.tool_calls[0].id in retained)]

    if fixed(source) != fixed(projected):
        raise _Stop("feedback_history_mismatch")


def _closed_ids(messages: Sequence[ChatMessage]) -> set[str]:
    """A projected request may omit a full group, never half of one."""
    seen = set()
    pending = []
    for index, message in enumerate(messages):
        if index and message.role == "system":
            raise _Stop("late_system_unsupported")
        if isinstance(message, RuntimeStatusMessage):
            if not index or messages[index - 1].role != "tool" or pending:
                raise _Stop("unpaired_history")
            try:
                status_snapshot(message)
            except ValueError:
                raise _Stop("invalid_runtime_status") from None
        if pending:
            if (message.role != "tool" or message.tool_calls
                    or message.tool_call_id != pending.pop()):
                raise _Stop("unpaired_history")
        elif message.role == "tool" or message.tool_call_id is not None:
            raise _Stop("unpaired_history")
        elif message.tool_calls:
            ids = [call.id for call in message.tool_calls]
            if (message.role != "assistant" or any(not key.strip() for key in ids)
                    or len(ids) != len(set(ids)) or seen.intersection(ids)):
                raise _Stop("unpaired_history")
            seen.update(ids)
            pending.extend(reversed(ids))
    if pending:
        raise _Stop("unpaired_history")
    return seen


def _check_projected_status(source, projected):
    """A retained receipt keeps its own status. A removed group takes its status with it."""
    if source is projected:
        return

    def attached(messages):
        return [(messages[i - 1].tool_call_id, m) for i, m in enumerate(messages)
                if isinstance(m, RuntimeStatusMessage)]

    # Both views have already passed native pairing. Compare by receipt so
    # shortening an observation cannot change the provenance of its status.
    retained = {m.tool_call_id for m in projected if m.role == "tool"}
    if attached(projected) != [pair for pair in attached(source) if pair[0] in retained]:
        raise _Stop("invalid_runtime_status")


def decode_native(response: ModelResponse, previous: Collection[str] = ()) -> tuple[
    ChatMessage, list[tuple[ModelToolCall, Problem | None]]
]:
    """Reject unpairable envelopes atomically. Bad JSON strings remain pairable."""
    choices = response.raw.get("choices")
    message = response.native_message
    if (not isinstance(choices, list) or len(choices) != 1 or not isinstance(message, Mapping)
            or message.get("role", "assistant") != "assistant" or message.get("refusal")):
        raise ValueError("invalid or refused model response")
    reason = response.finish_reason
    calls = message.get("tool_calls")
    if calls is None:
        calls = []
    if not isinstance(calls, list) or reason != ("tool_calls" if calls else "stop"):
        raise ValueError("incomplete or inconsistent response")
    content = message.get("content")
    if content is not None and not isinstance(content, str):
        raise ValueError("invalid assistant content")
    batch = []
    seen = set(previous)
    for item in calls:
        if not isinstance(item, Mapping) or item.get("type") != "function":
            raise ValueError("invalid native call")
        key, function = item.get("id"), item.get("function")
        if (not isinstance(key, str) or not key.strip() or key in seen
                or not isinstance(function, Mapping)):
            raise ValueError("unpairable native call")
        seen.add(key)
        name, raw = function.get("name"), function.get("arguments")
        if not isinstance(name, str) or not name.strip() or not isinstance(raw, str):
            raise ValueError("invalid function envelope")
        (key + name + raw).encode("utf-8")
        try:
            args = _object(raw)
            problem = None
        except (ValueError, RecursionError):
            args = {}
            problem = Problem(C.MODEL_TOOL_ARGS_JSON.value, "Supply one JSON object with unique keys.",
                              "arguments", retryable=True)
        index = item.get("index")
        if index is not None and (type(index) is not int or index != len(batch)):
            raise ValueError("inconsistent tool index")
        batch.append((ModelToolCall(key, name, args, raw, index), problem))
    return ChatMessage("assistant", content, tuple(call for call, _ in batch)), batch


def _same_json(left, right):
    """JSON has one numeric type. Keep exact value, including for large integers."""
    if type(left) in (int, float) and type(right) in (int, float):
        return left == right
    if type(left) is not type(right):
        return False
    if isinstance(left, dict):
        return left.keys() == right.keys() and all(_same_json(left[k], right[k]) for k in left)
    if isinstance(left, list):
        return len(left) == len(right) and all(_same_json(a, b) for a, b in zip(left, right))
    return left == right


def _public_fields(value, supplied):
    """A Pydantic input can have internal fields omitted from its public schema."""
    if isinstance(value, BaseModel):
        properties = type(value).model_json_schema().get("properties", {})
        if not isinstance(supplied, dict) or not supplied.keys() <= properties.keys():
            return False
        return all(_public_fields(getattr(value, key, None), item) for key, item in supplied.items())
    if isinstance(value, (list, tuple)) and isinstance(supplied, list):
        return all(_public_fields(item, raw) for item, raw in zip(value, supplied, strict=True))
    if isinstance(value, dict) and isinstance(supplied, dict):
        return all(_public_fields(value[key], raw) for key, raw in supplied.items())
    return True


def _validate(registry, call):
    tool = registry.get(call.name)
    schema = tool.args_schema
    try:
        args = schema.model_validate(deepcopy(call.arguments), strict=True)
        # StrictModel strips whitespace. Other validators can normalize nested
        # values too. Compare the explicit subset before injecting defaults.
        if (not _public_fields(args, call.arguments)
                or not _same_json(args.model_dump(mode="json", exclude_unset=True), call.arguments)):
            raise ValueError("non-public or changed field")
        return args
    except ValidationError as exc:
        issue = exc.errors(include_input=False, include_url=False)[0]
        bounds = {key: value for key, value in issue.get("ctx", {}).items()
                  if key in {"gt", "ge", "lt", "le", "min_length", "max_length", "expected"}}
        # Only publish static hints owned by the tool. Validator text can echo
        # arbitrary supplied values and is not safe as a runtime instruction.
        message = getattr(tool, "argument_error_hints", {}).get(issue["type"], issue["type"])
        return Problem(C.TOOL_ARGUMENT_SCHEMA.value, message,
                       ".".join(map(str, issue["loc"])) or "arguments", bounds or None, True)
    except ValueError:
        return Problem(C.TOOL_ARGUMENT_SCHEMA.value, "Use published fields without normalization.",
                       "arguments", retryable=True)


def _view(status, *, data=None, refs=(), warnings=(), error=None, dispatched=False, chars=0):
    return {"status": status, "data": data, "refs": list(refs), "warnings": list(warnings),
            "cost": {"dispatches": int(dispatched), "read_chars": chars},
            "error": asdict(error) if error else None}


class _Stop(DispatchStopped):
    """Stop at the next closed boundary and refuse any remaining dispatches."""


class ContextBlocked(_Stop):
    """The final request cannot be admitted or safely projected."""


def validate_resume_state(scope, limits, state, *, messages=None) -> None:
    """Check a caller-authenticated checkpoint before taking a write lease.

    The caller must also verify the source checkpoint, grants, external receipts
    and shared transport budgets. Only closed public tool groups are portable.
    """
    if limits.timeout_seconds is not None:
        raise ValueError("inconsistent public loop checkpoint")
    validate_closed_ledger(scope, limits, state, messages=messages)


def validate_closed_ledger(scope, limits, state, *, messages=None, refused_turns=0) -> None:
    """Validate public pairs and debits. Live callers retain the original running clock."""
    def require(condition):
        if not condition:
            raise ValueError("inconsistent public loop checkpoint")

    try:
        require(state.scope == scope and state.limits == limits)
        if state.history_binding is not None:
            require(len(state.history_binding) == 2 and all(
                re.fullmatch("[a-f0-9]{64}", digest) for digest in state.history_binding))
        _closed_ids(state.messages)
        require(all(m.native_ref is None for m in state.messages))
        start = next(i for i, m in enumerate(state.messages) if m.role == "assistant")
        require(start > 0 and all(m.role in {"user", "system"} for m in state.messages[:start]))
        if messages is not None:
            require(state.messages[:start] == tuple(messages))
        counts, chars, turns, n = {}, 0, 0, 0
        i = start
        while i < len(state.messages):
            assistant = state.messages[i]
            require(assistant.role == "assistant" and assistant.tool_calls)
            i += 1
            turns += 1
            for call in assistant.tool_calls:
                row = state.records[n]
                require(call == row.call and isinstance(call.raw_arguments, str))
                require(state.messages[i].content == _json(row.view))
                require(type(row.dispatched) is bool)
                status = row.view["status"]
                error = row.view["error"]
                require(status in {"ok", "empty", "partial", "denied", "error", "reused"})
                if status in {"ok", "empty", "reused"}:
                    require(error is None and row.observation is not None and row.observation.succeeded)
                else:
                    require(isinstance(error, dict) and isinstance(error["code"], str) and error["code"])
                cost = row.view["cost"]
                require(type(cost["dispatches"]) is int and cost["dispatches"] == int(row.dispatched))
                size = cost["read_chars"]
                require(type(size) is int and size >= 0)
                if row.dispatched:
                    require(status != "reused")
                    require(row.observation is not None and row.observation.tool_name == call.name)
                    require(row.arguments is not None and _json(_object(call.raw_arguments)) == _json(call.arguments))
                    counts[call.name] = counts.get(call.name, 0) + 1
                    require(counts[call.name] <= limits.per_tool_limits.get(call.name, limits.max_tool_calls))
                else:
                    require(size == 0 and row.view["status"] in {"denied", "reused", "error"})
                chars += size
                i += 1
                n += 1
        require(n == len(state.records) and counts == state.tool_counts)
        require(all(type(v) is int for v in state.tool_counts.values()))
        require(type(refused_turns) is int and refused_turns in (0, 1))
        require(type(state.turns_used) is int and turns + refused_turns == state.turns_used <= limits.max_turns)
        require(sum(counts.values()) <= limits.max_tool_calls)
        require(type(state.read_chars) is int and chars == state.read_chars)
        require(limits.max_read_chars is None or chars <= limits.max_read_chars)
    except (_Stop, AttributeError, IndexError, KeyError, StopIteration, TypeError, ValueError):
        raise ValueError("invalid public loop checkpoint") from None


class _Run:
    def __init__(self, state, registry, names, cancelled, record, checkpoint, revalidate_history):
        self.state = state
        self.registry = registry
        self.names = names
        self.cancelled = cancelled
        self.record = record
        self.checkpoint = checkpoint
        self.revalidate_history = revalidate_history
        self.history_verification_failed = False
        self.runtime = current_runtime_artifacts()
        self.request_id = ""
        self.stop = ""
        seconds = state.limits.timeout_seconds
        self.deadline = None if seconds is None else time.monotonic() + seconds
        if self.runtime is not None and self.runtime.deadline is not None:
            self.deadline = min(self.deadline, self.runtime.deadline) if self.deadline is not None else self.runtime.deadline
        self.failures = {}

    def remaining(self):
        if self.stop:
            raise _Stop(self.stop)
        if self.cancelled and self.cancelled():
            raise _Stop("cancelled")
        if self.deadline is None:
            return None
        left = self.deadline - time.monotonic()
        if left <= 0:
            raise _Stop("deadline_exhausted")
        return left

    def check_inputs(self, history: LoopState | None = None) -> None:
        self.remaining()
        if self.revalidate_history is not None:
            try:
                self.revalidate_history(self.state if history is None else history)
            except _Stop as exc:
                if str(exc) == C.READER_VERIFICATION_FAILED.value:
                    self.history_verification_failed = True
                raise
            except Exception:
                # Record this failure on the pair even if no terminal checkpoint follows.
                self.history_verification_failed = True
                raise ContextBlocked(C.READER_VERIFICATION_FAILED.value) from None
            self.remaining()

    def save(self, kind, payload):
        if self.checkpoint is not None:
            try:
                self.checkpoint(kind, self.state, payload)
            except Exception as exc:
                # The owner must reconcile the last uncertain write before
                # accepting another one, including a terminal checkpoint.
                self.checkpoint = None
                raise _Stop("record_failed") from exc

    def emit(self, kind, payload, **fields):
        try:
            if self.runtime:
                self.runtime.record_event(kind, payload, request_id=self.request_id or None, **fields)
            if self.record:
                self.record(kind, payload)
        except Exception as exc:
            raise _Stop("record_failed") from exc

    def check_budget(self, name, permit):
        limits = self.state.limits
        if type(permit.read_chars) is not int or permit.read_chars < 0:
            raise _Stop("invalid_read_reservation")
        if self.state.tool_calls_used >= limits.max_tool_calls:
            return Problem(C.BUDGET_TOOLS.value, "Tool limit reached.", allowed=limits.max_tool_calls)
        maximum = limits.per_tool_limits.get(name)
        if maximum is not None and self.state.tool_counts.get(name, 0) >= maximum:
            return Problem(C.BUDGET_PER_TOOL.value, "Per-tool limit reached.", name, maximum)
        if limits.max_read_chars is not None:
            left = limits.max_read_chars - self.state.read_chars
            if permit.read_chars > left:
                return Problem(C.BUDGET_READ_CHARS.value, "Requested read exceeds remaining characters.",
                               "max_chars", left, left > 0)
        return None

    def reuse(self, call, permit):
        # The role has just reauthorized this request. Bind the exact arguments
        # and material version to a complete, previously verified local read.
        for row in self.state.records:
            if (row.call.id == permit.reuse_call_id and row.call.name == call.name
                    and permit.version and row.version == permit.version
                    and _json(row.call.arguments) == _json(call.arguments)
                    and row.view["status"] in {"ok", "empty"}):
                return row.observation
        return None

    def track_failure(self, row):
        if not row.dispatched:
            return
        key = (row.call.name, _json(row.arguments), row.version)
        if row.view["error"]:
            code = row.view["error"]["code"]
            last, count = self.failures.get(key, (None, 0))
            self.failures[key] = (code, count + 1 if last == code else 1)
        else:
            self.failures.pop(key, None)

    async def invoke(self, call, problem, authorize, verify_result, history):
        """Reserve at the registry's actual dispatch edge, after its scope gates."""
        dispatched = False
        observation = reusable = handle = args = resolved = key = None
        permit = Permit()
        charge = 0

        def reserve():
            nonlocal dispatched, charge
            self.remaining()
            self.emit("tool.reserve", {"name": call.name, "read_chars": permit.read_chars,
                                       "version": permit.version}, call_id=call.id)
            self.check_inputs(history)
            before = self.state
            counts = dict(self.state.tool_counts)
            counts[call.name] = counts.get(call.name, 0) + 1
            charge = permit.read_chars
            self.state = replace(self.state, tool_counts=counts,
                                 read_chars=self.state.read_chars + charge)
            try:
                self.save("tool.reserved", {"call_id": call.id, "name": call.name,
                                            "request_id": self.request_id, "read_chars": charge})
                # The durable write can block while a material grant changes.
                # Recheck against the same paired history, before dispatch.
                if self.checkpoint is not None:
                    self.check_inputs(history)
                else:
                    self.remaining()
            except (_Stop, asyncio.CancelledError):
                # A failed write still needs reconciliation. No dispatch occurred.
                self.state, charge = before, 0
                raise
            dispatched = True

        try:
            if self.stop:
                problem = Problem(self.stop, "Invocation stopped before dispatch.")
            elif call.name not in self.names:
                problem = Problem(C.TOOL_SCOPE_DENIED.value, "Choose an authorized tool.",
                                  "name", sorted(self.names), True)
            elif not problem:
                args = _validate(self.registry, call)
                if isinstance(args, Problem):
                    problem = args
                else:
                    resolved = args.model_dump(mode="json")
            if self.runtime and self.stop != "record_failed":
                try:
                    handle = self.runtime.start_tool_call(
                        call.name, agent_tool_call_id=call.id, model_request_id=self.request_id or None,
                        agent_arguments={"raw": call.raw_arguments, "parsed": dict(call.arguments)},
                        resolved_arguments=resolved,
                    )
                except Exception as exc:
                    raise _Stop("record_failed") from exc
            self.remaining()
            if not problem:
                decision = authorize(self.state, call.name, args.model_copy(deep=True))
                if isinstance(decision, Problem):
                    problem = decision
                elif isinstance(decision, Permit):
                    permit = decision
                    key = (call.name, _json(resolved), permit.version)
                    if self.failures.get(key, (None, 0))[1] >= 2:
                        problem = Problem("no_progress", "Repeated failure on this material version.")
                    elif permit.reuse_call_id is not None:
                        reusable = self.reuse(call, permit)
                        if reusable is None:
                            problem = Problem("reuse_denied", "No matching complete authorized observation.")
                    else:
                        problem = self.check_budget(call.name, permit)
                else:
                    raise _Stop("invalid_authorization")
            if problem:
                view = _view("denied", error=problem)
            else:
                if reusable is not None:
                    # The registry returns a reusable observation without reserving.
                    self.check_inputs(history)
                async with asyncio.timeout(self.remaining()):
                    with tool_call_identity(self.request_id, call.id):
                        observation = await self.registry.execute_validated(
                            call.name, args, scope=self.state.scope, before_dispatch=reserve, reuse=reusable)
                if (not isinstance(observation, ResearcherToolObservation)
                        or observation.tool_name != call.name):
                    raise _Stop("invalid_observation")
                check = verify_result(self.state, call.name, args, observation)
                if isinstance(check, Problem):
                    view = _view("error", error=check, dispatched=dispatched, chars=charge)
                else:
                    if (not isinstance(check, Verified)
                            or check.status not in {"ok", "empty", "partial", "denied", "error"}
                            or type(check.read_chars) is not int or check.read_chars < 0
                            or (check.status in {"ok", "empty"} and (not observation.succeeded or check.error))
                            or (not dispatched and check.status not in {"ok", "empty"})):
                        raise _Stop("invalid_verification")
                    if dispatched:
                        self.state = replace(self.state, read_chars=self.state.read_chars - charge + check.read_chars)
                        reserved, charge = charge, check.read_chars
                        if charge > reserved:
                            raise _Stop("read_reservation_exceeded")
                    error = check.error
                    if not error and check.status in {"denied", "error", "partial"}:
                        error = Problem("tool." + check.status, "The tool did not complete in full.")
                    data = self.registry.project_model_context(call.name, observation)
                    view = _view(check.status if dispatched else "reused", data=data, refs=check.refs,
                                 warnings=check.warnings, error=error, dispatched=dispatched, chars=charge)
                    if check.stop_reason:
                        self.stop = check.stop_reason
                    if not dispatched:
                        self.emit("tool.reused", {"source_call_id": permit.reuse_call_id,
                                                   "version": permit.version}, call_id=call.id)
            _json(view).encode("utf-8")
        except (Exception, asyncio.CancelledError) as exc:
            if isinstance(exc, PermissionError) and not dispatched:
                code = C.TOOL_SCOPE_DENIED.value
            else:
                if isinstance(exc, _Stop):
                    code = str(exc)
                elif isinstance(exc, asyncio.CancelledError):
                    code = "cancelled"
                elif (isinstance(exc, TimeoutError) and self.deadline is not None
                      and time.monotonic() >= self.deadline):
                    code = "deadline_exhausted"
                else:
                    code = "dispatch_unresolved" if dispatched else "tool_preparation_failed"
                self.stop = self.stop or code
            view = _view("error" if dispatched else "denied", dispatched=dispatched, chars=charge,
                         error=Problem(code, "Check the operation receipt before retrying." if dispatched
                                       else "No tool was dispatched."))
        row = CallRecord(call, resolved, observation, view, dispatched, permit.version, self.request_id)
        self.track_failure(row)
        self.state = replace(self.state, records=(*self.state.records, row))
        try:
            if handle is not None:
                phase = ("UNRESOLVED" if dispatched and observation is None else
                         "TOOL" if dispatched else "PRE_TOOL")
                self.runtime.finish_tool_call(
                    handle, raw_result=observation, normalized_result=view,
                    succeeded=view["status"] in {"ok", "empty", "reused"},
                    business_status=view["status"], error=view["error"],
                    failure_phase=phase if view["error"] else None,
                )
                if phase == "UNRESOLVED":
                    self.runtime.require_reconciliation("dispatch_unresolved")
            pair = {"call_id": call.id, "name": call.name, "request_id": self.request_id, "view": view}
            if self.history_verification_failed:
                pair["history_verification_failed"] = True
            self.save("tool.paired", pair)
            if self.record:
                self.record("tool.paired", pair)
        except Exception:
            self.stop = self.stop or "record_failed"
        return ChatMessage("tool", _json(view), tool_call_id=call.id)

    async def request(self, client, options, continuation, seen, status, prepare_next, prepare_request):
        """Validate both the source and projected views before reserving a decision."""
        request = tuple(prepare_next(self.state)) if prepare_next else self.state.messages
        _closed_ids(request)
        _check_projected_feedback(self.state.messages, request)
        _check_projected_status(self.state.messages, request)
        if status is not None and status.mode != "off":
            updated = tuple(status.prepare(
                replace(self.state, messages=request), seconds_left=self.remaining(),
                tools=tuple(d.name for d in options.tools),
            ))
            history = updated
            if prepare_next:
                # The projected view can omit closed groups. Mirror only a new
                # status or the pending user tail into the complete source.
                if not request or not updated or request[-1] != self.state.messages[-1]:
                    raise _Stop("status_tail_mismatch")
                if isinstance(updated[-1], RuntimeStatusMessage) and updated[:-1] == request:
                    history = (*self.state.messages, updated[-1])
                elif request[-1].role == updated[-1].role == "user" and updated[:-1] == request[:-1]:
                    history = (*self.state.messages[:-1], updated[-1])
                else:
                    raise _Stop("status_tail_mismatch")
            self.state = replace(self.state, messages=history)
            request = updated
        seen.update(_closed_ids(request))
        left = self.remaining()
        timeout = options.timeout_seconds
        if left is not None:
            timeout = min(left, timeout) if timeout is not None else left
        prepared = nullcontext()
        projected = None
        if prepare_request:
            tail = request[-1] if request else None
            async with asyncio.timeout(left):
                with continuation.activate():
                    projected = await prepare_request(
                        self.state, request, replace(options, timeout_seconds=timeout), client)
            if isinstance(projected, PreparedRequest):
                request = projected.messages
                prepared = projected.activate()
            else:
                request = tuple(projected)
            if status is not None and status.mode != "off" and (not tail or not request or tail != request[-1]):
                from .context_handoff import retains_status
                from .standard_compression import Compressor
                if not tail or not isinstance(prepare_request, Compressor) or not retains_status(tail, request):
                    raise _Stop("status_tail_mismatch")
            seen.update(_closed_ids(request))
            self.remaining()
        try:
            _check_projected_feedback(self.state.messages, request, prepare_request)
            return await self._send(client, options, continuation, request, prepared, timeout)
        except ModelContextRefused as refusal:
            from .context_handoff import retains_status
            from .standard_compression import Compressor
            if (not isinstance(prepare_request, Compressor) or not isinstance(projected, PreparedRequest)
                    or self.state.turns_used >= self.state.limits.max_turns):
                raise
            async with asyncio.timeout(self.remaining()):
                with continuation.activate():
                    smaller = await prepare_request.rebuild_refused(self.state, client, options, projected, refusal)
            if status is not None and status.mode != "off" and not retains_status(tail, smaller.messages):
                raise _Stop("status_tail_mismatch")
            seen.update(_closed_ids(smaller.messages))
            self.remaining()
            _check_projected_feedback(self.state.messages, smaller.messages, prepare_request)
            return await self._send(client, options, continuation, smaller.messages, smaller.activate(), timeout)

    async def _send(self, client, options, continuation, request, prepared, timeout):
        _check_projected_status(self.state.messages, request)
        self.request_id = ""
        self.state = replace(self.state, turns_used=self.state.turns_used + 1)
        self.save("model.reserved", {"turn": self.state.turns_used})
        left = self.remaining()
        if left is not None:
            timeout = min(left, timeout)
        try:
            async with asyncio.timeout(timeout):
                with continuation.activate(), prepared:
                    response = await client.acomplete(request, options=replace(options, timeout_seconds=timeout))
        except TimeoutError:
            self.remaining()
            raise _Stop(C.MODEL_TIMEOUT.value) from None
        self.request_id = response.client_call_id
        return response

    async def close_group(self, assistant, batch, authorize, verify_result):
        """Always pair every declared ID, including calls denied after a stop."""
        replies = []
        for call, problem in batch:
            history = self.state
            if replies and self.revalidate_history is not None and not self.stop:
                # Validation sees only the already paired prefix and its debits.
                # Never bind, persist or send this partial assistant projection.
                prefix = replace(assistant, tool_calls=assistant.tool_calls[:len(replies)], native_ref=None)
                history = replace(history, messages=(*history.messages, prefix, *replies))
            replies.append(await self.invoke(call, problem, authorize, verify_result, history))
        self.state = replace(self.state, messages=(*self.state.messages, assistant, *replies))

    def finish(self, reason, completion=None):
        progress = any(r.view["status"] in {"ok", "empty", "partial", "reused"} for r in self.state.records)
        incomplete = "partial" if progress else "failed"
        status = "cancelled" if reason == "cancelled" else incomplete
        value = None
        if completion is not None:
            status = "partial" if completion.partial else "completed"
            value = completion.value
        try:
            self.save("loop.finish", {"reason": reason, "status": status})
            self.emit("loop.finish", {"reason": reason, "turns": self.state.turns_used,
                                     "tools": dict(self.state.tool_counts), "read_chars": self.state.read_chars,
                                     "reused": self.state.reused}, status=status)
        except _Stop:
            if self.runtime:
                self.runtime.require_reconciliation("record_failed")
            return LoopResult(incomplete, "record_failed", None, self.state)
        if self.runtime and reason in {"record_failed", "reconciliation_required", "dispatch_unresolved"}:
            self.runtime.require_reconciliation(reason)
        return LoopResult(status, reason, value, self.state)

    def handoff(self, reason):
        try:
            self.emit("history.handoff", {"reason": reason}, code=reason)
        except _Stop:
            return self.finish("record_failed")
        return self.finish("handoff_required")


async def run_standard(
    *, client: ModelClient, registry: ResearcherToolRegistry, scope: Any,
    messages: Sequence[ChatMessage], limits: LoopLimits,
    authorize: Callable[[LoopState, str, StrictModel], Permit | Problem],
    verify_result: Callable[[LoopState, str, StrictModel, ResearcherToolObservation], Verified | Problem],
    verify_completion: Callable[[LoopState, dict], Completion | Problem],
    options: ModelCallOptions | None = None, allowed: Collection[str] | None = None,
    expected_tools: Sequence[ToolDefinition] | None = None,
    user_followup: Callable[[LoopState], ChatMessage | None] | None = None,
    revalidate_history: Callable[[LoopState], None] | None = None,
    prepare_next: Callable[[LoopState], Sequence[ChatMessage]] | None = None,
    prepare_request: Callable[[LoopState, Sequence[ChatMessage], ModelCallOptions, ModelClient],
                              Awaitable[Sequence[ChatMessage] | PreparedRequest]] | None = None,
    standard: Any = None,
    status: StatusBar | None = None,
    cancelled: Callable[[], bool] | None = None,
    record: Callable[[str, Any], None] | None = None,
    checkpoint: Callable[[str, LoopState, dict], None] | None = None,
    resume_state: LoopState | None = None,
    at_boundary: Callable[[LoopState], None] | None = None,
) -> LoopResult:
    """Run a single scoped role. Only a verified completion may supply a result.

    The role owns binding, including unresolved failures and receipt coverage.
    prepare_next may project closed history, without changing the action catalog
    or ownership of budgets. The outer workflow owns durable publication.
    """
    names = frozenset(registry.names if allowed is None else allowed)
    run = _Run(LoopState(scope, tuple(messages), limits), registry, names, cancelled, record,
               None if resume_state is not None else checkpoint, revalidate_history)
    continuation = ChatHistory(status_mode=status.mode if status is not None else "off")
    auto_compressor = None
    repaired = False
    seen = set()
    try:
        if any(isinstance(m, RuntimeStatusMessage) for m in run.state.messages):
            return run.finish("invalid_runtime_status")
        if any(isinstance(m, RuntimeFeedbackMessage) for m in run.state.messages):
            return run.finish("invalid_runtime_feedback")
        if not names.issubset(registry.names):
            return run.finish("tool_catalog_changed")
        definitions = registry.definitions(names)
        if expected_tools is not None:
            # The order of schema properties also contributes to the request prefix.
            if (json.dumps([asdict(d) for d in definitions])
                    != json.dumps([asdict(d) for d in expected_tools])):
                return run.finish("tool_catalog_changed")
        options = replace(options or ModelCallOptions(), tools=definitions, standard_admission=True,
                          tool_choice="auto" if definitions else None, defer_tool_parsing=True)
        compression = (standard.get("compression") if isinstance(standard, Mapping)
                       else getattr(standard, "compression", None))
        enabled = (compression.get("enabled", False) if isinstance(compression, Mapping)
                   else getattr(compression, "enabled", False))
        if enabled is True and prepare_request is None:
            from .standard_compression import build_compressor
            auto_compressor = build_compressor(standard, registry=registry, scope=scope, remaining=run.remaining)
            prepare_request = auto_compressor
        if (prepare_next or prepare_request) and status is not None and status.mode == "replace":
            return run.finish("status_replace_with_projection")
        portable = (not prepare_next and not prepare_request and not user_followup
                    and (status is None or status.mode == "off") and run.deadline is None)
        if resume_state is not None:
            # Refuse incompatible state before any checkpoint callback can replace it.
            try:
                if not portable:
                    raise ValueError("non-portable invocation")
                validate_resume_state(scope, limits, resume_state, messages=messages)
                for row in resume_state.records:
                    if row.dispatched:
                        if row.call.name not in names:
                            raise ValueError("tool no longer permitted")
                        parsed = _validate(registry, row.call)
                        if (isinstance(parsed, Problem)
                                or _json(parsed.model_dump(mode="json")) != _json(row.arguments)):
                            raise ValueError("resolved arguments changed")
                    run.track_failure(row)
                restored = continuation.restore_public(resume_state.messages, resume_state.history_binding)
            except (ValueError, TypeError, KeyError, HandoffRequired):
                return LoopResult("failed", "invalid_resume_state", None, run.state)
            run.state = replace(resume_state, scope=scope, limits=limits, messages=restored)
            run.checkpoint = checkpoint
            run.emit("loop.restore", {"turns": run.state.turns_used, "tools": dict(run.state.tool_counts),
                                      "read_chars": run.state.read_chars})
        seen = _closed_ids(run.state.messages)
        while run.state.turns_used < limits.max_turns:
            run.remaining()
            if user_followup:
                amendment = user_followup(run.state)
                if amendment is not None:
                    if (isinstance(amendment, (RuntimeStatusMessage, RuntimeFeedbackMessage))
                            or amendment.role != "user" or amendment.tool_calls
                            or amendment.tool_call_id is not None or amendment.native_ref is not None):
                        return run.finish("invalid_user_followup")
                    run.emit("input.amendment", {"message": amendment})
                    continuation.user_followup_required = True
                    run.state = replace(run.state, messages=(*run.state.messages, amendment))
            if revalidate_history is not None:
                # Also cover scripted clients that do not use the HTTP adapter.
                await asyncio.to_thread(run.check_inputs)
            with guard_materials(run.check_inputs):
                response = await run.request(
                    client, options, continuation, seen, status, prepare_next, prepare_request)
            try:
                assistant, batch = decode_native(response, seen)
            except (ValueError, TypeError):
                return run.finish("invalid_native_envelope")
            try:
                assistant = continuation.bind_response(response, assistant)
            except HandoffRequired as exc:
                # A well-formed batch from an incompatible deployment still has
                # identifiable requests. Close every ID without executing it.
                if batch:
                    run.stop = "handoff_required"
                    await run.close_group(assistant, batch, authorize, verify_result)
                return run.handoff(str(exc))
            if revalidate_history is not None:
                try:
                    await asyncio.to_thread(run.check_inputs)
                except (_Stop, asyncio.CancelledError) as exc:
                    if batch:
                        run.stop = "cancelled" if isinstance(exc, asyncio.CancelledError) else str(exc)
                        await run.close_group(assistant, batch, authorize, verify_result)
                    raise
            if batch:
                seen.update(call.id for call, _ in batch)
                await run.close_group(assistant, batch, authorize, verify_result)
                run.remaining()
                if (at_boundary and portable and not repaired and not continuation.prefix_bound
                        and run.state.turns_used < limits.max_turns):
                    boundary = replace(run.state, history_binding=continuation.public_binding(),
                                       messages=tuple(replace(m, native_ref=None) for m in run.state.messages))
                    try:
                        validate_resume_state(scope, limits, boundary, messages=messages)
                        at_boundary(boundary)
                    except Exception:
                        run.checkpoint = None
                        return run.finish("record_failed")
                continue
            run.remaining()
            run.state = replace(run.state, messages=(*run.state.messages, assistant))
            try:
                # The provider adapter may unwrap the final JSON. Keep the original
                # assistant content intact in history, including on repair.
                draft = _object(response.content if response.content is not None else assistant.content or "")
            except (ValueError, RecursionError):
                verdict = Problem(C.MODEL_JSON_INVALID.value, "Supply one complete JSON object.",
                                  "completion", retryable=True)
            else:
                verdict = verify_completion(run.state, draft)
            if not isinstance(verdict, (Completion, Problem)):
                return run.finish("invalid_completion_verdict")
            accepted = isinstance(verdict, Completion)
            verification = {"accepted": accepted, "problem": None if accepted else asdict(verdict)}
            run.emit("verify.completion", verification)
            run.save("verify.completion", verification)
            run.remaining()
            if accepted:
                return run.finish("accepted", verdict)
            if not verdict.retryable or repaired or run.state.turns_used >= limits.max_turns:
                return run.finish(verdict.code)
            repaired = True
            continuation.user_followup_required = True
            feedback = _repair_feedback(verdict)
            run.emit("completion.feedback", {"origin": "runtime", "source": "completion_verifier",
                                             "role": feedback.role})
            run.state = replace(run.state, messages=(*run.state.messages, feedback))
        return run.finish(C.BUDGET_TURNS.value)
    except (_Stop, StatusError) as exc:
        return run.finish(str(exc))
    except HandoffRequired as exc:
        return run.handoff(str(exc))
    except asyncio.CancelledError:
        return run.finish("cancelled")
    except TimeoutError:
        return run.finish("deadline_exhausted")
    except ModelCallBudgetExceeded:
        return run.finish("model_call_budget_exhausted")
    except ModelContextRefused:
        return run.finish(C.MODEL_CONTEXT_LIMIT.value)
    except ModelClientError as exc:
        if seen and getattr(exc.__cause__, "code", None) == 400:
            return run.handoff("history_rejected")
        return run.finish(model_failure_code(exc).value)
    except Exception:
        return run.finish("loop_failed")
    finally:
        continuation.revoke()
        if auto_compressor is not None:
            auto_compressor.close()
