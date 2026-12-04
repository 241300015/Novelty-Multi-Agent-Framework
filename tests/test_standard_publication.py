"""Exercise standard publication on the real graph with deterministic local roles."""

import asyncio
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import json
from types import SimpleNamespace

import pytest

from backend.env import ModelCallEvent
from novelty_agent_framework import persistence
from novelty_agent_framework.agents import DemoCoordinator
from novelty_agent_framework.core.errors import WorkflowExecutionError
from novelty_agent_framework.core.runtime_artifacts import (
    RuntimeArtifactManager, RuntimeDebugConfig, current_runtime_artifacts,
)
from novelty_agent_framework.report_inputs import INDEX_NAME, ReportInputVersionError, report_digest
from novelty_agent_framework.schemas import PaperInput, TaskResearchResult, TaskResearchStatus
from novelty_agent_framework.tools.renderer import ReportRenderError, render_report
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowConfig
from test_integrity_gates import _ValidReportCoordinator


PAPER = PaperInput(paper_id="publication", title="Paper", full_text="body",
                   claimed_contributions=["claim"])


class StandardCoordinator(_ValidReportCoordinator):
    execution_mode = "standard"


class StandardInvalidCoordinator(DemoCoordinator):
    execution_mode = "standard"


def workflow(root, *, valid=True, debug=False, trajectory="off"):
    services = NoveltyWorkflow.default(output_root=root).services
    return NoveltyWorkflow(
        replace(services, coordinator=StandardCoordinator() if valid else StandardInvalidCoordinator()),
        NoveltyWorkflowConfig(max_rounds=1, metadata_verification_enabled=False,
            runtime_debug=RuntimeDebugConfig(enabled=debug, trajectory=trajectory, output_root=root,
                                             archive_root=root / "archive")),
    )


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def draft(flow):
    return read(flow.output_root / PAPER.paper_id / "recovery" / flow.last_runtime_run_id / "report-draft.json")


def test_demo_report_keeps_the_original_task_read(tmp_path):
    flow = workflow(tmp_path)
    flow.run(PAPER)
    files = list((tmp_path / PAPER.paper_id / "research-runs").glob("*/*/attempt-*.json"))
    assert files
    for path in files:
        result = TaskResearchResult.model_validate(read(path))
        source, = result.read_results
        item, = result.evidence
        assert item.provenance["read_id"] == source.read_id
        assert item.quote == source.text
        assert source.sha256 == hashlib.sha256(item.quote.encode()).hexdigest()


@pytest.mark.parametrize("role", ["coordinator", "point_extractor", "search_planner", "task_researcher", "reviewer"])
def test_any_standard_role_requires_gate_b(tmp_path, role):
    services = NoveltyWorkflow.default(output_root=tmp_path).services
    marker = SimpleNamespace(execution_mode="standard")
    if role in {"reviewer", "task_researcher"}:
        marker = SimpleNamespace(config=marker)
    flow = NoveltyWorkflow(replace(services, **{role: marker}), output_root=tmp_path)
    assert flow._require_gate_b


@pytest.mark.parametrize("debug", [False, True])
def test_failed_gate_keeps_prior_reports_and_distinct_drafts(tmp_path, debug):
    previous = workflow(tmp_path)
    previous.run(PAPER)
    root = tmp_path / PAPER.paper_id
    files = [root / "report.json", root / "integrity/gate-b.json",
             root / "report/publication-report.md", root / "report/publication-concise.md"]
    saved = {path: path.read_bytes() for path in files}
    flow = workflow(tmp_path, valid=False, debug=debug)
    failed = []
    for _ in range(2):
        with pytest.raises(WorkflowExecutionError, match="Gate B"):
            flow.run(PAPER)
        blocked = draft(flow)
        assert blocked["stage"] == "validate_report_integrity"
        assert blocked["reason"] == "gate_b_rejected"
        assert blocked["audit"]["validation_passed"] is False and blocked["audit"]["issues"]
        assert blocked["report_sha256"] == report_digest(blocked["report"])
        assert blocked["run_id"] == flow.last_runtime_run_id
        assert not flow.last_rendered_report_paths
        assert read(root / INDEX_NAME)["status"] != "ready"
        assert {path: path.read_bytes() for path in files} == saved
        if debug:
            assert read(root / "runtime" / flow.last_runtime_run_id / "summary.json")["run"]["status"] == "FAILED"
            assert not list((tmp_path / "archive").rglob("report-draft.json"))
        failed.append(blocked["run_id"])
    assert len(set(failed)) == 2
    assert all((root / "recovery" / run / "report-draft.json").is_file() for run in failed)


