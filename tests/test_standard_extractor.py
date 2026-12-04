"""Frozen PaperInput, native reads and independent, version-bound review."""

import asyncio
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
    after = json.loads(second[-1].content)["agent_status"]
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
    assert feedback.role == "system" and json.loads(feedback.content)["error"]["field"] == field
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
