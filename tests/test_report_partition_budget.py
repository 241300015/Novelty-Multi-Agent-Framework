"""The formal Coordinator partitions wire input and keeps synthesis calls available."""
import io
import json
import urllib.error

import pytest

from backend.env import ChatMessage, ModelProfile, ModelResponse, OpenAICompatibleChatClient
from novelty_agent_framework.agents import (
    DemoCoordinator, DemoSearchPlanner, DemoTaskResearcher, NoveltyCoordinatorAgent,
)
from novelty_agent_framework.agents import coordinator as coordinator_module
from novelty_agent_framework.core import RuntimeDebugConfig
from novelty_agent_framework.core.report_adoption import report_review_context
from novelty_agent_framework.schemas import NoveltyBrief, PaperInput
from novelty_agent_framework.schemas.domain import ReviewEvidence
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowConfig, NoveltyWorkflowServices
from test_context_admission import Response, chat_response
from test_report_narrative_contract import _case


def payload(messages):
    content = messages[-1].content
    if "<input_data>" in content:
        return json.loads(content.split("<input_data>", 1)[1].split("</input_data>", 1)[0])
    return json.loads(content.split("输入数据：", 1)[1])


def narrative(ids):
    return {"conclusions": [{"novelty_point_id": pid, "summary": "已根据可用材料完成陈述。"}
                            for pid in ids]}


@pytest.mark.parametrize("split", [False, True])
def test_report_projection_drops_ledgers_and_only_sends_small_cited_excerpts(monkeypatch, split):
    points, cards, reviews, _ = _case(4)
    quote = "该算法从原始观察构建稀疏图并评估复杂度。" * 500
    rows = [ReviewEvidence(evidence_id=f"read-{i}", review_id="r", origin_card_id=cards[0].card_id,
        novelty_point_id=points[0].point_id, work_id="work", artifact_id="body", namespace="research_reference",
        artifact_hash="hash", read_id=f"read-{i}", char_start=0, char_end=len(quote), exact_quote=quote,
        role="body", content_extent="full") for i in range(15)]
    review = reviews[0].model_copy(update={"review_evidence": rows, "summary_harness_state": {
        "audit_blob": "ledger entry" * 20_000}})
    review = type(review).model_validate({**review.model_dump(), "highly_relevant_works": [
        {"work_id": "work", "card_ids": [cards[0].card_id], "evidence_ids": ["read-0"],
         "relevance_reason": "That extract supports comparison."}]})
    reviews[0] = review
    captured = []

    class Client:
        def complete(self, messages, *, options=None):
            data = payload(messages)
            captured.append(data)
            assert "audit_blob" not in messages[-1].content and quote not in messages[-1].content
            assert len(messages[-1].content.encode()) < 40_000
            return ModelResponse(content=json.dumps(narrative([p["point_id"] for p in data["brief"]["novelty_points"]])))

    if split:
        monkeypatch.setattr(coordinator_module, "REPORT_INPUT_TOKEN_LIMIT", 1)
    draft = NoveltyCoordinatorAgent(model_client=Client()).synthesize_draft(
        PaperInput(paper_id="paper", title="Fixture", full_text="body"*100_000),
        brief=NoveltyBrief(paper_summary="Σ" * 100_000, novelty_points=points),
        evidence=cards, novelty_reviews=reviews, rejected_evidence=[], insufficient_final_evidence_points=[])
    assert len(captured) == (4 if split else 1)
    assert [row.novelty_point_id for row in draft.conclusions] == [point.point_id for point in points]
    projected, = report_review_context(review)["review_evidence"]
    assert projected["artifact_id"] == "body"
    assert projected["quote_excerpt"] == quote[:140]
    assert review.review_evidence[0].exact_quote == quote and len(review.review_evidence) == 15


def test_budget_cutoff_keeps_enough_calls_for_provider_context_fallback_and_gate_b(tmp_path, monkeypatch):
    client = OpenAICompatibleChatClient(ModelProfile(alias="test", model="test",
        base_url="http://test.example/v1", api_key="fixture"))
    coordinator = NoveltyCoordinatorAgent(model_client=client)
    calls = []

    def transport(request, **kwargs):
        messages = json.loads(request.data)["messages"]
        user = messages[-1]["content"]
        if user == "plan fixture":
            calls.append("plan")
            return Response(chat_response())
        part = json.loads(user.split("<input_data>", 1)[1].split("</input_data>", 1)[0]) if "<input_data>" in user else json.loads(user.split("输入数据：", 1)[1])
        ids = [point["point_id"] for point in part["brief"]["novelty_points"]]
        calls.append(ids)
        if len(ids) > 1:
            raise urllib.error.HTTPError(request.full_url, 400, "Bad Request", None,
                io.BytesIO(b'{"error":{"code":"context_length_exceeded"}}'))
        reply = chat_response()
        reply["choices"][0]["message"]["content"] = json.dumps(narrative(ids))
        return Response(reply)

    class Coordinator(DemoCoordinator):
        synthesize_draft = staticmethod(coordinator.synthesize_draft)

        def plan_supplement(self, *args, **kwargs):
            pytest.fail("the workflow must not use the report reservation for supplementation")

    class Planner(DemoSearchPlanner):
        def plan(self, point, task):
            client.complete([ChatMessage(role="user", content="plan fixture")])
            return super().plan(point, task)

    monkeypatch.setattr("urllib.request.urlopen", transport)
    workflow = NoveltyWorkflow(
        NoveltyWorkflowServices(coordinator=Coordinator(), task_researcher=DemoTaskResearcher(),
                                search_planner=Planner()),
        NoveltyWorkflowConfig(metadata_verification_enabled=False, runtime_debug=RuntimeDebugConfig(
            output_root=tmp_path/"outputs", archive_root=tmp_path/"archive", max_model_calls=6)))
    result = workflow.run(PaperInput(paper_id="paper", title="Fixture", full_text="paper body",
                                   claimed_contributions=["first point", "second point", "third point"]))
    assert calls == ["plan", "plan", ["NP-1", "NP-2", "NP-3"], ["NP-1"], ["NP-2"], ["NP-3"]]
    assert len(result.report.conclusions) == 3
    assert all(row.verdict is None for row in result.report.conclusions)
    assert any("剩余额度用于生成报告" in limitation for limitation in result.report.limitations)
    assert any(row.reason_code == "synthesis_call_reserve_reached" for row in result.report.recovery_decisions)
    runtime_dir = next((tmp_path/"outputs/paper/runtime").iterdir())
    summary = json.loads((runtime_dir/"summary.json").read_text())
    assert summary["synthesis_budget"]["reserved_synthesis_calls"] == 4
    assert summary["synthesis_budget"]["remaining_model_calls"] == 0
    assert summary["report_partitions"][0]["reason"] == "provider_context_limit"
    assert all(gate["validation_passed"] for gate in summary["integrity_gates"])
