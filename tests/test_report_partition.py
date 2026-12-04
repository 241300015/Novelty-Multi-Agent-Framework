"""Exercise local admission, independent point histories and atomic report assembly."""
import json
from io import BytesIO
from urllib.error import HTTPError
from xml.etree import ElementTree as ET

import pytest

from backend.env import (
    ContextTokenMeasurement, ModelCallBudgetExceeded, ModelCallOptions, ModelContextAdmissionError,
    OpenAICompatibleChatClient,
)
from novelty_agent_framework.agents.coordinator import NoveltyCoordinatorAgent
from novelty_agent_framework.core.report_partition import input_overflow, point_inputs
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.schemas.domain import NoveltyPointReview
from test_agent_legacy_replay import PAPER
from test_context_admission import Response, chat_response, profile
from test_independent_search_routes import POINT
from standard_chat_fixture import with_chat


def scope(body):
    node = ET.fromstring(body["messages"][1]["content"])
    return json.loads(node.find("scope_xml/*").text)


def fixture(monkeypatch, *, enabled=False, legacy=False, count=None, reply=None, refuse_whole=False):
    measured, sent = [], []

    def counter(body):
        ids = ["legacy"] if legacy else scope(body)
        measured.append(ids)
        size = count(body) if count else (100 if legacy or len(ids) > 1 else 10)
        return ContextTokenMeasurement(size, "fixture")

    def transport(request, **kwargs):
        body = json.loads(request.data)
        ids = scope(body)
        sent.append(body)
        if refuse_whole and len(ids) > 1:
            raise HTTPError("http://fixture.test", 400, "error", {},
                            BytesIO(b'{"error":{"code":"context_length_exceeded"}}'))
        value = reply(body) if reply else {
            "conclusions": [{"novelty_point_id": pid, "summary": pid} for pid in ids],
            "limitations": ["x" * 400] * 12,
        }
        response = chat_response(10)
        response["model"] = body["model"]
        response["choices"][0]["message"] = {"role": "assistant", "content": json.dumps(value)}
        response["choices"][0]["finish_reason"] = "stop"
        return Response(response)

    monkeypatch.setattr("urllib.request.urlopen", transport)
    client = OpenAICompatibleChatClient(with_chat(profile()), token_counter=counter)
    agent = NoveltyCoordinatorAgent(
        model_client=client, execution_mode="legacy" if legacy else "standard",
        standard={"compression": {"enabled": enabled, "margin_tokens": 0}},
        model_options=ModelCallOptions(max_tokens=20),
    )
    points = [POINT.model_copy(update={"point_id": pid}) for pid in ("A", "B")]
    brief = agent.plan(PAPER, points=points, attempt=1)
    reviews = [NoveltyPointReview(novelty_point_id=p.point_id, status="insufficient_evidence",
                                 incomplete_reason="semantic_evidence") for p in points]

    def run():
        return agent.synthesize_draft(PAPER, brief=brief, evidence=[], novelty_reviews=reviews,
                                      rejected_evidence=["Retain shared rejection"], insufficient_final_evidence_points=[])
    return run, measured, sent


@pytest.mark.parametrize("enabled", [False, True])
def test_two_whole_points_separate_histories_and_individually_long_limitations(monkeypatch, enabled):
    run, measured, sent = fixture(monkeypatch, enabled=enabled)
    result = run()
    assert measured == [["A", "B"], ["A"], ["B"], ["A"], ["B"]]
    assert [scope(b) for b in sent] == [["A"], ["B"]]
    assert all(len(b["messages"]) == 2 and "Retain shared rejection" in b["messages"][1]["content"] for b in sent)
    assert [c.novelty_point_id for c in result.conclusions] == ["A", "B"]
    assert result.point_limitations == {p: ["x" * 400] * 12 for p in ("A", "B")}
    assert not result.limitations


@pytest.mark.parametrize("enabled", [False, True])
@pytest.mark.parametrize("slots,invalid,expected", [(1, False, 0), (2, False, 2), (2, True, 1)])
def test_split_respects_minimum_remaining_calls(monkeypatch, tmp_path, enabled, slots, invalid, expected):
    run, _, sent = fixture(monkeypatch, enabled=enabled, reply=(lambda body: {"conclusions": []}) if invalid else None)
    config = RuntimeDebugConfig(output_root=tmp_path, max_model_calls=slots, trajectory="metadata")
    with RuntimeArtifactManager("paper", config=config) as runtime:
        if expected == 2:
            assert len(run().conclusions) == 2
        else:
            with pytest.raises(ModelCallBudgetExceeded, match="model_call_budget_exhausted"):
                run()
        assert runtime.budget_snapshot()["model_calls"]["used"] == len(sent) == expected
    events = map(json.loads, (runtime.run_dir / "events.jsonl").read_text(encoding="utf-8").splitlines())
    denied = [(e["code"], e["metrics"]) for e in events if e["kind"] == "model.denied"]
    assert denied == ([] if expected == 2 else [
        ("model_call_budget_exhausted", {"remaining": 1, "required": 2})
    ])


