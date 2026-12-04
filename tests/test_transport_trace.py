"""Transport-level tests with fixed public responses and synthetic private fields."""
import asyncio
import hashlib
import io
import json
import threading
import traceback
from urllib.error import HTTPError

import pytest

from backend.env import (
    ChatMessage, ModelClientError, ModelProfile, OpenAICompatibleChatClient,
    reset_model_call_observer, set_model_call_observer,
)
from backend.env.model_switch import ModelSwitchSession


MESSAGES = [ChatMessage("user", "合成输入")]
PRIVATE = "private-sentinel"


@pytest.fixture
def events():
    recorded = []
    token = set_model_call_observer(recorded.append)
    try:
        yield recorded
    finally:
        reset_model_call_observer(token)


def client(*, fallback=False):
    def profile(name):
        return ModelProfile(alias=name, model=name, api_key="test", base_url="https://example.test/v1")

    return OpenAICompatibleChatClient(
        profile("first"), fallback_profiles=[profile("second")] if fallback else [],
        switch_session=ModelSwitchSession(lambda *_: True),
    )


def response(message):
    return io.BytesIO(json.dumps({
        "model": "deployed", "system_fingerprint": "fp-test",
        "choices": [{"message": message, "finish_reason": "stop"}],
        "usage": {"completion_tokens": 7},
    }).encode())


def test_attempts_track_actual_bytes_and_restart_after_approved_switch(monkeypatch, events):
    bodies = []

    def send(request, **kwargs):
        bodies.append(request.data)
        if len(bodies) == 1:
            raise HTTPError("https://example.test", 503, "offline", {}, None)
        return response({"content": "ok"})

    monkeypatch.setattr("urllib.request.urlopen", send)
    active = client(fallback=True)
    active.complete(MESSAGES)
    asyncio.run(active.acomplete(MESSAGES))
    starts = [e for e in events if e.phase == "START"]
    assert [e.alias for e in starts] == ["first", "second", "second"]
    assert [e.attempt_number for e in starts] == [1, 2, 1]
    assert starts[0].operation_id == starts[1].operation_id != starts[2].operation_id
    assert len({e.call_id for e in starts}) == 3
    parsed = next(e for e in events if e.phase == "RESPONSE_PARSED")
    assert parsed.details["native_state"] == {"retention": "absent", "reason": "not_present", "kinds": []}
    for start, body in zip(starts, bodies, strict=True):
        assert start.operation_id
        attempt = [e for e in events if e.call_id == start.call_id]
        assert all((e.operation_id, e.attempt_number) == (start.operation_id, start.attempt_number)
                   for e in attempt)
        dispatch = next(e for e in attempt if e.phase == "TRANSPORT_INVOKED")
        assert dispatch.details["request_body_sha256"] == hashlib.sha256(body).hexdigest()
        assert body == json.dumps({
            "model": start.model, "messages": [{"role": "user", "content": "合成输入"}],
            "temperature": 0.7,
        }, ensure_ascii=False).encode()


def test_visible_wire_survives_invalid_arguments_without_revealing_native_state(monkeypatch, events):
    function = {"name": "read", "arguments": ' { "page": '}
    call = {"id": "c1", "type": "function", "function": function}
    message = {
        "role": "assistant", "content": None, "reasoning_content": PRIVATE,
        "tool_calls": [{**call, "extra_content": {"google": {"thought_signature": PRIVATE}}}],
    }
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(message))
    with pytest.raises(ModelClientError, match="arguments"):
        client().complete(MESSAGES)
    parsed = next(e for e in events if e.phase == "RESPONSE_PARSED")
    assert parsed.wire_message == {"role": "assistant", "content": None, "tool_calls": [call]}
    assert parsed.provider_usage == {"completion_tokens": 7}
    assert parsed.details["finish_reason"] == "stop"
    assert parsed.details["response_model"] == "deployed"
    assert parsed.details["system_fingerprint"] == "fp-test"
    assert parsed.details["reasoning_present"] is True
    assert parsed.details["native_state"]["retention"] == "memory_only"
    assert parsed.details["native_state"]["reason"] == "persistence_not_authorized"
    assert parsed.details["native_state"]["kinds"] == ["reasoning", "signature"]
    assert PRIVATE not in repr(events)
    assert "page" not in repr(parsed)


