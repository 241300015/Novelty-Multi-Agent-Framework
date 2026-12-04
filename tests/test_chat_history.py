"""Offline T04. Never enable protected history on an unverified transport."""

import asyncio
from copy import deepcopy
from dataclasses import asdict, replace
from io import BytesIO
import json
from pathlib import Path
from urllib.error import HTTPError

import pytest
from pydantic import ValidationError

from backend.env import ChatMessage, ModelCallOptions, ModelProfile, OpenAICompatibleChatClient
from backend.env.chat_history import ChatHistory, HandoffRequired, check_request, preview_request
from backend.env.model_switch import ModelSwitchSession
from novelty_agent_framework.config import build_model_registry, load_application_config
from novelty_agent_framework.config.experiment import preflight_config
from novelty_agent_framework.core.standard_loop import (
    Completion, ContextBlocked, LoopLimits, Permit, Verified, run_standard,
)
from novelty_agent_framework.core.standard_status import StatusBar
from novelty_agent_framework.schemas import ResearcherToolObservation, StrictModel
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from standard_chat_fixture import count_tokens, with_chat


ROOT = Path(__file__).resolve().parents[1]
USER = {"role": "user", "content": "task"}
TOOL = {"role": "tool", "tool_call_id": "a", "content": "observation"}
CALL = {"id": "a", "type": "function", "function": {"name": "read", "arguments": "{  }"}}
VISIBLE = {"role": "assistant", "content": None, "tool_calls": [CALL]}
SIGNED = {"role": "assistant", "reasoning_details": [
    {"type": "opaque", "data": "Zg==", "signature": "synthetic-one"},
    {"signature": "synthetic-two", "type": "opaque", "data": "Yg=="},
], "content": None, "tool_calls": [{**CALL, "signature": "synthetic-call"}]}
DEPLOYMENT = ["fixture/chat", "revision-a", "template-a"]
INITIAL = {"model": "fixture", "tools": [{"name": "read"}], "messages": [USER]}


def started(rule, native, **kwargs):
    history = ChatHistory(rule, **kwargs)
    history.encode(DEPLOYMENT, INITIAL, [None])
    ref = history.bind(native, VISIBLE)
    return history, ref


def continuation():
    return {**INITIAL, "messages": [USER, VISIBLE, TOOL]}


def test_ordered_signed_blocks_are_memory_only_and_cannot_enter_transport():
    native = deepcopy(SIGNED)
    history, ref = started("signed", {**native, "server_diagnostic": "omit"})
    native["reasoning_details"].reverse()
    encoded = history.encode(DEPLOYMENT, continuation(), [None, ref, None])
    assert json.dumps(encoded["messages"][1]) == json.dumps(SIGNED)
    assert "synthetic" not in repr(history)
    assert "synthetic" not in json.dumps(asdict(ChatMessage("assistant", native_ref=ref)))
    with pytest.raises(TypeError, match="memory-only"):
        deepcopy(history)
    with pytest.raises(HandoffRequired, match="unverified_history_rule"):
        with history.activate():
            pytest.fail("private codec reached a transport")


@pytest.mark.parametrize("change,code", [
    ("prefix", "bound_prefix_changed"), ("args", "assistant_changed"),
    ("missing", "protected_history_removed"), ("reordered_tools", "deployment_or_options_changed"),
    ("options", "deployment_or_options_changed"), ("template", "deployment_or_options_changed"),
    ("expiry", "history_expired"), ("revoked", "history_revoked"),
])
def test_bound_history_stops_before_reencoding_on_change(change, code):
    history, ref = started("signed", SIGNED)
    request = deepcopy(continuation())
    refs = [None, ref, None]
    deployment = list(DEPLOYMENT)
    if change == "prefix":
        request["messages"][0]["content"] = "rewritten"
    elif change == "args":
        request["messages"][1]["tool_calls"][0]["function"]["arguments"] = "{}"
    elif change == "missing":
        request["messages"], refs = [USER], [None]
    elif change == "reordered_tools":
        request["tools"].insert(0, {"name": "other"})
    elif change == "options":
        request["reasoning_effort"] = "changed"
    elif change == "template":
        deployment[-1] = "template-b"
    elif change == "expiry":
        history.expires_at = 0
    else:
        history.revoke()
    with pytest.raises(HandoffRequired, match=code):
        history.encode(deployment, request, refs)


