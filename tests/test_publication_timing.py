"""Publication years remain a separate, source-bound fact across the standard path."""
from __future__ import annotations

import asyncio
import json
from types import SimpleNamespace

import pytest

from novelty_agent_framework.core.integrity_gates import validate_report_integrity
from novelty_agent_framework.core.publication_timing import cutoff_from_paper, publication_scope, publication_timing
from novelty_agent_framework.core.report_binding import assemble_report_from_draft
from novelty_agent_framework.core.reviewer_publication import ReviewDates
from novelty_agent_framework.schemas import ReportNarrativeDraft
from novelty_agent_framework.agents.evidence_reviewer import _compact_summary_rows, _summary_model_rows
from test_agent_legacy_replay import PAPER
from test_reviewer_failure_classification import local_tool
from test_standard_research import researcher, run, task_request
from test_standard_research_recovery import decisions
from test_standard_reviewer import Client, card, judgment, point, reviewer, sample, single


@pytest.mark.parametrize("metadata,year", [
    ({}, None), ({"year": "2024", "doi": "10.2024/test"}, None), ({"publication_year": "2024-07-21"}, None),
    ({"publication_year": "2023", "publication_cutoff_year": "2024"}, None),
    ({"publication_year": "２０２４"}, None), ({"publication_year": "2099"}, None),
    ({"PUBLICATION_YEAR": " 2024 "}, 2024), ({"publication_cutoff_year": "2023"}, 2023),
])
def test_only_unambiguous_explicit_target_years_enter_standard_requests(metadata, year):
    paper = PAPER.model_copy(update={"metadata": metadata})
    assert cutoff_from_paper(paper) == year
    legacy = SimpleNamespace(config=SimpleNamespace(execution_mode="legacy"))
    standard = SimpleNamespace(config=SimpleNamespace(execution_mode="standard"))
    assert publication_scope(paper, legacy) == {}
    assert publication_scope(paper, standard) == ({"publication_cutoff_year": year} if year else {})
    for request in (task_request(), single()):
        raw = request.model_dump(mode="json")
        assert "publication_cutoff_year" not in raw
        assert "publication_cutoff_year" not in json.loads(request.model_dump_json())
        with pytest.raises(ValueError):
            type(request).model_validate({**raw, "publication_cutoff_year": "2025"})


@pytest.mark.parametrize("cutoff,years,reason", [
    (None, [2019], "target_year_unknown"), (2020, [], "source_year_unknown"),
    (2020, [2019, 2018], "conflicting_years"), (2020, [2020], "same_year"),
    (2020, [2021], "after_cutoff"), (2020, [2019, 2019], "earlier_year"),
])
def test_year_precision(cutoff, years, reason):
    timing = publication_timing(cutoff, years)
    assert timing["publication_years"] == sorted(set(years))
    assert timing["time_reason"] == reason
    assert (timing["time_relation"] == "earlier_year") == (reason == "earlier_year")


def test_receipt_alone_cannot_prove_an_earlier_year():
    req = single().model_copy(update={"publication_cutoff_year": 2024})
    req.evidence[0].provenance.update(publication_years=[2018], time_relation="earlier_year")
    facts = ReviewDates.for_request(req, None).evidence(req.evidence[0])
    assert facts["publication_years"] == [2018] and facts["time_relation"] == "unverified"


@pytest.mark.parametrize("cutoff,expected", [(2024, "unverified"), (2025, "earlier_year")])
def test_researcher_recovery_binds_cutoff_and_returns_order_with_receipt(tmp_path, monkeypatch, cutoff, expected):
    role = researcher(tmp_path, monkeypatch)
    req = task_request().model_copy(update={"publication_cutoff_year": cutoff})
    result, sent = run(monkeypatch, role, decisions(), req)
    evidence, = result.evidence
    receipt = json.loads(sent[3]["messages"][-1]["content"])["data"]
    facts = receipt["publication_timing"][evidence.evidence_id]
    assert facts["publication_years"] == [2024] and facts["publication_cutoff_year"] == cutoff
    assert facts["time_relation"] == expected
    assert all(evidence.provenance[k] == v for k, v in facts.items())
    invocation = evidence.provenance["invocation_id"]
    assert role.recover_checkpoint(req, invocation_id=invocation) == result
    with pytest.raises(ValueError):
        role.recover_checkpoint(req.model_copy(update={"publication_cutoff_year": None}), invocation_id=invocation)


