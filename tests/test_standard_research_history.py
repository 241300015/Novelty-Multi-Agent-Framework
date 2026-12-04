"""The Researcher must still have authority over everything carried forward."""

import asyncio
import json
import sqlite3

import pytest

from novelty_agent_framework.core.standard_evidence import checkpoint_path
from novelty_agent_framework.material_store import MaterialStore
from novelty_agent_framework.persistence import ReferenceStore, paper_workspace, read_only_references
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.schemas.materials import MaterialScope
from novelty_agent_framework.schemas.references import ExternalIdentifier
from novelty_agent_framework.workflows.research_recovery import ResearchJournal
from test_standard_research import CASE, researcher, run, task_request
from test_standard_research_recovery import decisions


INVALID = FailureCode.READER_VERIFICATION_FAILED.value


def _paired_reads():
    choose = decisions()

    def decide(turn, wire):
        answer = choose(turn, wire)
        if turn == 2:
            return [*answer, {**answer[0], "id": "second"}]
        return answer

    return decide


def test_paired_reader_prefix_remains_usable_and_recoverable(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    req = task_request()
    result, sent = run(monkeypatch, role, _paired_reads(), req)
    replies = sent[2]["messages"][-2:]
    assert [r["tool_call_id"] for r in replies] == ["read", "second"]
    assert [json.loads(r["content"])["status"] for r in replies] == ["ok", "ok"]
    audit = result.card_generation_audit[-1]
    assert audit["close_verified"] and audit["budget"]["tools"]["reader"] == 2
    assert role.recover_checkpoint(req, invocation_id=audit["invocation_id"]) == result


@pytest.mark.parametrize("interrupt", [False, True])
def test_revocation_during_second_reservation_is_durable_at_pairing(tmp_path, monkeypatch, interrupt):
    class Interrupted(BaseException):
        pass

    role = researcher(tmp_path, monkeypatch)
    req = task_request()
    store = role.evidence_builder.reference_store
    path = paper_workspace(req.subject_paper_id, output_root=tmp_path, create=False) / "references/list.json"
    checkpoint = ResearchJournal.checkpoint
    saved = []

    def revoke(self, phase, state, payload):
        checkpoint(self, phase, state, payload)
        if payload.get("call_id") != "second":
            return
        if phase == "tool.reserved":
            saved.append((self.session.invocation_id, path.read_bytes()))
            manifest = store.load_manifest(req.subject_paper_id)
            manifest.source_records[0].abstract = "withdrawn before dispatch"
            store.persist_manifest(req.subject_paper_id, manifest)
        elif phase == "tool.paired" and interrupt:
            # No terminal checkpoint can attest the failed verification.
            raise Interrupted()

    monkeypatch.setattr(ResearchJournal, "checkpoint", revoke)
    if interrupt:
        with pytest.raises(Interrupted):
            run(monkeypatch, role, _paired_reads(), req)
    else:
        result, sent = run(monkeypatch, role, _paired_reads(), req)
        assert len(sent) == 2 and [f.code.value for f in result.execution_failures] == [INVALID]
        assert not result.read_results and not result.evidence
    (invocation, original), = saved
    with sqlite3.connect(checkpoint_path(role.evidence_builder, req, invocation)) as db:
        rows = [json.loads(raw) for raw, in db.execute("SELECT payload FROM events WHERE kind='progress' ORDER BY seq")]
        assert db.execute("SELECT count(*) FROM events WHERE kind='read'").fetchone() == (1,)
    pair, = [r for r in rows if r["phase"] == "tool.paired" and r["detail"]["call_id"] == "second"]
    assert pair["detail"]["history_verification_failed"] is True
    assert pair["detail"]["dispatched"] is False and pair["detail"]["status"] == "denied"
    assert pair["detail"]["error_code"] == INVALID and pair["detail"]["read_chars"] == 0
    assert pair["budget"]["tools"]["reader"] == 1
    assert pair["budget"]["read_chars"] == len(CASE["materials"][0]["abstract"])
    if interrupt:
        assert rows[-1] == pair
    path.write_bytes(original)
    with pytest.raises(PermissionError, match="material verification"):
        role.recover_checkpoint(req, invocation_id=invocation)


@pytest.mark.parametrize(("change", "after", "turns"), [
    ("candidate", "database_search", 1),
    ("revoke", "database_search", 1),
    ("missing", "reader", 2),
    ("receipt", "submit_evidence", 3),
    ("revoked_receipt", "submit_evidence", 3),
    ("changed_journal", "submit_evidence", 3),
    ("last_group", "reader", 2),
])
def test_changed_history_stops_before_next_request_and_withholds_partial_output(
    tmp_path, monkeypatch, change, after, turns,
):
    options = {"harness": {"max_turns": turns}} if change == "last_group" else {}
    role = researcher(tmp_path, monkeypatch, **options)
    req = task_request()
    store = role.evidence_builder.reference_store
    path = paper_workspace(req.subject_paper_id, output_root=tmp_path, create=False) / "references/list.json"
    checkpoint = ResearchJournal.checkpoint
    saved = []

    def change_material(self, phase, state, payload):
        checkpoint(self, phase, state, payload)
        if phase != "tool.paired" or payload["name"] != after or saved:
            return
        saved.append(path.read_bytes())
        if change == "revoke":
            self.session.access._grants.clear()
        elif change == "revoked_receipt":
            self.session.ledger._active.clear()
        elif change == "changed_journal":
            with sqlite3.connect(self.session.ledger.path) as db:
                db.execute("UPDATE events SET payload='{}' WHERE kind='submit'")
        elif change == "missing":
            path.unlink()
        else:
            manifest = store.load_manifest(req.subject_paper_id)
            if change == "candidate":
                manifest.source_records[0].abstract = "different discovery"
            elif change == "receipt":
                # Changes the compiled citation without changing the text,
                # Reader grant, visible search columns or selected span.
                manifest.works[0].identifiers = [ExternalIdentifier(namespace="doi", value="10.1234/another")]
            else:
                manifest.artifacts[-1].version_label = "different version"
            store.persist_manifest(req.subject_paper_id, manifest)

    monkeypatch.setattr(ResearchJournal, "checkpoint", change_material)
    result, sent = run(monkeypatch, role, decisions(), req)
    assert saved and len(sent) == turns
    assert result.status == "failed" and [f.code.value for f in result.execution_failures] == [INVALID]
    assert not (result.evidence or result.evidence_cards or result.read_results or result.research_bundles
                or result.candidate_audit or result.search_executions)
    audit, = result.card_generation_audit
    assert not audit["close_verified"] and not audit["recoverable"]
    assert audit["budget"]["turns"] == turns
    assert audit["budget"]["read_chars"] == (len(CASE["materials"][0]["abstract"]) if turns > 1 else 0)
    assert path.exists() is (change != "missing")
    with sqlite3.connect(checkpoint_path(role.evidence_builder, req, audit["invocation_id"])) as db:
        kinds = [row[0] for row in db.execute("SELECT kind FROM events")]
        assert kinds.count("read") == int(turns > 1)
        assert kinds.count("submit") == int(turns > 2)
    # Even restoring the exact original cannot resurrect a rejected invocation.
    path.write_bytes(saved[0])
    with pytest.raises((PermissionError, ValueError), match="material verification|inconsistent evidence checkpoint"):
        role.recover_checkpoint(req, invocation_id=audit["invocation_id"])


def test_check_scope_never_bootstraps_missing_stores_or_shares_manifests_across_tasks(tmp_path):
    store = ReferenceStore(tmp_path)
    scope = MaterialScope(subject_paper_id="paper", namespace="research_reference")
    with read_only_references():
        with pytest.raises(FileNotFoundError):
            store.load_manifest("paper")
        assert not MaterialStore(store).load(scope).raw
        assert not list(tmp_path.iterdir())

    original = store.load_manifest("paper")

    async def writer():
        current = store.load_manifest("paper")
        store.persist_manifest("paper", current)
        return current

    async def check():
        with read_only_references():
            pinned = store.load_manifest("paper")
            assert pinned == original and pinned is store.load_manifest("paper")
            with pytest.raises(PermissionError):
                store.merge_manifest("paper")
            assert await asyncio.create_task(writer()) is not pinned
            assert await asyncio.to_thread(store.load_manifest, "paper") is not pinned
            with read_only_references():
                assert store.load_manifest("paper") is not pinned
            assert store.load_manifest("paper") is pinned
        assert store.load_manifest("paper") is not pinned

    asyncio.run(check())
