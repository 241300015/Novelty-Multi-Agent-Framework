"""统一模型调用入口。

该模块只负责模型运行配置和通用调用协议，不放具体查新业务逻辑。
"""

from __future__ import annotations

import asyncio
import concurrent.futures
import contextvars
import hashlib
import json
import os
import time
import threading
import uuid
import urllib.error
import urllib.request
from collections.abc import Mapping, Sequence
from contextlib import contextmanager, suppress
from dataclasses import asdict, dataclass, field, replace
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable, Protocol

from .model_switch import MODEL_ORDER, ModelSwitchSession, model_switch_session
from .dispatch_limits import DispatchLimits, check_materials, guard_materials, run_limits
from .chat_history import check_request, check_switch, has_active_history, preview_request
from .luna_chat import is_luna_chat, needs_result_wrapper, prepare_luna_payload, unwrap_luna_content

from .context_admission import (ContextAdmissionConfig, ContextTokenMeasurement, ContextRecordingError, ContextMeasurementUnavailable,
    EstimateCalibration, TokenCounter, count_vllm_tokens, diagnostic_endpoint, estimate_text_admission,
    evaluate_context_admission)


def _load_dev_env() -> None:
    """开发环境可选加载 ``backend/.env``；未安装 python-dotenv 时静默跳过。"""

    env_path = Path(__file__).resolve().parents[1] / ".env"
    if not env_path.exists():
        return
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    # override=False：真实环境变量优先于 .env，生产部署不受影响
    load_dotenv(env_path, override=False)


_load_dev_env()


class ModelClientError(RuntimeError):
    """模型客户端调用失败；failure_reason 只记录调用边界可核实的事实。"""

    def __init__(self, message: str, *, failure_reason: str | None = None):
        super().__init__(message)
        self.failure_reason = failure_reason


class ModelContextAdmissionError(ModelClientError):
    """A context policy refused this request before chat transport."""

    def __init__(self, admission: Mapping[str, Any]) -> None:
        self.admission = dict(admission)
        self.code = str(admission["code"])
        super().__init__(f"{self.code}: {admission.get('reason') or 'input plus output exceeds effective context window'}")


class ModelContextRefused(ModelClientError):
    """The Chat service explicitly refused an already dispatched request."""

    def __init__(self, *, status: int, wire_hash: str, input_tokens: int, body_bytes: int, input_budget: int):
        super().__init__("Chat service refused the context length.", failure_reason="model.context_limit")
        self.status = status
        self.wire_hash = wire_hash
        self.input_tokens = input_tokens
        self.body_bytes = body_bytes
        self.input_budget = input_budget

    @property
    def diagnostic(self) -> dict[str, Any]:
        return {
            "code": "context_length_exceeded", "status": self.status, "wire_hash": self.wire_hash,
            "input_tokens": self.input_tokens, "body_bytes": self.body_bytes, "input_budget": self.input_budget,
        }


def _explicit_context_refusal(error: urllib.error.HTTPError) -> bool:
    """Accept only an unambiguous, bounded JSON response. Never retain provider text."""
    limit = 16 * 1024

    def unique(pairs):
        value = dict(pairs)
        if len(value) != len(pairs):
            raise ValueError("duplicate response key")
        return value

    def invalid_number(_):
        raise ValueError("invalid JSON number")

    try:
        body = error.read(limit + 1)
        declared = error.headers.get("Content-Length") if error.headers else None
        if len(body) > limit or (declared is not None and int(declared) != len(body)):
            return False
        value = json.loads(body.decode("utf-8"), object_pairs_hook=unique, parse_constant=invalid_number)
        return (isinstance(value, dict) and isinstance(value.get("error"), dict)
                and value["error"].get("code") == "context_length_exceeded")
    except Exception:
        # Truncated, unreadable and malformed bodies retain the ordinary HTTP classification.
        return False


class ModelTransportTimeout(ModelClientError):
    """The HTTP transport timed out before a complete model response."""


class ModelTraceError(RuntimeError):
    """Runtime trace failed; stop before another paid model request."""


class ModelCallBudgetExceeded(RuntimeError):
    """A run has reached its model-call cap before dispatch."""


@dataclass(frozen=True)
class ModelCallEvent:
    """A model request boundary; the recorder redacts before persistence."""

    alias: str
    provider: str
    model: str
    started_at: datetime
    duration_ms: int
    message_count: int
    response: ModelResponse | None = None
    error: BaseException | None = None
    call_id: str = ""
    phase: str = "COMPLETE"
    request_payload: Mapping[str, Any] | None = None
    request_options: Mapping[str, Any] | None = None
    details: Mapping[str, Any] = field(default_factory=dict)
    # Provider consumption can be known before choices/tool arguments validate.
    provider_usage: Mapping[str, Any] | None = None
    operation_id: str = ""
    attempt_number: int = 1
    # Visible fields before argument validation. The recorder still applies its
    # own retention policy to content and arguments, including malformed text.
    wire_message: Mapping[str, Any] | None = field(default=None, repr=False)


@dataclass
class _CallOperation:
    """Shared only by a single caller and its optional transport thread."""

    operation_id: str = field(default_factory=lambda: uuid.uuid4().hex)
    cancelled: threading.Event = field(default_factory=threading.Event)
    current: ModelCallEvent | None = None
    dispatched: bool = False
    admitted_input: tuple[int, int] | None = None
    holdout_scope: object | None = None


