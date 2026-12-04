"""Offline receipt lifecycle tests using persisted originals, the real Builder and Gate A."""

from __future__ import annotations

import asyncio
from copy import deepcopy
from datetime import timedelta
from hashlib import sha256
import json
import os
import sqlite3
import subprocess
import sys

import pytest

from novelty_agent_framework.agents import DefaultEvidenceValidator
from novelty_agent_framework.core.standard_evidence import (
    EvidenceLedger, ResearchClose, SubmitEvidenceTool, checkpoint_path,
)
from novelty_agent_framework.persistence import ReferenceStore, read_only_references
from novelty_agent_framework.schemas import SearchExecution
from novelty_agent_framework.schemas.failures import FailureCode, make_failure
from novelty_agent_framework.tools.reference_reader import ReferenceArtifactReaderTool
from novelty_agent_framework.tools.standard_reader import ReadAccess, StandardReaderTool
from novelty_agent_framework.schemas.research import TargetPaperIdentity
from novelty_agent_framework.tools import EvidenceCardBuilder, ResearcherToolRegistry
from test_evidence_card_builder import NOW, prepare_store, scope
from test_full_text_record_reader import corpus
from test_reader_namespace_chain import PAPER_ID, _scope
from test_standard_read_access import database, materials, reference
from test_standard_reader import blocked, invoke


QUOTE = "仅离线  – trials."
TEXT = f"prefix\n\n{QUOTE}\n\n{QUOTE}"


@pytest.fixture
def case(tmp_path):
    store = prepare_store(tmp_path)
    manifest = store.load_manifest("paper-1")
    artifacts = []
    for item, content in zip(manifest.artifacts, (TEXT, "Another work."), strict=True):
        store.write_document("paper-1", work_id=item.work_id, artifact_id=item.artifact_id,
                             extension="txt", content=content)
        artifacts.append(item.model_copy(update={"sha256": sha256(content.encode()).hexdigest()}))
    store.persist_manifest("paper-1", manifest.model_copy(update={"artifacts": artifacts}))
    request = scope().model_copy(update={"target_identity": TargetPaperIdentity(title="Distinct target")})
    return EvidenceCardBuilder(store), request


def read(builder, suffix="a", start=0):
    return builder.reference_store.read_document_slice(
        "paper-1", artifact_id=f"art_{suffix}", char_start=start, max_chars=1000,
    )


def issue(ledger, original):
    return [s["span_ref"] for s in ledger.issue_spans(original)]


def submit(*refs, supersedes=None):
    return {
        "card": {
            "main_contribution": "Selective update", "overlaps": ["F1"], "differences": [],
            "possible_baseline": True, "relevance": 0.7, "confidence": 0.8,
            "quote_selections": [
                {"span_ref": ref, "interpretation": "Offline only", "confidence": 0.8} for ref in refs
            ],
        },
        "supersedes": supersedes,
    }


def close(*ids, withdraw=()):
    return {
        "keep": list(ids), "withdraw": [{"receipt_id": i, "reason": "Insufficient"} for i in withdraw],
        "scope_note": "Checked task scope", "open_questions": ["Latency?"],
        "no_evidence_reason": None if ids else "No usable evidence in scope",
    }


def restore(case, ledger, **kwargs):
    return EvidenceLedger.restore(*case, invocation_id=ledger.invocation_id, **kwargs)