@pytest.mark.parametrize("change", ["candidate", "audit", "unsettled_write", "research_receipt", "write_failure"])
def test_publication_rechecks_approval_and_keeps_failed_candidate(tmp_path, monkeypatch, change):
    root = tmp_path / PAPER.paper_id
    original = NoveltyWorkflow._persist_report

    async def intervene(self, state):
        if change == "candidate":
            state["report"].limitations.append("changed after validation")
        elif change == "audit":
            (root / "integrity/gate-b.json").write_text("{}")
        elif change == "unsettled_write":
            current_runtime_artifacts().require_reconciliation("record_failed")
        elif change == "research_receipt":
            state["task_research_results"].append(TaskResearchResult(
                task_id="T-1", novelty_point_id="NP-1", steps_used=1, status=TaskResearchStatus.FAILED,
                card_generation_audit=[{"kind": "research_close", "interruption": "record_failed",
                                        "invocation_id": "uncertain"}],
            ))
        elif change == "write_failure":
            writer = persistence._atomic_write_json

            def fail(path, payload):
                if path.name == "report.json":
                    raise OSError("private-storage-error")
                writer(path, payload)

            monkeypatch.setattr(persistence, "_atomic_write_json", fail)
        return await original(self, state)

    monkeypatch.setattr(NoveltyWorkflow, "_persist_report", intervene)
    flow = workflow(tmp_path)
    with pytest.raises(WorkflowExecutionError, match="Gate B"):
        flow.run(PAPER)
    blocked = draft(flow)
    assert blocked["stage"] == "persist_report" and blocked["audit"]["validation_passed"]
    assert "private-storage-error" not in json.dumps(blocked)
    if change == "candidate":
        assert blocked["report_sha256"] != blocked["audit"]["report_sha256"]
    if change == "unsettled_write":
        assert blocked["pending"]
    if change == "research_receipt":
        assert blocked["pending"] == ["research/uncertain"]
    assert not (root / "report.json").exists()
    assert not list((root / "report").glob("*.md"))


def test_failed_binding_retains_only_typed_draft(tmp_path, monkeypatch):
    def reject(*args, **kwargs):
        raise ValueError("private-failure")

    monkeypatch.setattr("novelty_agent_framework.workflows.novelty.assemble_report", reject)
    flow = workflow(tmp_path)
    with pytest.raises(WorkflowExecutionError, match="bind_report"):
        flow.run(PAPER)
    blocked = draft(flow)
    assert blocked["report"]["paper_id"] == PAPER.paper_id
    assert blocked["reason"] == "bind_report_failed"
    assert "private-failure" not in json.dumps(blocked)
    assert not (tmp_path / PAPER.paper_id / "report.json").exists()


def test_failed_seal_restores_previous_bytes(tmp_path, monkeypatch):
    root = tmp_path / PAPER.paper_id
    root.mkdir()
    path = root / "report.json"
    path.write_bytes(b'{"previous":true}\n')

    def fail(*args, **kwargs):
        assert read(path)["paper_id"] == PAPER.paper_id
        raise OSError("index storage unavailable")

    monkeypatch.setattr(persistence, "finalize_report_inputs", fail)
    flow = workflow(tmp_path)
    with pytest.raises(WorkflowExecutionError, match="persist_report"):
        flow.run(PAPER)
    assert draft(flow)["reason"] == "persist_report_failed"
    assert path.read_bytes() == b'{"previous":true}\n'
    assert read(root / INDEX_NAME)["status"] == "collecting"
    assert not list((root / "report").glob("*.md"))


def test_second_template_failure_cannot_publish_mixed_markdown(tmp_path, monkeypatch):
    root = tmp_path / PAPER.paper_id
    output = root / "report"
    output.mkdir(parents=True)
    previous = {output / "publication-report.md": "old full", output / "publication-concise.md": "old concise"}
    for path, text in previous.items():
        path.write_text(text, encoding="utf-8")

    def fail_second(**kwargs):
        if kwargs["template_name"] == "concise":
            raise OSError("second template failed")
        return render_report(**kwargs)

    monkeypatch.setattr("novelty_agent_framework.workflows.report_publication.render_report", fail_second)
    flow = workflow(tmp_path)
    with pytest.raises(WorkflowExecutionError, match="render_report"):
        flow.run(PAPER)
    assert draft(flow)["reason"] == "render_report_failed"
    assert not flow.last_rendered_report_paths
    assert {path: path.read_text(encoding="utf-8") for path in previous} == previous
    assert not list(root.glob(".render-report-*"))