ModelCallObserver = Callable[[ModelCallEvent], None]
_active_operation: contextvars.ContextVar[_CallOperation | None] = (
    contextvars.ContextVar("novelty_active_operation", default=None)
)
# Pass cancellation state to the worker's first complete() only. A nested
# complete() (e.g. from a token counter) must start a distinct operation.
_pending_operation: contextvars.ContextVar[_CallOperation | None] = (
    contextvars.ContextVar("novelty_pending_operation", default=None)
)
_model_call_observer: contextvars.ContextVar[ModelCallObserver | None] = (
    contextvars.ContextVar("novelty_model_call_observer", default=None)
)
_model_call_budget: contextvars.ContextVar[ModelCallObserver | None] = (
    contextvars.ContextVar("novelty_model_call_budget", default=None)
)


def set_model_call_observer(
    observer: ModelCallObserver,
) -> contextvars.Token[ModelCallObserver | None]:
    """Install a task-local observer and return the token needed to restore it."""

    owner = run_limits.get().observer
    if owner is not None and observer != owner:
        raise ValueError("cannot replace the active run budget observer")
    return _model_call_observer.set(observer)


def reset_model_call_observer(
    token: contextvars.Token[ModelCallObserver | None],
) -> None:
    _model_call_observer.reset(token)


def set_model_call_budget(budget: ModelCallObserver) -> contextvars.Token[ModelCallObserver | None]:
    if run_limits.get().owns_cost:
        raise ValueError("only one model cost budget may own a run")
    return _model_call_budget.set(budget)


def bind_dispatch_limits(limits: DispatchLimits):
    if limits.owns_cost and _model_call_budget.get() is not None:
        raise ValueError("only one model cost budget may own a run")
    if run_limits.get() != DispatchLimits():
        raise ValueError("cannot replace an active bounded run")
    return run_limits.set(limits)


def reset_model_call_budget(token: contextvars.Token[ModelCallObserver | None]) -> None:
    _model_call_budget.reset(token)


def _notify_budget(event: ModelCallEvent) -> None:
    budget = _model_call_budget.get()
    if budget is None:
        return
    try:
        budget(event)
    except ModelCallBudgetExceeded:
        raise
    except Exception as exc:
        # In particular, a ledger OSError must never trigger paid fallback as
        # though it were a network error from the provider.
        raise ModelTraceError("trace_incomplete: model budget recording failed") from exc


def _release_undispatched(start: ModelCallEvent, error: BaseException) -> None:
    # Only the dispatching thread can prove that urlopen was never entered.
    # A cancellation notification alone leaves the transport outcome unknown.
    _notify_budget(replace(start, phase="NOT_DISPATCHED", error=error))


def _emit_model_call(event: ModelCallEvent) -> None:
    _notify_budget(event)
    observer = run_limits.get().observer or _model_call_observer.get()
    if observer is None:
        return
    try:
        observer(event)
    except BaseException as exc:
        if event.phase == "START":
            _release_undispatched(event, exc)
        if isinstance(exc, ModelCallBudgetExceeded) or not isinstance(exc, Exception):
            raise
        raise ModelTraceError("trace_incomplete: model call recording failed") from exc


@dataclass(frozen=True)
class ImageContentPart:
    """多模态消息中的图片片段（OpenAI vision 格式）。"""

    image_url: str
    detail: str = "high"


ContentPart = str | ImageContentPart


@dataclass(frozen=True)
class ToolDefinition:
    """Provider-independent function tool definition."""

    name: str
    description: str
    parameters: Mapping[str, Any]


@dataclass(frozen=True)
class ModelToolCall:
    """A model request to invoke one named tool with JSON-object arguments."""

    id: str
    name: str
    arguments: Mapping[str, Any]
    # Native history must echo even a rejected argument string byte for byte.
    raw_arguments: str | None = field(default=None, repr=False)
    index: int | None = None


@dataclass(frozen=True)
class ChatMessage:
    role: str
    content: str | Sequence[ContentPart] | None = None
    tool_calls: Sequence[ModelToolCall] = ()
    tool_call_id: str | None = None
    native_ref: str | None = field(default=None, repr=False)


@dataclass(frozen=True)
class ModelCallOptions:
    temperature: float | None = None
    max_tokens: int | None = None
    timeout_seconds: float | None = None
    response_format: Mapping[str, Any] | None = None
    top_p: float | None = None
    stop: Sequence[str] | None = None
    tools: Sequence[ToolDefinition] | None = None
    tool_choice: str | Mapping[str, Any] | None = None
    extra_body: Mapping[str, Any] = field(default_factory=dict)
    # A native loop validates the whole envelope before decoding individual calls.
    defer_tool_parsing: bool = False
    # Standard roles require a verified count or a separately declared conservative bound.
    standard_admission: bool = False


@dataclass(frozen=True)
class ModelResponse:
    content: str | None
    tool_calls: Sequence[ModelToolCall] = ()
    raw: Mapping[str, Any] = field(default_factory=dict, repr=False)
    usage: Mapping[str, Any] = field(default_factory=dict)
    client_call_id: str = field(default="", compare=False, repr=False)

    @property
    def native_message(self) -> Mapping[str, Any] | None:
        """Ordered provider message, including private blocks. In-memory use only."""
        return _assistant_message(_first_choice(self.raw))

    @property
    def finish_reason(self) -> str | None:
        return _string_field(_first_choice(self.raw), "finish_reason")


