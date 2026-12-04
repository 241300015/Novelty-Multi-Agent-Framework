"""The original limits apply across tasks, debug modes and writer processes."""

from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
from dataclasses import replace
import json

import pytest

from novelty_agent_framework.core import trajectory
from novelty_agent_framework.core.runtime_artifacts import (
    ProviderPhysicalBudgetExceeded, RuntimeArtifactManager, RuntimeDebugConfig,
)
from test_standard_research import task_request


def spend(manager, source):
    return manager.reserve_provider_request(provider=source, operation="synthetic")


@pytest.mark.parametrize("enabled", [False, True])
def test_all_limits_apply_atomically_across_stage_instances(tmp_path, enabled):
    config = RuntimeDebugConfig(output_root=tmp_path, enabled=enabled, max_run_provider_requests=5,
                                provider_totals_by_stage={"a": 3}, provider_totals_by_source={"x": 2})
    with RuntimeArtifactManager("p", config=config) as manager:
        stage = manager.start_stage("a", {})
        def reserve():
            try:
                spend(manager, "x")
                return 1
            except ProviderPhysicalBudgetExceeded:
                return 0
        with ThreadPoolExecutor(max_workers=6) as pool:
            futures = [pool.submit(copy_context().run, reserve) for _ in range(10)]
            assert sum(f.result() for f in futures) == 2
        manager.finish_stage(stage, {})
        stage = manager.start_stage("a", {})
        spend(manager, "y")
        with pytest.raises(ProviderPhysicalBudgetExceeded, match="stage"):
            spend(manager, "y")
        manager.finish_stage(stage, {})
        stage = manager.start_stage("b", {})
        with pytest.raises(ProviderPhysicalBudgetExceeded, match="source"):
            spend(manager, "x")
        spend(manager, "y")
        spend(manager, "z")
        with pytest.raises(ProviderPhysicalBudgetExceeded, match="run"):
            spend(manager, "z")
        snap = manager.budget_snapshot()
        assert snap["run_provider_requests"] == {"limit": 5, "used": 5, "remaining": 0}
        assert snap["provider_totals_by_source"]["x"]["used"] == 2
        assert snap["provider_totals_by_stage"]["a"]["used"] == 3
        assert snap["provider_requests"]["used"] == 2
        manager.finish_stage(stage, {})


def saved(tmp_path, *, retain=None):
    request = task_request()
    config = RuntimeDebugConfig(output_root=tmp_path, archive_root=tmp_path / "archive", enabled=True,
                                trajectory="approved", public_resume_ttl_seconds=120,
                                max_run_provider_requests=2, provider_totals_by_source={"x": 1})
    options = dict(paper_id=request.subject_paper_id, run_id=request.run_id, config=config)
    manager = RuntimeArtifactManager(**options)
    # Use a separate context so an abruptly lost process leaves no live stage.
    def checkpoint():
        with manager:
            manager.start_stage("run_research_task", request)
            with manager.invocation("i", point_id="NP-1", task_id="T-1", attempt=1):
                spend(manager, "x")
                assert manager.save_continuation({"approved": "public synthetic"})
    copy_context().run(checkpoint)
    options["expected_head"] = manager.trajectory_head_sha256
    manager.close()
    if retain is not None:
        retain.append(manager)
    return manager.run_dir, options


def test_reopen_reconciles_physical_debits_and_debug_summary(tmp_path):
    retained = []
    root, options = saved(tmp_path, retain=retained)
    assert retained[0].trajectory_head_sha256 == options["expected_head"]
    with RuntimeArtifactManager.reopen_single_task(**options) as manager:
        handle = manager.resume_stage(task_request())
        with manager.invocation("i", point_id="NP-1", task_id="T-1", attempt=1):
            assert manager.take_continuation(invocation_id="i") == {"approved": "public synthetic"}
            with pytest.raises(ValueError):
                manager.take_continuation(invocation_id="i")
            with pytest.raises(ProviderPhysicalBudgetExceeded, match="source"):
                spend(manager, "x")
            spend(manager, "y")
            with pytest.raises(ProviderPhysicalBudgetExceeded, match="run"):
                spend(manager, "z")
        manager.finish_stage(handle, {})
        private = root.parents[1] / "standard-evidence"
        private.mkdir()
        (private / "private.sqlite3").write_bytes(b"local")
        _, archive = manager.finish_run("SUCCESS")
    assert not list(archive.rglob("private.sqlite3"))
    assert not (archive / "events.lock").exists()
    manifest = json.loads((archive / "manifest.json").read_text())
    assert manifest["physical_provider_requests_reserved"] == 2
    assert manifest["physical_provider_totals"]["run_provider_requests"]["remaining"] == 0


@pytest.mark.parametrize("failure", ["expired", "changed", "revoked"])
def test_unauthorized_checkpoint_does_not_even_open_payloads(tmp_path, monkeypatch, failure):
    root, options = saved(tmp_path)
    monkeypatch.setattr(trajectory, "_object", lambda *a, **kw: pytest.fail("read unauthorized payload"))
    if failure == "expired":
        monkeypatch.setattr(trajectory.time, "time", lambda: 10**11)
    elif failure == "changed":
        options["config"] = replace(options["config"], max_run_provider_requests=200)
    else:
        options["config"] = replace(options["config"], public_resume_ttl_seconds=None)
    with pytest.raises((ValueError, trajectory.TrajectoryError)):
        RuntimeArtifactManager.reopen_single_task(**options)
    head = json.loads((root / "events.head").read_text())
    event, = trajectory.replay(root, run_id=options["run_id"], paper_id=options["paper_id"],
                               event_id=f'E{head["seq"]}')
    assert not event["replayable"] and event["payload"] is None


def test_changed_debug_budget_record_cannot_be_reused(tmp_path):
    root, options = saved(tmp_path)
    (root / "provider_budget" / "0001.json").write_text("{}")
    with pytest.raises(ValueError, match="snapshot changed"):
        RuntimeArtifactManager.reopen_single_task(**options)


def test_revocation_only_removes_checkpoint_objects_and_keeps_a_verifiable_index(tmp_path):
    root, options = saved(tmp_path)
    run = {k: options[k] for k in ("run_id", "paper_id")}
    tail = json.loads((root / "events.jsonl").read_text().splitlines()[-1])
    with pytest.raises(trajectory.TrajectoryError):
        trajectory.dispose_continuations(root, **run, expected_head="wrong")
    assert (root / tail["payload_ref"]).exists()
    assert trajectory.dispose_continuations(root, **run, expected_head=options["expected_head"]) == 1
    assert not (root / tail["payload_ref"]).exists()
    events = list(trajectory.replay(root, **run, continuation_binding=tail["operation_id"]))
    assert events[-1]["kind"] == "continuations.disposed"
    assert events[-3]["gap_reason"] == "continuation_revoked" and events[-3]["payload"] is None
    assert events[1]["payload"]["subject_paper_id"] == run["paper_id"]
    with pytest.raises(trajectory.TrajectoryError):
        RuntimeArtifactManager.reopen_single_task(**options)
