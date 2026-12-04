"""Crash boundaries of the standard workflow, including an unacknowledged durable submit."""

import asyncio
from dataclasses import replace
import json
import os
import sqlite3
import subprocess
import sys

import pytest

from novelty_agent_framework.core.standard_evidence import checkpoint_path
from novelty_agent_framework.workflows.research_recovery import ResearchJournal
from test_standard_research import CASE, call, end, researcher, run, task_request


def decisions():
    receipts = []

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "find")]
        previous = json.loads(wire["messages"][-1]["content"])
        if turn == 2:
            rid = previous["data"]["results"][0]["source_record_id"]
            return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}}, "read")]
        if turn == 3:
            span = previous["data"]["spans"][0]["span_ref"]
            return [call("submit_evidence", {"card": {
                "main_contribution": "A synthetic comparison", "relevance": .7, "confidence": .8,
                "quote_selections": [{"span_ref": span, "interpretation": "Method", "confidence": .8}],
            }}, "submit")]
        if turn == 4:
            receipts.append(previous["data"]["receipt_id"])
            return [call("database_search", {"source_id": "arxiv"}, "reuse")]
        return end(*receipts)

    return decide


def deny_network(*args, **kwargs):
    pytest.fail("read-only recovery attempted an external call")


def test_confirmed_result_rechecks_permissions_quotations_and_budget_without_reexecution(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    req = task_request()
    result, sent = run(monkeypatch, role, decisions(), req)
    assert result.status == "completed" and len(sent) == 5
    audit = result.card_generation_audit[-1]
    invocation = audit["invocation_id"]
    assert audit["budget"] == {
        "turns": 5, "tools": {"database_search": 1, "reader": 1, "submit_evidence": 1},
        "read_chars": len(CASE["materials"][0]["abstract"]), "reused": 1,
    }
    assert result.evidence[0].provenance["invocation_id"] == invocation
    path = checkpoint_path(role.evidence_builder, req, invocation)
    stamp = path.stat().st_mtime_ns
    monkeypatch.setattr("urllib.request.urlopen", deny_network)
    for _ in range(2):
        assert role.recover_checkpoint(req, invocation_id=invocation) == result
    assert path.stat().st_mtime_ns == stamp
    changed = req.model_copy(update={"run_id": "other"})
    with pytest.raises(ValueError):
        role.recover_checkpoint(changed, invocation_id=invocation)
    with monkeypatch.context() as patch:
        patch.setattr(role, "config", replace(role.config, max_steps=role.config.max_steps + 1))
        with pytest.raises(ValueError, match="permission"):
            role.recover_checkpoint(req, invocation_id=invocation)
    store = role.evidence_builder.reference_store
    manifest = store.load_manifest(req.subject_paper_id)
    manifest.source_records[0].abstract = "new version"
    store.persist_manifest(req.subject_paper_id, manifest)
    with pytest.raises((PermissionError, ValueError)):
        role.recover_checkpoint(req, invocation_id=invocation)


def test_completed_partial_preserves_failure_and_turn_limit(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, harness={"max_turns": 1})
    result, _ = run(monkeypatch, role, decisions())
    audit = result.card_generation_audit[-1]
    assert result.status == "partial" and result.execution_failures
    assert audit["budget"]["turns"] == 1
    assert role.recover_checkpoint(task_request(), invocation_id=audit["invocation_id"]) == result


def test_process_exit_between_submit_and_pair_recovers_one_candidate_and_no_budget_reset(tmp_path, monkeypatch):
    code = """
import os, sys
from pathlib import Path
from types import SimpleNamespace
import pytest
from novelty_agent_framework.workflows import standard_research
from novelty_agent_framework.workflows.research_recovery import ResearchJournal
from test_standard_research_recovery import decisions, researcher, run
patch = pytest.MonkeyPatch()
role = researcher(Path(sys.argv[1]), patch)
standard_research.uuid4 = lambda: SimpleNamespace(hex="lost-ack")
checkpoint = ResearchJournal.checkpoint
def crash(self, phase, state, payload):
    if phase == "tool.paired" and payload["name"] == "submit_evidence":
        os._exit(19)
    return checkpoint(self, phase, state, payload)
ResearchJournal.checkpoint = crash
run(patch, role, decisions())
"""
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(sys.path))
    process = subprocess.run([sys.executable, "-c", code, str(tmp_path)], env=env, timeout=60)
    assert process.returncode == 19
    role = researcher(tmp_path, monkeypatch)
    req = task_request()
    monkeypatch.setattr("urllib.request.urlopen", deny_network)
    path = checkpoint_path(role.evidence_builder, req, "lost-ack")
    stamp = path.stat().st_mtime_ns
    for _ in range(2):
        recovered = role.recover_checkpoint(req, invocation_id="lost-ack")
        assert recovered.status == "partial"
        assert len(recovered.evidence_cards) == len(recovered.evidence) == 1
        assert recovered.evidence[0].quote == CASE["materials"][0]["abstract"]
        assert recovered.candidate_audit[0].card_ids == [recovered.evidence_cards[0].card_id]
        assert recovered.research_bundles and recovered.execution_failures
        audit = recovered.card_generation_audit[-1]
        assert audit["recovery"]["pending"]["call_id"] == "submit"
        assert audit["recovery"]["resume_allowed"] is False
        assert audit["draft"] is None
        assert audit["budget"]["turns"] == 3
        assert audit["budget"]["tools"]["submit_evidence"] == 1
    assert path.stat().st_mtime_ns == stamp
    with sqlite3.connect(path) as db:
        assert db.execute("SELECT count(*) FROM events WHERE kind='submit'").fetchone()[0] == 1