def test_bound_metadata_overrides_neither_source_changes_nor_future_work(tmp_path):
    req, reader, _ = local_tool(tmp_path)
    store = reader.reader.reference_store
    item = req.evidence[0]
    manifest = store.load_manifest(req.subject_paper_id)
    work = next(w for w in manifest.works if w.work_id == item.work_id)
    artifact = next(a for a in manifest.artifacts if a.artifact_id == item.artifact_id)
    record = next(r for r in manifest.source_records if r.source_record_id == artifact.source_record_id)
    req = req.model_copy(update={"publication_cutoff_year": 2025})
    work.publication_year, record.publication_year = 2023, 2024
    store.persist_manifest(req.subject_paper_id, manifest)
    facts = ReviewDates.for_request(req, reader).evidence(item)
    assert facts["time_reason"] == "conflicting_years" and facts["publication_years"] == [2023, 2024]
    item.provenance["publication_years"] = [2023]
    with pytest.raises(ValueError, match="differ"):
        ReviewDates.for_request(req, reader).evidence(item)
    item.provenance.pop("publication_years")
    work.publication_year = 2026
    store.persist_manifest(req.subject_paper_id, manifest)
    with pytest.raises(ValueError, match="cutoff"):
        ReviewDates.for_request(req, reader).evidence(item)


def test_report_gate_detects_removed_date_warning():
    req, rows, _ = sample()
    review = asyncio.run(reviewer(Client(point("C-1", insufficient=True))).summarize_reviews(req, rows))
    draft = ReportNarrativeDraft(conclusions=[{"novelty_point_id": req.novelty_point.point_id,
                                                "summary": "对照文献披露了对应机制。"}])
    bound = dict(novelty_reviews=[review], novelty_points=[req.novelty_point], evidence_cards=req.cards)
    report = assemble_report_from_draft(draft, paper_id=req.subject_paper_id, **bound)
    notes = [n for n in report.limitations if "发表先后待核" in n]
    assert len(notes) == 1 and "不能证明" in notes[0]
    assert not any("publication_limits" in x for x in validate_report_integrity(report, **bound).issues)
    report.limitations.remove(notes[0])
    checked = validate_report_integrity(report, **bound)
    assert not checked.validation_passed and any("publication_limits" in x for x in checked.issues)


def test_single_card_handoff_persists_original_years_and_cannot_promote_copied_order():
    req = single().model_copy(update={"publication_cutoff_year": 2025})
    req.evidence[0].provenance.update(publication_years=[2024], time_relation="earlier_year")
    client = Client(card(judgment()))
    agent = reviewer(client)
    card_review = asyncio.run(agent.review_card(req))
    rows = [{"index": 0, "card_id": "C-1", "novelty_point_id": "NP-1", "status": "completed",
             "review": card_review.model_dump(mode="json")}]
    compact, _ = _compact_summary_rows(req, rows)
    handle, = _summary_model_rows(compact)[0]["selected_evidence"]
    assert handle["publication_years"] == [2024] and handle["time_relation"] == "unverified"
    rows[0]["review"]["harness_state"]["publication_timing"]["E-1"].update(
        time_relation="earlier_year", time_reason="earlier_year")
    failed = asyncio.run(agent.summarize_reviews(req, rows))
    assert failed.incomplete_reason == "technical_error" and len(client.calls) == 1


def test_publication_rechecks_target_even_if_both_review_and_report_claim_earlier():
    req, rows, _ = sample()
    review = asyncio.run(reviewer(Client(point("C-1", insufficient=True))).summarize_reviews(req, rows))
    for value in review.summary_harness_state["publication_timing"].values():
        value.update(publication_timing(2025, [2024]))
    draft = ReportNarrativeDraft(conclusions=[{"novelty_point_id": req.novelty_point.point_id,
                                              "summary": "对照文献披露了对应机制。"}])
    bound = dict(novelty_reviews=[review], novelty_points=[req.novelty_point], evidence_cards=req.cards)
    report = assemble_report_from_draft(draft, paper_id=req.subject_paper_id, **bound)
    target = PAPER.model_copy(update={"paper_id": req.subject_paper_id, "metadata": {}})
    check = validate_report_integrity(report, target_paper=target, evidence=req.evidence, **bound)
    assert not check.validation_passed and any("publication_timing" in x for x in check.issues)