@pytest.mark.parametrize("trajectory", ["off", "metadata"])
def test_outstanding_tool_blocks_even_without_debug(tmp_path, trajectory):
    flow = workflow(tmp_path, trajectory=trajectory)

    def outstanding(stage, _round):
        if stage == "persist_report":
            runtime = current_runtime_artifacts()
            handle = runtime.start_tool_call("submit_evidence", agent_arguments={}, resolved_arguments={})
            runtime.finish_tool_call(handle, raw_result=None, normalized_result=None,
                                     succeeded=False, failure_phase="UNRESOLVED")

    with pytest.raises(WorkflowExecutionError, match="未核对"):
        asyncio.run(flow.arun(PAPER, progress_callback=outstanding))
    assert any(item.startswith("tool/") for item in draft(flow)["pending"])
    assert not (tmp_path / PAPER.paper_id / "report.json").exists()


def test_late_unsettled_write_blocks_independent_rendering(tmp_path):
    flow = workflow(tmp_path)

    def late(stage, _round):
        if stage == "render_report":
            current_runtime_artifacts().require_reconciliation("record_failed")

    with pytest.raises(WorkflowExecutionError, match="未核对"):
        asyncio.run(flow.arun(PAPER, progress_callback=late))
    assert draft(flow)["reason"] == "reconciliation_required"
    assert read(tmp_path / PAPER.paper_id / INDEX_NAME)["status"] == "blocked"
    with pytest.raises(ReportRenderError, match="Gate B"):
        render_report(paper_name=PAPER.paper_id, output_root=tmp_path)


@pytest.mark.parametrize("trajectory", ["off", "metadata"])
def test_cancelled_transport_requires_late_completion(tmp_path, trajectory):
    config = RuntimeDebugConfig(enabled=False, trajectory=trajectory, output_root=tmp_path)
    start = ModelCallEvent("fixture", "chat", "fixture", datetime.now(timezone.utc), 0, 1,
                           phase="START", call_id="attempt")
    with RuntimeArtifactManager("paper", config=config) as runtime:
        for phase in ("START", "TRANSPORT_INVOKED", "CANCELLED"):
            runtime.record_model_call(replace(start, phase=phase))
        assert runtime.publication_pending() == ["model/attempt"]
        runtime.record_model_call(replace(start, phase="COMPLETE"))
        assert runtime.publication_pending() == []


def test_repeated_commit_is_stable_and_renderer_checks_approved_content(tmp_path):
    flow = workflow(tmp_path)
    result = flow.run(PAPER)
    root = tmp_path / PAPER.paper_id
    index = read(root / INDEX_NAME)
    assert index["require_gate_b"] and index["status"] == "ready"
    assert "发布前必检" in (root / "report/publication-report.md").read_text(encoding="utf-8")
    with pytest.raises(ReportRenderError, match="Gate B"):
        render_report(paper_name=PAPER.paper_id, output_root=tmp_path, expected_report_sha256="0" * 64)
    persistence.persist_report(PAPER, result.report, output_root=tmp_path, run_id=flow.last_runtime_run_id)
    assert read(root / INDEX_NAME) == index
    changed = result.report.model_copy(update={"limitations": ["not approved"]})
    with pytest.raises(ReportInputVersionError, match="Gate B"):
        persistence.persist_report(PAPER, changed, output_root=tmp_path, run_id=flow.last_runtime_run_id)
    # Even a newly registered file digest cannot substitute for Gate B approval.
    path = root / "report.json"
    path.write_text(changed.model_dump_json(), encoding="utf-8")
    index["artifacts"]["report.json"]["sha256"] = hashlib.sha256(path.read_bytes()).hexdigest()
    (root / INDEX_NAME).write_text(json.dumps(index), encoding="utf-8")
    with pytest.raises(ReportRenderError, match="Gate B"):
        render_report(paper_name=PAPER.paper_id, output_root=tmp_path)