def test_tool_exact_repeated_quote_replay_and_validator(case):
    builder, req = case
    ledger = EvidenceLedger(*case)
    original = read(builder, start=6)
    spans = ledger.issue_spans(original, source_record_id="src_a")
    assert len(spans) == 2
    chosen = spans[-1]
    assert original.text[chosen["start"]:chosen["end"]] == QUOTE
    ref = chosen["span_ref"]
    registry = ResearcherToolRegistry([SubmitEvidenceTool(ledger)])
    for _ in range(10):
        observed = asyncio.run(registry.execute("submit_evidence", submit(ref), scope=req))
        assert observed.succeeded, observed.error
        assert registry.project_model_context("submit_evidence", observed) == observed.payload
        assert ledger.active_receipts == [observed.payload]
    with sqlite3.connect(ledger.path) as db:
        assert db.execute("SELECT COUNT(*) FROM events WHERE kind='submit'").fetchone()[0] == 1
    receipt = observed.payload["receipt_id"]
    result = restore(case, ledger).close(close(receipt), steps_used=4, warnings=["task note"])
    restored = restore(case, ledger)
    assert restored.close(close(receipt)) == result
    assert result.status == "completed" and result.read_results == [original]
    close_audit = result.card_generation_audit[-1]
    assert close_audit["close_verified"]
    assert (close_audit["run_id"], close_audit["point_id"], close_audit["task_id"], close_audit["attempt"]) == (
        req.run_id, req.novelty_point.point_id, req.research_task.task_id, req.research_task.attempt,
    )
    assert "Latency?" in str(result.warnings)
    evidence, = result.evidence
    assert evidence.quote == QUOTE
    assert evidence.locator.char_start == TEXT.rindex(QUOTE)
    assert evidence.locator.char_end == len(TEXT)
    assert evidence.provenance["span_ref"] == ref
    assert evidence.provenance["sha256"] == original.sha256
    assert evidence.provenance["source_record_id"] == "src_a"
    assert evidence.provenance["time_relation"] == "unverified"
    checked = DefaultEvidenceValidator().validate(
        result.evidence_cards, tasks=[req.research_task], evidence=result.evidence,
        novelty_points=[req.novelty_point], paper_id=req.subject_paper_id,
        reference_store=builder.reference_store,
    )
    assert checked.accepted == tuple(result.evidence_cards), checked.rejected


def test_revise_withdraw_recover_and_reject_invalid_dispositions(case):
    ledger = EvidenceLedger(*case)
    _, a, b = issue(ledger, read(case[0]))
    c, = issue(ledger, read(case[0], "b"))
    r1 = ledger.submit(submit(a), operation_id="logical")["receipt_id"]
    r2 = ledger.submit(submit(c))["receipt_id"]
    with pytest.raises(ValueError, match="same operation ID"):
        ledger.submit(submit(b), operation_id="logical")
    with pytest.raises(ValueError, match="supersede"):
        ledger.submit(submit(b))
    with pytest.raises(ValueError, match="supersede"):
        ledger.submit(submit(b, supersedes=r2))
    with pytest.raises(ValueError, match="unknown span"):
        ledger.submit(submit("fabricated", supersedes=r1))
    assert {r["receipt_id"] for r in ledger.active_receipts} == {r1, r2}
    r3 = ledger.submit(submit(b, supersedes=r1))["receipt_id"]
    assert ledger.submit(submit(a), operation_id="logical")["state"] == "superseded"
    resumed = restore(case, ledger)
    for bad in (close(r3), close(r1, r2), close(r2, r3, withdraw=[r3]), close(r2, r3, r3)):
        with pytest.raises(ValueError):
            resumed.close(bad)
    final = close(r3, withdraw=[r2])
    result = resumed.close(final)
    assert [e.locator.char_start for e in result.evidence] == [TEXT.rindex(QUOTE)]
    assert result.card_generation_audit[-1]["draft"] == final
    recovered = restore(case, resumed)
    assert [r["receipt_id"] for r in recovered.active_receipts] == [r3]
    assert recovered.interrupted("cancelled").evidence == result.evidence
    with pytest.raises(ValueError):
        recovered.close(close(r2, r3))


def test_no_card_is_distinct_from_interruption_and_missing_reason(case):
    ledger = EvidenceLedger(*case)
    assert ledger.interrupted("cancelled").status == "failed"
    for bad in (dict(close(), no_evidence_reason=None), dict(close(), scope_note=" "),
                dict(close(), cards=[]), dict(close(), keep=["r"])):
        with pytest.raises(ValueError):
            ResearchClose.model_validate(bad)
    result = ledger.close(close())
    assert result.status == "completed" and not result.evidence_cards
    assert "No database search execution" in str(result.warnings)
    assert result.card_generation_audit[-1]["unobserved_plan_routes"] == [
        {"strategy_id": "S1", "level": "strict"},
    ]