def test_required_fields_cannot_be_synthesized_or_replaced_by_a_summary():
    for rule, native, code in [
        ("signed", {**SIGNED, "reasoning_details": [{"type": "summary"}]}, "missing_signature"),
        ("reasoning_content", {**VISIBLE, "reasoning_content": ""}, "missing_continuation"),
        ("public", SIGNED, "unsupported_protected_state"),
        ("public", {**VISIBLE, "content": "rewritten"}, "assistant_changed"),
    ]:
        with pytest.raises(HandoffRequired, match=code):
            started(rule, native)


@pytest.mark.parametrize("until_user", [False, True])
def test_runtime_user_feedback_obeys_the_actual_user_history_boundary(until_user):
    native = {**VISIBLE, "reasoning_content": "synthetic-a"}
    history, ref = started("reasoning_content", native, until_user=until_user)
    request = continuation()
    request["messages"].append({"role": "user", "content": "runtime verification feedback"})
    encoded = history.encode(DEPLOYMENT, request, [None, ref, None, None])
    assert ("reasoning_content" in encoded["messages"][1]) is not until_user
    plain = {"role": "assistant", "content": "answer"}
    second = history.bind({**plain, "reasoning_content": "synthetic-b"}, plain)
    request["messages"].extend([plain, {"role": "user", "content": "follow-up"}])
    encoded = history.encode(DEPLOYMENT, request, [None, ref, None, None, second, None])
    assert ("reasoning_content" in encoded["messages"][1]) is not until_user
    assert ("reasoning_content" in encoded["messages"][-2]) is not until_user


class Args(StrictModel):
    pass


class Read:
    name = description = "read"
    args_schema = Args

    def __init__(self):
        self.count = 0

    async def ainvoke(self, arguments, *, scope):
        self.count += 1
        return ResearcherToolObservation(tool_name="read", succeeded=True)


def response(message, *, model="fixture", fingerprint="build"):
    reason = "tool_calls" if message.get("tool_calls") else "stop"
    return BytesIO(json.dumps({"model": model, "system_fingerprint": fingerprint,
             "choices": [{"message": message, "finish_reason": reason}]}).encode())


def exercise(monkeypatch, steps, *, switch=False, chat=None, **kwargs):
    wire, events = [], []
    replies = iter(steps)

    def send(request, **kw):
        wire.append(json.loads(request.data))
        item = next(replies)
        if isinstance(item, Exception):
            raise item
        return item

    monkeypatch.setattr("urllib.request.urlopen", send)
    profile = with_chat(ModelProfile(alias="fixture", model="fixture", api_key="synthetic",
        supported_params=frozenset({"reasoning_effort", "thinking", "model"}),
        defaults={"max_tokens": 128}, base_url="https://fixture.invalid/v1"))
    if chat is not None:
        profile = replace(profile, chat={**profile.chat, **chat} if chat else None)
    client = OpenAICompatibleChatClient(profile, token_counter=count_tokens,
        fallback_profiles=(replace(profile, alias="other", model="other"),) if switch else (),
        switch_session=ModelSwitchSession(approve=lambda *_: pytest.fail("unexpected model switch")))
    reader = Read()
    values = dict(client=client, registry=ResearcherToolRegistry([reader]), messages=[ChatMessage("user", "task")],
                  scope="fixture", limits=LoopLimits(4, 4), authorize=lambda *a: Permit(),
                  verify_result=lambda *a: Verified(), verify_completion=lambda s, d: Completion(d),
                  record=lambda kind, payload: events.append((kind, payload)))
    result = asyncio.run(run_standard(**{**values, **kwargs}))
    return result, wire, events, reader.count


