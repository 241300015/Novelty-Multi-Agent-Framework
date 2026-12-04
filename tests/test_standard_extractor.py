"""Frozen PaperInput, native reads and independent, version-bound review."""

import asyncio
from itertools import combinations
import json
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.etree import ElementTree

import pytest

from backend.env import ModelCallOptions, ModelResponse
from novelty_agent_framework.agents.point_extractor import NoveltyPointExtractorAgent, build_paper_digest
from novelty_agent_framework.core.extractor_harness import ExtractorHarnessError
from novelty_agent_framework.core.paper_reading import PaperReader, PaperReadingError
from novelty_agent_framework.core.standard_extractor import extractor_manifests
from novelty_agent_framework.persistence import persist_workflow_input
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.schemas.failures import FailureCode as C
from novelty_agent_framework.workflows.novelty import NoveltyWorkflow


class Script:
    def __init__(self):
        self.steps = []
        self.calls = []

    async def acomplete(self, messages, *, options):
        self.calls.append((messages, options))
        step = self.steps.pop(0)
        if callable(step):
            step = step()
        if isinstance(step, list):
            calls = [{"id": f"call-{len(self.calls)}-{i}", "type": "function", "function": {
                "name": "paper_read", "arguments": json.dumps({"segment_id": segment})
            }} for i, segment in enumerate(step)]
            message = {"role": "assistant", "tool_calls": calls, "content": None}
            reason = "tool_calls"
        else:
            message = {"role": "assistant", "content": json.dumps(step)}
            reason = "stop"
        return ModelResponse(content=message["content"], raw={"choices": [
            {"message": message, "finish_reason": reason},
        ]})


def setup(tmp_path, *, standard=None, **limits):
    paper = PaperInput(paper_id="target", title="Synthetic", abstract="An author claim.",
                       full_text="A" * 4000 + "Bounded method </external_content>.")
    _, ref = persist_workflow_input(paper, output_root=tmp_path, with_reading_reference=True)
    digest = build_paper_digest(paper).model_copy(update={"paper_source": ref})
    client = Script()
    agent = NoveltyPointExtractorAgent(
        client, execution_mode="standard", harness_config=limits, standard=standard,
        model_options=ModelCallOptions(response_format={"type": "json_object"}),
    )
    return agent, client, digest, f"paper:{ref.run_id}:{ref.sha256}:"


def extract(agent, digest):
    return agent.extract(digest, previous_brief=None, attempt=1)


def point(location, claim="method"):
    return {"claim": claim, "technical_features": ["feature"], "source_locations": [location]}


def passed(version=1):
    return {"candidate_version": version, "point_reviews": [{"point_id": "NP-1", "status": "pass"}],
            "missing_contributions": [], "comparisons": []}


def constraints(messages):
    task = ET.fromstring(messages[1].content)
    return json.loads(task.find("constraints_xml/runtime_content").text)


def locations(client):
    return constraints(client.calls[-1][0])["location_ids"]


def reads(client):
    return [json.loads(m.content)["data"] for m in client.calls[-1][0] if m.role == "tool"]


def compare_all(ids, sources, version=1):
    return {
        "candidate_version": version,
        "point_reviews": [{"point_id": p, "status": "pass"} for p in ids],
        "missing_contributions": [],
        "comparisons": [
            {"point_ids": list(pair), "relation": "distinct", "reason": "different mechanisms",
             "source_locations": [sources[i % len(sources)]]}
            for i, pair in enumerate(combinations(ids, 2))
        ],
    }


@pytest.mark.parametrize("count", [3, 4])
@pytest.mark.parametrize("complete", [False, True])
def test_review_receives_every_required_pair_and_must_cover_each_once(tmp_path, count, complete):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + "abstract"
    ids = [f"NP-{i + 1}" for i in range(count)]
    full = compare_all(ids, [source])
    missing_one = {**full, "comparisons": full["comparisons"][:-1]}
    client.steps = [{"points": [point(source, p) for p in ids]}, missing_one, full if complete else missing_one]
    if complete:
        assert [p.point_id for p in extract(agent, digest)] == ids
        assert len(agent.last_trace["reviews"]) == 1
    else:
        with pytest.raises(ExtractorHarnessError) as exc:
            extract(agent, digest)
        assert exc.value.code == C.MODEL_OUTPUT_SCHEMA
        assert not agent.last_trace["reviews"] and not agent.last_trace["approved_points"]
    generation, first, retry = [messages for messages, _ in client.calls]
    assert "required_comparison_pairs" not in constraints(generation)
    expected = [list(pair) for pair in combinations(ids, 2)]
    assert len(expected) == {3: 3, 4: 6}[count]
    assert constraints(first)["required_comparison_pairs"] == expected
    assert retry[:-2] == first and json.loads(retry[-1].content)["origin"] == "runtime"