def test_cross_work_duplicate_unissued_copied_and_wrong_scope_fail(case):
    ledger = EvidenceLedger(*case)
    original = read(case[0])
    a = issue(ledger, original)[-1]
    b, = issue(ledger, read(case[0], "b"))
    alias, = issue(ledger, read(case[0], start=TEXT.rindex(QUOTE)))
    other = EvidenceLedger(*case)
    foreign = issue(other, original)[-1]
    assert foreign != a
    copied = submit(a)
    copied["card"]["quote_selections"][0]["quote"] = QUOTE
    for bad in (submit(a, b), submit(a, a), submit(a, alias), submit(foreign), copied):
        with pytest.raises(ValueError):
            ledger.submit(bad)
    with pytest.raises(ValueError):
        ledger.issue_spans(original, source_record_id="src_b")
    with pytest.raises(ValueError):
        ledger.issue_spans(original.model_copy(update={"text": "forged"}))
    req = case[1].model_copy(update={"run_id": "other"})
    registry = ResearcherToolRegistry([SubmitEvidenceTool(ledger)])
    assert not asyncio.run(registry.execute("submit_evidence", submit(a), scope=req)).succeeded
    assert ledger.active_receipts == []


def test_revoked_access_blocks_commit_restore_and_interrupt_retention(case):
    allowed = True

    def permission(_read):
        if not allowed:
            raise PermissionError("revoked")

    ledger = EvidenceLedger(*case, revalidate=permission)
    a = issue(ledger, read(case[0]))[-1]
    receipt = ledger.submit(submit(a))["receipt_id"]
    assert ledger.interrupted("budget").status == "partial"
    allowed = False
    with pytest.raises(PermissionError):
        ledger.close(close(receipt))
    with pytest.raises(ValueError, match="permission"):
        restore(case, ledger)
    with pytest.raises(PermissionError):
        restore(case, ledger, revalidate=permission)
    with pytest.raises(PermissionError, match="revoked"):
        restore(case, ledger, revalidate=permission, reopen=lambda address: permission(None))
    partial = ledger.interrupted("budget")
    assert not partial.evidence and not partial.read_results and partial.status != "completed"


def test_conflicting_writer_and_corrupt_or_mismatched_checkpoints_fail_closed(case):
    ledger = EvidenceLedger(*case)
    a = issue(ledger, read(case[0]))[-1]
    receipt = ledger.submit(submit(a))["receipt_id"]
    with pytest.raises(ValueError):
        restore(case, ledger, permission_version="new")
    restore(case, ledger).close(close(withdraw=[receipt]))
    assert not ledger.interrupted("timeout").evidence
    assert ledger.blocked
    with sqlite3.connect(ledger.path) as db:
        db.execute("UPDATE events SET payload='{}' WHERE kind='read'")
    with pytest.raises(ValueError, match="inconsistent"):
        restore(case, ledger)


def test_real_reader_abstract_continuation_and_distinct_namespaces(materials):
    req = _scope().model_copy(update={"target_identity": TargetPaperIdentity(title="Distinct target")})
    store = materials.reference_store
    manifest = store.load_manifest(PAPER_ID)
    manifest.source_records[0].abstract = "中é\nend"
    store.persist_manifest(PAPER_ID, manifest)
    access = ReadAccess(materials, scope=req)
    for discovery in (database(materials, scope=req), reference()):
        access.observe(discovery, scope=req)
    reader = StandardReaderTool(materials, scope=req, authorize=access)
    case = EvidenceCardBuilder(store), req
    ledger = EvidenceLedger(*case, revalidate=reader.revalidate)
    reader.issue_spans = ledger.issue_spans
    candidate = {"namespace": "research_reference", "source_record_id": "src_W1", "part": "abstract"}
    obs, first = invoke(reader, candidate=candidate, max_chars=1)
    assert obs.succeeded, obs
    obs, rest = invoke(reader, next_ref=first["next_ref"])
    assert obs.succeeded, obs
    assert first["text"] + rest["text"] == "中é\nend"
    a = first["spans"][0]["span_ref"]
    b = rest["spans"][0]["span_ref"]
    page = reader.snapshot()["pages"][0]["candidate_page"]
    forged = deepcopy(page)
    forged["citations"][0]["block_id"] = "0" * 64
    with pytest.raises(ValueError):
        ledger.issue_spans(reader.trusted_reads[0], source_record_id="src_W1", candidate_page=forged)
    obs, other = invoke(reader, namespace="subject_reference", artifact_id="A1")
    assert obs.succeeded, obs
    c = other["spans"][0]["span_ref"]
    with pytest.raises(ValueError, match="one bound work"):
        ledger.submit(submit(a, c))
    receipt = ledger.submit(submit(a, b))
    second = ledger.submit(submit(c))
    assert receipt["card_id"] != second["card_id"]
    recovered = restore(case, ledger, revalidate=reader.revalidate, reopen=reader.reopen)
    result = recovered.close(close(receipt["receipt_id"], second["receipt_id"]))
    assert [item.quote for item in result.evidence] == ["中", "é\nend", "reference"]
    assert result.evidence[1].provenance["location"]["citations"] == rest["citations"]


