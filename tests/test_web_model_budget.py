"""Web run budget reserves before transport and never recycles unknown requests."""

from decimal import Decimal
from dataclasses import replace
from datetime import datetime, timezone
import io
import json

import pytest

from backend.env import (ChatMessage, ModelCallBudgetExceeded, ModelCallEvent, ModelCallOptions, ModelClientError,
                         ModelProfile, OpenAICompatibleChatClient,
                         reset_model_call_budget, reset_model_call_observer,
                         set_model_call_budget, set_model_call_observer)
from backend.env.model_client import ModelTraceError
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.services.model_budget import RunModelBudget


def test_shared_web_model_budget_stops_second_transport(tmp_path, monkeypatch):
    dispatches = []

    class Reply:
        status = 200
        headers = {}

        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return None

        def read(self):
            return json.dumps({"id": "reply", "choices": [{"message": {"content": "ok"}}],
                               "usage": {"prompt_tokens": 10, "completion_tokens": 2}}).encode()

    def urlopen(request, timeout):
        dispatches.append((request, timeout))
        return Reply()

    monkeypatch.setattr("urllib.request.urlopen", urlopen)
    profile = ModelProfile(alias="deepseek-flash", provider="openai_compatible",
                           model="deepseek-ai/DeepSeek-V4-Flash",
                           base_url="https://example.invalid/v1", api_key="test-only")
    client = OpenAICompatibleChatClient(profile)
    budget = RunModelBudget(tmp_path / "budget-ledger.json", cap_rmb=Decimal("1"), max_attempts=1)
    token = set_model_call_budget(budget)
    try:
        client.complete([ChatMessage(role="user", content="test")], options=ModelCallOptions(max_tokens=8))
        with pytest.raises(ModelCallBudgetExceeded):
            client.complete([ChatMessage(role="user", content="second")], options=ModelCallOptions(max_tokens=8))
    finally:
        reset_model_call_budget(token)
    assert len(dispatches) == 1
    ledger = json.loads((tmp_path / "budget-ledger.json").read_text())
    assert len(ledger["attempts"]) == 1
    assert ledger["attempts"][0]["status"] == "response_received"
    assert ledger["attempts"][0]["actual_bill_rmb"] is None
    assert ledger["reserved_total_rmb"] > 0


def test_failed_transport_keeps_unknown_charge_reserved(tmp_path, monkeypatch):
    calls = []

    def timeout(_request, *, timeout):
        calls.append(1)
        raise TimeoutError("test transport timeout")

    monkeypatch.setattr("urllib.request.urlopen", timeout)
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="deepseek-flash", provider="openai_compatible",
        model="deepseek-ai/DeepSeek-V4-Flash",
        base_url="https://example.invalid/v1", api_key="test-only"))
    budget = RunModelBudget(tmp_path / "budget-ledger.json", cap_rmb=Decimal("1"), max_attempts=1)
    token = set_model_call_budget(budget)
    try:
        with pytest.raises(Exception, match="模型传输超时"):
            client.complete([ChatMessage(role="user", content="test")], options=ModelCallOptions(max_tokens=8))
        with pytest.raises(ModelCallBudgetExceeded):
            client.complete([ChatMessage(role="user", content="retry")], options=ModelCallOptions(max_tokens=8))
    finally:
        reset_model_call_budget(token)
    ledger = json.loads((tmp_path / "budget-ledger.json").read_text())
    assert calls == [1]
    assert ledger["attempts"][0]["status"] == "failed_billing_unknown"
    assert ledger["attempts"][0]["actual_bill_rmb"] is None
    assert ledger["reserved_total_rmb"] > 0