def test_public_chat_two_rounds_with_null_content_and_real_followup(monkeypatch):
    a = {**VISIBLE, "reasoning_content": "synthetic-private", "tool_calls": [{**CALL, "index": 0}]}
    b = {**VISIBLE, "tool_calls": [{**CALL, "id": "b"}]}

    def followup(state):
        if len(state.records) == 2:
            return ChatMessage("user", "real follow-up")

    result, wire, _, count = exercise(monkeypatch, [
        response(a), response(b), response({"role": "assistant", "content": '{"ok":true}'}),
    ], user_followup=followup)
    assert result.status == "completed" and len(wire) == 3 and count == 2
    assert result.state.records[0].call.index == 0
    assert "synthetic-private" not in json.dumps(wire)
    assert wire[1]["messages"][1] == VISIBLE
    assert wire[2]["messages"][:3] == wire[1]["messages"]
    assert [m["role"] for m in wire[2]["messages"]] == [
        "user", "assistant", "tool", "assistant", "tool", "user",
    ]
    assert all("native_ref" not in str(request) for request in wire)
    assert result.state.messages[-2] == ChatMessage("user", "real follow-up")


@pytest.mark.parametrize("fault", ["switch", "rejected", "revision", "projection", "signed"])
def test_live_boundary_hands_off_without_retry_or_cross_model_dispatch(monkeypatch, fault):
    async def project(state, messages, *_):
        if fault == "projection" and state.records:
            messages = list(messages)
            messages[1] = replace(messages[1], content="changed")
        return messages

    first = response(SIGNED if fault == "signed" else VISIBLE)
    second = (response({"role": "assistant", "content": "{}"}, fingerprint="new-build")
              if fault == "revision" else HTTPError("", 503 if fault == "switch" else 400, "", {}, BytesIO()))
    result, wire, events, count = exercise(monkeypatch, [first, second], switch=fault == "switch",
                                           prepare_request=project)
    assert result.reason == "handoff_required" and result.value is None
    assert len(wire) == (1 if fault in {"signed", "projection"} else 2)
    assert {request["model"] for request in wire} == {"fixture"}
    assert count == int(fault != "signed")
    assert any(kind == "history.handoff" for kind, _ in events)
    assert "synthetic-one" not in str(events)


def test_final_admission_block_does_not_reserve_or_send_a_decision(monkeypatch):
    async def refuse(*args):
        raise ContextBlocked("context_unavailable")

    result, wire, _, _ = exercise(monkeypatch, [], prepare_request=refuse)
    assert result.reason == "context_unavailable" and not wire and result.state.turns_used == 0


def test_preview_checks_history_before_counting_without_binding_unsent_options():
    history = ChatHistory()
    profile = with_chat(ModelProfile(alias="fixture", model="fixture"))
    messages = [ChatMessage("user", "task")]
    with history.activate():
        preview_request(profile, messages, {**INITIAL, "temperature": 0.1})
        with pytest.raises(HandoffRequired, match="missing_request_binding"):
            history.bind(VISIBLE, VISIBLE)
        check_request(profile, messages, INITIAL)
        ref = history.bind(VISIBLE, VISIBLE)
        sent = [*messages, ChatMessage("assistant", None, native_ref=ref)]
        payload = {**INITIAL, "messages": [USER, VISIBLE]}
        with pytest.raises(HandoffRequired, match="deployment_or_options_changed"):
            preview_request(profile, sent, {**payload, "temperature": 0.1})
        with pytest.raises(HandoffRequired, match="assistant_changed"):
            preview_request(profile, sent, {**payload, "messages": [USER, dict(VISIBLE, content="changed")]})
        preview_request(profile, sent, payload)
        with pytest.raises(HandoffRequired, match="missing_request_binding"):
            history.bind(VISIBLE, VISIBLE)
    with pytest.raises(HandoffRequired, match="detached_history"):
        preview_request(profile, sent, payload)


