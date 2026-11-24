"""Reviewer 在 TaskResearcher 主链中的集成契约。"""

from __future__ import annotations

import asyncio
import json

import pytest

from novelty_agent_framework.agents import DemoCoordinator, DemoPointExtractor, DemoSearchPlanner, DemoTaskResearcher
from novelty_agent_framework.ports import ReviewResult, ValidationResult
from novelty_agent_framework.core.report_binding import assemble_report_from_draft
from novelty_agent_framework.schemas import (
    Evidence,
    EvidenceCard,
    EvidenceReviewDecision,
    EvidenceReviewIssue,
    EvidenceSource,
    IssueSeverity,
    NoveltyBrief,
    NoveltyPoint,
    NoveltyPointReview,
    PaperInput,
    ResearchTask,
    ReviewVerdict,
    ReportNarrativeDraft,
)
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowServices


@pytest.fixture(autouse=True)
def _isolated_outputs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def _paper() -> PaperInput:
    return PaperInput(paper_id="review", title="Review", full_text="body")


def _task() -> ResearchTask:
    return ResearchTask(task_id="T1", novelty_point_id="NP1", task_type="prior", language="en")


def _point() -> NoveltyPoint:
    return NoveltyPoint(point_id="NP1", claim="claim")


def _card(card_id: str) -> EvidenceCard:
    return EvidenceCard(
        card_id=card_id,
        task_id="T1",
        novelty_point_id="NP1",
        document_title="Paper",
        main_contribution="Contribution",
        sources=[EvidenceSource(title="Paper", quote="quote")],
        relevance=0.9,
        confidence=0.8,
    )


class RecordingReviewer:
    def __init__(self, result: ReviewResult | None = None, crash: bool = False):
        self.result = result
        self.crash = crash
        self.cards = ()

    def review(self, cards, *, points, tasks):
        self.cards = tuple(cards)
        if self.crash:
            raise RuntimeError("boom")
        assert self.result is not None
        return self.result


class FilteringValidator:
    def validate(self, cards, *, tasks, **context):
        return ValidationResult(
            accepted=(cards[0],),
            rejected=((cards[1].card_id, "validator_reject"),),
        )


def _workflow(*, reviewer=None, validator=None) -> NoveltyWorkflow:
    return NoveltyWorkflow(
        NoveltyWorkflowServices(
            coordinator=DemoCoordinator(),
            task_researcher=DemoTaskResearcher(),
            search_planner=DemoSearchPlanner(),
            point_extractor=DemoPointExtractor(),
            validator=validator,
            reviewer=reviewer,
        )
    )


def _state(cards):
    return {
        "paper": _paper(),
        "raw_evidence_cards": cards,
        "all_research_tasks": [_task()],
        "novelty_points": [_point()],
        "task_research_results": [],
        "rejected_evidence": [],
    }


def test_validator_rejections_never_reach_reviewer():
    accepted, rejected = _card("accepted"), _card("rejected")
    decision = EvidenceReviewDecision(
        card_id="accepted", verdict=ReviewVerdict.ACCEPT, reviewed_confidence=0.8
    )
    reviewer = RecordingReviewer(
        ReviewResult(accepted=(accepted,), rejected=(), needs_more=(), decisions=(decision,))
    )
    workflow = _workflow(reviewer=reviewer, validator=FilteringValidator())
    validated = asyncio.run(workflow._validate_evidence(_state([accepted, rejected])))
    reviewed = asyncio.run(workflow._review_evidence({**_state([accepted, rejected]), **validated}))
    assert [card.card_id for card in reviewer.cards] == ["accepted"]
    assert reviewed["evidence_cards"] == [accepted]
    assert {item.card_id for item in reviewed["rejected_evidence"]} == {"rejected"}


def test_reject_and_needs_more_do_not_enter_final_evidence():
    rejected, more = _card("reject"), _card("more")
    issue = EvidenceReviewIssue(
        code="unsupported_overlap", message="unsupported", severity=IssueSeverity.WARNING
    )
    decisions = (
        EvidenceReviewDecision(card_id="reject", verdict=ReviewVerdict.REJECT, issues=[issue], reviewed_confidence=0.2),
        EvidenceReviewDecision(card_id="more", verdict=ReviewVerdict.NEEDS_MORE_EVIDENCE, reviewed_confidence=0.4),
    )
    reviewer = RecordingReviewer(
        ReviewResult(accepted=(), rejected=(("reject", "unsupported"),), needs_more=("more",), decisions=decisions)
    )
    state = {**_state([rejected, more]), "validator_accepted_cards": [rejected, more]}
    result = asyncio.run(_workflow(reviewer=reviewer)._review_evidence(state))
    assert result["evidence_cards"] == []
    assert {item.card_id for item in result["rejected_evidence"]} == {"reject"}
    assert {item.code for item in result["issues"]} == {"unsupported_overlap", "needs_more_evidence"}
    persisted = json.loads(open("outputs/review/evidence-cards.json", encoding="utf-8").read())
    assert len(persisted["review_decisions"]) == 2


