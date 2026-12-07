"""Cross-round reuse still passes the normal Gate A with live ReferenceStore bindings."""
import asyncio
import json

import pytest

from novelty_agent_framework.schemas import PaperInput, NoveltyPointReview
from novelty_agent_framework.schemas.domain import ReviewerSupportReview
from test_reviewer_evidence_repair import BODY_ID
from test_reviewer_failure_classification import local_tool
from test_workflow_reviewer import _workflow


class Reviewer:
    def __init__(self):
        self.cards = []
        self.points = []

    def review(self, request):
        raise AssertionError("expected two-stage review")

    def review_card(self, request):
        self.cards.append(request.cards[0].card_id)
        return ReviewerSupportReview(novelty_point_id=request.novelty_point.point_id,
            support_reason="Fixture supports comparison.", status="reviewed", support_status="usable",
            harness_state={"stage": "complete"})

    def summarize_reviews(self, request, rows):
        self.points.append(request.novelty_point.point_id)
        return NoveltyPointReview(novelty_point_id=request.novelty_point.point_id,
            status="insufficient_evidence", incomplete_reason="semantic_evidence")


@pytest.mark.parametrize("change", ["none", "card", "file", "version", "year", "failed"])
def test_cross_round_card_and_point_reuse(tmp_path, monkeypatch, change):
    monkeypatch.chdir(tmp_path)
    request, _, body_path = local_tool(tmp_path)
    reviewer = Reviewer()
    workflow = _workflow(reviewer=reviewer)
    workflow.reference_store.output_root = tmp_path
    point = request.novelty_point
    card, = request.cards
    state = {
        "paper": PaperInput(paper_id=request.subject_paper_id, title="Fixture", full_text="Body."),
        "novelty_points": [point], "all_research_tasks": request.tasks,
        "validator_accepted_cards": [card], "raw_evidence": request.evidence, "rounds": 1,
    }
    state.update(asyncio.run(workflow._review_evidence(state)))
    state.update(asyncio.run(workflow._validate_synthesis_input(state)))
    assert state["synthesis_integrity"]["validation_passed"]

    if change == "card":
        state["validator_accepted_cards"] = [card.model_copy(update={"confidence": 0.1})]
    elif change == "file":
        body_path.write_text("updated unquoted material", encoding="utf-8")
    elif change in {"version", "year"}:
        manifest = tmp_path / request.subject_paper_id / "references/list.json"
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if change == "version":
            next(row for row in data["artifacts"] if row["artifact_id"] == BODY_ID)["version_label"] = "updated"
        else:
            work = next(row for row in data["works"] if row["work_id"] == request.evidence[0].work_id)
            work["publication_year"] = (work.get("publication_year") or 2000) - 1
        manifest.write_text(json.dumps(data), encoding="utf-8")
    elif change == "failed":
        state["review_card_results"][0]["status"] = "failed"

    result = asyncio.run(workflow._review_evidence({**state, "rounds": 2}))
    reused = change == "none"
    assert reviewer.cards == [card.card_id] * (1 if reused else 2)
    assert reviewer.points == [point.point_id] * (1 if reused else 2)
    assert result["review_card_results"][0]["reused"] is reused
    assert result["review_point_results"][point.point_id]["reused"] is reused
    if reused:
        assert result["review_card_results"][0]["source_round"] == 1
        assert asyncio.run(workflow._validate_synthesis_input(
            {**state, **result}))["synthesis_integrity"]["validation_passed"]