def test_html_and_pdf_bind_to_structural_maps_and_replay(corpus, tmp_path):
    _, record, _ = corpus
    store = ReferenceStore(tmp_path)
    case = EvidenceCardBuilder(store), scope().model_copy(update={
        "target_identity": TargetPaperIdentity(title="Distinct target"),
    })
    reader = StandardReaderTool(ReferenceArtifactReaderTool(store), scope=case[1], authorize=lambda *a: True)
    ledger = EvidenceLedger(*case, revalidate=reader.revalidate)
    reader.issue_spans = ledger.issue_spans
    options = blocked(reader, candidate={"source_record_id": record.source_record_id, "part": "full_text"})
    refs = []
    for choice in options["choices"]:
        obs, first = invoke(reader, candidate=choice["candidate"], max_chars=3)
        assert obs.succeeded, obs
        obs, rest = invoke(reader, next_ref=first["next_ref"])
        assert obs.succeeded, obs
        refs.append(rest["spans"][0]["span_ref"])
    issued = ledger.submit(submit(*refs))
    receipt = issued["receipt_id"]
    position = ledger.checkpoint
    with read_only_references():
        reader.revalidate_history()
        ledger.revalidate_history([issued])
    assert ledger.checkpoint == position
    result = restore(case, ledger, revalidate=reader.revalidate, reopen=reader.reopen).close(close(receipt))
    locations = [item.provenance["location"] for item in result.evidence]
    assert {loc["citations"][0]["locator"]["origin"]["kind"] for loc in locations} == {"html_xpath", "pdf_page"}
    assert all(loc["origins"] and loc["source_ref"]["sha256"] == loc["handle"]["sha256"]
               and len(loc["map_sha256"]) == 64 for loc in locations)


def test_route_is_actual_source_scoped_execution_not_just_plan(case):
    builder, request = case
    first, = request.search_plan.strategies
    second = first.model_copy(update={"strategy_id": "S2", "level": "medium"})
    request.search_plan.strategies.append(second)
    ledger = EvidenceLedger(*case)

    def execution(key, strategy, *, source="test", hit=True, status="succeeded"):
        return SearchExecution(
            execution_id=key, run_id=request.run_id, tool_name="database_search", source_id=source,
            query="query", started_at=NOW, status=status,
            parameters={"strategy_id": strategy.strategy_id, "level": strategy.level,
                        "task_id": request.research_task.task_id,
                        "novelty_point_id": request.novelty_point.point_id},
            results=[{"source_record_id": "src_a", "rank": 1}] if hit else [],
        )

    calls = [execution("bad", first, status="failed"), execution("empty", first, hit=False),
             execution("other", first, source="unrelated")]
    calls.append(execution("bad", first, hit=False).model_copy(update={"started_at": NOW + timedelta(seconds=1)}))
    ledger.observe_search(calls)
    assert ledger.route_context("research_reference", "wrk_a")["scope"] == "task_reference"
    a = issue(ledger, read(builder))[0]
    hit = execution("hit", second)
    ledger.observe_search([hit])
    ledger.observe_search([hit])
    with pytest.raises(ValueError):
        ledger.observe_search([execution("hit", first)])
    with pytest.raises(ValueError):
        ledger.observe_search([hit.model_copy(update={"run_id": "other"})])
    receipt = ledger.submit(submit(a))["receipt_id"]
    result = restore(case, ledger).close(close(receipt))
    route = result.card_generation_audit[0]["route_context"]
    assert route["scope"] == "work_bound"
    assert [s["level"] for s in route["routes"]] == [second.level]
    assert result.search_executions == calls + [hit]
    assert len(result.card_generation_audit[-1]["execution_statuses"]) == len(calls) + 1
    assert result.status == "completed"  # The earlier failed route was recovered.


