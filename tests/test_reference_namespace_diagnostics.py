from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pytest

from novelty_agent_framework.persistence import ReferenceStore, SubjectReferenceStore
from novelty_agent_framework.schemas import (
    AccessStatus,
    Artifact,
    ArtifactNamespace,
    ArtifactRole,
    ContentExtent,
    ReferenceManifest,
    SourceKind,
    SourceRecord,
    Work,
)
from scripts.reference_namespace_diagnostics import inspect_workspace


NOW = datetime(2026, 9, 7, tzinfo=timezone.utc)
PAPER_ID = "paper-diagnostics"


def _write(path: Path, payload) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload), encoding="utf-8")


def _put(store: ReferenceStore, *, work_id: str, text: str) -> None:
    artifact_id = "artifact_same"
    source_id = f"src_{work_id}"
    work = Work(work_id=work_id, work_type="article", title=work_id)
    record = SourceRecord(
        source_record_id=source_id,
        work_id=work_id,
        source_id="diagnostics-test",
        source_kind=SourceKind.LOCAL,
        title=work_id,
        access_status=AccessStatus.FULL_TEXT_ACQUIRED,
        observed_at=NOW,
    )
    store.write_document(
        PAPER_ID,
        work_id=work_id,
        artifact_id=artifact_id,
        extension="txt",
        content=text,
    )
    artifact = Artifact(
        artifact_id=artifact_id,
        work_id=work_id,
        source_record_id=source_id,
        role=ArtifactRole.EXTRACTED_TEXT,
        media_type="text/plain",
        relative_path=f"documents/{work_id}/{artifact_id}.txt",
        sha256=hashlib.sha256(text.encode()).hexdigest(),
        content_extent=ContentExtent.FULL,
        acquired_at=NOW,
    )
    store.persist_manifest(
        PAPER_ID,
        ReferenceManifest(
            subject_paper_id=PAPER_ID,
            updated_at=NOW,
            works=[work],
            source_records=[record],
            artifacts=[artifact],
        ),
    )


def _workspace(tmp_path: Path) -> Path:
    output_root = tmp_path / "outputs"
    _put(ReferenceStore(output_root), work_id="research_work", text="SECRET RESEARCH")
    _put(
        SubjectReferenceStore(output_root),
        work_id="subject_work",
        text="SECRET SUBJECT",
    )
    workspace = output_root / PAPER_ID
    _write(
        workspace / "runtime/run-1/tools/0001_reader.json",
        {
            "tool_name": "reader",
            "execution_status": "SUCCESS",
            "resolved_arguments": {
                "namespace": "subject_reference",
                "artifact_id": "artifact_same",
            },
            "raw_result": {
                "payload": {
                    "read_result": {
                        "namespace": "subject_reference",
                        "artifact_id": "artifact_same",
                        "text": "SECRET SUBJECT",
                    }
                }
            },
        },
    )
    _write(
        workspace / "research-runs/NP-1/T-1/attempt-1.json",
        {
            "evidence": [
                {
                    "evidence_id": "evidence-1",
                    "artifact_id": "artifact_same",
                    "quote": "SECRET SUBJECT",
                    "provenance": {"artifact_namespace": "subject_reference"},
                }
            ]
        },
    )
    return workspace


def test_diagnostics_reports_closed_chain_and_allowed_collision(tmp_path) -> None:
    workspace = _workspace(tmp_path)
    report = inspect_workspace(
        workspace,
        namespace=ArtifactNamespace.SUBJECT_REFERENCE,
        artifact_id="artifact_same",
    )

    assert report["ok"] is True
    assert report["artifact_id_collisions"] == ["artifact_same"]
    assert report["address_lookup"]["found"] is True
    assert report["reader_calls"][0]["namespace_match"] is True
    assert report["evidence_bindings"][0]["resolved"] is True
    serialized = json.dumps(report)
    assert "SECRET RESEARCH" not in serialized
    assert "SECRET SUBJECT" not in serialized


def test_diagnostics_finds_reader_and_evidence_namespace_breaks(tmp_path) -> None:
    workspace = _workspace(tmp_path)
    reader_path = workspace / "runtime/run-1/tools/0001_reader.json"
    reader = json.loads(reader_path.read_text(encoding="utf-8"))
    reader["raw_result"]["payload"]["read_result"]["namespace"] = (
        "research_reference"
    )
    _write(reader_path, reader)
    attempt_path = workspace / "research-runs/NP-1/T-1/attempt-1.json"
    attempt = json.loads(attempt_path.read_text(encoding="utf-8"))
    attempt["evidence"][0]["provenance"].pop("artifact_namespace")
    _write(attempt_path, attempt)

    report = inspect_workspace(workspace)

    assert report["ok"] is False
    assert any("Reader namespace mismatch" in item for item in report["errors"])
    assert any(
        "Evidence missing or invalid artifact_namespace" in item
        for item in report["errors"]
    )


