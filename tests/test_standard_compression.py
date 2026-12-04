"""Offline checks for exact prepared requests, scope and atomic view changes."""
from __future__ import annotations

import asyncio
from dataclasses import replace
from types import SimpleNamespace
import json

import pytest

from backend.env import (
    ChatMessage, ContextAdmissionConfig, ContextTokenMeasurement, ImageContentPart, ModelCallOptions,
    ModelContextAdmissionError, ModelToolCall, OpenAICompatibleChatClient, ToolDefinition,
)
from novelty_agent_framework.config.context_options import CompressionOptions
from novelty_agent_framework.core.context_archive import ArchiveReader
from novelty_agent_framework.core.context_projection_standard import closed_groups, ingress
from novelty_agent_framework.core.context_views import restore_view
from novelty_agent_framework.core.runtime_messages import status_message
from novelty_agent_framework.core.standard_compression import Compressor, build_archive, build_compressor
from novelty_agent_framework.core.standard_loop import (
    Completion, ContextBlocked, LoopLimits, LoopState, Permit, Verified, run_standard,
)
from novelty_agent_framework.core.standard_status import StatusBar
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from test_standard_loop import Tool, call, reply
from standard_chat_fixture import with_chat
from novelty_agent_framework.core.trajectory import Trajectory, TrajectoryError
from test_context_admission import Response, chat_response, exact, profile


def test_preparation_binds_tools_order_and_reserves_output_once(monkeypatch):
    measured, sent = [], []
    def count(body):
        measured.append(body)
        return ContextTokenMeasurement(50, "fixture", server_context_window=90)
    def transport(request, **kwargs):
        sent.append(json.loads(request.data))
        return Response(chat_response(50))
    monkeypatch.setattr("urllib.request.urlopen", transport)
    client = OpenAICompatibleChatClient(profile(ContextAdmissionConfig()), token_counter=count)
    tools = [ToolDefinition(name, name, {"type": "object"}) for name in ("b", "a")]
    options = ModelCallOptions(max_tokens=30, tools=tools)
    prepared = client.prepare_request([ChatMessage("user", "hi")], options=options,
                                      margin_tokens=10, input_limit=65)
    assert prepared.admission["input_budget"] == 50
    monkeypatch.setattr(client, "_build_payload", lambda *a: pytest.fail("rebuilt prepared request"))
    with prepared.activate():
        asyncio.run(client.acomplete(prepared.messages, options=replace(options, timeout_seconds=5)))
        with pytest.raises(ModelContextAdmissionError, match="PREPARATION_CHANGED"):
            client.complete(prepared.messages, options=replace(options, tools=list(reversed(tools))))
    assert len(sent) == 1 and measured == [sent[0], sent[0]]


@pytest.mark.parametrize("kwargs", [{"margin_tokens": 21}, {"input_limit": 59}, {"output_limit": 19}])
def test_prepared_limits_are_hard_even_if_profile_is_off(kwargs):
    client = OpenAICompatibleChatClient(profile(ContextAdmissionConfig()), token_counter=exact(60))
    prepared = client.prepare_request([], options=ModelCallOptions(), **kwargs)
    with pytest.raises(ModelContextAdmissionError, match="CONTEXT_LIMIT_EXCEEDED"), prepared.activate():
        pytest.fail("must not activate an over-limit view")