def test_reject_target_generated_web_later_and_changed_original(case):
    builder, req = case
    original = read(builder)
    store = builder.reference_store
    manifest = store.load_manifest("paper-1")
    self_scope = req.model_copy(update={"target_identity": TargetPaperIdentity(title="Trusted Work A")})
    with pytest.raises(PermissionError):
        EvidenceLedger(builder, self_scope).issue_spans(original)
    ledger = EvidenceLedger(*case, publication_cutoff_year=2020)
    for provenance in ({"tool": "browser"}, {"content_origin": "llm_summary"}):
        manifest.artifacts[0].provenance = provenance
        store.persist_manifest("paper-1", manifest)
        assert ledger.issue_spans(original) == []
    manifest.artifacts[0].provenance = {}
    manifest.works[0].publication_year = 2021
    store.persist_manifest("paper-1", manifest)
    with pytest.raises(PermissionError):
        ledger.issue_spans(original)
    manifest.works[0].publication_year = 2019
    store.persist_manifest("paper-1", manifest)
    a = issue(ledger, original)[0]
    receipt = ledger.submit(submit(a))["receipt_id"]
    assert ledger.interrupted("budget").evidence[0].provenance["time_relation"] == "earlier_year"
    _, path, _ = store.verify_artifact_file("paper-1", "art_a")
    path.write_text("changed")
    with pytest.raises(ValueError):
        ledger.close(close(receipt))
    with pytest.raises(ValueError):
        restore(case, ledger, publication_cutoff_year=2020)
    assert not ledger.interrupted("cancelled").evidence


def test_lost_ack_after_commit_requires_reconciliation(case, monkeypatch):
    from novelty_agent_framework.core import standard_evidence

    class LostEvent:
        def record_event(self, *args, **kwargs):
            raise OSError("simulated failure after commit")

    ledger = EvidenceLedger(*case)
    a = issue(ledger, read(case[0]))[-1]
    with monkeypatch.context() as m:
        m.setattr(standard_evidence, "current_runtime_artifacts", LostEvent)
        with pytest.raises(OSError):
            ledger.submit(submit(a))
    assert ledger.blocked and not ledger.interrupted("lost receipt").evidence
    resumed = restore(case, ledger)
    receipt = resumed.submit(submit(a))
    assert resumed.active_receipts == [receipt]
    with sqlite3.connect(ledger.path) as db:
        assert db.execute("SELECT COUNT(*) FROM events WHERE kind='submit'").fetchone()[0] == 1


def test_readonly_reconciliation_restart_preserves_closure_and_partial_failures(case):
    builder, request = case
    ledger = EvidenceLedger(*case)
    invocation = ledger.invocation_id
    assert checkpoint_path(*case, invocation) == ledger.path
    original = read(builder)
    receipt = ledger.submit(submit(issue(ledger, original)[-1]))["receipt_id"]
    before = ledger.checkpoint
    pending = EvidenceLedger.reconcile(*case, invocation_id=invocation, expected_checkpoint=before, steps_used=3)
    assert pending.status == "partial" and pending.evidence[0].quote == QUOTE and pending.steps_used == 3
    assert ledger.checkpoint == before
    failure = make_failure(FailureCode.MODEL_TIMEOUT, scope={"task_id": request.research_task.task_id})
    closed = ledger.close(close(receipt), steps_used=5, execution_failures=[failure], warnings=["limited"])
    assert closed.status == "partial"
    assert closed.card_generation_audit[-1]["failure_ids"] == [failure.event_id]
    with pytest.raises(ValueError, match="position"):
        EvidenceLedger.reconcile(*case, invocation_id=invocation, expected_checkpoint=before)
    # A new interpreter must reconstruct the same result without transient
    # dictionaries, provider calls, or another write to the journal.
    code = """
import json, sys
from novelty_agent_framework.core.standard_evidence import EvidenceLedger
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import TaskResearchRequest
from novelty_agent_framework.tools import EvidenceCardBuilder
builder = EvidenceCardBuilder(ReferenceStore(sys.argv[1]))
request = TaskResearchRequest.model_validate_json(sys.stdin.readline())
result = EvidenceLedger.reconcile(builder, request, invocation_id=sys.argv[2],
                                  expected_checkpoint=json.loads(sys.stdin.readline()))
print(result.model_dump_json())
"""
    stamp = ledger.path.stat().st_mtime_ns
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(sys.path), PYTHONIOENCODING="utf-8")
    result = subprocess.run(
        [sys.executable, "-c", code, str(builder.reference_store.output_root), invocation],
        input=request.model_dump_json() + "\n" + json.dumps(ledger.checkpoint),
        text=True, encoding="utf-8", capture_output=True, check=True, env=env, timeout=30,
    )
    assert json.loads(result.stdout) == closed.model_dump(mode="json")
    assert ledger.path.stat().st_mtime_ns == stamp


