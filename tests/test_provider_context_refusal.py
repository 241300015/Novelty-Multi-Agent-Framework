"""Only a typed refusal from an already dispatched standard Chat call permits rebuilding."""
import asyncio
from dataclasses import replace
import hashlib
from io import BytesIO
import json
import traceback
from urllib.error import HTTPError

import pytest

from backend.env import (
    ChatMessage, ContextAdmissionConfig, ContextTokenMeasurement, ModelCallBudgetExceeded,
    ModelCallOptions, ModelClientError, ModelContextAdmissionError, OpenAICompatibleChatClient,
    reset_model_call_observer, set_model_call_observer,
)
from backend.env.model_client import ModelContextRefused
from novelty_agent_framework.core.failure_classification import model_failure_code
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.trajectory import replay
from test_context_admission import exact, profile


MESSAGES = [ChatMessage("user", "原始请求 ✨")]
STANDARD = ModelCallOptions(standard_admission=True, max_tokens=20)
ECHO = "private-response-marker"
BODY = json.dumps({
    "error": {"code": "context_length_exceeded", "message": ECHO, "reasoning_content": ECHO},
    "usage": {"total_tokens": 0},
}).encode()


class Stream(BytesIO):
    def __init__(self, body):
        super().__init__(body)
        self.read_sizes = []

    def read(self, size=-1):
        self.read_sizes.append(size)
        return super().read(size)


def reject(monkeypatch, *, status=400, body=BODY, headers=None, stream=None):
    sent = []
    stream = stream or Stream(body)

    def send(request, **kwargs):
        sent.append(request.data)
        raise HTTPError("https://invalid.test/" + ECHO, status, ECHO, headers or {"x-note": ECHO}, stream)

    monkeypatch.setattr("urllib.request.urlopen", send)
    return sent, stream


def assert_clean(error):
    assert ECHO not in "".join(traceback.format_exception(error))
    assert error.__context__ is None


@pytest.mark.parametrize("status", [400, 413])
def test_standard_refusal_binds_final_measurement_and_sent_bytes(monkeypatch, status):
    sent, stream = reject(monkeypatch, status=status, body=BODY.ljust(16 * 1024))
    counts = iter([(41, 100), (52, 97)])
    def count(_):
        tokens, window = next(counts)
        return ContextTokenMeasurement(tokens, "fixture", server_context_window=window)

    client = OpenAICompatibleChatClient(profile(), token_counter=count)
    prepared = client.prepare_request(MESSAGES, options=STANDARD, margin_tokens=4)
    events = []
    token = set_model_call_observer(events.append)
    try:
        with prepared.activate(), pytest.raises(ModelContextRefused) as caught:
            asyncio.run(client.acomplete(MESSAGES, options=STANDARD))
    finally:
        reset_model_call_observer(token)
    error = caught.value
    assert_clean(error)
    assert error.__cause__ is None
    assert model_failure_code(error).value == error.failure_reason == "model.context_limit"
    assert len(sent) == 1 and stream.closed and stream.read_sizes == [16 * 1024 + 1]
    assert error.status == status
    assert error.wire_hash == prepared.wire_hash == hashlib.sha256(sent[0]).hexdigest()
    assert error.body_bytes == prepared.body_bytes == len(sent[0]) > len(sent[0].decode())
    assert error.input_tokens == 52 and error.input_budget == 73
    assert events[-1].phase == "COMPLETE" and events[-1].error is error
    assert events[-1].details == {"transport_invoked": True, "context_refusal": error.diagnostic}
    assert ECHO not in repr(events)