def test_only_tested_public_profiles_have_a_deployment_record(monkeypatch):
    for name in ("local-dev-4b", "openai-gpt6-luna"):
        config = load_application_config(profile_path=ROOT / f"config/profiles/{name}.json", environ={},
            overrides={"researcher": {"execution_mode": "standard"}})
        alias = config.researcher.model.alias
        target = config.models[alias]
        monkeypatch.setenv(target.api_key_env, "fixture")
        chat = target.capabilities.chat
        assert chat.history_rule == "public" and chat.multi_call and chat.user_followup
        assert chat.interleaved is None and chat.context_edit is None
        assert chat.status_replace is None
        if chat.allows_prefix_rewrite:
            assert (ROOT / chat.prefix_rewrite_source).is_file()
        assert (ROOT / chat.source).is_file()
        assert build_model_registry(config).client_for(alias).profile.chat == chat.model_dump()
        with pytest.raises(ValidationError):
            type(chat).model_validate({**chat.model_dump(), "history_rule": "signed"})
        target.model = "unverified-version"
        assert any(i["code"] == "chat_deployment_mismatch" for i in preflight_config(config, environ={}))

    config = load_application_config(profile_path=ROOT / "config/profiles/local-dev-9b.json", environ={})
    assert config.models[config.researcher.model.alias].capabilities.chat is None
    assert not any(i["code"] == "chat_evidence_unknown" for i in preflight_config(config, environ={}))
    config = load_application_config(profile_path=ROOT / "config/profiles/local-dev-9b.json",
        environ={}, overrides={"researcher": {"execution_mode": "standard"}})
    issues = preflight_config(config, environ={})
    assert any(i["code"] == "chat_evidence_unknown" and i["severity"] == "error" for i in issues)


def test_public_wire_resume_rebinds_the_original_request_and_detects_changed_options(monkeypatch):

    states = []
    _, wire, _, _ = exercise(monkeypatch, [response(VISIBLE), response({"content": "{}"})],
                              at_boundary=states.append)
    saved, = states
    assert saved.history_binding and all(m.native_ref is None for m in saved.messages)
    result, resumed, _, count = exercise(monkeypatch, [response({"content": "{}"})], resume_state=saved)
    assert result.status == "completed" and resumed == wire[1:] and count == 0
    result, sent, _, _ = exercise(monkeypatch, [], resume_state=saved,
                                   options=ModelCallOptions(temperature=0.1))
    assert result.reason == "handoff_required" and not sent


def test_profile_authorization_checks_each_response_and_actual_model_options(monkeypatch):
    chat = {"multi_call": False}
    for first in (
        response(VISIBLE, model="unverified"),
        response({**VISIBLE, "tool_calls": [CALL, {**CALL, "id": "b"}]}),
    ):
        result, wire, _, count = exercise(monkeypatch, [first], chat=chat)
        assert result.reason == "handoff_required" and len(wire) == 1 and count == 0
        assert all(r.view["status"] == "denied" for r in result.state.records)
    result, wire, _, _ = exercise(monkeypatch, [], chat={**chat, "endpoint": "https://other.invalid"})
    assert result.reason == "handoff_required" and not wire


@pytest.mark.parametrize("chat", [{}, {"source": " "}, {"tested_on": "2026-02-30"},
                                  {"history_rule": "signed"}, {"multi_call": 1}])
def test_missing_or_invalid_wire_deployment_blocks_before_transport(monkeypatch, chat):
    result, wire, events, count = exercise(monkeypatch, [], chat=chat)
    assert result.reason == "handoff_required" and not wire and count == 0
    assert ("history.handoff", {"reason": "chat_evidence_unknown"}) in events


@pytest.mark.parametrize("extra", [{"reasoning_effort": "high"}, {"thinking": "enabled"},
                                   {"model": "different"}])
def test_check_the_effective_payload_before_transport(monkeypatch, extra):
    result, wire, _, _ = exercise(monkeypatch, [], options=ModelCallOptions(extra_body=extra))
    assert result.reason == "handoff_required" and not wire


@pytest.mark.parametrize("chat", [
    {"status_replace": None}, {"legal_status_slot": "tool_tail"}, {"legal_status_slot": None},
    {"user_followup": False}, {"user_followup": None},
])
def test_runtime_rechecks_status_permission_even_when_preflight_was_skipped(monkeypatch, chat):
    bar = StatusBar("replace", allow_replace=True, objective_ref="point", invocation_id="i")
    result, wire, events, _ = exercise(monkeypatch, [], chat=chat, status=bar)
    assert result.reason == "handoff_required" and not wire
    assert ("history.handoff", {"reason": "status_placement_unverified"}) in events