def test_budget_resume_preserves_prior_unknown_attempt(tmp_path):
    path = tmp_path / "budget-ledger.json"
    path.write_text(json.dumps({
        "cap_rmb": 4.0, "max_attempts": 4, "reserved_total_rmb": 0.35817,
        "attempts": [{"attempt": 1, "reserved_rmb": 0.35817,
                      "status": "failed_billing_unknown", "actual_bill_rmb": None}],
    }))
    budget = RunModelBudget(path, cap_rmb=Decimal("4"), max_attempts=4, resume=True)
    assert budget._reserved == Decimal("0.35817")
    assert len(budget._attempts) == 1
    assert json.loads(path.read_text())["attempts"][0]["status"] == "failed_billing_unknown"
    with pytest.raises(ValueError, match="caps do not match"):
        RunModelBudget(path, cap_rmb=Decimal("5"), max_attempts=4, resume=True)
    with pytest.raises(FileExistsError):
        RunModelBudget(path, cap_rmb=Decimal("4"), max_attempts=4)


@pytest.mark.parametrize("token_field", ["max_tokens", "max_completion_tokens"])
def test_amount_only_budget_has_no_request_count_cap(tmp_path, token_field):
    budget = RunModelBudget(tmp_path / "budget-ledger.json",
                            cap_rmb=Decimal("1"), max_attempts=None)
    event = ModelCallEvent(
        alias="deepseek-flash", provider="openai_compatible",
        call_id="first", phase="START", model="deepseek-ai/DeepSeek-V4-Flash",
        started_at=datetime.now(timezone.utc), duration_ms=0, message_count=1,
        request_payload={"messages": [{"role": "user", "content": "x"}], token_field: 8},
    )
    for index in range(81):
        budget(replace(event, call_id=f"attempt-{index}"))
    with pytest.raises(ModelCallBudgetExceeded, match="budget exhausted"):
        budget(replace(event, call_id="over_amount",
                       request_payload={"messages": [], token_field: 1_000_000_000}))
    ledger = json.loads((tmp_path / "budget-ledger.json").read_text())
    assert ledger["max_attempts"] is None
    assert len(ledger["attempts"]) == 81


@pytest.fixture
def billed(tmp_path, monkeypatch):
    path = tmp_path / "budget-ledger.json"
    budget = RunModelBudget(path, cap_rmb=Decimal("1"), max_attempts=2)
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="deepseek-flash", model="deepseek-ai/DeepSeek-V4-Flash",
        base_url="https://example.invalid/v1", api_key="test-only", defaults={"max_tokens": 8}))
    calls = []
    reply = {"choices": [{"message": {"content": "ok"}}],
             "usage": {"prompt_tokens": 10, "completion_tokens": 2}}

    def send(request, **kwargs):
        calls.append(request.data)
        return io.BytesIO(json.dumps(reply).encode())

    monkeypatch.setattr("urllib.request.urlopen", send)
    token = set_model_call_budget(budget)
    try:
        yield client, path, calls, reply
    finally:
        reset_model_call_budget(token)


@pytest.mark.parametrize("debug", [True, False])
def test_runtime_count_denial_does_not_spend_web_reservation(billed, tmp_path, debug):
    client, path, calls, _ = billed
    manager = RuntimeArtifactManager("paper", config=RuntimeDebugConfig(
        enabled=debug, max_model_calls=1, output_root=tmp_path / "runs", archive_root=None))
    manager.activate()
    try:
        client.complete([ChatMessage("user", "accepted")])
        before = json.loads(path.read_text())
        with pytest.raises(ModelCallBudgetExceeded, match="model_call_budget_exhausted"):
            client.complete([ChatMessage("user", "denied")])
    finally:
        manager.deactivate()
    ledger = json.loads(path.read_text())
    assert len(calls) == len(ledger["attempts"]) == 1
    assert ledger["reserved_total_rmb"] == before["reserved_total_rmb"] > 0
    assert ledger["attempts"] == before["attempts"]
    assert ledger["attempts"][0]["usage_estimated_charge_rmb"] > 0
    assert ledger["not_dispatched"][0]["error_type"] == "ModelCallBudgetExceeded"
    # The Web dispatch cap and the runtime START cap are separate. A fresh runtime
    # under the same Web budget can still dispatch exactly one request.
    client.complete([ChatMessage("user", "accepted again")])
    with pytest.raises(ModelCallBudgetExceeded, match="run model budget exhausted"):
        client.complete([ChatMessage("user", "web cap")])
    assert len(calls) == 2
    resumed = RunModelBudget(path, cap_rmb=Decimal("1"), max_attempts=2, resume=True)
    assert len(resumed._attempts) == 2


