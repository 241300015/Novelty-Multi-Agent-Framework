"""Replay the archived NP-3 receipts using only a temporary reference store."""
import asyncio
import json

import pytest

from novelty_agent_framework.agents.reviewer_standard_tools import CardReader
from novelty_agent_framework.core.integrity_gates import validate_review_integrity
from novelty_agent_framework.schemas import NoveltyPointReview, PaperInput, TaskResearchResult
from novelty_agent_framework.schemas.references import ArtifactRole
from novelty_agent_framework.workflows.report_materials import ReportMaterialStop, report_material_check
from test_reviewer_evidence_repair import BODY_ID, CARD_ID, STAGE
from test_reviewer_failure_classification import local_tool


@pytest.fixture
def report(tmp_path):
    request, reader, path = local_tool(tmp_path)
    stage = json.loads(STAGE.read_text(encoding="utf-8"))
    task, = (TaskResearchResult.model_validate(row) for row in stage["task_research_results"]
             if any(card["card_id"] == CARD_ID for card in row["evidence_cards"]))
    review = NoveltyPointReview(novelty_point_id=request.novelty_point.point_id,
                                status="insufficient_evidence", incomplete_reason="semantic_evidence")
    state = dict(paper=PaperInput(paper_id=request.subject_paper_id, title="Target", full_text="body"),
                 novelty_points=[request.novelty_point], all_research_tasks=request.tasks,
                 task_research_results=[task], evidence_cards=request.cards,
                 raw_evidence=request.evidence, novelty_reviews=[review])
    return state, request, reader, path


def test_repeated_originals_must_agree(report):
    state, request, reader, _ = report
    task, = state["task_research_results"]
    read_id = request.evidence[0].provenance["read_id"]
    copies = [r for r in task.read_results if r.read_id == read_id]
    assert len(copies) > 1 and copies[0].content_extent is None
    check = report_material_check(state, reader.reader.reference_store)
    check()
    check()
    copies[-1].text = "!" + copies[-1].text[1:]
    with pytest.raises(ReportMaterialStop, match="/receipts/invalid"):
        check()


@pytest.mark.parametrize("legacy", ["implicit_namespace", "canonical_record"])
def test_legacy_card_bindings(report, legacy):
    state, request, reader, _ = report
    store = reader.reader.reference_store
    item, = request.evidence
    if legacy == "implicit_namespace":
        task, = state["task_research_results"]
        original = next(e for e in task.evidence if e.evidence_id == item.evidence_id)
        for evidence in (item, original):
            evidence.provenance.pop("artifact_namespace")
    else:
        manifest = store.load_manifest(request.subject_paper_id)
        artifact = next(a for a in manifest.artifacts if a.artifact_id == item.artifact_id)
        work = next(w for w in manifest.works if w.work_id == item.work_id)
        work.canonical_source_record_id = artifact.source_record_id
        artifact.source_record_id = None
        store.persist_manifest(request.subject_paper_id, manifest)
    check = report_material_check(state, store)
    check()
    check()


@pytest.mark.parametrize("auxiliary", ["whitespace", "metadata"])
def test_reviewer_auxiliary_read_stays_valid_only_while_available(report, auxiliary):
    state, request, reader, path = report
    store = reader.reader.reference_store
    if auxiliary == "metadata":
        manifest = store.load_manifest(request.subject_paper_id)
        next(a for a in manifest.artifacts if a.artifact_id == BODY_ID).role = ArtifactRole.METADATA
        store.persist_manifest(request.subject_paper_id, manifest)
        start, size = 0, 32
    else:
        start = next(i for i, c in enumerate(path.read_bytes().decode("utf-8")) if c.isspace())
        size = 1
    tool = CardReader(request, reader)
    args = tool.args_schema(artifact_id=BODY_ID, char_start=start, max_chars=size)
    assert tool.verify(asyncio.run(tool.ainvoke(args, scope=request))).status == "ok"
    review = state["novelty_reviews"][0].model_copy(update={
        "reader_observations": list(tool.ledger.audits.values()),
        "review_evidence": list(tool.ledger.evidence.values()),
    })
    rows = [dict(novelty_point_id=review.novelty_point_id, card_id=CARD_ID, index=0,
                 status="completed", review=review.model_dump(mode="json"))]
    gate = validate_review_integrity(
        [review], evidence_cards=request.cards, evidence=request.evidence, tasks=request.tasks,
        novelty_points=[request.novelty_point], paper_id=request.subject_paper_id,
        reference_store=store, card_reviews=rows,
    )
    assert not gate.rejected
    state["novelty_reviews"] = list(gate.reviews)
    check = report_material_check(state, store)
    check()
    check()
    path.unlink()
    with pytest.raises(ReportMaterialStop, match="/receipts/"):
        check()