@pytest.mark.parametrize("support", [None, False])
def test_runtime_user_repair_requires_deployment_evidence(monkeypatch, support):
    result, wire, events, _ = exercise(
        monkeypatch, [response({"role": "assistant", "content": "```json\n{}\n```"})],
        chat={"user_followup": support},
    )
    assert result.reason == "handoff_required" and len(wire) == 1
    assert ("history.handoff", {"reason": "user_boundary_unverified"}) in events
    assert ("completion.feedback", {
        "origin": "runtime", "source": "completion_verifier", "role": "user",
    }) in events
    assert all(kind != "input.amendment" for kind, _ in events)


def test_verified_status_replace_removes_only_the_old_snapshot_from_runtime_feedback(monkeypatch):
    bar = StatusBar("replace", allow_replace=True, objective_ref="point", invocation_id="i")
    result, wire, _, count = exercise(monkeypatch, [
        response({"role": "assistant", "content": "invalid"}),
        response(VISIBLE),
        response({"role": "assistant", "content": "{}"}),
    ], status=bar)
    assert result.status == "completed" and count == 1
    correction = json.loads(wire[1]["messages"][-1]["content"])
    assert correction.pop("agent_status")["seq"] == 2
    final = wire[2]["messages"]
    assert [m["role"] for m in final] == ["user", "assistant", "user", "assistant", "tool", "user"]
    assert final[1]["content"] == "invalid"
    assert json.loads(final[2]["content"]) == correction
    assert json.loads(final[-1]["content"])["agent_status"]["seq"] == 3


@pytest.mark.parametrize("check", [preview_request, check_request])
def test_final_wire_cannot_insert_a_late_system_even_when_followup_is_supported(check):
    profile = with_chat(ModelProfile(alias="fixture", model="fixture", api_key="synthetic"))
    messages = [ChatMessage("user", "task"), ChatMessage("user", "correction")]
    payload = {**INITIAL, "messages": [USER, {"role": "system", "content": "correction"}]}
    with ChatHistory().activate(), pytest.raises(HandoffRequired, match="late_system_unsupported"):
        check(profile, messages, payload)


def test_projecting_away_every_group_cannot_hide_an_unverified_user_boundary(monkeypatch):
    result, wire, _, count = exercise(monkeypatch, [response(VISIBLE)], chat={"user_followup": None},
        user_followup=lambda state: ChatMessage("user", "new scope") if state.records else None,
        prepare_next=lambda state: (state.messages[-1],))
    assert result.reason == "handoff_required" and len(wire) == count == 1


@pytest.mark.parametrize("name", ["local-dev-4b", "openai-gpt6-luna"])
def test_chat_status_requires_evidence_for_the_specific_placement(name):
    config = load_application_config(profile_path=ROOT / f"config/profiles/{name}.json", environ={},
        overrides={"researcher": {"execution_mode": "standard", "standard": {"status_mode": "append"}}})
    chat = config.models[config.researcher.model.alias].capabilities.chat
    assert chat.user_followup is True and chat.status_replace is None
    assert chat.legal_status_slot == ("user" if name == "openai-gpt6-luna" else None)
    codes = {i["code"] for i in preflight_config(config, environ={})}
    assert ("chat_status_unverified" in codes) == (name == "local-dev-4b")

    # Synthetic evidence below tests the policy independently of the shipped profiles.
    chat.legal_status_slot = "tool_tail"
    assert "chat_status_unverified" in {i["code"] for i in preflight_config(config, environ={})}
    chat.legal_status_slot = "user"
    chat.user_followup = None
    assert "chat_status_unverified" in {i["code"] for i in preflight_config(config, environ={})}
    chat.user_followup = True
    config.researcher.standard.allow_status_replace = True
    config.researcher.standard.status_mode = "replace"
    assert "chat_status_unverified" in {i["code"] for i in preflight_config(config, environ={})}
    chat.status_replace = True
    codes = {i["code"] for i in preflight_config(config, environ={})}
    assert ("chat_status_unverified" in codes) == (name == "local-dev-4b")