@dataclass(frozen=True)
class ModelRuntimeConfig:
    provider: str = "openai_compatible"
    model: str = "qwen2.5-7b-instruct"
    base_url: str = "http://127.0.0.1:8000/v1"
    api_key: str | None = None
    default_temperature: float = 0.2
    default_timeout_seconds: float = 60.0

    @classmethod
    def from_env(cls, prefix: str = "NOVELTY") -> "ModelRuntimeConfig":
        """从项目专属环境变量读取配置，并回退到通用 LLM_* 配置。"""

        def read(name: str, default: str | None = None) -> str | None:
            return os.getenv(f"{prefix}_{name}") or os.getenv(f"LLM_{name}") or default

        temperature = read("TEMPERATURE")
        timeout = read("TIMEOUT_SECONDS")
        base_url = read("BASE_URL", cls.base_url) or cls.base_url
        return cls(
            provider=read("PROVIDER", cls.provider) or cls.provider,
            model=read("MODEL", cls.model) or cls.model,
            base_url=base_url,
            api_key=(os.getenv("LOCAL_VLLM_API_KEY") if base_url.rstrip("/") == cls.base_url
                     else read("API_KEY")),
            default_temperature=(
                float(temperature) if temperature else cls.default_temperature
            ),
            default_timeout_seconds=(
                float(timeout) if timeout else cls.default_timeout_seconds
            ),
        )


@dataclass(frozen=True)
class ModelProfile:
    """单个模型的完整运行描述，供按角色选择不同模型。

    ``supported_params`` 是允许透传给厂商 API 的参数白名单（例如
    ``enable_thinking``、``thinking_budget``、``reasoning_effort``）。
    ``defaults`` 存放模型级默认参数，优先级低于单次调用选项。
    """

    alias: str
    model: str
    base_url: str = "http://127.0.0.1:8000/v1"
    api_key: str | None = None
    provider: str = "openai_compatible"
    context_window: int = 128_000
    supported_params: frozenset[str] = frozenset()
    defaults: Mapping[str, Any] = field(default_factory=dict)
    context_admission: ContextAdmissionConfig = field(default_factory=ContextAdmissionConfig)
    chat: Mapping[str, Any] | None = None


def _wire_body(value: Any, *, allow_nan: bool = True) -> bytes:
    return json.dumps(value, ensure_ascii=False, allow_nan=allow_nan).encode("utf-8")


def _order_hash(value: Any) -> str:
    return hashlib.sha256(_wire_body(value, allow_nan=False)).hexdigest()


def _input_hash(messages, options):
    # Transport time may shrink after a projection. It is never part of the chat body.
    return _order_hash([[asdict(m) for m in messages], asdict(replace(options, timeout_seconds=None))])


@dataclass(frozen=True, repr=False)
class PreparedRequest:
    """An in-memory chat body, bound to its originating adapter and logical input."""

    messages: tuple[ChatMessage, ...]
    admission: Mapping[str, Any]
    wire_hash: str
    _owner: Any
    _input: str
    _payload: dict[str, Any]
    _bounds: tuple[int, int | None, int | None]
    on_admitted: Callable[[Mapping[str, Any]], None] | None = None

    @property
    def has_tools(self) -> bool:
        return bool(self._payload.get("tools") or self._payload.get("functions"))

    @property
    def body_bytes(self) -> int:
        return len(_wire_body(self._payload))

    def _checked_body(self, owner, messages, options):
        if (self._owner is not owner or self._input != _input_hash(messages, options)
                or self.wire_hash != _order_hash(self._payload)):
            raise ModelContextAdmissionError({"code": "CONTEXT_PREPARATION_CHANGED"})
        return self._payload

    @contextmanager
    def activate(self):
        if self.admission["decision"] != "allow":
            raise ModelContextAdmissionError(self.admission)
        token = _prepared_request.set(self)
        try:
            yield
        finally:
            _prepared_request.reset(token)


_prepared_request: contextvars.ContextVar[PreparedRequest | None] = contextvars.ContextVar(
    "prepared_chat_request", default=None,
)