@pytest.mark.parametrize("status,body", [
    (401, BODY), (429, BODY), (500, BODY),
    (400, b"context_length_exceeded"), (413, b"<html>too large</html>"),
    (400, b'{"code":"context_length_exceeded"}'),
    (400, b'{"error":{"message":"context_length_exceeded","code":123}}'),
    (400, b'{"error":{"code":"other","code":"context_length_exceeded"}}'),
    (400, b'{"error":null,"error":{"code":"context_length_exceeded"}}'),
    (400, b'{"error":{"code":"context_length_exceeded"},"extra":NaN}'),
    (413, BODY + b"\xff"), (400, BODY[:-1]), (400, BODY.ljust(16 * 1024 + 1)),
])
def test_ambiguous_or_unrelated_response_keeps_sanitized_http_status(monkeypatch, status, body):
    sent, stream = reject(monkeypatch, status=status, body=body)
    client = OpenAICompatibleChatClient(profile(), token_counter=exact(40))
    with pytest.raises(ModelClientError) as caught:
        client.complete(MESSAGES, options=STANDARD)
    assert_clean(caught.value)
    assert caught.value.failure_reason == "http_status" and caught.value.__cause__.code == status
    assert len(sent) == 1 and stream.closed
    assert stream.read_sizes == ([16 * 1024 + 1] if status in (400, 413) else [])


@pytest.mark.parametrize("truncated", [True, False])
def test_incomplete_or_unreadable_error_stream_cannot_trigger_a_rebuild(monkeypatch, truncated):
    class Broken(Stream):
        def read(self, size=-1):
            raise OSError(ECHO)

    stream = Stream(BODY) if truncated else Broken(BODY)
    reject(monkeypatch, stream=stream, headers={"Content-Length": str(len(BODY) + 1)})
    with pytest.raises(ModelClientError) as caught:
        OpenAICompatibleChatClient(profile(), token_counter=exact(40)).complete(MESSAGES, options=STANDARD)
    assert_clean(caught.value)
    assert stream.closed and caught.value.failure_reason == "http_status"


@pytest.mark.parametrize("prepare", [True, False])
def test_nonstandard_chat_never_inspects_error_body(monkeypatch, prepare):
    _, stream = reject(monkeypatch)
    client = OpenAICompatibleChatClient(profile(ContextAdmissionConfig()), token_counter=exact(40))
    options = replace(STANDARD, standard_admission=False)
    with pytest.raises(ModelClientError) as caught:
        if prepare:
            with client.prepare_request(MESSAGES, options=options).activate():
                client.complete(MESSAGES, options=options)
        else:
            client.complete(MESSAGES)
    assert_clean(caught.value)
    assert caught.value.failure_reason == "http_status" and caught.value.__cause__.code == 400
    assert stream.closed and not stream.read_sizes


def test_provider_refusal_keeps_call_and_usage_reservations_in_approved_trace(monkeypatch, tmp_path):
    sent, _ = reject(monkeypatch)
    config = RuntimeDebugConfig(output_root=tmp_path / "runs", archive_root=tmp_path / "archive",
                                trajectory="approved", max_model_calls=1, max_run_model_tokens=60)
    client = OpenAICompatibleChatClient(profile(), token_counter=exact(40))
    with RuntimeArtifactManager("p", config=config) as manager:
        with pytest.raises(ModelContextRefused) as caught:
            client.complete(MESSAGES, options=STANDARD)
        snapshot = manager.budget_snapshot()
        assert snapshot["model_calls"]["remaining"] == snapshot["model_tokens"]["remaining"] == 0
        assert snapshot["model_usage_unsettled"] == 1
        assert any(reason.startswith("model_usage/") for reason in manager.publication_pending())
        with pytest.raises(ModelCallBudgetExceeded):
            client.complete(MESSAGES, options=STANDARD)
    assert len(sent) == 1
    events = list(replay(manager.run_dir, run_id=manager.run_id, paper_id="p"))
    refusal, = [e for e in events if e["kind"] == "model.response"]
    assert refusal["code"] == "model.context_limit" and refusal["status"] == "FAILED"
    assert refusal["payload"]["context_refusal"] == caught.value.diagnostic
    assert not any(e["kind"] == "model.not_dispatched" for e in events)
    assert all(ECHO.encode() not in path.read_bytes() for path in tmp_path.rglob("*") if path.is_file())


def test_local_limit_is_still_an_undispatched_admission_failure(monkeypatch):
    sent, _ = reject(monkeypatch)
    client = OpenAICompatibleChatClient(profile(), token_counter=exact(81))
    with pytest.raises(ModelContextAdmissionError):
        client.complete(MESSAGES, options=STANDARD)
    assert not sent
