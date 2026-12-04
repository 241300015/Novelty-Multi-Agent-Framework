"""Exercise live revocations between standard Reviewer turns, using only local files."""
import asyncio
import json

import pytest

from novelty_agent_framework.agents.reviewer_standard_tools import CardReader, PointRecheck
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas.failures import FailureCode as C
from test_reviewer_evidence_repair import BODY_ID
from test_reviewer_failure_classification import local_tool
from test_standard_reviewer import Client, point, reviewer
from test_standard_reviewer_checkpoint import fixture


@pytest.mark.parametrize("change", ["content", "version", "year", "revoked", "partial", "eof"])
def test_card_revalidates_even_partial_and_empty_reads_without_reissuing(tmp_path, monkeypatch, change):
    request, reader, path = local_tool(tmp_path)
    original = CardReader.verify
    reads = []
    read = ReferenceStore.read_document_slice

    def counted(store, *args, **kwargs):
        reads.append(kwargs["artifact_id"])
        return read(store, *args, **kwargs)

    def after_read(tool, observation):
        result = original(tool, observation)
        assert result.status == {"partial": "partial", "eof": "empty"}.get(change, "ok")
        if change == "revoked":
            catalog = reader.material_catalog
            monkeypatch.setattr(reader, "material_catalog", lambda scope: [
                m for m in catalog(scope) if m["artifact_id"] != BODY_ID])
        elif change in {"version", "year"}:
            manifest = tmp_path / request.subject_paper_id / "references/list.json"
            data = json.loads(manifest.read_text())
            artifact = next(a for a in data["artifacts"] if a["artifact_id"] == BODY_ID)
            if change == "version":
                artifact["version_label"] = "changed"
            else:
                work = next(w for w in data["works"] if w["work_id"] == artifact["work_id"])
                work["publication_year"] = 2001
            manifest.write_text(json.dumps(data))
        else:
            path.write_text("changed", encoding="utf-8")
        return result

    monkeypatch.setattr(ReferenceStore, "read_document_slice", counted)
    monkeypatch.setattr(CardReader, "verify", after_read)
    length = len(path.read_bytes().decode())
    args = {"artifact_id": BODY_ID, "char_start": length if change == "eof" else 0, "max_chars": 8}
    if change == "partial":
        args = {"reads": [args, {**args, "char_start": length + 1}]}
    client = Client([("reader", args)])
    result = asyncio.run(reviewer(client, reader).review_card(request))
    assert result.harness_state["stop_reason"] == C.READER_VERIFICATION_FAILED.value
    assert len(client.calls) == len(result.reader_observations) == 1
    assert reads == [BODY_ID] * (2 if change == "partial" else 1)
    assert result.harness_state["tool_counts"] == {"reader": 1}
    assert len(result.review_evidence) == (0 if change == "eof" else 1)


def test_missing_card_store_is_not_recreated_during_reply_check(tmp_path):
    request, reader, _ = local_tool(tmp_path)
    workspace = tmp_path / request.subject_paper_id

    def remove_store(messages):
        workspace.rename(tmp_path / "moved")
        return {}

    client = Client(remove_store)
    result = asyncio.run(reviewer(client, reader).review_card(request))
    assert result.harness_state["stop_reason"] == C.READER_VERIFICATION_FAILED.value
    assert len(client.calls) == 1 and not workspace.exists()


@pytest.mark.parametrize("change", ["content", "feature", "quote", "unchanged"])
def test_checkpoint_summary_rechecks_retained_source_and_exact_feature(tmp_path, monkeypatch, change):
    req, _, client, begin, _, path = fixture(tmp_path)
    cid = req.cards[0].card_id
    eid, = json.loads(client.calls[-1][0][-1].content)["refs"]
    target = {"card_id": cid, "work_id": req.evidence[0].work_id, "feature_id": "F1",
              "evidence_ids": [eid], "question": "核对原文"}
    invoke = PointRecheck.ainvoke
    records = []

    async def after_recheck(tool, arguments, *, scope):
        result = await invoke(tool, arguments, scope=scope)
        records.append(tool.verification.records)
        if change == "content":
            path.write_text("changed", encoding="utf-8")
        elif change == "feature":
            handoff = tool.verification.by_card[cid]["handoff"]
            handoff["review"]["feature_comparisons"][0]["evidence_refs"].clear()
        elif change == "quote":
            tool.verification.sources[eid].exact_quote = "x" * 32
        return result

    monkeypatch.setattr(PointRecheck, "ainvoke", after_recheck)
    before = len(client.calls)
    attempt = begin([("reviewer_recheck", target)], point(cid))
    state = attempt.review.summary_harness_state
    assert len(records) == len(records[0]) == 1
    assert state["tool_counts"] == {"reviewer_recheck": 1} and state["read_chars"] == 32
    if change == "unchanged":
        assert attempt.status == "completed" and len(client.calls) == before + 2
    else:
        assert state["stop_reason"] == C.READER_VERIFICATION_FAILED.value
        assert attempt.status == "failed" and len(client.calls) == before + 1


def test_checkpoint_without_reader_still_uses_live_checkpoint_store(tmp_path):
    req, _, _, begin, _, path = fixture(tmp_path)
    cid = req.cards[0].card_id
    rows = begin(point(cid)).partial_card_results

    def replace_source(messages):
        path.write_text("changed", encoding="utf-8")
        return point(cid)

    client = Client(replace_source)
    result = asyncio.run(reviewer(client).summarize_with_checkpoint(
        req, rows, output_root=tmp_path, run_id="without-reader"))
    assert len(client.calls) == 1 and result.status == "failed"
    assert result.review.summary_harness_state["stop_reason"] == C.READER_VERIFICATION_FAILED.value


def test_summary_rejects_relabelled_card_source_before_first_call(tmp_path):
    req, agent, client, begin, _, _ = fixture(tmp_path)
    rows = begin(point(req.cards[0].card_id)).partial_card_results
    before = len(client.calls)
    manifest = tmp_path / req.subject_paper_id / "references/list.json"
    data = json.loads(manifest.read_text())
    next(a for a in data["artifacts"] if a["artifact_id"] == BODY_ID)["version_label"] = "changed"
    manifest.write_text(json.dumps(data))
    result = asyncio.run(agent.summarize_reviews(req, rows))
    assert result.incomplete_reason == "technical_error" and len(client.calls) == before
