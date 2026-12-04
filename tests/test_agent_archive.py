"""Custodian checks use the production graph archives and never a scored Trial."""

import hashlib
import json
from pathlib import Path

import pytest

from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.run_identity import file_run_identity
from novelty_agent_framework.core.trajectory import Trajectory
from novelty_agent_framework.experiments.agent_archive import _references, inspect_archive
from novelty_agent_framework.report_inputs import report_digest
from scripts.evaluate_agents import main
from test_standard_workflow import run


def archive(tmp_path, monkeypatch, request, scenario="normal"):
    workspace, events, _ = run(tmp_path, monkeypatch, request, scenario=scenario)
    return workspace / "runtime" / events[0]["run_id"]


def register_changes(workspace, changes):
    """Simulate re-registration of changed files, keeping the original journal."""
    path = workspace / "report-inputs.json"
    index = json.loads(path.read_bytes())
    for name, data in changes.items():
        raw = json.dumps(data, ensure_ascii=False).encode()
        (workspace / name).write_bytes(raw)
        index["artifacts"][name]["sha256"] = hashlib.sha256(raw).hexdigest()
        if name == "report.json":
            index["approved_report_sha256"] = report_digest(data)
    for item in index["artifacts"].values():
        if item:
            for dep in item["dependencies"]:
                item["dependencies"][dep] = index["artifacts"][dep]["sha256"]
    path.write_text(json.dumps(index))


def test_worksheet_from_parallel_archive_and_fail_closed(tmp_path, monkeypatch, request):
    directory = archive(tmp_path, monkeypatch, request)
    out = tmp_path / "worksheet.json"
    assert main(["inspect-run", str(directory), "--output", str(out)]) == 0
    sheet = json.loads(out.read_bytes())
    assert sheet == inspect_archive(directory)
    assert sheet["kind"] == "custodian_worksheet"
    assert sheet["unresolved_at_finish"] == 0 and not sheet["events_after_finish"]
    assert set(sheet["tasks"]) == {"NP-1/T-1/1", "NP-2/T-1/1"}
    for task in sheet["tasks"].values():
        assert task["finish"] > task["start"] and task["result_status"] == "completed"
        assert task["matches_stage_result"] is True
    assert sheet["report"]["report_source_card_count"] == 2
    for point, data in sheet["report"]["points"].items():
        assert len(data["comparisons"]) == 1
        assert len(data["references"]) == 3  # comparison, related work and card are distinct surfaces
        for ref in data["references"].values():
            assert f"research-runs/{point}/T-1/attempt-1.json#" in ref["origin"]
            assert len(ref["quote_sha256"]) == 64
            assert ref["locator"]["char_start"] < ref["locator"]["char_end"]
            assert ref["catalog"]["origin"].startswith("references/list.json#/artifacts/")
    assert "We use a frequency sketch" not in out.read_text()
    with pytest.raises(SystemExit):
        main(["inspect-run", str(directory), "--output", str(out)])

    manifest = directory / "manifest.json"
    raw = manifest.read_bytes()
    changed = json.loads(raw)
    changed["runtime_config"]["reviewer"]["execution_mode"] = "legacy"
    manifest.write_text(json.dumps(changed))
    with pytest.raises(ValueError, match="execution modes"):
        inspect_archive(directory)
    manifest.write_bytes(raw)

    report = directory.parents[1] / "report.json"
    report.write_bytes(report.read_bytes() + b" ")
    with pytest.raises(ValueError, match="report.json"):
        inspect_archive(directory)


def test_registration_cannot_replace_original_task_or_synthesis(tmp_path, monkeypatch, request):
    directory = archive(tmp_path, monkeypatch, request)
    workspace = directory.parents[1]
    name = "research-runs/NP-1/T-1/attempt-1.json"
    original = json.loads((workspace / name).read_bytes())
    register_changes(workspace, {name: dict(original, status="failed")})
    with pytest.raises(ValueError, match="research stage"):
        inspect_archive(directory)

    report = json.loads((workspace / "report.json").read_bytes())
    report["conclusions"][0]["summary"] = "changed after synthesis"
    gate = json.loads((workspace / "integrity/gate-b.json").read_bytes())
    gate["report_sha256"] = report_digest(report)
    register_changes(workspace, {name: original, "integrity/gate-b.json": gate, "report.json": report})
    with pytest.raises(ValueError, match="synthesis stage"):
        inspect_archive(directory)


def test_partial_point_and_gate_rejections_remain_visible(tmp_path, monkeypatch, request):
    directory = archive(tmp_path, monkeypatch, request, "no_card")
    workspace = directory.parents[1]
    name = "integrity/gate-a.json"
    gate = json.loads((workspace / name).read_bytes())
    register_changes(workspace, {name: dict(gate, validation_passed=False, rejected_review_count=1)})
    sheet = inspect_archive(directory)
    report = sheet["report"]
    assert not report["gate_a_passed"] and report["gate_b_passed"] and report["rejected_review_count"] == 1
    assert report["failures"] and report["points"]["NP-2"]["review_status"] == "insufficient_evidence"
    assert report["points"]["NP-2"]["report_source_card_count"] == 0
    assert sheet["tasks"]["NP-2/T-1/1"]["result_card_count"] == 0