class ModelClient(Protocol):
    def complete(
        self,
        messages: Sequence[ChatMessage],
        *,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        ...

    async def acomplete(
        self,
        messages: Sequence[ChatMessage],
        *,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        ...


class OpenAICompatibleChatClient:
    """兼容 OpenAI chat completions 格式的模型客户端。"""

    def __init__(self, profile: ModelProfile | ModelRuntimeConfig, *,
                 token_counter: TokenCounter | None = None,
                 fallback_profiles: Sequence[ModelProfile] = (),
                 calibration: EstimateCalibration | None = None,
                 switch_session: ModelSwitchSession | None = None) -> None:
        if isinstance(profile, ModelRuntimeConfig):
            profile = ModelProfile(
                alias="default",
                provider=profile.provider,
                model=profile.model,
                base_url=profile.base_url,
                api_key=profile.api_key,
                defaults={
                    "temperature": profile.default_temperature,
                    "timeout_seconds": profile.default_timeout_seconds,
                },
            )
        self.profile = profile
        self._fallback_profiles = tuple(fallback_profiles)
        self._switch_session = switch_session or ModelSwitchSession()
        self._token_counter = token_counter
        self._calibration = calibration or EstimateCalibration()
        self._deployment = (profile.provider, profile.base_url.rstrip("/"), profile.model)
        self._context_measurement_mismatch: dict[str, Any] | None = None

    @property
    def continuation_allowed(self) -> bool:
        return self._context_measurement_mismatch is None and not self._calibration.blocked(self._deployment)

    def complete(
        self,
        messages: Sequence[ChatMessage],
        *,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        operation = _pending_operation.get()
        if operation is None:
            operation = _CallOperation()
        else:
            _pending_operation.set(None)
        session = model_switch_session.get() or self._switch_session
        from . import holdout_budget
        operation.holdout_scope = holdout_budget.capture(self.profile, self._fallback_profiles)
        profiles = (self.profile, *self._fallback_profiles)
        chain = tuple(profile.alias for profile in profiles)
        index = session.selected(chain)
        if index:
            check_switch()
        attempt_number = 1
        while True:
            session.check(operation.cancelled.is_set)
            client = self if index == 0 else OpenAICompatibleChatClient(
                profiles[index], switch_session=session, calibration=self._calibration,
            )
            try:
                return client._complete_once(messages, options=options, operation=operation,
                                             attempt_number=attempt_number)
            except ModelClientError as exc:
                # Do not escalate schema/semantic failures, context refusals, trace
                # failures or exhausted budgets into additional paid requests.
                retryable = isinstance(exc, ModelTransportTimeout) or exc.failure_reason in {
                    "model.transport", "model.config.credential_missing",
                }
                if exc.failure_reason == "http_status":
                    status = getattr(exc.__cause__, "code", None)
                    retryable = status in {401, 402, 403, 408, 429} or (isinstance(status, int) and status >= 500)
                # Another deployment needs its own serialization, measurement and continuation check.
                if _prepared_request.get() is not None or not retryable or index + 1 >= len(profiles):
                    raise
                run_limits.get().remaining()
                check_switch()
                index += 1
                reason = "传输超时" if isinstance(exc, ModelTransportTimeout) else {
                    "model.transport": "连接失败",
                    "model.config.credential_missing": "缺少模型凭据",
                    "http_status": "服务不可用、鉴权失败或额度受限",
                }.get(exc.failure_reason, "调用失败")
                # While waiting for consent, no new transport is in flight.
                operation.current = None
                session.switch(chain, index, reason, operation.cancelled.is_set)
                attempt_number += 1

    def _snapshot_payload(self, messages, options):
        return json.loads(json.dumps(self._build_payload(messages, options), ensure_ascii=False))

    def _measure(self, payload, observe, bounds=None):
        check_materials()
        config = self.profile.context_admission
        if bounds is not None:
            config = replace(config, mode="enforce", on_unavailable="reject")
        counter = self._token_counter
        if counter is None and config.counter == "vllm":
            counter = lambda body: count_vllm_tokens(
                body, base_url=self.profile.base_url, api_key=self.profile.api_key,
                config=config, observe=observe,
            )
        if self._context_measurement_mismatch is not None:
            def invalid_counter(_payload):
                raise ContextMeasurementUnavailable("prior_measurement_usage_mismatch",
                                                    previous=self._context_measurement_mismatch)
            counter = invalid_counter
        if bounds is not None and counter is None and config.hosted_text_estimate is not None:
            admission = estimate_text_admission(payload, window=self.profile.context_window, config=config)
            if self._calibration.blocked(self._deployment):
                admission.update(status="measurement_unavailable", code="CONTEXT_MEASUREMENT_UNAVAILABLE",
                                 decision="reject", would_reject=True, reason="prior_estimate_bound_exceeded")
        else:
            admission = evaluate_context_admission(payload, profile_context_window=self.profile.context_window,
                                                   config=config, counter=counter)
        if bounds is not None and admission["status"] in {"admitted", "context_limit"}:
            margin, input_limit, output_limit = bounds
            margin = max(margin, admission.get("margin_tokens", 0))
            output = admission["output_tokens_reserved"]
            budget = admission["effective_context_window"] - output - margin
            budget = min(budget, input_limit) if input_limit is not None else budget
            admission.update(input_budget=budget, margin_tokens=margin, input_limit=input_limit,
                             output_limit=output_limit)
            if budget <= 0 or admission["input_tokens"] > budget or (
                output_limit is not None and output > output_limit
            ):
                admission.update(status="context_limit", code="CONTEXT_LIMIT_EXCEEDED",
                                 decision="reject", would_reject=True)
        return admission

    def prepare_request(
        self, messages: Sequence[ChatMessage], *, options: ModelCallOptions,
        margin_tokens: int = 0, input_limit: int | None = None, output_limit: int | None = None,
        observe=None,
    ) -> PreparedRequest:
        """Measure the actual native body without starting or charging a chat call.

        Preparation requires a count or declared text bound. Dispatch checks the same
        object again, including any intervening counter mismatch or window change.
        """
        if (type(margin_tokens) is not int or margin_tokens < 0
                or any(n is not None and (type(n) is not int or n < 1) for n in (input_limit, output_limit))):
            raise ValueError("invalid request limits")
        messages = tuple(messages)
        binding = _input_hash(messages, options)
        body = self._snapshot_payload(messages, options)
        preview_request(self.profile, messages, body)
        bounds = (margin_tokens, input_limit, output_limit)
        admission = self._measure(body, observe, bounds)
        return PreparedRequest(messages, admission, _order_hash(body), self, binding, body, bounds)

    def _complete_once(
        self,
        messages: Sequence[ChatMessage],
        *,
        operation: _CallOperation,
        attempt_number: int,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        started_at = datetime.now(timezone.utc)
        monotonic_started = time.monotonic()
        call_id = uuid.uuid4().hex
        effective_options = options or ModelCallOptions()
        # Snapshot once: count, trace and transport must refer to identical
        # serialized input even if a caller later mutates a defaults mapping.
        prepared = _prepared_request.get()
        request_payload = (prepared._checked_body(self, messages, effective_options) if prepared
                           else self._snapshot_payload(messages, effective_options))
        check_request(self.profile, messages, request_payload)
        bounds = prepared._bounds if prepared else (
            (0, None, None) if (effective_options.standard_admission or has_active_history()
                                or run_limits.get().require_measurement) else None
        )
        wire_hash = _order_hash(request_payload) if bounds is not None else None
        request_options = {
            "timeout_seconds": (effective_options.timeout_seconds
                                if effective_options.timeout_seconds is not None
                                else self.profile.defaults.get("timeout_seconds", 60.0)),
            "endpoint": diagnostic_endpoint(f"{self.profile.base_url.rstrip('/')}/chat/completions"),
        }
        common = dict(alias=self.profile.alias, provider=self.profile.provider,
                      model=self.profile.model, started_at=started_at,
                      message_count=len(messages), call_id=call_id,
                      operation_id=operation.operation_id, attempt_number=attempt_number,
                      request_payload=request_payload, request_options=request_options)
        start = ModelCallEvent(**common, duration_ms=0, phase="START")
        _emit_model_call(start)
        operation.current = start
        operation.dispatched = False
        operation_token = _active_operation.set(operation)
        try:
            def measurement_event(phase, details):
                try:
                    _emit_model_call(ModelCallEvent(**common, duration_ms=0,
                        phase=phase, details=details))
                except ModelCallBudgetExceeded:
                    raise
                except Exception as exc:
                    raise ContextRecordingError("context admission trace could not be recorded") from exc

            # START and measurement observers share the trace body. Refuse drift
            # before a remote count, and again before publishing or sending a view.
            def check_body():
                if prepared:
                    prepared._checked_body(self, messages, effective_options)
                elif wire_hash is not None and wire_hash != _order_hash(request_payload):
                    raise ModelContextAdmissionError({"code": "CONTEXT_PREPARATION_CHANGED"})
                if has_active_history():
                    preview_request(self.profile, messages, request_payload)

            check_body()
            admission = self._measure(request_payload, measurement_event, bounds)
            if admission["mode"] != "off":
                measurement_event("CONTEXT_ADMISSION", dict(admission))
            if admission["decision"] == "reject":
                raise ModelContextAdmissionError(admission)

            def check_dispatch():
                if operation.cancelled.is_set():
                    raise asyncio.CancelledError("model call cancelled before chat dispatch")
                (model_switch_session.get() or self._switch_session).check()
                check_body()
                if admission.get("measurement") == "estimate" and self._calibration.blocked(self._deployment):
                    raise ModelContextAdmissionError({"code": "CONTEXT_MEASUREMENT_UNAVAILABLE",
                                                      "reason": "prior_estimate_bound_exceeded"})
                run_limits.get().remaining()

            check_materials()
            check_dispatch()
            if prepared and prepared.on_admitted is not None:
                prepared.on_admitted(dict(admission))
                check_dispatch()
            operation.admitted_input = (
                (admission["input_tokens"], admission["input_budget"])
                if effective_options.standard_admission is True else None
            )
            response = replace(self._complete(messages, options=options), client_call_id=call_id)
            if admission.get("measurement") == "estimate":
                verification = self._calibration.observe(self._deployment, admission, response.usage or {})
                measurement_event("CONTEXT_MEASUREMENT_VERIFIED", verification)
                if verification["blocked"]:
                    raise ModelContextAdmissionError({"code": "CONTEXT_MEASUREMENT_UNAVAILABLE",
                                                      "reason": "estimate_bound_exceeded"})
            if admission["exact"]:
                usage = response.usage if isinstance(response.usage, Mapping) else {}
                actual = usage.get("prompt_tokens", usage.get("input_tokens"))
                comparable = isinstance(actual, int) and not isinstance(actual, bool) and actual >= 0
                verification = {"status": ("matched" if actual == admission["input_tokens"] else "mismatched")
                                if comparable else "usage_unavailable",
                    "measured_input_tokens": admission["input_tokens"], "provider_input_tokens": actual,
                    "payload_sha256": admission["payload_sha256"]}
                if verification["status"] == "mismatched":
                    self._context_measurement_mismatch = verification
                measurement_event("CONTEXT_MEASUREMENT_VERIFIED", verification)
        except BaseException as exc:
            if not operation.dispatched:
                _release_undispatched(start, exc)
            details: dict[str, Any] = {"transport_invoked": operation.dispatched}
            if isinstance(exc, ModelContextRefused):
                details["context_refusal"] = exc.diagnostic
            _emit_model_call(
                ModelCallEvent(
                    **common,
                    phase=("CANCELLED" if isinstance(exc, (KeyboardInterrupt, asyncio.CancelledError))
                           else "COMPLETE"),
                    details=details,
                    duration_ms=max(
                        0, int((time.monotonic() - monotonic_started) * 1000)
                    ),
                    error=exc,
                )
            )
            raise
        finally:
            _active_operation.reset(operation_token)
        _emit_model_call(
            ModelCallEvent(
                **common,
                duration_ms=max(
                    0, int((time.monotonic() - monotonic_started) * 1000)
                ),
                response=response,
            )
        )
        return response

    def _complete(
        self,
        messages: Sequence[ChatMessage],
        *,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        if not self.profile.api_key:
            raise ModelClientError("缺少模型 API Key，请配置 NOVELTY_API_KEY 或 LLM_API_KEY", failure_reason='model.config.credential_missing')

        call_options = options or ModelCallOptions()
        operation = _active_operation.get()
        active = operation.current if operation else None
        payload = active.request_payload if active is not None else None
        if payload is None:
            payload = self._build_payload(messages, call_options)
        endpoint = f"{self.profile.base_url.rstrip('/')}/chat/completions"
        timeout = call_options.timeout_seconds
        if timeout is None:
            timeout = self.profile.defaults.get("timeout_seconds", 60.0)
        timeout = run_limits.get().timeout(timeout)
        request = urllib.request.Request(
            endpoint,
            data=_wire_body(payload),
            headers={
                "Authorization": f"Bearer {self.profile.api_key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )

        def milestone(phase: str, *, provider_usage: Mapping[str, Any] | None = None,
                      wire_message: Mapping[str, Any] | None = None,
                      **details: Any) -> None:
            _emit_model_call(ModelCallEvent(
                alias=self.profile.alias, provider=self.profile.provider,
                model=self.profile.model, started_at=datetime.now(timezone.utc),
                duration_ms=0, message_count=len(messages),
                call_id=active.call_id if active else "", phase=phase, details=details,
                operation_id=active.operation_id if active else "",
                attempt_number=active.attempt_number if active else 1,
                provider_usage=provider_usage, wire_message=wire_message,
            ))

        wire_hash = hashlib.sha256(request.data).hexdigest()
        body_bytes = len(request.data)
        http_error = http_cause = None
        from . import holdout_budget
        ticket = holdout_budget.reserve(self.profile, request, operation)
        try:
            milestone("TRANSPORT_INVOKED", timeout_seconds=timeout,
                      request_body_sha256=wire_hash)
            if ticket:
                ticket.before_send()
            check_materials()
            timeout = run_limits.get().timeout(timeout)
            if operation is not None:
                if operation.cancelled.is_set():
                    raise asyncio.CancelledError("model call cancelled before chat dispatch")
                operation.dispatched = True
            stream = (ticket.open(request, timeout=timeout, operation=operation) if ticket
                      else urllib.request.urlopen(request, timeout=timeout))
            with stream as response:
                headers = getattr(response, "headers", None)
                milestone("RESPONSE_HEADERS", http_status=getattr(response, "status", None),
                          provider_request_id=(headers.get("x-request-id") if headers else None))
                body = response.read()
                milestone("RESPONSE_BODY_COMPLETE", body_bytes=len(body))
                raw = ticket.parse(body) if ticket else json.loads(body.decode("utf-8"))
                envelope = raw if isinstance(raw, Mapping) else {}
                choice = _first_choice(envelope)
                message = _assistant_message(choice)
                visible = _visible_message(message)
                native = _native_state(message, visible)
                provider_usage = envelope.get("usage")
                milestone("RESPONSE_PARSED", response_id=_string_field(envelope, "id"),
                          response_model=_string_field(envelope, "model"),
                          finish_reason=_string_field(choice, "finish_reason"),
                          system_fingerprint=_string_field(envelope, "system_fingerprint"),
                          wire_message=visible, native_state=native,
                          reasoning_present="reasoning" in native["kinds"],
                          usage_available=isinstance(provider_usage, Mapping) and bool(provider_usage),
                          provider_usage=provider_usage if isinstance(provider_usage, Mapping) else None)
        except urllib.error.HTTPError as exc:
            admitted = operation.admitted_input if operation is not None and operation.dispatched else None
            if admitted is not None and exc.code in (400, 413) and _explicit_context_refusal(exc):
                inputs, budget = admitted
                http_error = ModelContextRefused(status=exc.code, wire_hash=wire_hash, body_bytes=body_bytes,
                                                 input_tokens=inputs, input_budget=budget)
            else:
                http_cause = urllib.error.HTTPError("", exc.code, "HTTP request failed", {}, None)
                http_error = ModelClientError(f"模型 HTTP 调用失败: {exc.code}", failure_reason="http_status")
            with suppress(Exception):  # A failed stream close can also contain provider text.
                exc.close()
        except TimeoutError as exc:
            run_limits.get().remaining()
            raise ModelTransportTimeout(f"模型传输超时: {_transport_detail(exc)}") from None
        except urllib.error.URLError as exc:
            if isinstance(exc.reason, TimeoutError):
                raise ModelTransportTimeout(f"模型传输超时: {_transport_detail(exc.reason)}") from None
            raise ModelClientError("模型网络调用失败", failure_reason='model.transport') from None
        except OSError as exc:
            raise ModelClientError(f"模型网络调用失败: {_transport_detail(exc)}", failure_reason='model.transport') from None
        finally:
            if ticket:
                ticket.close(operation.dispatched)

        # Raise outside the HTTPError handler. Even a suppressed __context__ could
        # otherwise retain the original URL, headers, reason and response stream.
        if http_error is not None:
            raise http_error from http_cause

        if message is None:
            raise ModelClientError("模型返回格式不符合 chat completions", failure_reason='model.response.envelope_invalid')

        content = message.get("content")
        if content is not None and not isinstance(content, str):
            raise ModelClientError("模型返回的 message.content 必须是字符串或 null", failure_reason='model.response.content_type_invalid')
        if (is_luna_chat(self.profile.base_url, self.profile.model)
                and needs_result_wrapper(call_options.response_format or self.profile.defaults.get("response_format"))):
            content = unwrap_luna_content(content)
        tool_calls = () if call_options.defer_tool_parsing else _parse_tool_calls(message.get("tool_calls"))

        return ModelResponse(
            content=content,
            tool_calls=tool_calls,
            raw=raw,
            usage=provider_usage if isinstance(provider_usage, Mapping) else {},
        )

    def _build_payload(
        self,
        messages: Sequence[ChatMessage],
        options: ModelCallOptions,
    ) -> dict[str, Any]:
        """按“单次调用 > 模型默认”合并参数，并过滤厂商参数白名单。"""

        profile = self.profile
        defaults = dict(profile.defaults or {})
        payload: dict[str, Any] = {
            "model": profile.model,
            "messages": [_serialize_message(message) for message in messages],
            "temperature": (
                options.temperature
                if options.temperature is not None
                else defaults.get("temperature", 0.7)
            ),
        }
        for key in ("max_tokens", "top_p", "stop"):
            value = getattr(options, key, None)
            if value is None:
                value = defaults.get(key)
            if value is not None:
                payload[key] = value
        if options.response_format is not None:
            payload["response_format"] = dict(options.response_format)
        elif "response_format" in defaults:
            payload["response_format"] = dict(defaults["response_format"])
        if options.tools:
            payload["tools"] = [_serialize_tool_definition(tool) for tool in options.tools]
        if options.tool_choice is not None:
            payload["tool_choice"] = (
                dict(options.tool_choice)
                if isinstance(options.tool_choice, Mapping)
                else options.tool_choice
            )

        for key, value in defaults.items():
            if key in (
                "temperature",
                "max_tokens",
                "top_p",
                "stop",
                "timeout_seconds",
                "response_format",
            ):
                continue
            if key in profile.supported_params and key not in payload:
                if profile.base_url.rstrip("/") == "https://api.deepseek.com" and key == "enable_thinking":
                    payload["thinking"] = {"type": "enabled" if value else "disabled"}
                else:
                    payload[key] = value
        for key, value in (options.extra_body or {}).items():
            if key in profile.supported_params:
                if profile.base_url.rstrip("/") == "https://api.deepseek.com" and key == "enable_thinking":
                    payload["thinking"] = {"type": "enabled" if value else "disabled"}
                else:
                    payload[key] = value
        if is_luna_chat(profile.base_url, profile.model):
            payload = prepare_luna_payload(payload)
        from . import holdout_budget
        return holdout_budget.configure(profile, payload)

    async def acomplete(
        self,
        messages: Sequence[ChatMessage],
        *,
        options: ModelCallOptions | None = None,
    ) -> ModelResponse:
        operation = _CallOperation()
        try:
            # Poll a daemon transport thread. Some hosted event loops do not wake
            # reliably from the cross-thread callback used by asyncio.to_thread().
            # The synchronous transport still runs after coroutine cancellation;
            # its observer records any late result under the same call_id.
            result: concurrent.futures.Future[ModelResponse] = concurrent.futures.Future()
            context = contextvars.copy_context()
            context.run(_pending_operation.set, operation)

            def check_cancelled():
                if operation.cancelled.is_set():
                    raise asyncio.CancelledError("model operation cancelled")

            def complete_in_scope():
                with guard_materials(check_cancelled):
                    return self.complete(messages, options=options)

            def invoke() -> None:
                if not result.set_running_or_notify_cancel():
                    return
                try:
                    result.set_result(context.run(complete_in_scope))
                except BaseException as exc:
                    result.set_exception(exc)

            threading.Thread(target=invoke, name=f"model-call-{operation.operation_id[:8]}", daemon=True).start()
            while not result.done():
                await asyncio.sleep(0.02)
            return result.result()
        except asyncio.CancelledError as exc:
            operation.cancelled.set()
            active = operation.current
            if active is not None:
                elapsed = (datetime.now(timezone.utc) - active.started_at).total_seconds()
                _emit_model_call(replace(active, phase="CANCELLED", duration_ms=max(0, int(elapsed * 1000)),
                                         error=exc))
            raise


def _transport_detail(exc: OSError) -> str:
    """Keep familiar fixed diagnostics, never an arbitrary URL or server body."""
    detail = str(exc)
    if detail in ("offline", "socket read deadline", "timed out", "The read operation timed out"):
        return detail
    return type(exc).__name__


def _first_choice(raw: Mapping[str, Any]) -> Mapping[str, Any]:
    choices = raw.get("choices")
    if isinstance(choices, list) and choices and isinstance(choices[0], Mapping):
        return choices[0]
    return {}


def _assistant_message(choice: Mapping[str, Any]) -> Mapping[str, Any] | None:
    message = choice.get("message")
    return message if isinstance(message, Mapping) else None


def _string_field(obj: Mapping[str, Any], key: str) -> str | None:
    value = obj.get(key)
    return value if isinstance(value, str) else None


def _visible_message(message: Mapping[str, Any] | None) -> dict[str, Any] | None:
    """Project only Chat text and function fields, even on validation failure.

    The original argument string matters for diagnostics. Never copy provider
    extensions, including nested signatures attached to function calls.
    """
    if message is None:
        return None

    def fields(obj, *names):
        return {k: obj[k] for k in names if k in obj and (obj[k] is None or isinstance(obj[k], str))}

    visible = fields(message, "role", "content", "refusal", "name")
    content = message.get("content")
    if isinstance(content, list):
        visible["content"] = [
            fields(part, "type", "text") for part in content
            if isinstance(part, Mapping) and part.get("type") in ("text", "output_text")
        ]
    calls = message.get("tool_calls")
    if isinstance(calls, list):
        visible["tool_calls"] = []
        for call in calls:
            if not isinstance(call, Mapping):
                continue
            item = fields(call, "id", "type")
            if isinstance(call.get("index"), int):
                item["index"] = call["index"]
            if isinstance(call.get("function"), Mapping):
                item["function"] = fields(call["function"], "name", "arguments")
            visible["tool_calls"].append(item)
    elif "tool_calls" in message and calls is None:
        visible["tool_calls"] = None
    return visible


def _native_state(message: Mapping[str, Any] | None,
                  visible: Mapping[str, Any] | None) -> dict[str, Any]:
    """Public metadata only. Unknown extensions are also withheld by default."""
    if message == visible:
        return {"retention": "absent", "reason": "not_present" if message is not None else "message_unavailable",
                "kinds": []}
    kinds = set()
    pending = [message]
    while pending:
        node = pending.pop()
        if isinstance(node, list):
            pending.extend(node)
        elif isinstance(node, Mapping):
            pending.extend(node.values())
            # A provider may send reasoning_content=null even with thinking
            # disabled. Empty fields do not establish a returned reasoning block.
            labels = {key for key, value in node.items() if value}
            if isinstance(node.get("type"), str):
                labels.add(node["type"])
            if labels & {"reasoning", "reasoning_content", "reasoning_details", "thinking"}:
                kinds.add("reasoning")
            if labels & {"signature", "thought_signature", "thoughtSignature"}:
                kinds.add("signature")
            if labels & {"redacted_thinking", "encrypted_content", "opaque"}:
                kinds.add("opaque")
    return {"retention": "memory_only", "reason": "persistence_not_authorized",
            "kinds": sorted(kinds or {"other"})}


def _serialize_message(message: ChatMessage) -> dict[str, Any]:
    """Serialize normal, assistant tool-call, and tool-result messages."""

    serialized: dict[str, Any] = {
        "role": message.role,
        "content": _serialize_content(message.content),
    }
    if message.tool_calls:
        serialized["tool_calls"] = [
            _serialize_model_tool_call(tool_call) for tool_call in message.tool_calls
        ]
    if message.tool_call_id is not None:
        serialized["tool_call_id"] = message.tool_call_id
    return serialized


def _serialize_content(content: str | Sequence[ContentPart] | None) -> Any:
    """把消息内容序列化为 OpenAI chat completions 的 content 字段。"""

    if content is None or isinstance(content, str):
        return content
    parts: list[dict[str, Any]] = []
    for part in content:
        if isinstance(part, str):
            parts.append({"type": "text", "text": part})
        else:
            parts.append(
                {
                    "type": "image_url",
                    "image_url": {"url": part.image_url, "detail": part.detail},
                }
            )
    return parts


def _serialize_tool_definition(tool: ToolDefinition) -> dict[str, Any]:
    return {
        "type": "function",
        "function": {
            "name": tool.name,
            "description": tool.description,
            "parameters": dict(tool.parameters),
        },
    }


def _serialize_model_tool_call(tool_call: ModelToolCall) -> dict[str, Any]:
    return {
        "id": tool_call.id,
        "type": "function",
        "function": {
            "name": tool_call.name,
            "arguments": (tool_call.raw_arguments if tool_call.raw_arguments is not None
                          else json.dumps(tool_call.arguments, ensure_ascii=False)),
        },
    }


def _parse_tool_calls(value: Any) -> tuple[ModelToolCall, ...]:
    if value is None:
        return ()
    if not isinstance(value, list):
        raise ModelClientError("模型返回的 message.tool_calls 必须是数组", failure_reason='model.response.tool_calls_not_array')

    parsed: list[ModelToolCall] = []
    for index, item in enumerate(value):
        if not isinstance(item, Mapping):
            raise ModelClientError(f"模型返回的 tool_calls[{index}] 必须是对象", failure_reason='model.response.tool_call_not_object')
        call_id = item.get("id")
        function = item.get("function")
        if not isinstance(call_id, str) or not call_id:
            raise ModelClientError(f"模型返回的 tool_calls[{index}] 缺少 id", failure_reason='model.response.tool_call_id_missing')
        if not isinstance(function, Mapping):
            raise ModelClientError(f"模型返回的 tool_calls[{index}] 缺少 function", failure_reason='model.response.function_missing')
        name = function.get("name")
        if not isinstance(name, str) or not name:
            raise ModelClientError(f"模型返回的 tool_calls[{index}] 缺少 function.name", failure_reason='model.response.function_name_missing')
        raw_arguments = function.get("arguments")
        if not isinstance(raw_arguments, str):
            raise ModelClientError(
                f"模型返回的 tool_calls[{index}].function.arguments 必须是 JSON 字符串",
                failure_reason='model.response.arguments_not_string',
            )
        try:
            arguments = json.loads(raw_arguments)
        except json.JSONDecodeError as exc:
            raise ModelClientError(
                f"模型返回的 tool_calls[{index}].function.arguments 不是合法 JSON",
                failure_reason='model.response.arguments_json_invalid',
            ) from exc
        if not isinstance(arguments, dict):
            raise ModelClientError(
                f"模型返回的 tool_calls[{index}].function.arguments 必须是 JSON object",
                failure_reason='model.response.arguments_not_object',
            )
        parsed.append(ModelToolCall(id=call_id, name=name, arguments=arguments))
    return tuple(parsed)


class ModelRegistry:
    """按业务别名注册模型 profile，并为每个别名提供独立的 ModelClient。"""

    def __init__(self, profiles: Mapping[str, ModelProfile], *, fallback_order: Sequence[str] = ()) -> None:
        self._profiles = dict(profiles)
        self._fallback_order = tuple(fallback_order)
        self._switch_session = ModelSwitchSession()
        self._clients: dict[str, ModelClient] = {}
        self._calibration = EstimateCalibration()

    def client_for(self, alias: str) -> ModelClient:
        profile = self._profiles.get(alias)
        if profile is None:
            raise ModelClientError(f"未注册模型别名: {alias}", failure_reason='model.config.alias_unknown')
        if alias not in self._clients:
            remaining = (self._fallback_order[self._fallback_order.index(alias) + 1:]
                         if alias in self._fallback_order else ())
            self._clients[alias] = OpenAICompatibleChatClient(
                profile, fallback_profiles=[self._profiles[name] for name in remaining if name in self._profiles],
                switch_session=self._switch_session, calibration=self._calibration,
            )
        return self._clients[alias]

    @property
    def aliases(self) -> tuple[str, ...]:
        return tuple(self._profiles)


def build_model_client(
    config: ModelRuntimeConfig | None = None,
    *, 
    prefix: str = "NOVELTY",
) -> ModelClient:
    runtime_config = config or ModelRuntimeConfig.from_env(prefix)
    if runtime_config.provider != "openai_compatible":
        raise ModelClientError(f"暂不支持模型供应商: {runtime_config.provider}", failure_reason='model.config.provider_unsupported')
    if config is None and runtime_config.model == ModelRuntimeConfig.model and runtime_config.base_url == ModelRuntimeConfig.base_url:
        from novelty_agent_framework.config import build_model_registry, load_application_config
        return build_model_registry(load_application_config()).client_for(MODEL_ORDER[0])
    return OpenAICompatibleChatClient(runtime_config)
