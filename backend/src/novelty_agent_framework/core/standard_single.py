"""Deployment, envelope and invocation binding for non-tool standard calls."""
from __future__ import annotations

from contextlib import contextmanager, nullcontext
from uuid import uuid4

from backend.env.chat_history import ChatHistory, HandoffRequired

from ..schemas.failures import CodedFailure, FailureCode as C
from .runtime_artifacts import current_runtime_artifacts
from .standard_loop import decode_native


@contextmanager
def invocation(**scope):
    runtime = current_runtime_artifacts()
    with (runtime.invocation(uuid4().hex, **scope) if runtime else nullcontext()):
        try:
            yield
        except HandoffRequired as exc:
            if runtime:
                runtime.record_event("history.handoff", {"reason": str(exc)})
            raise


def bind_response(history: ChatHistory, response, *, forbidden=C.MODEL_RESPONSE_SHAPE):
    if response.finish_reason == "length":
        raise CodedFailure(C.MODEL_OUTPUT_TRUNCATED, "output_truncated")
    try:
        assistant, batch = decode_native(response)
    except (TypeError, ValueError) as exc:
        raise CodedFailure(C.MODEL_RESPONSE_SHAPE, "invalid_native_envelope") from exc
    if batch or response.tool_calls:
        raise CodedFailure(forbidden, "unexpected_tool_call")
    if assistant.content != response.content:
        raise CodedFailure(C.MODEL_RESPONSE_SHAPE, "native_content_changed")
    return history.bind_response(response, assistant)
