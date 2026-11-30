"""Offline regression coverage for the experiment dispatch ledger."""

import asyncio
import gzip
import io
import json
import threading
from urllib.error import HTTPError

import pytest

from backend.env.model_client import (
    ChatMessage,
    ModelCallBudgetExceeded,
    ModelCallOptions,
    ModelProfile,
    ModelTraceError,
    OpenAICompatibleChatClient,
    reset_model_call_observer,
    set_model_call_observer,
)
from scripts.formal_revalidation import ledger


_RESPONSE = {
    "id": "private-response-id",
    "model": "gpt-6-luna",
    "service_tier": "default",
    "choices": [{"message": {"content": "private completion"}}],
    "usage": {
        "prompt_tokens": 100,
        "prompt_tokens_details": {"cached_tokens": 30, "cache_write_tokens": 10},
        "completion_tokens": 20,
        "completion_tokens_details": {"reasoning_tokens": 6},
    },
}


def _client(*, model="gpt-6-luna", base_url="https://api.openai.com/v1"):
    return OpenAICompatibleChatClient(
        ModelProfile("formal-test", model, base_url, api_key="fake-credential"),
    )


def _messages():
    return [ChatMessage(role="user", content="private message")]


class _FakeResponse(io.BytesIO):
    status = 200
    headers = {"x-request-id": "private-provider-id"}


def _response(payload):
    return _FakeResponse(json.dumps(payload).encode())


def _export(tmp_path):
    summary = ledger.publish(private_root=tmp_path / "private", public_dir=tmp_path / "public")
    text = (tmp_path / "public" / "calls.jsonl").read_text()
    assert "private message" not in text
    assert "private completion" not in text
    assert "private-provider-id" not in text
    assert "private-response-id" not in text
    assert "fake-credential" not in text
    rows = [json.loads(line) for line in text.splitlines()]
    return summary, rows


def test_lifecycle_limits_retries_and_known_cost(tmp_path, monkeypatch):
    attempts = []

    def transport(request, *, timeout):
        attempts.append(request.data)
        if len(attempts) == 1:
            raise HTTPError(request.full_url, 502, "private failure", {}, io.BytesIO(b"error"))
        return _response(_RESPONSE)

    monkeypatch.setattr("urllib.request.urlopen", transport)
    client = _client()
    budget_kwargs = dict(experiment_phase="P2", model="gpt-6-luna", max_calls=2,
                         private_root=tmp_path / "private")
    with ledger.run_budget("run", nominal_cells=["DSGNN.FB4.16.r1"], **budget_kwargs):
        with ledger.phase("researcher"):
            with pytest.raises(Exception, match="502"):
                client.complete(_messages())
            client.complete(_messages())
            with pytest.raises(ModelCallBudgetExceeded):
                client.complete(_messages())
    with pytest.raises(ledger.LedgerBoundaryError, match="only be used once"):
        with ledger.run_budget("run", **budget_kwargs):
            pytest.fail("duplicate physical runs may not dispatch")

    summary, (unknown, known, blocked) = _export(tmp_path)
    assert len(attempts) == 2
    assert unknown["transport_invoked"] and unknown["usage_estimated_charge"] is None
    assert known["retry_of"] == unknown["call_id"]
    assert known["phase"] == "researcher"
    assert known["reasoning_tokens"] == 6
    assert known["usage_estimated_charge"] == pytest.approx(0.00001755)
    assert known["actual_bill"] is None
    assert blocked["failure_reason"] == "call_limit_reached"
    assert not blocked["transport_invoked"]
    assert summary["total"]["unknown_or_incomplete_usage"] == 1
    assert summary["runs"][0]["unused_call_admissions"] == 0
    assert not summary["private_archive"]["missing_or_invalid_sha256"]
    archive = tmp_path / "private" / "raw" / f'{known["request_sha256"]}.json.gz'
    assert gzip.decompress(archive.read_bytes()) == attempts[1]