@pytest.mark.parametrize("evidence", [
    {"prefix_bound": None}, {"prefix_bound": True}, {"prefix_rewrite_source": None},
])
@pytest.mark.parametrize("change", ["rewrite", "drop"])
def test_unverified_prefix_rejects_changed_or_removed_sent_groups(monkeypatch, evidence, change):
    def project(state):
        if len(state.records) < 2:
            return state.messages
        if change == "drop":
            return (state.messages[0], *state.messages[3:])
        messages = list(state.messages)
        messages[2] = replace(messages[2], content="changed tool result")
        return messages

    second = {**VISIBLE, "tool_calls": [{**CALL, "id": "b"}]}
    result, sent, _, count = exercise(monkeypatch, [response(VISIBLE), response(second)],
                                      chat=evidence, prepare_next=project)
    assert result.reason == "handoff_required" and len(sent) == count == 2


def test_append_only_allows_unchanged_public_checkpoint_and_blocks_status_replacement(monkeypatch):
    evidence = {"prefix_bound": None, "prefix_rewrite_source": None}
    saved = []
    result, wire, _, _ = exercise(monkeypatch, [response(VISIBLE), response({"content": "{}"})],
                                   chat=evidence, at_boundary=saved.append)
    assert result.status == "completed"
    result, resumed, _, _ = exercise(monkeypatch, [response({"content": "{}"})],
                                      chat=evidence, resume_state=saved[0])
    assert result.status == "completed" and resumed == wire[1:]
    bar = StatusBar("replace", allow_replace=True, objective_ref="point", invocation_id="i")
    result, sent, _, _ = exercise(monkeypatch, [], chat=evidence, status=bar)
    assert result.reason == "handoff_required" and not sent


def test_gpt_public_prefix_rewrite_and_append_do_not_enable_status_replacement():
    config = load_application_config(profile_path=ROOT / "config/profiles/openai-gpt6-luna.json", environ={},
                                     agent_profile_path=ROOT / "config/profiles/agent-compression.json")
    chat = config.models[config.researcher.model.alias].capabilities.chat
    assert chat.allows_prefix_rewrite and chat.legal_status_slot == "user" and chat.status_replace is None
    assert not config.researcher.standard.allow_status_replace
    assert "chat_prefix_preserved" not in {i["code"] for i in preflight_config(config, environ={})}
    chat.prefix_rewrite_source = None
    assert not chat.allows_prefix_rewrite
    assert "chat_prefix_preserved" in {i["code"] for i in preflight_config(config, environ={})}


def test_shipped_deployment_preserves_sent_prefix_and_warns_on_compression():
    name = "local-dev-4b"
    config = load_application_config(profile_path=ROOT / f"config/profiles/{name}.json", environ={},
                                     agent_profile_path=ROOT / "config/profiles/agent-compression.json")
    chat = config.models[config.researcher.model.alias].capabilities.chat
    assert not chat.allows_prefix_rewrite
    assert "chat_prefix_preserved" in {i["code"] for i in preflight_config(config, environ={})}
    standard = config.researcher.standard
    standard.compression = standard.compression.model_copy(update={"enabled": False})
    standard.allow_status_replace = True
    standard.status_mode = "replace"
    chat.legal_status_slot = "user"  # Synthetic support to isolate the prefix checks below.
    chat.status_replace = True
    assert "chat_status_unverified" in {i["code"] for i in preflight_config(config, environ={})}
    chat.prefix_bound = False
    assert not chat.allows_prefix_rewrite
    chat.prefix_rewrite_source = "tests/test_standard_compression.py (synthetic)"
    assert chat.allows_prefix_rewrite
    assert "chat_status_unverified" not in {i["code"] for i in preflight_config(config, environ={})}
    standard.status_mode = "off"
    standard.compression = standard.compression.model_copy(update={"enabled": True})
    assert "chat_prefix_preserved" not in {i["code"] for i in preflight_config(config, environ={})}