@pytest.mark.parametrize("phase,dispatched", [
    ("START", False), ("TRANSPORT_INVOKED", False), ("RESPONSE_PARSED", True),
])
def test_trace_failure_releases_only_proven_undispatched_requests(billed, phase, dispatched):
    client, path, calls, _ = billed

    def fail(event):
        if event.phase == phase:
            raise OSError("trace unavailable")

    token = set_model_call_observer(fail)
    try:
        with pytest.raises(ModelTraceError):
            client.complete([ChatMessage("user", "probe")])
    finally:
        reset_model_call_observer(token)
    ledger = json.loads(path.read_text())
    assert len(calls) == len(ledger["attempts"]) == int(dispatched)
    if dispatched:
        assert ledger["reserved_total_rmb"] > 0
        assert ledger["attempts"][0]["usage_estimated_charge_rmb"] > 0
    else:
        assert ledger["reserved_total_rmb"] == 0
        assert len(ledger["not_dispatched"]) == 1


def test_invalid_response_keeps_usage_and_one_reservation(billed):
    client, path, calls, reply = billed
    reply["choices"] = []
    with pytest.raises(ModelClientError):
        client.complete([ChatMessage("user", "malformed")])
    ledger = json.loads(path.read_text())
    assert len(calls) == len(ledger["attempts"]) == 1
    attempt = ledger["attempts"][0]
    assert attempt["status"] == "failed_billing_unknown"
    assert attempt["actual_bill_rmb"] is None
    assert attempt["usage_estimated_charge_rmb"] > 0
    assert ledger["reserved_total_rmb"] == attempt["reserved_rmb"]


def test_credential_denial_is_known_before_transport(billed):
    client, path, calls, _ = billed
    missing = OpenAICompatibleChatClient(replace(client.profile, api_key=None))
    with pytest.raises(ModelClientError, match="API Key"):
        missing.complete([ChatMessage("user", "no credential")])
    ledger = json.loads(path.read_text())
    assert not calls and not ledger["attempts"] and ledger["reserved_total_rmb"] == 0
    assert ledger["not_dispatched"][0]["released_rmb"] > 0


def test_ledger_start_write_failure_blocks_dispatch_and_rolls_back(billed, monkeypatch):
    client, path, calls, _ = billed

    def fail(_budget):
        raise OSError("ledger unavailable")

    with monkeypatch.context() as patched:
        patched.setattr(RunModelBudget, "_write", fail)
        with pytest.raises(ModelTraceError, match="budget recording failed"):
            client.complete([ChatMessage("user", "not sent")])
    assert not calls and not json.loads(path.read_text())["attempts"]
    for _ in range(2):
        client.complete([ChatMessage("user", "retry")])
    assert len(calls) == 2


def test_ledger_failure_after_transport_cannot_be_retried_as_network(billed, monkeypatch):
    client, path, calls, _ = billed
    write = RunModelBudget._write

    def fail_after_dispatch(budget):
        if calls:
            raise OSError("ledger unavailable")
        write(budget)

    monkeypatch.setattr(RunModelBudget, "_write", fail_after_dispatch)
    with pytest.raises(ModelTraceError, match="budget recording failed"):
        client.complete([ChatMessage("user", "sent")])
    ledger = json.loads(path.read_text())
    assert len(calls) == len(ledger["attempts"]) == 1
    assert ledger["reserved_total_rmb"] > 0
