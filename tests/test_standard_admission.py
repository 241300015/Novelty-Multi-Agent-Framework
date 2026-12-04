"""A real Chat adapter with synthetic transport exercises the mandatory standard gate."""
from dataclasses import replace
import json

import pytest

from backend.env import (
    ChatMessage, ContextAdmissionConfig, ImageContentPart, ModelCallOptions,
    ModelContextAdmissionError, ModelProfile, ModelRegistry, OpenAICompatibleChatClient,
    reset_model_call_observer, set_model_call_observer,
)
from backend.env.chat_history import ChatHistory, HandoffRequired
from novelty_agent_framework.config.schemas import ContextAdmissionSettings
from standard_chat_fixture import with_chat
from test_context_admission import Response, chat_response


BOUND = {"source": "synthetic project assumption", "error_upper_bound_tokens": 18, "margin_tokens": 10}
STANDARD = ModelCallOptions(max_tokens=32, standard_admission=True)
TEXT = [ChatMessage("user", "纯文本")]


def deployment(*, estimate=BOUND, mode="off", window=4096, **kwargs):
    config = ContextAdmissionConfig(mode=mode, on_unavailable="allow", hosted_text_estimate=estimate)
    return with_chat(ModelProfile(alias="fixture", model="fixture", api_key="fixture", context_window=window,
                                  context_admission=config, **kwargs))


def test_optional_estimate_omits_empty_legacy_defaults_and_requires_error_provenance():
    assert "hosted_text_estimate" not in ContextAdmissionSettings().model_dump(mode="json")
    for field, invalid in [("source", " "), ("margin_tokens", 0), ("error_upper_bound_tokens", -1)]:
        bad = {**BOUND, field: invalid}
        with pytest.raises(ValueError):
            ContextAdmissionSettings(hosted_text_estimate=bad)
        with pytest.raises(ValueError):
            deployment(estimate=bad)


@pytest.mark.parametrize("mode", ["off", "observe"])
def test_standard_requires_measurable_body_even_without_compression(monkeypatch, mode):
    calls = []
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: calls.append(a) or Response(chat_response()))
    client = OpenAICompatibleChatClient(deployment(estimate=None, mode=mode))
    with pytest.raises(ModelContextAdmissionError, match="no_exact_token_counter"):
        client.complete(TEXT, options=STANDARD)
    with ChatHistory().activate(), pytest.raises(ModelContextAdmissionError, match="no_exact_token_counter"):
        client.complete(TEXT, options=replace(STANDARD, standard_admission=False))
    assert not calls
    client.complete(TEXT, options=replace(STANDARD, standard_admission=False))
    assert len(calls) == 1


def test_estimate_is_explicit_and_bound_plus_margin_sets_exact_rejection_boundary():
    prepared = OpenAICompatibleChatClient(deployment()).prepare_request(TEXT, options=STANDARD)
    result = prepared.admission
    assert result["measurement"] == "estimate" and not result["exact"]
    size = len(json.dumps(prepared._payload, ensure_ascii=False).encode())
    assert result["estimate_input_tokens"] == size and result["input_upper_bound"] == size + 18
    required = size + 18 + 10 + 32
    for window, decision in [(required, "allow"), (required - 1, "reject")]:
        client = OpenAICompatibleChatClient(deployment(window=window))
        assert client.prepare_request(TEXT, options=STANDARD).admission["decision"] == decision


def test_estimate_refuses_images_remote_state_and_missing_output(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected transport"))
    client = OpenAICompatibleChatClient(deployment(supported_params=frozenset({"previous_response_id"})))
    for messages, options in [
        ([ChatMessage("user", [ImageContentPart("data:image/png;base64,AA==")])], STANDARD),
        (TEXT, replace(STANDARD, extra_body={"previous_response_id": "foreign"})),
        (TEXT, replace(STANDARD, max_tokens=None)),
    ]:
        with pytest.raises(ModelContextAdmissionError):
            client.complete(messages, options=options)


def test_estimate_calibration_tracks_worst_error_and_trips_across_aliases(monkeypatch):
    calls, events = [], []
    def transport(request, **kwargs):
        calls.append(request)
        actual = len(request.data) + [3, -8, 19][len(calls) - 1]
        return Response(chat_response(actual))

    monkeypatch.setattr("urllib.request.urlopen", transport)
    registry = ModelRegistry({"first": deployment(), "other": replace(deployment(), alias="other")})
    client, other = registry.client_for("first"), registry.client_for("other")
    token = set_model_call_observer(events.append)
    try:
        client.complete(TEXT, options=STANDARD)
        other.complete(TEXT, options=STANDARD)
        with pytest.raises(ModelContextAdmissionError, match="estimate_bound_exceeded"):
            client.complete(TEXT, options=STANDARD)
        assert not client.continuation_allowed and not other.continuation_allowed
        with pytest.raises(ModelContextAdmissionError, match="prior_estimate_bound_exceeded"):
            other.complete(TEXT, options=STANDARD)
    finally:
        reset_model_call_observer(token)
    assert len(calls) == 3
    checks = [e.details for e in events if e.phase == "CONTEXT_MEASUREMENT_VERIFIED"]
    assert [c["worst_actual_minus_estimate"] for c in checks] == [3, 3, 19]
    assert [c["worst_absolute_error"] for c in checks] == [3, 8, 19]
    assert checks[-1]["status"] == "upper_bound_exceeded"


def test_foreign_history_or_deployment_refused_before_even_a_tokenizer_probe():
    client = OpenAICompatibleChatClient(deployment(), token_counter=lambda _: pytest.fail("unexpected probe"))
    with pytest.raises(HandoffRequired):
        client.prepare_request([ChatMessage("assistant", "foreign", native_ref="old")], options=STANDARD)
    client.profile = replace(client.profile, model="changed")
    with ChatHistory().activate(), pytest.raises(HandoffRequired):
        client.prepare_request(TEXT, options=STANDARD)


@pytest.mark.parametrize("phase", ["START", "CONTEXT_ADMISSION", "commit"])
def test_observer_cannot_drift_a_counted_request_before_send(monkeypatch, phase):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected send"))
    client = OpenAICompatibleChatClient(deployment())
    seen = []

    def record(event):
        if event.phase == "START":
            seen.append(event.request_payload)
        if event.phase == phase:
            seen[-1]["messages"][0]["content"] = "changed"

    token = set_model_call_observer(record)
    try:
        with pytest.raises(ModelContextAdmissionError, match="PREPARATION_CHANGED"):
            if phase == "commit":
                prepared = client.prepare_request(TEXT, options=STANDARD)
                prepared = replace(prepared, on_admitted=lambda _: seen[-1].clear())
                with prepared.activate():
                    client.complete(TEXT, options=STANDARD)
            else:
                client.complete(TEXT, options=STANDARD)
    finally:
        reset_model_call_observer(token)
