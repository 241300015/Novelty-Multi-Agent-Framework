"""Public single-task continuation across a real process exit. All material and model replies are synthetic."""

import asyncio
from dataclasses import replace
from io import BytesIO
import json
import os
import sqlite3
import subprocess
import sys

import pytest

from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.standard_evidence import ResearchClose, checkpoint_path
from novelty_agent_framework.core.standard_prompts import freeze_standard_prompt
from test_standard_prompts import registry as catalog
from test_standard_research import CASE, call, end, researcher, run, task_request


def _runtime(root):
    req = task_request()
    return dict(
        paper_id=req.subject_paper_id, run_id=req.run_id,
        config=RuntimeDebugConfig(output_root=root, archive_root=root / "archive", enabled=True,
                                  trajectory="approved", public_resume_ttl_seconds=3600, max_model_calls=6),
        runtime_config={"fixture": "public synthetic only"}, stage_names=["run_research_task"],
    )


def _submit(*refs, supersedes=None):
    return {"card": {
        "main_contribution": "Synthetic comparison", "relevance": .8, "confidence": .9,
        "quote_selections": [{"span_ref": ref, "interpretation": "Method", "confidence": .7} for ref in refs],
    }, "supersedes": supersedes}


def _before(turn, wire):
    if turn == 1:
        return [call("database_search", {"source_id": "arxiv"}, "find")]
    data = json.loads(wire["messages"][-1]["content"])["data"]
    if turn == 2:
        rid = data["results"][0]["source_record_id"]
        return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}, "max_chars": 10},
                     "read")]
    if turn == 3:
        return [call("submit_evidence", _submit(data["spans"][0]["span_ref"]), "submit")]
    pytest.fail("expected exit immediately after the third committed group")


def _stop_after_three(root):
    patch = pytest.MonkeyPatch()
    role = researcher(root, patch, harness={"max_turns": 6})
    boundaries = []

    def crash(receipt):
        boundaries.append(receipt)
        if len(boundaries) == 3:
            (root / "trusted.json").write_text(json.dumps({
                "head": receipt["head"], "invocation": receipt["invocation_id"],
            }))
            os._exit(23)

    with RuntimeArtifactManager(**_runtime(root), on_public_checkpoint=crash) as manager:
        manager.start_stage("run_research_task", task_request())
        result, _ = run(patch, role, _before)
        raise AssertionError(f"no approved continuation was committed: {result.status} {result.warnings}")


def _crash(root):
    env = dict(os.environ, PYTHONPATH=os.pathsep.join(sys.path))
    process = subprocess.run([sys.executable, "-c",
        "import sys; from pathlib import Path; from test_standard_research_continuation import _stop_after_three; "
        "_stop_after_three(Path(sys.argv[1]))", str(root)], env=env, timeout=60)
    assert process.returncode == 23
    return json.loads((root / "trusted.json").read_text())


def _after(wire):
    replies = {m["tool_call_id"]: json.loads(m["content"]) for m in wire["messages"] if m["role"] == "tool"}
    first = replies["read"]["data"]
    if "rest" not in replies:
        return [call("reader", {"next_ref": first["next_ref"]}, "rest"),
                call("database_search", {"source_id": "arxiv"}, "use-again")]
    assert replies["use-again"]["status"] == "reused"
    if "revision" not in replies:
        rest = replies["rest"]["data"]
        assert first["text"] + rest["text"] == CASE["materials"][0]["abstract"]
        return [call("submit_evidence", _submit(first["spans"][0]["span_ref"], rest["spans"][0]["span_ref"],
                     supersedes=replies["submit"]["data"]["receipt_id"]), "revision")]
    return end(replies["revision"]["data"]["receipt_id"])


def test_resume_verified_group_without_repeating_search_or_resetting_call_budget(tmp_path, monkeypatch):
    trusted = _crash(tmp_path)
    role = researcher(tmp_path, monkeypatch, harness={"max_turns": 6})
    req = task_request()
    invocation = trusted["invocation"]
    sent = []

    def respond(request, **kwargs):
        wire = json.loads(request.data)
        sent.append(wire)
        answer = _after(wire)
        calls = isinstance(answer, list)
        return BytesIO(json.dumps({"model": wire["model"], "choices": [{
            "message": {"role": "assistant", **({"tool_calls": answer} if calls else {"content": json.dumps(answer)})},
            "finish_reason": "tool_calls" if calls else "stop",
        }]}).encode())

    monkeypatch.setattr("urllib.request.urlopen", respond)
    with RuntimeArtifactManager.reopen_single_task(expected_head=trusted["head"], **_runtime(tmp_path)) as manager:
        stage = manager.resume_stage(req)
        assert manager.budget_snapshot()["model_calls"]["used"] == 3
        result = asyncio.run(role.aresume_checkpoint(req, invocation_id=invocation))
        assert result.status == "completed", (result.warnings, result.execution_failures)
        assert manager.budget_snapshot()["model_calls"] == {"used": 6, "remaining": 0, "limit": 6}
        with pytest.raises(ValueError):
            asyncio.run(role.aresume_checkpoint(req, invocation_id=invocation))
        manager.finish_stage(stage, result)
    assert len(sent) == 3
    assert result.steps_used == 6 and len(result.evidence_cards) == 1
    assert "".join(item.quote for item in result.evidence) == CASE["materials"][0]["abstract"]
    assert result.card_generation_audit[-1]["budget"] == {
        "turns": 6, "tools": {"database_search": 1, "reader": 2, "submit_evidence": 2},
        "read_chars": len(CASE["materials"][0]["abstract"]), "reused": 1,
    }
    path = checkpoint_path(role.evidence_builder, req, invocation)
    with sqlite3.connect(path) as db:
        assert db.execute("SELECT COUNT(*) FROM events WHERE kind='submit'").fetchone()[0] == 2
    assert role.recover_checkpoint(req, invocation_id=invocation) == result