def test_reviewer_none_transparently_preserves_legacy_format():
    card = _card("accepted")
    result = asyncio.run(
        _workflow()._review_evidence({**_state([card]), "validator_accepted_cards": [card]})
    )
    assert result["evidence_cards"] == [card]
    persisted = json.loads(open("outputs/review/evidence-cards.json", encoding="utf-8").read())
    assert "validator_accepted_cards" not in persisted
    assert "review_decisions" not in persisted
    assert result["issues"][0].code == "reviewer_unavailable"
    assert result["issues"][0].severity == IssueSeverity.ERROR
    assert result["novelty_reviews"][0].incomplete_reason == "technical_error"


def test_reviewer_crash_is_fail_closed_and_audited():
    card = _card("accepted")
    result = asyncio.run(
        _workflow(reviewer=RecordingReviewer(crash=True))._review_evidence(
            {**_state([card]), "validator_accepted_cards": [card]}
        )
    )
    assert result["evidence_cards"] == []
    assert result["rejected_evidence"][0].reason == "review_failed"
    assert result["issues"][0].code == "review_failed"
    assert result["novelty_reviews"][0].incomplete_reason == "technical_error"


@pytest.mark.parametrize("failure_stage", ["point", "card", "summary"])
def test_reviewer_execution_failure_remains_technical_in_report(failure_stage):
    class FailingReviewer:
        async def review(self, request):
            raise RuntimeError("review service unavailable")

    class FailingTwoStageReviewer(FailingReviewer):
        async def review_card(self, request):
            if failure_stage == "card":
                raise RuntimeError("reader unavailable")
            return {"novelty_point_id": "NP1", "status": "insufficient_evidence",
                    "incomplete_reason": "semantic_evidence"}

        async def summarize_reviews(self, request, rows):
            raise RuntimeError("summary service unavailable")

    card = _card("accepted").model_copy(update={"evidence_ids": ["E1"]})
    evidence = Evidence(evidence_id="E1", work_id="W1", artifact_id="A1",
                        novelty_point_id="NP1", task_id="T1", quote="quote",
                        interpretation="partial overlap", confidence=0.8)
    reviewer = FailingReviewer() if failure_stage == "point" else FailingTwoStageReviewer()
    state = {**_state([card]), "validator_accepted_cards": [card], "raw_evidence": [evidence]}
    result = asyncio.run(_workflow(reviewer=reviewer)._review_evidence(state))
    review = result["novelty_reviews"][0]
    assert review.incomplete_reason == "technical_error"
    assert result["evidence_cards"] == [card]
    persisted = json.loads(open("outputs/review/reviewer/point-reviews.json", encoding="utf-8").read())
    assert persisted["reviews"][0]["incomplete_reason"] == "technical_error"
    report = assemble_report_from_draft(
        ReportNarrativeDraft.model_validate({"conclusions": [
            {"novelty_point_id": "NP1", "summary": "untrusted narrative"}
        ]}),
        paper_id="review", novelty_reviews=[review], novelty_points=[_point()],
        evidence_cards=[card],
    )
    conclusion = report.conclusions[0]
    assert conclusion.incomplete_reason == "technical_error"
    assert conclusion.verdict is None
    assert "文献比较评审发生技术错误" in conclusion.summary
    assert "关键比较证据不足" not in conclusion.summary


def test_semantic_insufficiency_is_preserved_by_workflow():
    class SemanticReviewer:
        async def review(self, request):
            return NoveltyPointReview(novelty_point_id="NP1", status="insufficient_evidence",
                                      incomplete_reason="semantic_evidence")

    result = asyncio.run(_workflow(reviewer=SemanticReviewer())._review_evidence(_state([])))
    assert result["novelty_reviews"][0].incomplete_reason == "semantic_evidence"
    assert result["issues"] == []