def test_newly_unmeasurable_request_cannot_reuse_old_admission(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected network"))
    client = OpenAICompatibleChatClient(profile(), token_counter=exact(60))
    prepared = client.prepare_request([], options=ModelCallOptions())
    client._token_counter = None
    with prepared.activate(), pytest.raises(ModelContextAdmissionError, match="UNAVAILABLE"):
        client.complete([], options=ModelCallOptions())


def test_options_reject_no_hysteresis_and_inconsistent_ingress_limits():
    with pytest.raises(ValueError):
        CompressionOptions(high_water=.75, target=.75)
    with pytest.raises(ValueError):
        CompressionOptions(item_chars=1024, batch_chars=512)


TASK = (ChatMessage("system", "Frozen prefix."), ChatMessage("user", "Keep limitations and failures."))
OPTIONS = ModelCallOptions(max_tokens=20)
LIMIT = LoopLimits(max_turns=12, max_tool_calls=9)
BODY = " ".join(["Ordinary discovery prose."] * 100 + ["Only offline. No streaming evidence."])


def _group(n, *, body=BODY, tool="database_search"):
    value = {"status": "ok", "error": None, "cost": {"dispatches": 1}, "refs": [],
             "data": {"source_record_id": f"W{n}", "sha256": "version", "next_ref": "K7",
                      "abstract": body, "limitations": ["unresolved"], "receipts": ["C7"]},
             "warnings": ["previous fetch timed out"]}
    call = ModelToolCall(id=f"c{n}", name=tool, arguments={})
    return (ChatMessage("assistant", None, tool_calls=(call,)),
            ChatMessage("tool", json.dumps(value), tool_call_id=call.id))


def _turn(n, **kwargs):
    return (*_group(n, **kwargs), status_message({"origin": "runtime", "seq": n}))


def _legacy_group(n):
    call, tool, status = _turn(n)
    value = {**json.loads(tool.content), "agent_status": json.loads(status.content)["agent_status"]}
    return call, replace(tool, content=json.dumps(value))


class Catalog:
    names = ("reader", "database_search")

    def __init__(self, scope):
        self.reader = SimpleNamespace(archive=ArchiveReader("invocation", scope))

    def get(self, name):
        assert name == "reader"
        return self.reader

    def definitions(self):
        return tuple(ToolDefinition(n, n, {}) for n in self.names)


def _fixture(*, record=None, count=None, **kwargs):
    scope = {"point": "P7", "attempt": 2}
    registry = Catalog(scope)
    cfg = CompressionOptions(**{"enabled": True, "margin_tokens": 0, "keep_recent": 1,
                                "summary_tokens": 20, **kwargs})
    compressor = Compressor(cfg, registry=registry, scope=scope, record=record)
    client = OpenAICompatibleChatClient(with_chat(profile()), token_counter=count or exact(64))
    def project(messages, state=None, *, admit=True):
        state = state or LoopState(scope, messages, LIMIT)
        prepared = asyncio.run(compressor(state, messages, OPTIONS, client))
        if admit:
            prepared.on_admitted(prepared.admission)
        return prepared
    return project, compressor, registry.reader.archive, scope


def _summaries(monkeypatch, *, invalid=False, refusal=False):
    calls = []
    def transport(request, **kwargs):
        payload = json.loads(request.data)
        calls.append(payload)
        assert "tools" not in payload and "tool_choice" not in payload
        sources = json.loads(payload["messages"][1]["content"])["sources"]
        selected = {s["id"]: ([] if invalid else s["required"]) for s in sources}
        return Response({"model": "fixture-model", "choices": [{"finish_reason": "stop", "message": {
            "role": "assistant", "content": json.dumps(selected), "refusal": "declined" if refusal else None,
        }}]})
    monkeypatch.setattr("urllib.request.urlopen", transport)
    return calls


def _counter(before):
    def count(body):
        text = json.dumps(body["messages"])
        after = "archive_summary" in text
        return ContextTokenMeasurement(40 if after else before, "fixture")
    return count


@pytest.mark.parametrize("before,expected,turn", [(63, 0, _turn), (64, 1, _turn), (65, 1, _turn),
                                                   (64, 1, _legacy_group)])
def test_exact_single_request_threshold_and_protected_tail(monkeypatch, before, expected, turn):
    calls = _summaries(monkeypatch)
    project, compressor, archive, scope = _fixture(count=_counter(before))
    first = (*TASK, *turn(1))
    project(first)
    source = (*first, *turn(2))
    current = project(source)
    assert len(calls) == expected
    old, recent = closed_groups(source)
    reply_index, = old.positions()
    assert old.end == recent.first and recent.end == len(source)
    assert current.messages[reply_index + 1:] == source[reply_index + 1:]
    assert current.messages[:reply_index] == source[:reply_index]
    assert closed_groups(current.messages) == [old, recent]
    if not expected:
        assert current.messages == source
        return
    prompt = json.loads(calls[0]["messages"][1]["content"])
    assert prompt["task"] == [TASK[-1].content]
    assert prompt["covered_ranges"] == [[old.first, old.end]]
    compact = json.loads(current.messages[reply_index].content)
    assert compact["data"]["next_ref"] == "K7" and compact["data"]["receipts"] == ["C7"]
    assert compact["warnings"] == ["previous fetch timed out"] and "agent_status" not in compact
    summary = compact["data"]["abstract"]
    assert [e["text"] for e in summary["excerpts"]] == ["Only offline.", "No streaming evidence."]
    ref = summary["archive_ref"]
    first_page = archive.read(ref, char_start=0, max_chars=32)
    tail = archive.read(ref, char_start=first_page["next_char_start"], max_chars=9999)
    assert tail["next_char_start"] is None and tail["sha256"] == first_page["sha256"]
    archived = json.loads(first_page["text"] + tail["text"])
    assert archived["data"]["abstract"] == BODY and "agent_status" not in archived
    with pytest.raises(PermissionError):
        ArchiveReader("other", scope).check(ref)
    scope["point"] = "other"
    with pytest.raises(PermissionError):
        archive.check(ref)


def test_summary_missing_negation_is_rejected_once_then_view_stays_stable(monkeypatch):
    calls = _summaries(monkeypatch, invalid=True)
    project, compressor, _, _ = _fixture(count=_counter(70), max_summary_calls=7)
    first = (*TASK, *_group(1))
    project(first)
    source = (*first, *_group(2))
    assert project(source).messages == source
    assert project(source).messages == source
    assert len(calls) == 2 and compressor.calls == 2


def test_refused_summary_never_replaces_the_admissible_original_even_with_valid_indices(monkeypatch):
    calls = _summaries(monkeypatch, refusal=True)
    project, _, _, _ = _fixture(count=_counter(70))
    first = (*TASK, *_group(1))
    project(first)
    original = (*first, *_group(2))
    assert project(original).messages == original
    assert len(calls) == 1


def test_no_credible_count_or_protected_prefix_overflow_never_dispatches(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected send"))
    for counter, code in [(lambda body: ContextTokenMeasurement(5, "estimate", exact=False), "unavailable"),
                          (exact(81), "context_limit")]:
        project, compressor, _, _ = _fixture(count=counter)
        with pytest.raises(ContextBlocked, match=code):
            project(TASK)
        assert compressor.views.head is None


@pytest.mark.parametrize("legacy_inline", [False, True])
def test_ingress_keeps_indices_versions_and_status_and_is_stable_on_append(legacy_inline):
    project, _, _, _ = _fixture(item_chars=700, batch_chars=720, count=exact(20))
    turn = _legacy_group if legacy_inline else _turn
    first = (*TASK, *turn(1))
    owner = project(TASK)._owner
    owner.profile = replace(owner.profile, chat={**owner.profile.chat, "prefix_bound": None})
    clipped = project(first)
    group, = closed_groups(clipped.messages)
    index, = group.positions()
    view = json.loads(clipped.messages[index].content)
    if legacy_inline:
        assert view["agent_status"] == json.loads(first[index].content)["agent_status"]
    else:
        assert "agent_status" not in view and clipped.messages[-1] == first[-1]
    preview = view["data"]["abstract"]
    assert preview["truncated"] and not preview["citation"] and preview["total_chars"] == len(BODY)
    assert view["data"]["next_ref"] == "K7"
    assert project((*first, *turn(2))).messages[:len(first)] == clipped.messages


def test_unpaired_or_protected_oversize_never_drops_a_receipt():
    project, _, _, _ = _fixture(item_chars=500, batch_chars=500)
    with pytest.raises(ContextBlocked):
        project((*TASK, _group(1)[0]))
    with pytest.raises(ContextBlocked):
        project((*TASK, *_group(1, tool="reader")))


@pytest.mark.parametrize("approved", [True, False])
def test_recovery_ignores_staged_but_uncommitted_candidate(tmp_path, approved):
    journal = Trajectory(tmp_path, run_id="run", paper_id="paper", retain_payloads=approved)
    fail = False
    def record(kind, payload, **fields):
        if fail and kind == "compress.committed":
            raise OSError("simulated interruption before commit")
        journal.append(kind, scope={"invocation_id": "i"}, payload=payload, **fields)
    project, compressor, _, _ = _fixture(record=record, item_chars=700, count=exact(20))
    source = (*TASK, *_turn(1))
    visible = project(source)
    head = compressor.views.head
    fail = True
    with pytest.raises(OSError):
        project((*source, *_group(2)))
    assert compressor.views.head == head
    def recover(messages):
        return restore_view(tmp_path, run_id="run", paper_id="paper", invocation_id="i", messages=messages)
    if approved:
        recovered, counts = recover(source)
        assert recovered == visible.messages and counts["summary_calls"] == 0
        with pytest.raises(TrajectoryError):
            recover((*TASK, *_turn(1, body="changed")))
        with pytest.raises(TrajectoryError):
            recover((*source[:-1], ChatMessage("user", source[-1].content)))
    else:
        with pytest.raises(TrajectoryError):
            recover(source)


def test_disabled_compression_does_not_change_reader_or_require_a_counter():
    assert build_archive({}, invocation_id="i", scope={}) is None
    assert build_compressor({}, registry=None, scope={}) is None


def test_late_refusal_does_not_advance_active_view(monkeypatch):
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected send"))
    project, compressor, _, _ = _fixture(count=exact(40))
    prepared = project(TASK, admit=False)
    client = prepared._owner
    client._token_counter = exact(81)
    with prepared.activate(), pytest.raises(ModelContextAdmissionError):
        client.complete(prepared.messages, options=OPTIONS)
    assert compressor.views.head is None


def test_group_budget_preserves_each_record_and_never_rewrites_evidence_or_errors():
    first, to_one = _group(1)
    second, to_two = _group(2)
    data = json.loads(to_two.content)
    data["data"]["receipts"] = [{"abstract": "untouched"}]
    data["data"]["results"] = [{"source_record_id": "W2", "abstract_preview": BODY}]
    source = (*TASK, replace(first, tool_calls=(*first.tool_calls, *second.tool_calls)),
              to_one, replace(to_two, content=json.dumps(data)), status_message({"origin": "runtime", "seq": 1}))
    edits = ingress(source, closed_groups(source)[0], item_chars=1300, batch_chars=1750)
    one, two = [json.loads(edits[i]) for i in (3, 4)]
    assert one["data"]["source_record_id"] == "W1"
    assert two["data"]["results"][0]["source_record_id"] == "W2"
    assert two["data"]["receipts"] == data["data"]["receipts"]
    assert two["data"]["results"][0]["abstract_preview"]["truncated"]
    assert all("agent_status" not in value for value in (one, two))
    assert sum(len(json.dumps(v, separators=(",", ":"))) for v in (one, two)) <= 1750


@pytest.mark.parametrize("evidence", [
    {"prefix_bound": True},
    {"prefix_bound": None},
    {"prefix_rewrite_source": None},
    {"endpoint": "https://other.invalid"},
])
def test_unverified_prefix_defers_and_unknown_service_edit_never_saves_space(monkeypatch, evidence):
    calls = _summaries(monkeypatch)
    project, compressor, _, _ = _fixture(count=_counter(70))
    first = (*TASK, *_group(1))
    prepared = project(first)
    profile = prepared._owner.profile
    prepared._owner.profile = replace(profile, chat={**profile.chat, **evidence})
    source = (*first, *_group(2))
    assert project(source).messages == source
    assert not calls
    prepared._owner._token_counter = exact(81)
    with pytest.raises(ContextBlocked, match="context_limit"):
        project(source)
    assert not calls


def test_clipped_sensitive_tail_is_not_retained_in_approved_journal(tmp_path):
    journal = Trajectory(tmp_path, run_id="run", paper_id="paper", retain_payloads=True)
    def record(kind, payload, **fields):
        journal.append(kind, scope={"invocation_id": "i"}, payload=payload, **fields)
    marker = "sk-" + "synthetic-secret-marker"
    project, _, _, _ = _fixture(record=record, item_chars=700, count=exact(20))
    project((*TASK, *_group(1, body=BODY + marker)))
    assert all(marker.encode() not in path.read_bytes() for path in tmp_path.rglob("*") if path.is_file())


@pytest.mark.parametrize("verified", [True, False])
def test_native_loop_measures_status_images_and_only_summarizes_verified_prefixes(monkeypatch, verified):
    class Discovery(Tool):
        def project_model_context(self, observation):
            return {"results": [{"source_record_id": "W7", "abstract_preview": BODY}]}

    sent, measured = [], []
    def count(body):
        measured.append(body)
        archived = "archive_summary" in json.dumps(body["messages"])
        return ContextTokenMeasurement(40 if archived else 64, "fixture")
    def transport(request, **kwargs):
        body = json.loads(request.data)
        sent.append(body)
        if "tools" not in body:
            slots = json.loads(body["messages"][1]["content"])["sources"]
            return Response(dict(reply(text=json.dumps({s["id"]: s["required"] for s in slots})).raw,
                                 model=body["model"]))
        if len(sent) <= 2:
            answer = reply(call(f"id-{len(sent)}", name="database_search"))
        else:
            answer = reply(text='{"answer":1}')
        return Response({**answer.raw, "model": body["model"]})

    monkeypatch.setattr("urllib.request.urlopen", transport)
    scope = {"point": "P7"}
    reader = Tool("reader")
    reader.archive = ArchiveReader("i", scope)
    registry = ResearcherToolRegistry([reader, Discovery("database_search")])
    deployment = with_chat(profile())
    if not verified:
        deployment = replace(deployment, chat={**deployment.chat, "prefix_bound": None})
    client = OpenAICompatibleChatClient(deployment, token_counter=count)
    image = ChatMessage("user", ["Figure", ImageContentPart("data:image/png;base64,AA==")])
    result = asyncio.run(run_standard(
        client=client, registry=registry, scope=scope, limits=LIMIT, options=OPTIONS,
        messages=[TASK[0], image, TASK[1]], authorize=lambda *a: Permit(),
        verify_result=lambda *a: Verified(), verify_completion=lambda state, d: Completion(d),
        standard={"compression": {"enabled": True, "keep_recent": 1, "margin_tokens": 0, "summary_tokens": 20}},
        status=StatusBar("append", objective_ref="U1", invocation_id="i"),
    ))
    assert result.status == "completed", result.reason
    assert result.state.turns_used == 3 and len(sent) == (4 if verified else 3)
    assert all(body in measured for body in sent)
    first, second, *summaries, final = sent
    prefix = len(first["messages"])
    assert first["messages"] == second["messages"][:prefix] == final["messages"][:prefix]
    assert "agent_status" in first["messages"][-1]["content"]
    old, recent = closed_groups(result.state.messages)
    assert final["messages"][old.first] == second["messages"][old.first]
    assert final["messages"][old.status_index] == second["messages"][old.status_index]
    assert [m["role"] for m in final["messages"][recent.first:]] == ["assistant", "tool", "user"]
    if verified:
        assert "tools" not in summaries[0]
        prompt = json.loads(summaries[0]["messages"][1]["content"])
        assert prompt["task"] == ["Figure", first["messages"][-1]["content"]]
        index, = old.positions()
        assert "archive_summary" in final["messages"][index]["content"]
    else:
        assert not summaries
        assert final["messages"][:len(second["messages"])] == second["messages"]
    assert json.loads(final["messages"][-1]["content"])["agent_status"]["calls"]["executed"] == 2
    assert all("native_ref" not in m for m in final["messages"])