@pytest.mark.parametrize("change", ["model_options", "missing_chat", "counter_blocked", "material_version"])
def test_changed_conditions_refuse_continuation_before_dispatch(tmp_path, monkeypatch, change):
    trusted = _crash(tmp_path)
    role = researcher(tmp_path, monkeypatch, harness={"max_turns": 6})
    req = task_request()
    invocation = trusted["invocation"]
    if change == "model_options":
        role.config = replace(role.config, model_options=replace(role.config.model_options, temperature=.97))
    elif change == "missing_chat":
        role.model_client.profile = replace(role.model_client.profile, chat=None)
    elif change == "counter_blocked":
        monkeypatch.setattr(type(role.model_client), "continuation_allowed", property(lambda self: False))
    else:
        store = role.evidence_builder.reference_store
        manifest = store.load_manifest(req.subject_paper_id)
        manifest.source_records[0].abstract = "Changed since the original invocation"
        store.persist_manifest(req.subject_paper_id, manifest)
    path = checkpoint_path(role.evidence_builder, req, invocation)
    stamp = path.stat().st_mtime_ns
    monkeypatch.setattr("urllib.request.urlopen", lambda *a, **k: pytest.fail("unexpected new dispatch"))
    with RuntimeArtifactManager.reopen_single_task(expected_head=trusted["head"], **_runtime(tmp_path)) as manager:
        stage = manager.resume_stage(req)
        with pytest.raises((ValueError, PermissionError)) as rejected:
            asyncio.run(role.aresume_checkpoint(req, invocation_id=invocation))
        manager.fail_stage(stage, rejected.value)
        assert manager.budget_snapshot()["model_calls"]["used"] == 3
    assert path.stat().st_mtime_ns == stamp
    if change == "material_version":
        with pytest.raises((ValueError, PermissionError)):
            role.recover_checkpoint(req, invocation_id=invocation)
    else:
        assert "deployment" in str(rejected.value)
        assert role.recover_checkpoint(req, invocation_id=invocation).status == "partial"


def test_no_manager_cannot_activate_or_create_a_checkpoint(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    req = task_request()
    with pytest.raises(ValueError):
        asyncio.run(role.aresume_checkpoint(req, invocation_id="missing"))
    assert not checkpoint_path(role.evidence_builder, req, "missing").exists()


def test_rebuild_only_verified_visible_skill_receipts():
    def tools():
        registry = catalog("reader")
        freeze_standard_prompt("researcher", registry, ResearchClose)
        return registry

    def load(registry):
        return asyncio.run(registry.execute("load_skill", {"name": "database-research"}, scope=None))

    first = tools()
    original = load(first)
    repeated = load(first)
    assert repeated.payload["seen_event_id"] == original.payload["event_id"]
    fresh = tools()
    invalid = repeated.model_copy(deep=True)
    invalid.payload["seen_event_id"] = "unrelated"
    with pytest.raises(ValueError):
        fresh.get("load_skill").restore_visible([original, invalid])
    fresh.get("load_skill").restore_visible([original, repeated])
    assert load(fresh).payload["seen_event_id"] == original.payload["event_id"]


def test_rejected_revision_is_repairable_and_keeps_previous_receipt(tmp_path, monkeypatch):
    role = researcher(tmp_path, monkeypatch)
    receipts = []

    def decide(turn, wire):
        if turn <= 3:
            return _before(turn, wire)
        previous = json.loads(wire["messages"][-1]["content"])
        if turn == 4:
            receipts.append(previous["data"]["receipt_id"])
            return [call("submit_evidence", _submit("unissued", supersedes=receipts[0]), "bad")]
        if turn == 5:
            assert previous["status"] == "error"
            assert "span_ref" in previous["error"]["message"]
            data = next(json.loads(m["content"])["data"] for m in wire["messages"]
                        if m.get("tool_call_id") == "read")
            return [call("submit_evidence", _submit(data["spans"][0]["span_ref"], supersedes=receipts[0]), "fix")]
        receipts.append(previous["data"]["receipt_id"])
        return end(receipts[-1])

    result, sent = run(monkeypatch, role, decide)
    assert len(sent) == 6 and len(set(receipts)) == 2
    assert result.card_generation_audit[0]["supersedes"] == receipts[0]
    assert result.card_generation_audit[-1]["retained_receipts"] == [receipts[1]]
    assert result.status == "completed", result.execution_failures
    invocation = result.card_generation_audit[-1]["invocation_id"]
    assert role.recover_checkpoint(task_request(), invocation_id=invocation) == result