def test_native_order_remains_in_memory_only(monkeypatch, events):
    blocks = [{"type": "thinking", "thinking": PRIVATE, "signature": PRIVATE},
              {"type": "redacted_thinking", "data": PRIVATE}]
    message = {"content": "ok", "reasoning_details": blocks}
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(message))
    result = client().complete(MESSAGES)
    assert result.native_message is result.raw["choices"][0]["message"]
    assert result.client_call_id == next(e.call_id for e in events if e.phase == "COMPLETE")
    assert result.native_message["reasoning_details"] == blocks
    assert PRIVATE not in repr(result)
    assert PRIVATE not in repr(events)
    parsed = next(e for e in events if e.phase == "RESPONSE_PARSED")
    assert parsed.wire_message == {"content": "ok"}
    assert parsed.details["native_state"]["retention"] == "memory_only"
    assert parsed.details["native_state"]["kinds"] == ["opaque", "reasoning", "signature"]


def test_private_content_blocks_excluded_even_if_chat_content_invalid(monkeypatch, events):
    message = {"content": [{"type": "thinking", "thinking": PRIVATE},
                           {"type": "text", "text": "hello", "signature": PRIVATE}]}
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(message))
    with pytest.raises(ModelClientError, match="message.content"):
        client().complete(MESSAGES)
    parsed = next(e for e in events if e.phase == "RESPONSE_PARSED")
    assert parsed.wire_message == {"content": [{"type": "text", "text": "hello"}]}
    assert PRIVATE not in repr(events)


@pytest.mark.parametrize("empty", [None, ""])
def test_empty_reasoning_field_is_not_evidence_of_thinking(monkeypatch, events, empty):
    message = {"content": "ok", "reasoning_content": empty}
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(message))
    client().complete(MESSAGES)
    parsed = next(e for e in events if e.phase == "RESPONSE_PARSED")
    assert parsed.details["reasoning_present"] is False
    assert parsed.wire_message == {"content": "ok"}


@pytest.mark.parametrize("failure", ["envelope", "http", "network"])
def test_response_errors_keep_codes_without_echoing_raw_values(monkeypatch, events, failure):
    def send(*a, **kw):
        if failure == "http":
            raise HTTPError("https://example.test", 403, PRIVATE, {}, io.BytesIO(PRIVATE.encode()))
        if failure == "network":
            raise OSError(PRIVATE)
        return response(PRIVATE)

    monkeypatch.setattr("urllib.request.urlopen", send)
    with pytest.raises(ModelClientError) as raised:
        client().complete(MESSAGES)
    if failure == "http":
        assert raised.value.__cause__.code == 403
    elif failure == "network":
        assert raised.value.failure_reason == "model.transport"
    else:
        assert raised.value.failure_reason == "model.response.envelope_invalid"
    assert PRIVATE not in "".join(traceback.format_exception(raised.value))
    assert PRIVATE not in repr(events)


def test_nested_calls_get_independent_operations_and_keep_public_arguments(monkeypatch):
    events = []
    active = client()
    raw_args = ' { "page": 2 } '
    message = {"tool_calls": [
        {"id": name, "type": "function", "function": {"name": "read", "arguments": raw_args}}
        for name in ("a", "b")
    ], "unknown_extension": PRIVATE}

    def record(event):
        events.append(event)
        if len(events) == 1:
            active.complete(MESSAGES)

    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **kw: response(message))
    token = set_model_call_observer(record)
    try:
        asyncio.run(active.acomplete(MESSAGES))
    finally:
        reset_model_call_observer(token)
    parsed = [e for e in events if e.phase == "RESPONSE_PARSED"]
    assert len(parsed) == len({e.operation_id for e in parsed}) == 2
    for event in parsed:
        assert event.wire_message == {"tool_calls": message["tool_calls"]}
        assert event.details["native_state"]["kinds"] == ["other"]
    assert PRIVATE not in repr(events)


def test_cancellation_follows_active_fallback_and_late_result(monkeypatch, events):
    entered, release = threading.Event(), threading.Event()

    def send(request, **kw):
        if json.loads(request.data)["model"] == "first":
            raise HTTPError("https://example.test", 503, "offline", {}, None)
        entered.set()
        assert release.wait(5)
        return response({"content": "late"})

    monkeypatch.setattr("urllib.request.urlopen", send)

    async def run():
        task = asyncio.create_task(client(fallback=True).acomplete(MESSAGES))
        try:
            assert await asyncio.to_thread(entered.wait, 3)
            task.cancel()
            with pytest.raises(asyncio.CancelledError):
                await task
        finally:
            release.set()
        async with asyncio.timeout(3):
            while not any(e.response for e in events):
                await asyncio.sleep(0.01)

    asyncio.run(run())
    cancelled = next(e for e in events if e.phase == "CANCELLED")
    late = next(e for e in events if e.response)
    assert late.phase == "COMPLETE"
    assert cancelled.alias == "second"
    assert cancelled.request_payload["model"] == "second"
    assert cancelled.call_id == late.call_id
    assert cancelled.operation_id == late.operation_id
    assert cancelled.attempt_number == late.attempt_number == 2