def test_workflow_persists_support_result_and_keeps_point_contract():
    from novelty_agent_framework.schemas import ReviewerSupportReview

    class SupportReviewer:
        async def review(self, request):
            raise AssertionError("two-stage path required")

        async def review_card(self, request):
            return ReviewerSupportReview(novelty_point_id="NP1", status="reviewed",
                support_status="needs_verification", support_reason="局部材料尚需核验",
                harness_state={"stage": "complete"})

        async def summarize_reviews(self, request, rows):
            assert rows[0]["review"]["kind"] == "card_support"
            assert "verdict" not in rows[0]["review"]
            return NoveltyPointReview(novelty_point_id="NP1", status="insufficient_evidence")

    card = _card("accepted").model_copy(update={"evidence_ids": ["E1"]})
    evidence = Evidence(evidence_id="E1", work_id="W1", artifact_id="A1", novelty_point_id="NP1",
                        task_id="T1", quote="quote", interpretation="partial overlap", confidence=0.8)
    state = {**_state([card]), "validator_accepted_cards": [card], "raw_evidence": [evidence]}
    result = asyncio.run(_workflow(reviewer=SupportReviewer())._review_evidence(state))
    assert result["review_card_results"][0]["review"]["support_status"] == "needs_verification"
    assert result["evidence_cards"] == [card]
    assert result["novelty_reviews"][0].verdict is None


def test_review_question_follows_only_the_card_produced_from_the_observed_route(monkeypatch):
    from conftest import independent_route_plan, minimal_v1_search_plan
    from novelty_agent_framework.persistence import persist_workflow_input
    from novelty_agent_framework.schemas.research import TaskResearchRequest, TaskResearchResult
    from novelty_agent_framework.workflows.route_review import card_route_origins, reading_questions_for_cards

    plan = independent_route_plan("T1", "NP1")
    task = _task().model_copy(update={"attempt": 2})
    request = TaskResearchRequest(subject_paper_id="review", run_id="run", novelty_point=_point(),
                                 research_task=task, search_plan=plan)
    observed_at = "2026-01-01T00:00:00Z"
    record = dict(source_id="arxiv", source_record_id="r", work_id="w", title="Paper",
                  source_kind="structured_database", access_status="metadata_only", observed_at=observed_at)
    execution = dict(execution_id="x", run_id="run", tool_name="database_search", source_id="arxiv",
        query="sensor", status="succeeded", started_at=observed_at,
        parameters=dict(task_id="T1", novelty_point_id="NP1", attempt=2, strategy_id="S2", level="route_2"),
        results=[{"source_record_id":"r", "rank":4}])
    bundle = dict(bundle_id="b", producer="database_search", source_records=[record],
        search_executions=[execution, {**execution, "execution_id":"retry"},
            {**execution, "run_id":"old", "parameters":{**execution["parameters"],
                "strategy_id":"S1", "level":"route_1"}}])
    source = Evidence(evidence_id="e", work_id="w", artifact_id="a", novelty_point_id="NP1", task_id="T1",
        quote="quote", interpretation="reading", confidence=.8,
        provenance={"artifact_namespace":"research_reference", "source_record_id":"r"})
    cited = source.model_copy(update={"evidence_id":"c", "provenance":{"artifact_namespace":"subject_reference"}})
    other = source.model_copy(update={"evidence_id":"o", "provenance":{
        "artifact_namespace":"research_reference", "source_record_id":"unmatched"}})
    cards = [_card(e.evidence_id).model_copy(update={"evidence_ids":[e.evidence_id]})
             for e in (source, cited, other)]
    result = TaskResearchResult(task_id="T1", novelty_point_id="NP1", status="completed", steps_used=1,
        evidence_cards=cards, evidence=[source,cited,other], research_bundles=[bundle])
    received = {}

    class Reviewer:
        def review(self, request):
            raise AssertionError("expected a two-stage review")

        async def review_card(self, request):
            from novelty_agent_framework.schemas import ReviewerSupportReview
            card = request.cards[0]
            received[card.card_id] = request
            return ReviewerSupportReview(novelty_point_id="NP1", status="reviewed",
                support_status="needs_verification", support_reason="核验", harness_state={"stage":"complete"})

        async def summarize_reviews(self, request, rows):
            return NoveltyPointReview(novelty_point_id="NP1", status="insufficient_evidence")

    async def research(request):
        return result

    workflow = _workflow(reviewer=Reviewer())
    persist_workflow_input(_paper(), run_id="run", output_root=workflow.output_root)
    monkeypatch.setattr(workflow.services.task_researcher, "ainvoke", research)
    task_state = asyncio.run(workflow._run_research_task({
        "subject_paper_id":"review", "run_id":"run", "current_task":task,
        "current_point":_point(), "current_search_plan":plan,
    }))
    scoped = task_state["task_research_results"][0]
    assert (scoped.run_id, scoped.attempt) == ("run", 2)
    question = plan.strategies[1].verify_on_read
    assert [row.model_dump() for row in scoped.card_route_origins["e"]] == [
        {"work_id":"w", "source_id":"arxiv", "strategy_id":"S2", "rank":4, "reading_question":question}
    ]
    archived = json.loads((workflow.output_root / "review/research-runs/NP1/T1/attempt-2.json").read_text())
    assert archived["card_route_origins"] == scoped.model_dump()["card_route_origins"]
    review_state = {**_state(cards), **task_state, "validator_accepted_cards":cards, "run_id":"run"}
    asyncio.run(workflow._review_evidence(review_state))
    assert {cid: req.planner_reading_questions for cid, req in received.items()} == {
        "e":{"e":[question]}, "c":{}, "o":{}}
    # Exercise both wire projections with the same producer-bound card and archived route.
    from test_reviewer_controlled_reading import ChoosingClient, reviewer
    for enabled in (False, True):
        client = ChoosingClient(read=False)
        reviewed = asyncio.run(reviewer(client, planner_reading_guidance=enabled).review_card(received["e"]))
        assert reviewed.status.value == "reviewed"
        model_input = json.loads(client.calls[0][0][1].content)
        guidance = model_input.pop("planner_reading_guidance", None)
        assert (guidance["items_to_check"] if guidance else []) == ([question] if enabled else [])
        assert question not in json.dumps(model_input)
    assert received["e"].planner_reading_questions == {"e": [question]}
    workflow.services.reviewer.accepts_planner_reading_questions = False
    received.clear()
    asyncio.run(workflow._review_evidence(review_state))
    assert {cid: req.planner_reading_questions for cid, req in received.items()} == {"e": {}, "c": {}, "o": {}}
    assert scoped.card_route_origins["e"][0].reading_question == question
    assert result.evidence_cards == cards

    assert reading_questions_for_cards(cards, [scoped], run_id="another") == {}
    duplicate_attempt = scoped.model_copy(update={"attempt":3})
    assert reading_questions_for_cards(cards, [scoped, duplicate_attempt], run_id="run") == {}
    assert card_route_origins(request, duplicate_attempt) == {}
    assert card_route_origins(request.model_copy(update={"search_plan":minimal_v1_search_plan("T1", "NP1")}),
                              result) == {}

    # Older cards have no namespace; their actual read or source record still binds the work.
    from novelty_agent_framework.schemas.references import ArtifactNamespace
    from novelty_agent_framework.schemas.research_tools import ReferenceReadResult
    read = ReferenceReadResult(namespace="research_reference", read_id="read", work_id="w", artifact_id="a",
                               role="abstract", char_start=0, char_end=5, text="quote", has_more=False,
                               sha256="a" * 64)
    old = result.model_copy(update={"evidence": [source.model_copy(update={"provenance": {}})],
                                    "evidence_cards": cards[:1], "read_results": [read]})
    assert card_route_origins(request, old) == scoped.card_route_origins
    assert card_route_origins(request, old.model_copy(update={"read_results": []})) == {}
    subject = read.model_copy(update={"namespace": ArtifactNamespace.SUBJECT_REFERENCE})
    assert card_route_origins(request, old.model_copy(update={"read_results": [subject]})) == {}