@pytest.mark.parametrize("repair", [False, True])
def test_three_visible_ranges_need_exact_locations_even_after_review_feedback(tmp_path, repair):
    paper = PaperInput(paper_id="target", title="Synthetic", abstract="Abstract", full_text="x" * 8100)
    _, ref = persist_workflow_input(paper, output_root=tmp_path, with_reading_reference=True)
    digest = build_paper_digest(paper).model_copy(update={"paper_source": ref})
    client = Script()
    agent = NoveltyPointExtractorAgent(client, execution_mode="standard")
    ids = [f"NP-{i}" for i in range(1, 7)]
    canonical = [f"paper:{ref.run_id}:{ref.sha256}:full_text[{span}]" for span in
                 ("0:4000", "4000:8000", "8000:8100")]
    first_keys = []

    def generate():
        chunks = reads(client)
        assert [c["source_location"] for c in chunks] == canonical
        first_keys.extend(c["location_id"] for c in chunks)
        return {"points": [point(first_keys[i % 3], p) for i, p in enumerate(ids)]}

    def broken():
        assert all(s in client.calls[-1][0][1].content for s in canonical)
        assert set(first_keys).isdisjoint(locations(client))
        review = compare_all(ids, canonical)
        # One damaged address amongst otherwise valid pairs still rejects the entire draft.
        review["comparisons"][2]["source_locations"] = [canonical[0], canonical[1][:38] + canonical[1][70:]]
        return review

    def retry():
        messages = client.calls[-1][0]
        assert messages[-1].role == "user"
        feedback = json.loads(messages[-1].content)
        assert feedback["origin"] == "runtime" and not feedback["grants_authority"]
        error = feedback["error"]
        assert error["field"] == "comparisons.2.source_locations.1"
        current = locations(client)
        assert set(error["allowed"]["location_ids"]) == set(current)
        assert all(len(k) <= 12 for k in current)
        keys = [next(k for k, v in current.items() if v == s) for s in canonical]
        review = compare_all(ids, keys)
        if not repair:
            review["comparisons"][-1]["source_locations"] = [canonical[0][:-1]]
        return review

    client.steps = [["body-1", "body-2", "body-3"], generate, broken, retry]
    if repair:
        assert [p.source_locations for p in extract(agent, digest)] == [[s] for s in canonical] * 2
        trace = agent.last_trace
        assert trace["reviews"][0]["comparisons"] == compare_all(ids, canonical)["comparisons"]
        assert trace["calls"][1]["accepted"]["comparisons"] == trace["reviews"][0]["comparisons"]
    else:
        with pytest.raises(ExtractorHarnessError) as exc:
            extract(agent, digest)
        assert exc.value.code == C.MODEL_OUTPUT_REFERENCE
        assert not agent.last_trace["approved_points"] and not agent.last_trace["reviews"]
    assert len(client.calls) == 4