def test_truncated_tail_cannot_resurrect_withdrawn_evidence(case):
    ledger = EvidenceLedger(*case)
    receipt = ledger.submit(submit(issue(ledger, read(case[0]))[0]))["receipt_id"]
    ledger.close(close(withdraw=[receipt]))
    with sqlite3.connect(ledger.path) as db:
        db.execute("DELETE FROM events WHERE kind='close'")
    with pytest.raises(ValueError):
        EvidenceLedger.reconcile(*case, invocation_id=ledger.invocation_id)


def test_manifest_version_change_even_with_identical_bytes_requires_new_binding(case):
    builder, _ = case
    store = builder.reference_store
    ledger = EvidenceLedger(*case)
    first = issue(ledger, read(builder))[0]
    manifest = store.load_manifest("paper-1")
    manifest.artifacts[0].version_label = "new"
    store.persist_manifest("paper-1", manifest)
    assert issue(ledger, read(builder))[0] != first
    with pytest.raises(ValueError, match="changed"):
        ledger.submit(submit(first))
    assert not ledger.active_receipts
    with pytest.raises(ValueError):
        restore(case, ledger)


@pytest.mark.parametrize("where", ["scope_note", "interpretation", "bundle_warning", "nested_field"])
def test_restricted_business_input_commits_only_a_gap_and_cannot_be_recovered(case, where):
    marker = "synthetic-private-marker-42"
    restricted = f"Bearer {marker}"
    ledger = EvidenceLedger(*case)
    original = read(case[0])
    ref = issue(ledger, original)[-1]
    with pytest.raises(OSError, match="restricted"):
        if where == "scope_note":
            ledger.close(dict(close(), scope_note=restricted))
        elif where == "interpretation":
            draft = submit(ref)
            draft["card"]["quote_selections"][0]["interpretation"] = restricted
            ledger.submit(draft)
        elif where == "bundle_warning":
            ledger.close(close(), research_bundles=[{
                "bundle_id": "b", "producer": "test", "warnings": [restricted],
            }])
        else:
            ledger.observe_search([SearchExecution(
                execution_id="e", run_id=case[1].run_id, tool_name="database_search", source_id="test",
                query="q", started_at=NOW, status="succeeded", parameters={"nested": [{"X-Api-Key": marker}]},
            )])
    assert ledger.blocked
    result = ledger.interrupted("stopped", warnings=[restricted])
    assert result.status == "failed" and result.card_generation_audit[-1]["recoverable"] is False
    assert marker not in result.model_dump_json()
    with sqlite3.connect(ledger.path) as db:
        kind, payload = db.execute("SELECT kind, payload FROM events ORDER BY seq DESC LIMIT 1").fetchone()
        assert kind == "blocked" and json.loads(payload)["reason"] == "restricted_payload"
    assert all(marker.encode() not in path.read_bytes() for path in ledger.path.parent.glob(ledger.path.name + "*"))
    with pytest.raises(ValueError, match="restricted"):
        restore(case, ledger)