def test_pending_coverage_scope_is_exposed_without_claiming_complete_contributions():
    class PendingExtractor:
        last_trace = {
            "scope_status": "pending_coverage", "exit_reason": "review_passed",
            "semantic_review_passed": True, "semantic_completeness_verified": False,
            "coverage_complete": False,
            "reading": {"unread_segments": ["segment-2"]},
            "budgets": {"read_chars": 4000},
        }

        def extract(self, *args, **kwargs):
            return [_point()]

    workflow = _workflow()
    workflow.point_extractor = PendingExtractor()
    result = asyncio.run(workflow._extract_points({"paper": _paper()}))
    issue = next(item for item in result["issues"] if item.code == "point_coverage_unresolved")
    assert "不代表已独立验证整篇论文的贡献覆盖" in issue.message
    assert result["novelty_points"] == [_point()]
    assert result["point_coverage"] == {
        "scope_status": "pending_coverage", "exit_reason": "review_passed",
        "semantic_review_passed": True, "semantic_completeness_verified": False,
        "coverage_complete": False, "unread_segments": ["segment-2"], "read_chars": 4000,
    }


def test_scope_limits_survive_report_synthesis():
    from novelty_agent_framework.schemas import WorkflowIssue

    issue = WorkflowIssue(node="extract_points", code="point_coverage_unresolved",
                          message="候选通过模型审核不代表已独立验证整篇论文的贡献覆盖，提取范围仍待核查。")
    state = {"paper": _paper(), "novelty_points": [_point()],
             "brief": NoveltyBrief(paper_summary="summary", novelty_points=[_point()], research_tasks=[]),
             "novelty_reviews": [NoveltyPointReview(novelty_point_id="NP1", status="insufficient_evidence",
                                                    incomplete_reason="material_unavailable")],
             "issues": [issue]}
    report = asyncio.run(_workflow()._synthesize_report(state))["report"]
    assert issue.message in report.limitations
    assert report.conclusions[0].incomplete_reason == "material_unavailable"