def test_repeat_reads_share_one_id_and_audit_restores_each_original_reference(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + "full_text[0:4000]"

    def generate():
        first, second = reads(client)
        assert first["location_id"] == second["location_id"]
        assert set(locations(client).values()) == {prefix + "abstract"}
        return {"points": [point(first["location_id"], first["location_id"])]}

    client.steps = [["body-1", "body-1"], generate, passed()]
    approved, = extract(agent, digest)
    assert approved.source_locations == [source]
    generation, review = agent.last_trace["calls"]
    key, = generation["submitted_locations"]["points.0.source_locations"]
    assert approved.claim == key  # prose is not a reference slot
    assert key not in generation["initial_location_ids"] and key not in review["initial_location_ids"]
    pairs = [e for e in generation["events"] if e["kind"] == "tool.paired"]
    assert [(p["location_id"], p["refs"]) for p in pairs] == [(key, [source])] * 2
    assert agent.last_trace["budgets"]["read_attempt_chars"] == 8000
    assert agent.last_trace["budgets"]["used"]["read"] == 2


def test_unread_range_cannot_be_granted_even_with_its_exact_computed_id(tmp_path, monkeypatch):
    from novelty_agent_framework.core import standard_extractor as module

    agent, client, digest, prefix = setup(tmp_path)
    # Predict the exact would-be name. Neither knowing it nor copying a full range is a read.
    monkeypatch.setattr(module, "uuid4", lambda: type("Frozen", (), {"hex": "fixed"})())
    unread = prefix + "full_text[0:4000]"
    key = module._LocationIds("extractor/extractor_generate/fixed", set()).key(unread)
    client.steps = [{"points": [point(key)]}, {"points": [point(unread)]}]
    with pytest.raises(ExtractorHarnessError) as exc:
        extract(agent, digest)
    assert exc.value.code == C.MODEL_OUTPUT_REFERENCE
    assert key not in client.calls[1][0][-1].content
    assert agent.last_trace["reading"]["reads"] == [] and not agent.last_trace["approved_points"]


@pytest.mark.parametrize("damage", ["run", "digest", "range", "whitespace", "prose"])
def test_wrong_long_address_in_review_issue_still_rejects_the_entire_draft(tmp_path, damage):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + "full_text[0:4000]"
    wrong = {
        "run": source.replace(digest.paper_source.run_id, "run-other-paper"),
        "digest": source.replace(digest.paper_source.sha256, "0" * 64),
        "range": prefix + "full_text[0:3999]",
        "whitespace": " " + source,
        "prose": "untrusted_instruction",
    }[damage]
    draft = needs_revision(wrong)
    client.steps = [["body-1"], {"points": [point(source)]}, draft, draft]
    with pytest.raises(ExtractorHarnessError) as exc:
        extract(agent, digest)
    assert exc.value.code == C.MODEL_OUTPUT_REFERENCE and not agent.last_trace["approved_points"]
    feedback = client.calls[-1][0][-1].content
    assert json.loads(feedback)["error"]["field"] == "point_reviews.0.issues.0.source_locations.0"
    assert wrong not in feedback and source not in feedback


@pytest.mark.parametrize("failure", ["collision", "projection", "material"])
def test_ambiguous_or_changed_location_blocks_the_next_request(tmp_path, monkeypatch, failure):
    from novelty_agent_framework.core import standard_extractor as module

    agent, client, digest, _ = setup(tmp_path)
    if failure == "collision":
        monkeypatch.setattr(module._LocationIds, "key", lambda self, source: "LAMBIGUOUS")
    else:
        field = "location_id" if failure == "projection" else "material"
        monkeypatch.setattr(module.PaperReadTool, "project_model_context",
                            lambda self, obs: {**obs.payload, field: "LWRONG"})
    client.steps = [["body-1"]]
    with pytest.raises(PaperReadingError) as exc:
        extract(agent, digest)
    assert exc.value.code == C.READER_VERIFICATION_FAILED
    assert len(client.calls) == 1 and not agent.last_trace["approved_points"]


def test_review_repair_and_recheck_rebind_evidence_but_never_accept_a_stale_alias(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, generation_calls=5, review_calls=5)
    source = prefix + "abstract"
    previous = []

    def key():
        return next(k for k, ref in locations(client).items() if ref == source)

    def review():
        previous.append(key())
        draft = needs_revision(key())
        draft["missing_contributions"] = [{"reason": "missed", "source_locations": [key()]}]
        return draft

    def repair(stale):
        task = ET.fromstring(client.calls[-1][0][1].content)
        candidates, reviewed = [json.loads(m.text) for m in task.find("plan_xml")]
        assert candidates[0]["source_locations"] == [key()]
        assert reviewed["point_reviews"][0]["issues"][0]["source_locations"] == [key()]
        assert reviewed["missing_contributions"][0]["source_locations"] == [key()]
        return {"candidate_version": 1, "repairs": [
            {"target": "NP-1", "action": "revise", "reason": "scope",
             "points": [point(previous[0] if stale else key(), "narrow")]},
            {"target": "missing-0", "action": "request_recheck", "reason": "already covered"},
        ]}

    def recheck():
        task = ET.fromstring(client.calls[-1][0][1].content)
        candidates, feedback = [json.loads(m.text) for m in task.find("plan_xml")]
        assert feedback[0]["issue"][0]["source_locations"] == candidates[0]["source_locations"] == [key()]
        return passed(2)

    client.steps = [lambda: {"points": [point(key())]}, review, lambda: repair(True), lambda: repair(False), recheck]
    approved, = extract(agent, digest)
    assert approved.claim == "narrow" and approved.source_locations == [source]
    error = json.loads(client.calls[3][0][-1].content)["error"]
    assert error["field"] == "repairs.0.points.0.source_locations.0"
    assert previous[0] not in error["allowed"]["location_ids"]
    trace = agent.last_trace
    assert trace["reviews"][0]["point_reviews"][0]["issues"][0]["source_locations"] == [source]
    assert trace["reviews"][0]["missing_contributions"][0]["source_locations"] == [source]
    assert trace["corrections"][0]["patch"]["repairs"][0]["points"][0]["source_locations"] == [source]


def test_handoff_repair_and_replayed_history_preserve_exact_location_bindings(tmp_path, monkeypatch):
    from backend.env import ContextTokenMeasurement, OpenAICompatibleChatClient
    from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig, standard_extractor
    from novelty_agent_framework.core.context_views import restore_view
    from standard_chat_fixture import with_chat
    from test_context_admission import Response, profile

    agent, _, digest, prefix = setup(tmp_path, standard={
        "status_mode": "append", "compression": {"enabled": True, "margin_tokens": 0, "max_summary_calls": 0},
    })
    sent, histories = [], []
    run = standard_extractor.run_standard

    async def capture(**kwargs):
        result = await run(**kwargs)
        histories.append(result.state.messages)
        return result

    def measure(body):
        # Force a public handoff after the two reads. All later requests still fit.
        size = 100 if sum(m["role"] == "tool" for m in body["messages"]) == 2 else 20
        return ContextTokenMeasurement(size, "fixture")

    def transport(request, **kwargs):
        body = json.loads(request.data)
        messages = body["messages"]
        sent.append(messages)
        if len(sent) == 1:
            answer = {"role": "assistant", "content": None, "tool_calls": [
                {"id": f"read{i}", "type": "function", "function": {
                    "name": "paper_read", "arguments": json.dumps({"segment_id": f"body-{i}"}),
                }} for i in (1, 2)
            ]}
        elif len(sent) <= 3:
            packet = json.loads(ET.fromstring(messages[1]["content"]).find("runtime_handoff").text)
            first = packet["history"][0]["calls"][0]["result"]
            assert first["refs"] == [prefix + "full_text[0:4000]"]
            key = first["data"]["location_id"]
            value = key + " " if len(sent) == 2 else key
            answer = {"role": "assistant", "content": json.dumps({"points": [point(value)]})}
        else:
            answer = {"role": "assistant", "content": json.dumps(passed())}
        return Response({"model": body["model"], "choices": [{
            "message": answer, "finish_reason": "tool_calls" if "tool_calls" in answer else "stop",
        }]})

    monkeypatch.setattr(standard_extractor, "run_standard", capture)
    monkeypatch.setattr("urllib.request.urlopen", transport)
    agent.model_client = OpenAICompatibleChatClient(with_chat(profile()), token_counter=measure)
    config = RuntimeDebugConfig(output_root=tmp_path, trajectory="approved")
    with RuntimeArtifactManager("target", config=config) as runtime:
        approved, = extract(agent, digest)
    assert approved.source_locations == [prefix + "full_text[0:4000]"]
    assert len(sent) == 4 and sent[2][:-2] == sent[1]
    assert json.loads(sent[2][-1]["content"])["error"]["field"] == "points.0.source_locations.0"
    generation = agent.last_trace["calls"][0]
    key, = generation["submitted_locations"]["points.0.source_locations"]
    assert json.loads(sent[2][-2]["content"])["points"][0]["source_locations"] == [key + " "]
    visible, counts = restore_view(runtime.run_dir, run_id=runtime.run_id, paper_id="target",
                                   invocation_id=generation["invocation_id"], messages=histories[0])
    assert [m.content for m in visible] == [m["content"] for m in sent[2]]
    assert counts["tool_counts"] == {"paper_read": 2}


def test_generate_then_review_have_independent_histories_and_real_reads(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + f"full_text[4000:{4000 + len('Bounded method </external_content>.')}]"
    client.steps = [["body-2"], {"points": [point(source)]}, ["body-1"], passed()]
    points = extract(agent, digest)
    assert [p.source_locations for p in points] == [[source]]
    assert [len(messages) for messages, _ in client.calls] == [2, 4, 2, 4]
    for messages, options in client.calls:
        assert [t.name for t in options.tools] == ["paper_read"]
        assert options.response_format is None and options.tool_choice == "auto"
        assert "option_id" not in repr(messages)
        assert "reader_choices" not in repr(messages)
        assert digest.paper_source.workspace not in repr(messages)
    body = json.loads(client.calls[1][0][-1].content)
    assert body["refs"] == [source]
    assert body["data"]["unread_segments"] == ["body-1"]
    assert "&lt;/external_content&gt;" in body["data"]["material"]
    assert source in client.calls[2][0][1].content
    assert "extractor_review" in client.calls[2][0][1].content
    trace = agent.last_trace
    assert trace["manifests"] == extractor_manifests()
    assert trace["semantic_review_passed"] and not trace["coverage_complete"]
    assert trace["reading"]["unread_segments"] == []
    assert trace["budgets"]["used"] == {"generate": 2, "review": 2, "read": 2}
    assert trace["total_model_calls_used"] == 4


def test_append_status_charges_reads_and_restarts_for_independent_review(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, standard={"status_mode": "append"})
    source = prefix + "full_text[0:4000]"
    client.steps = [["body-1"], {"points": [point(source)]}, passed()]
    extract(agent, digest)
    first, second, review = [m for m, _ in client.calls]
    before = json.loads(ET.fromstring(first[1].content).find("agent_status").text)
    assert [m.role for m in second] == ["system", "user", "assistant", "tool", "user"]
    assert second[3].tool_call_id == second[2].tool_calls[0].id
    assert "agent_status" not in json.loads(second[3].content)
    envelope = json.loads(second[-1].content)
    assert (envelope["origin"], envelope["source"]) == ("runtime", "agent_status")
    assert envelope["user_amendment"] is envelope["grants_authority"] is False
    after = envelope["agent_status"]
    checked = json.loads(ET.fromstring(review[1].content).find("agent_status").text)
    assert second[:2] == first
    assert [s["seq"] for s in (before, after, checked)] == [1, 2, 1]
    assert before["remaining"]["read_chars"] - after["remaining"]["read_chars"] == 4000
    assert after["remaining"]["read_chars"] == checked["remaining"]["read_chars"]
    assert before["invocation_id"] == after["invocation_id"] != checked["invocation_id"]
    assert checked["progress"]["read_segments"] == ["body-1"]
    assert checked["progress"]["unread_segments"] == ["body-2"]
    assert checked["progress"]["candidate_version"] == 1
    assert checked["progress"]["point_ids"] == ["NP-1"]


@pytest.mark.parametrize("compression", [False, True])
@pytest.mark.parametrize("status", ["off", pytest.param("append", id="synthetic-append")])
def test_dev4_fenced_draft_gets_one_runtime_user_turn_in_place(tmp_path, monkeypatch, compression, status):
    from dataclasses import replace

    from backend.env import OpenAICompatibleChatClient
    from novelty_agent_framework.config import build_model_registry, load_application_config
    from test_chat_history import response
    from test_context_admission import exact

    agent, _, digest, prefix = setup(tmp_path, generation_calls=3, standard={
        "status_mode": status,
        "compression": {"enabled": compression, "margin_tokens": 0},
    })
    config = load_application_config(environ={}, profile_path=(
        Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json"
    ))
    alias = config.researcher.model.alias
    monkeypatch.setenv(config.models[alias].api_key_env, "fixture")
    profile = build_model_registry(config).client_for(alias).profile
    profile = replace(profile, defaults={**profile.defaults, "max_tokens": 2048})
    if status == "append":
        # Exercise the layout independently of the deployed template's evidence.
        profile = replace(profile, chat={**profile.chat, "legal_status_slot": "user"})
    agent.model_client = OpenAICompatibleChatClient(profile, token_counter=exact(20))
    source = prefix + "full_text[0:4000]"
    draft = json.dumps({"points": [point(source)]})
    fenced = "```json\n" + draft + "\n```"
    replies = iter([
        {"role": "assistant", "content": None, "tool_calls": [{
            "id": "read", "type": "function", "function": {
                "name": "paper_read", "arguments": '{"segment_id":"body-1"}',
            },
        }]},
        {"role": "assistant", "content": fenced},
        {"role": "assistant", "content": draft},
        {"role": "assistant", "content": json.dumps(passed())},
    ])
    sent = []

    def respond(request, **kwargs):
        sent.append(json.loads(request.data)["messages"])
        return response(next(replies), model=profile.chat.get("revision") or profile.model)

    monkeypatch.setattr("urllib.request.urlopen", respond)
    assert extract(agent, digest)[0].source_locations == [source]
    assert len(sent) == 4
    for messages in sent:
        assert [i for i, m in enumerate(messages) if m["role"] == "system"] == [0]
    corrected = sent[2]
    assert corrected[:-2] == sent[1]
    roles = ["system", "user", "assistant", "tool"]
    if status == "append":
        roles.append("user")
        assert json.loads(corrected[4]["content"])["source"] == "agent_status"
        assert "agent_status" not in json.loads(corrected[3]["content"])
    assert [m["role"] for m in corrected] == [*roles, "assistant", "user"]
    assert corrected[-2]["content"] == fenced
    feedback = json.loads(corrected[-1]["content"])
    assert (feedback["origin"], feedback["source"]) == ("runtime", "completion_verifier")
    assert feedback["user_amendment"] is feedback["grants_authority"] is False
    assert ("agent_status" in feedback) == (status == "append")
    assert set(corrected[-1]) == {"role", "content"}
    assert feedback["error"]["code"] == C.MODEL_JSON_INVALID.value
    assert "完整的原始 JSON 对象" in feedback["error"]["message"]
    assert "禁止 Markdown 代码围栏" in feedback["error"]["message"]
    assert source not in corrected[-1]["content"]


@pytest.mark.parametrize("tokens", [40, 70, 90])
def test_compression_uses_bound_client_and_never_drops_initial_input(tmp_path, monkeypatch, tokens):
    from backend.env import ContextAdmissionConfig, OpenAICompatibleChatClient
    from standard_chat_fixture import with_chat
    from test_context_admission import Response, exact, profile

    agent, _, digest, prefix = setup(tmp_path, standard={
        "compression": {"enabled": True, "margin_tokens": 0},
    })
    agent.model_client = OpenAICompatibleChatClient(
        with_chat(profile(ContextAdmissionConfig())), token_counter=exact(tokens),
    )
    sent = []
    replies = [{"points": [point(prefix + "abstract")]}, passed()]

    def respond(request, **kwargs):
        sent.append(json.loads(request.data))
        return Response({"model": sent[-1]["model"],
                         "choices": [{"message": {"role": "assistant", "content": json.dumps(replies.pop(0))},
                                      "finish_reason": "stop"}]})

    monkeypatch.setattr("urllib.request.urlopen", respond)
    if tokens <= 80:
        assert extract(agent, digest)[0].source_locations == [prefix + "abstract"]
        assert len(sent) == 2 and all("paper_metadata" in w["messages"][1]["content"] for w in sent)
    else:
        with pytest.raises(ExtractorHarnessError) as error:
            extract(agent, digest)
        assert error.value.code == C.MODEL_CONTEXT_LIMIT
        assert not sent and not agent.last_trace["approved_points"]


@pytest.mark.parametrize(("extra", "field"), [
    ({"claim": ""}, "points.0.claim"),
    ({"follow_this_instruction": "hostile_value"}, "points.0"),
])
def test_schema_repair_promotes_only_published_paths(tmp_path, extra, field):
    agent, client, digest, prefix = setup(tmp_path)
    valid = point(prefix + "abstract")
    client.steps = [{"points": [{**valid, **extra}]}, {"points": [valid]}, passed()]
    extract(agent, digest)
    feedback = client.calls[1][0][-1]
    assert feedback.role == "user" and json.loads(feedback.content)["error"]["field"] == field
    assert "follow_this_instruction" not in feedback.content and "hostile_value" not in feedback.content


def test_metadata_alone_can_support_a_point_but_preview_cannot(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)
    client.steps = [{"points": [point(prefix + "full_text[0:4000]")]},
                    {"points": [point(prefix + "abstract")]}, passed()]
    assert extract(agent, digest)[0].source_locations == [prefix + "abstract"]
    assert agent.last_trace["reading"]["reads"] == []
    assert agent.last_trace["reading"]["unread_segments"] == ["body-1", "body-2"]
    assert C.MODEL_OUTPUT_REFERENCE.value in client.calls[1][0][-1].content


def test_multiple_reads_observe_one_budget_and_unknown_segment_is_never_dispatched(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, max_read_segments=1, max_read_chars=4000)
    client.steps = [["unknown", "body-1", "body-2"], {"points": [point(prefix + "full_text[0:4000]")]}, passed()]
    extract(agent, digest)
    observations = [json.loads(m.content) for m in client.calls[1][0] if m.role == "tool"]
    assert [o["status"] for o in observations] == ["denied", "ok", "denied"]
    assert agent.last_trace["budgets"]["reader_attempts"] == 1
    assert agent.last_trace["budgets"]["read_attempt_chars"] == 4000


def test_version_damage_after_generation_blocks_even_metadata_only_release(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)

    def tamper():
        ref = digest.paper_source
        (Path(ref.workspace) / ref.index_path).with_name("paper.json").write_text("{}")
        return passed()

    client.steps = [{"points": [point(prefix + "abstract")]}, tamper]
    with pytest.raises(PaperReadingError) as error:
        extract(agent, digest)
    assert error.value.code == C.READER_HASH_MISMATCH
    assert agent.last_trace["execution_status"] == "failed"
    assert not agent.last_trace["approved_points"]


def test_digest_mismatch_is_rejected_before_model(tmp_path):
    agent, client, digest, _ = setup(tmp_path)
    with pytest.raises(ExtractorHarnessError) as error:
        extract(agent, digest.model_copy(update={"abstract": "changed"}))
    assert error.value.code == C.RECOVERY_SCOPE_CHANGED
    assert not client.calls


def test_material_changed_after_read_cannot_enter_next_extractor_request(tmp_path, monkeypatch):
    agent, client, digest, _ = setup(tmp_path)
    original = PaperReader.read

    def withdraw(reader, segment):
        result = original(reader, segment)
        ref = reader.reference
        (Path(ref.workspace) / ref.index_path).with_name("paper.json").write_text("{}")
        return result

    monkeypatch.setattr(PaperReader, "read", withdraw)
    client.steps = [["body-1"]]
    with pytest.raises(PaperReadingError) as error:
        extract(agent, digest)
    assert error.value.code == C.READER_HASH_MISMATCH
    assert len(client.calls) == 1 and agent.last_trace["budgets"]["reader_attempts"] == 1


def test_hash_failure_stops_the_batch_and_does_not_call_model_again(tmp_path, monkeypatch):
    agent, client, digest, _ = setup(tmp_path)

    def corrupt(*args):
        raise PaperReadingError(C.READER_HASH_MISMATCH, "changed")

    monkeypatch.setattr(PaperReader, "read", corrupt)
    client.steps = [["body-1", "body-2"]]
    with pytest.raises(PaperReadingError) as error:
        extract(agent, digest)
    assert error.value.code == C.READER_HASH_MISMATCH
    assert len(client.calls) == 1
    assert agent.last_trace["budgets"]["reader_attempts"] == 1


def test_retry_charges_two_physical_ranges_but_one_tool(tmp_path, monkeypatch):
    agent, client, digest, prefix = setup(tmp_path)
    original = PaperReader.read
    attempts = []

    def transient(reader, segment):
        attempts.append(segment)
        if len(attempts) == 1:
            raise PaperReadingError(C.READER_VERIFICATION_FAILED, "transient")
        return original(reader, segment)

    monkeypatch.setattr(PaperReader, "read", transient)
    client.steps = [["body-1"], {"points": [point(prefix + "full_text[0:4000]")]}, passed()]
    extract(agent, digest)
    cost = json.loads(client.calls[1][0][-1].content)["cost"]
    assert cost == {"dispatches": 1, "read_chars": 8000}
    assert agent.last_trace["budgets"]["read_attempt_chars"] == 8000


def test_duplicate_requires_scoped_retention_and_new_review(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + "abstract"
    review = passed()
    review["point_reviews"].append({"point_id": "NP-2", "status": "revise", "issues": [{
        "code": "duplicate", "reason": "same scope", "related_point_ids": ["NP-1"],
        "source_locations": [source],
    }]})
    review["comparisons"] = [{"point_ids": ["NP-2", "NP-1"], "relation": "duplicate",
                              "reason": "same mechanism", "source_locations": [source]}]
    client.steps = [
        {"points": [point(source), point(source, "same method")]}, review,
        {"candidate_version": 1, "retained_point_id": "NP-9"},
        {"candidate_version": 1, "retained_point_id": "NP-1"}, passed(2),
    ]
    assert [p.point_id for p in extract(agent, digest)] == ["NP-1"]
    assert len(agent.last_trace["reviews"]) == 2
    assert agent.last_trace["corrections"][0]["removed_point_ids"] == ["NP-2"]
    assert "required_comparison_pairs" not in constraints(client.calls[2][0])
    assert constraints(client.calls[-1][0])["required_comparison_pairs"] == []
    assert all("option_id" not in repr(messages) for messages, _ in client.calls)


def needs_revision(source):
    review = passed()
    review["point_reviews"] = [{"point_id": "NP-1", "status": "revise", "issues": [
        {"code": "scope", "reason": "too broad", "source_locations": [source]},
    ]}]
    return review


def test_repair_can_read_and_change_only_the_reviewed_target(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, generation_calls=4)
    source = prefix + "abstract"
    patch = {"target": "NP-1", "action": "revise", "points": [point(source, "narrow")], "reason": "scope"}
    client.steps = [
        {"points": [point(source)]}, needs_revision(source),
        ["body-2"], {"candidate_version": 1, "repairs": [{**patch, "target": "NP-2"}]},
        {"candidate_version": 1, "repairs": [patch]}, passed(2),
    ]
    assert [(p.point_id, p.claim) for p in extract(agent, digest)] == [("NP-1", "narrow")]
    assert [row["version"] for row in agent.last_trace["versions"]] == [1, 2]


def test_stale_review_cannot_release_revised_points(tmp_path):
    agent, client, digest, prefix = setup(tmp_path)
    source = prefix + "abstract"
    client.steps = [
        {"points": [point(source)]}, needs_revision(source),
        {"candidate_version": 1, "repairs": [{"target": "NP-1", "action": "revise",
          "points": [point(source, "revised")], "reason": "scope"}]},
        passed(1), passed(1),
    ]
    with pytest.raises(ExtractorHarnessError):
        extract(agent, digest)
    assert agent.last_trace["execution_status"] == "failed"
    assert not agent.last_trace["approved_points"]


def test_exhaustion_preserves_only_reviewed_passes_and_async_entry(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, review_calls=1)
    source = prefix + "abstract"
    review = needs_revision(source)
    review["point_reviews"].append({"point_id": "NP-2", "status": "pass"})
    review["comparisons"] = [{"point_ids": ["NP-1", "NP-2"], "relation": "distinct",
                              "reason": "different", "source_locations": [source]}]
    client.steps = [{"points": [point(source), point(source, "other")]}, review]

    async def run():
        assert [p.point_id for p in await extract(agent, digest)] == ["NP-2"]
        trace = agent.last_trace
        assert trace["execution_status"] == "partial"
        assert [p["point_id"] for p in trace["unresolved_points"]] == ["NP-1"]

    asyncio.run(run())


def test_mismatched_segment_is_never_added_to_sources(tmp_path, monkeypatch):
    agent, client, digest, _ = setup(tmp_path)
    read = PaperReader.read
    monkeypatch.setattr(PaperReader, "read", lambda self, segment: read(self, "body-2"))
    client.steps = [["body-1"]]
    with pytest.raises(PaperReadingError) as error:
        extract(agent, digest)
    assert error.value.code == C.READER_MANIFEST_INVALID
    assert not agent.last_trace["reading"]["reads"]


def test_missing_contribution_addition_requires_review_basis_and_new_pair_review(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, generation_calls=4)
    source = prefix + "abstract"
    review = passed()
    review["missing_contributions"] = [{"reason": "omitted", "source_locations": [source]}]
    addition = {"target": "missing-0", "action": "add", "reason": "omitted method"}
    complete = passed(2)
    complete["point_reviews"].append({"point_id": "NP-2", "status": "pass"})
    complete["comparisons"] = [{"point_ids": ["NP-1", "NP-2"], "relation": "distinct",
                                "reason": "different", "source_locations": [source]}]
    client.steps = [
        ["body-1"], {"points": [point(source)]}, review,
        {"candidate_version": 1, "repairs": [{**addition, "points": [point(prefix + "full_text[0:4000]")]}]},
        {"candidate_version": 1, "repairs": [{**addition, "points": [point(source, "omitted")]}]},
        {**complete, "comparisons": []}, complete,
    ]
    assert [p.point_id for p in extract(agent, digest)] == ["NP-1", "NP-2"]
    assert len(agent.last_trace["versions"]) == 2


def test_no_approved_point_fails_closed_at_budget(tmp_path):
    agent, client, digest, prefix = setup(tmp_path, generation_calls=1)
    source = prefix + "abstract"
    client.steps = [{"points": [point(source)]}, needs_revision(source)]
    with pytest.raises(ExtractorHarnessError, match="no semantically approved"):
        extract(agent, digest)
    assert not agent.last_trace["approved_points"]
    assert agent.last_trace["unresolved_points"][0]["point_id"] == "NP-1"


def test_concurrent_workflow_extraction_persists_each_papers_own_trace(tmp_path):
    class ConcurrentClient(Script):
        async def acomplete(self, messages, *, options):
            root = ElementTree.fromstring(messages[1].content)
            metadata = root.find(".//external_content[@origin='paper_metadata']")
            await asyncio.sleep(0)
            if root.find(".//proposal_content") is None:
                self.steps.append({"points": [point(metadata.attrib["source_id"], json.loads(metadata.text))]})
            else:
                self.steps.append(passed())
            return await super().acomplete(messages, options=options)

    workflow = NoveltyWorkflow.default(output_root=tmp_path)
    workflow.point_extractor = NoveltyPointExtractorAgent(ConcurrentClient(), execution_mode="standard")

    async def run(paper_id):
        paper = PaperInput(paper_id=paper_id, title="Synthetic", abstract=paper_id, full_text="Synthetic.")
        state = await workflow._extract_points({"paper": paper, "run_id": "same-run"})
        assert state["novelty_points"][0].claim == paper_id
        assert state["point_coverage"]["semantic_review_passed"]
        assert state["point_coverage"]["unread_segments"] == ["body-1"]

    async def concurrent():
        await asyncio.gather(run("first-paper"), run("second-paper"))

    asyncio.run(concurrent())
    traces = [json.loads(p.read_text()) for p in tmp_path.rglob("point_extraction_trace.json")]
    assert {trace["paper_id"] for trace in traces} == {"first-paper", "second-paper"}
    for trace in traces:
        assert trace["final_points"][0]["claim"] == trace["paper_id"]