def test_repeated_review_evidence_is_listed_at_each_feature_and_keeps_exact_whitespace():
    # Exercise the projection alone. Two features explicitly cite the same read.
    from types import SimpleNamespace as Row

    read = Row(evidence_id="E", novelty_point_id="P", work_id="W", artifact_id="A",
               source_record_id="S", read_id="R", namespace="research_reference", artifact_hash="h",
               origin_card_id="C", char_start=3, char_end=6, exact_quote=" x ")
    conclusion = Row(novelty_point_id="P", review_status="insufficient_evidence", verdict=None,
                     incomplete_reason="unknown", review_evidence=[read], highly_relevant_works=[],
                     supporting_card_ids=[], counter_card_ids=[], feature_comparisons=[
                         Row(feature_id=f, work_id="W", relation="supported", evidence_refs=["E"])
                         for f in ("F1", "F2")])
    report = Row(sources=Row(cards=[], card_reviews=[]), conclusions=[conclusion],
                 partial_card_reviews=[], execution_failures=[], recovery_decisions=[])
    refs = _references(report, {}, {})["points"]["P"]["references"]
    assert len(refs) == 2
    assert all(r["catalog"] is None and r["quote_sha256"] == hashlib.sha256(b" x ").hexdigest()
               for r in refs.values())
    read.novelty_point_id = "other"
    with pytest.raises(ValueError, match="reviewer evidence"):
        _references(report, {}, {})


def test_failed_run_retains_unknown_instead_of_zero(tmp_path, monkeypatch, request):
    directory = archive(tmp_path, monkeypatch, request, "budget")
    sheet = inspect_archive(directory)
    assert sheet["status"] == "FAILED" and sheet["tasks"] == {}
    assert sheet["report"] is None and sheet["hashes"]["report_inputs"] is None
    with (directory / "events.jsonl").open("ab") as stream:
        stream.write(b"{")
    with pytest.raises(ValueError, match="incomplete"):
        inspect_archive(directory)


def test_numbered_metadata_only_run_binds_identity_and_retains_late_events(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "synthetic-offline")
    root = tmp_path / "0001"
    target = tmp_path / "input.JSON"
    target.write_text(json.dumps({"paper_id": "Paper 1", "title": "Example", "full_text": "Example"}))
    config = load_application_config(
        environ={}, profile_path=Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json",
        overrides={"project": {"runtime_debug": {"enabled": False, "trajectory": "metadata"}}},
    )
    frozen = prepare_startup(config, entrypoint="paper_input", input_path=target, output_root=root,
                             snapshot_dir=root / "startup")
    (root / "experiment-manifest.json").write_text(json.dumps(frozen))
    identity = file_run_identity("paper_input", target, project_root=tmp_path)
    identity["run_number"] = 1
    outer = dict(entrypoint="paper_input", runtime_run_id="r", run_number=1, paper_id="Paper 1",
                 status="FAILED", started_at="2026-01-01T00:00:00Z", paper_json_source=target.name,
                 paper_sha256=identity["input_identity"]["paper_sha256"],
                 effective_config_sha256=frozen["effective_config_sha256"])
    (root / "run.json").write_text(json.dumps(outer))
    effective = frozen.pop("effective_config")
    effective["configuration_manifest"] = frozen
    registry = ["reference_search", "database_search"]
    registry.extend(k for k in ("web_search", "browser") if effective["researcher"]["tools"][k]["enabled"])
    directory = root / "Paper_1/runtime/r"
    journal = Trajectory(directory, run_id="r", paper_id="Paper 1", retain_payloads=False)
    start = journal.append("run.started", scope={}, payload={
        "identity": identity, "config": effective, "tools": [*registry, "reader"],
    })
    task = journal.append("stage.started", parents=[start["event_id"]], payload={}, scope={
        "point_id": "P", "task_id": "T", "attempt": 1, "stage_name": "run_research_task", "stage_id": "s",
    })
    end = journal.append("run.finished", scope={}, parents=[task["event_id"]], payload={},
                         status="FAILED", metrics={"unresolved": 1})
    journal.append("model.cancelled", scope={}, parents=[end["event_id"]], payload={})
    journal.close()
    sheet = inspect_archive(directory)
    assert sheet["unresolved_at_finish"] == 1 and sheet["events_after_finish"] == ["model.cancelled"]
    assert sheet["tasks"]["P/T/1"]["result_card_count"] is None and sheet["report"] is None
    (root / "run.json").write_text(json.dumps(dict(outer, run_number=2)))
    with pytest.raises(ValueError, match="first event"):
        inspect_archive(directory)


def test_supplement_keeps_first_empty_attempt_and_all_retries(tmp_path, monkeypatch, request):
    directory = archive(tmp_path, monkeypatch, request, "supplement")
    sheet = inspect_archive(directory)
    assert len(sheet["tasks"]) == 4
    assert sheet["tasks"]["NP-2/T-1/1"]["result_status"] == "completed"
    assert sheet["tasks"]["NP-2/T-1/1"]["result_card_count"] == 0
    assert sum(task["result_card_count"] for task in sheet["tasks"].values()) == 3
    assert sheet["report"]["report_source_card_count"] == 2
    assert sum(key.endswith("/2") for key in sheet["tasks"]) == 2
    assert sheet["report"]["points"]["NP-2"]["references"]