def test_diagnostics_requires_and_resolves_complete_address(tmp_path) -> None:
    workspace = _workspace(tmp_path)
    with pytest.raises(ValueError, match="provided together"):
        inspect_workspace(workspace, artifact_id="artifact_same")

    report = inspect_workspace(
        workspace,
        namespace=ArtifactNamespace.SUBJECT_REFERENCE,
        artifact_id="missing",
    )
    assert report["ok"] is False
    assert report["address_lookup"]["found"] is False
    assert any("unknown artifact address" in item for item in report["errors"])


def test_runtime_reader_checks_are_isolated_by_run_id(tmp_path) -> None:
    workspace = _workspace(tmp_path)
    _write(
        workspace / "runtime/run-2/tools/0001_reader.json",
        {
            "tool_name": "reader",
            "execution_status": "SUCCESS",
            "resolved_arguments": {
                "namespace": "subject_reference",
                "artifact_id": "artifact_same",
            },
            "raw_result": {
                "payload": {
                    "read_result": {
                        "namespace": "research_reference",
                        "artifact_id": "artifact_same",
                    }
                }
            },
        },
    )

    run_1 = inspect_workspace(workspace, run_id="run-1")
    run_2 = inspect_workspace(workspace, run_id="run-2")

    assert run_1["ok"] is True
    assert len(run_1["reader_calls"]) == 1
    assert run_1["reader_calls"][0]["namespace_match"] is True
    assert run_2["ok"] is False
    assert len(run_2["reader_calls"]) == 1
    assert run_2["reader_calls"][0]["namespace_match"] is False


def test_candidate_abstract_verifies_field_not_manifest_and_checks_owner(tmp_path):
    _put(ReferenceStore(tmp_path), work_id="work", text="abstract")
    workspace = tmp_path / PAPER_ID
    path = workspace / "references/list.json"
    manifest = json.loads(path.read_text())
    manifest["source_records"][0]["abstract"] = "abstract"
    artifact = manifest["artifacts"][0]
    artifact.update(relative_path="list.json", source_field="abstract", role="abstract")
    _write(path, manifest)
    log = workspace / "runtime/run-1/tools/0001_reader.json"
    call = {"execution_status": "SUCCESS",
            "resolved_arguments": {"candidate": {"source_record_id": "src_work", "part": "abstract"}},
            "normalized_result": {"read_result": {"namespace": "research_reference", "artifact_id": "artifact_same"}}}
    _write(log, call)
    assert not inspect_workspace(workspace)["errors"]
    call["resolved_arguments"]["candidate"]["source_record_id"] = "wrong"
    _write(log, call)
    assert any("candidate source mismatch" in err for err in inspect_workspace(workspace)["errors"])
    manifest["source_records"][0]["abstract"] = "tampered"
    _write(path, manifest)
    assert any("sha256 mismatch" in err for err in inspect_workspace(workspace)["errors"])


def test_supplement_task_material_is_not_a_reference_and_must_match_handle(tmp_path):
    _put(ReferenceStore(tmp_path), work_id="work", text="source")
    workspace = tmp_path / PAPER_ID
    log = workspace / "runtime/run-1/tools/0001_reader.json"
    call = {"execution_status": "SUCCESS", "stage_name": "plan_supplement",
            "resolved_arguments": {"material_id": "M1"},
            "normalized_result": {"read_result": {"material_id": "M1", "kind": "task_result"}}}
    _write(log, call)
    report = inspect_workspace(workspace)
    assert not report["errors"] and not report["reader_calls"]
    call["resolved_arguments"]["material_id"] = "M2"
    _write(log, call)
    assert any("material mismatch" in err for err in inspect_workspace(workspace)["errors"])


def test_compact_reader_checks_are_scoped_and_validate_namespace(tmp_path):
    from novelty_agent_framework.runtime_trace import RunTrace

    workspace = _workspace(tmp_path)
    (workspace / "runtime/run-2").mkdir()
    trace = RunTrace(workspace / "runtime/run-2/traces", "run-2")
    payload = {"tool_name": "reader", "tool_call_id": "t1", "execution_status": "SUCCESS",
               "resolved_arguments": {"namespace": "subject_reference", "artifact_id": "artifact_same"},
               "normalized_result": {"read_result": {"namespace": "research_reference",
                                                     "artifact_id": "artifact_same"}}}
    trace.append("stage_0001", "tool.end", payload)
    assert not inspect_workspace(workspace, run_id="run-1")["errors"]
    report = inspect_workspace(workspace, run_id="run-2")
    assert [row["tool_call_id"] for row in report["reader_calls"]] == ["t1"]
    assert any("Reader namespace mismatch" in item for item in report["errors"])