def test_endpoint_and_trace_failure_are_not_dispatches(tmp_path, monkeypatch):
    def transport(*args, **kwargs):
        pytest.fail("an invalid endpoint or trace failure may not reach transport")

    def observer(event):
        if event.phase == "TRANSPORT_INVOKED":
            raise OSError("fake trace writer failure")

    monkeypatch.setattr("urllib.request.urlopen", transport)
    with ledger.run_budget("trace", experiment_phase="P1", model="gpt-6-luna",
                           max_calls=10, private_root=tmp_path / "private"):
        with pytest.raises(ledger.LedgerBoundaryError, match="model/endpoint"):
            _client(base_url="https://example.invalid/v1").complete(_messages())
        token = set_model_call_observer(observer)
        try:
            with pytest.raises(ModelTraceError):
                _client().complete(_messages())
        finally:
            reset_model_call_observer(token)
    summary, (wrong_endpoint, failed_trace) = _export(tmp_path)
    assert summary["total"]["real_dispatches"] == 0
    assert wrong_endpoint["failure_reason"] == "model_or_endpoint_mismatch"
    assert failed_trace["failure_reason"] == "ModelTraceError"
    assert failed_trace["usage_state"] == "not_dispatched"


def test_cancelled_local_transport_can_reconcile_late_usage(tmp_path, monkeypatch):
    transport_entered = threading.Event()
    response_ready = threading.Event()
    response_recorded = threading.Event()

    def transport(*args, **kwargs):
        transport_entered.set()
        assert response_ready.wait(2)
        return _response(dict(_RESPONSE, model="qwen-test:local"))

    def observer(event):
        if event.phase == "COMPLETE" and event.response is not None:
            response_recorded.set()

    async def cancel_in_flight():
        client = _client(model="qwen-test:local", base_url="http://127.0.0.1:11434/v1")
        task = asyncio.create_task(client.acomplete(_messages()))
        assert await asyncio.to_thread(transport_entered.wait, 2)
        task.cancel()
        with pytest.raises(asyncio.CancelledError):
            await task

    monkeypatch.setattr("urllib.request.urlopen", transport)
    token = set_model_call_observer(observer)
    try:
        with ledger.run_budget("local", experiment_phase="P3", model="qwen-test:local",
                               max_calls=4, expected_endpoint="http://127.0.0.1:11434/v1",
                               private_root=tmp_path / "private"):
            asyncio.run(cancel_in_flight())
        _, (pending,) = _export(tmp_path)
        assert pending["outcome"] == "cancelled"
        assert pending["usage_state"] == "unknown"
        response_ready.set()
        assert response_recorded.wait(2)
    finally:
        reset_model_call_observer(token)
        response_ready.set()

    summary, (late,) = _export(tmp_path)
    assert late["outcome"] == "late_response"
    assert late["usage_state"] == "reported"
    assert late["pricing_basis"] == "local_compute_unpriced"
    assert late["usage_estimated_charge"] is None
    assert summary["total"]["late_responses"] == 1
    assert summary["total"]["paid_dispatches_without_usage_estimate"] == 0


def test_local_named_tool_choice_is_refused_before_transport(tmp_path, monkeypatch):
    def transport(*args, **kwargs):
        pytest.fail("the local server cannot enforce a named tool choice")

    monkeypatch.setattr("urllib.request.urlopen", transport)
    endpoint = "http://127.0.0.1:11434/v1"
    client = _client(model="qwen-test:local", base_url=endpoint)
    tool_choice = {"type": "function", "function": {"name": "reader"}}
    with ledger.run_budget("local", experiment_phase="P3", model="qwen-test:local",
                           max_calls=4, expected_endpoint=endpoint,
                           private_root=tmp_path / "private"):
        with pytest.raises(ledger.LedgerBoundaryError, match="cannot enforce"):
            client.complete(_messages(), options=ModelCallOptions(tool_choice=tool_choice))

    summary, (blocked,) = _export(tmp_path)
    assert summary["total"]["real_dispatches"] == 0
    assert not blocked["admitted"]
    assert blocked["failure_reason"] == "p3_unsupported_tool_choice"