def test_fit_uses_whole_report_and_legacy_keeps_refusal(monkeypatch):
    run, _, sent = fixture(monkeypatch, count=lambda body: 10)
    assert len(run().conclusions) == 2 and len(sent) == 1
    run, _, sent = fixture(monkeypatch, legacy=True)
    with pytest.raises(ModelContextAdmissionError):
        run()
    assert not sent


def test_verified_provider_overflow_partitions_after_charging_first_dispatch(monkeypatch, tmp_path):
    run, _, sent = fixture(monkeypatch, count=lambda body: 10 * len(scope(body)), refuse_whole=True)
    with RuntimeArtifactManager("paper", config=RuntimeDebugConfig(output_root=tmp_path, max_model_calls=3)) as runtime:
        assert len(run().conclusions) == 2
        assert runtime.budget_snapshot()["model_calls"]["used"] == 3
    assert [scope(b) for b in sent] == [["A", "B"], ["A"], ["B"]]


def test_provider_overflow_does_not_send_any_point_if_one_is_not_smaller(monkeypatch):
    run, _, sent = fixture(monkeypatch, count=lambda body: 10 if scope(body) == ["A"] else 20,
                           refuse_whole=True)
    with pytest.raises(ModelContextAdmissionError):
        run()
    assert [scope(b) for b in sent] == [["A", "B"]]


def test_second_point_too_large_stops_before_sending_first(monkeypatch):
    run, measured, sent = fixture(monkeypatch, count=lambda body: 10 if scope(body) == ["A"] else 100)
    with pytest.raises(ModelContextAdmissionError, match="CONTEXT_LIMIT_EXCEEDED"):
        run()
    assert measured == [["A", "B"], ["A"], ["B"]] and not sent


def test_cross_point_response_can_only_be_repaired_in_the_same_history(monkeypatch):
    def answer(body):
        pid, = scope(body)
        wrong = pid == "A" and len(body["messages"]) == 2
        return {"conclusions": [{"novelty_point_id": "B" if wrong else pid, "summary": "draft"}]}

    run, _, sent = fixture(monkeypatch, reply=answer)
    assert [c.novelty_point_id for c in run().conclusions] == ["A", "B"]
    assert [(scope(b), len(b["messages"])) for b in sent] == [(["A"], 2), (["A"], 4), (["B"], 2)]


def test_oversized_correction_is_not_restarted_or_repartitioned(monkeypatch):
    run, _, sent = fixture(monkeypatch, count=lambda body: 10 if len(body["messages"]) == 2 else 100,
                           reply=lambda body: {"conclusions": []})
    with pytest.raises(ModelContextAdmissionError):
        run()
    assert [scope(b) for b in sent] == [["A", "B"]]


def test_partition_never_drops_unknown_owners_or_shared_constraints():
    data = {"brief": {"novelty_points": [{"point_id": p} for p in "AB"], "research_tasks": []},
            "novelty_reviews": [{"novelty_point_id": p} for p in "AB"], "evidence": [],
            "rejected_evidence": ["rejected"], "insufficient_final_evidence_points": [{"novelty_point_id": "B"}]}
    first, second = point_inputs(data)
    assert not first[1]["insufficient_final_evidence_points"]
    assert second[1]["insufficient_final_evidence_points"] == data["insufficient_final_evidence_points"]
    assert first[1]["rejected_evidence"] == second[1]["rejected_evidence"] == ["rejected"]
    data["brief"]["research_tasks"].append({"novelty_point_id": "C"})
    with pytest.raises(ValueError, match="outside"):
        list(point_inputs(data))


def test_only_verified_input_overflow_can_change_request_scope():
    a = dict(decision="reject", code="CONTEXT_LIMIT_EXCEEDED", input_tokens=101, input_budget=100,
             output_tokens_reserved=10, output_limit=10)
    assert input_overflow(a)
    for change in [dict(decision="allow"), dict(code="CONTEXT_MEASUREMENT_UNAVAILABLE"),
                   dict(output_limit=9), dict(input_budget=0), dict(input_tokens=None), dict(input_tokens=100)]:
        assert not input_overflow({**a, **change})