def test_crash_after_close_cannot_promote_an_unconfirmed_completion(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    checkpoint = ResearchJournal.checkpoint

    def lost(self, phase, state, payload):
        if phase == "verify.completion":
            raise OSError("crash after evidence disposition")
        return checkpoint(self, phase, state, payload)

    monkeypatch.setattr(ResearchJournal, "checkpoint", lost)
    result, _ = run(monkeypatch, role, decisions())
    assert result.status != "completed"
    recovered = role.recover_checkpoint(
        task_request(), invocation_id=result.card_generation_audit[-1]["invocation_id"],
    )
    assert recovered.status == "partial" and len(recovered.evidence_cards) == 1
    assert not recovered.card_generation_audit[-1]["close_verified"]
    assert recovered.card_generation_audit[-1]["recovery"]["resume_allowed"] is False


def test_todo_checkpoint_and_invocation_are_required_for_restore(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch, standard={"todos_enabled": True})

    def decide(turn, wire):
        if turn == 1:
            return [call("rewrite_todo_list", {"expected_rev": 0, "items": [
                {"id": "r", "text": "Read abstract", "status": "pending"},
            ]}, "plan")]
        return end()

    result, _ = run(monkeypatch, role, decide)
    invocation = result.card_generation_audit[-1]["invocation_id"]
    req = task_request()
    path = checkpoint_path(role.evidence_builder, req, invocation).with_suffix(".todo.sqlite3")
    stamp = path.stat().st_mtime_ns
    assert role.recover_checkpoint(req, invocation_id=invocation) == result
    assert path.stat().st_mtime_ns == stamp
    with sqlite3.connect(path) as db:
        db.execute("DELETE FROM events WHERE seq > 1")
    with pytest.raises((ValueError, OSError)):
        role.recover_checkpoint(req, invocation_id=invocation)


def test_restricted_close_stops_the_loop_without_preserving_the_text(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    marker = "synthetic-private-marker-42"
    result, sent = run(monkeypatch, role, lambda *_: dict(end(), scope_note=f"Bearer {marker}"))
    assert len(sent) == 1 and result.status == "failed"
    assert marker not in result.model_dump_json()
    audit = result.card_generation_audit[-1]
    assert audit["interruption"] == "restricted_payload" and audit["recoverable"] is False
    invocation = audit["invocation_id"]
    path = checkpoint_path(role.evidence_builder, task_request(), invocation)
    assert marker.encode() not in path.read_bytes()
    with pytest.raises(ValueError, match="restricted"):
        role.recover_checkpoint(task_request(), invocation_id=invocation)


def test_only_confirmed_pre_dispatch_cancellation_refunds_reserved_read(tmp_path, monkeypatch):
    from types import SimpleNamespace
    from novelty_agent_framework.workflows import standard_research

    role = researcher(tmp_path, monkeypatch)
    original = standard_research.run_standard

    async def cancel_before_read(*, checkpoint, cancelled, **options):
        stopped = False

        def stop(phase, state, payload):
            nonlocal stopped
            checkpoint(phase, state, payload)
            if phase == "tool.reserved" and payload["name"] == "reader":
                assert state.read_chars > 0
                stopped = True

        return await original(checkpoint=stop, cancelled=lambda: stopped or cancelled(), **options)

    monkeypatch.setattr(standard_research, "run_standard", cancel_before_read)
    monkeypatch.setattr(standard_research, "uuid4", lambda: SimpleNamespace(hex="cancel-before-read"))
    with pytest.raises(asyncio.CancelledError):
        run(monkeypatch, role, decisions())
    result = role.recover_checkpoint(task_request(), invocation_id="cancel-before-read")
    audit = result.card_generation_audit[-1]
    assert result.status == "partial" and not result.read_results and audit["interruption"] == "cancelled"
    assert audit["budget"] == {"turns": 2, "tools": {"database_search": 1}, "read_chars": 0, "reused": 0}
    assert not audit["close_verified"]
