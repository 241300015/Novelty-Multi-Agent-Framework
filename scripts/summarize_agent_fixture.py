"""Recheck one public synthetic single-task run and emit a text-free evidence summary."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.config.experiment import verify_startup_snapshot
from novelty_agent_framework.core.integrity_gates import validate_synthesis_input
from novelty_agent_framework.core.request_prefix import summarize
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import TaskResearchRequest, TaskResearchResult


def _read(path):
    return json.loads(path.read_bytes())


def _sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _total(rows, key):
    values = [r.get(key) for r in rows]
    return sum(values) if values and all(v is not None for v in values) else None


def verify(root: Path):
    directory, = (root / ".startup").iterdir()
    verify_startup_snapshot(directory)
    frozen = _read(directory / "manifest.json")
    request = TaskResearchRequest.model_validate_json((directory / "inputs/request.json").read_bytes())
    paper = request.subject_paper_id
    run = root / paper / "runtime" / request.run_id
    for record in (_read(run / "manifest.json"), _read(run / "summary.json")["run"]):
        if record.get("status") != "SUCCESS" or record.get("run_id") != request.run_id:
            raise ValueError("runtime did not finalize successfully")
    indexed = list(replay(run, run_id=request.run_id, paper_id=paper))
    if (not indexed or indexed[-1]["kind"] != "run.finished" or indexed[-1]["status"] != "SUCCESS"
            or indexed[-1]["metrics"].get("unresolved") != 0):
        raise ValueError("expected a reconciled, successful fixture")
    startup = {k: v for k, v in frozen.items() if k not in {"snapshot_sha256", "snapshot_files"}}
    if (indexed[0]["kind"] != "run.started" or not indexed[0]["replayable"]
            or indexed[0]["payload"]["config"] != startup):
        raise ValueError("trajectory and startup snapshot differ")
    opening, = [e for e in indexed if e["kind"] == "stage.started" and e["stage_name"] == "run_research_task"]
    if not opening["replayable"] or opening["payload"] != request.model_dump(mode="json"):
        raise ValueError("trajectory and frozen task differ")
    requests = [r for r in indexed if r["kind"] == "model.request"]
    starts = {r["request_id"]: r for r in requests}
    sends = [r for r in indexed if r["kind"] == "model.transport_invoked"]
    final = [r for r in indexed if r["kind"] == "model.response"]
    parsed = [r for r in indexed if r["kind"] == "model.response_parsed"]
    if (not sends or len(starts) != len(requests) or len(starts) != len(sends) or len(final) != len(sends)
            or any(r["kind"] == "model.not_dispatched" for r in indexed)
            or any(r["status"] != "SUCCESS" for r in final)
            or len(parsed) != len(sends) or {r["request_id"] for r in parsed} != set(starts)
            or {r["request_id"] for r in final} != set(starts)
            or {r["request_id"] for r in sends} != set(starts)):
        raise ValueError("missing or extra model requests")
    for row in sends:
        start = starts[row["request_id"]]
        if (not start["replayable"] or not row["replayable"]
                or start["payload_sha256"] != row["payload"]["request_body_sha256"]):
            raise ValueError("request bytes cannot be verified")
    result_path = root / "result.json"
    result = TaskResearchResult.model_validate_json(result_path.read_bytes())
    stage, = [e for e in indexed if e["kind"] == "stage.finished" and e["stage_name"] == "run_research_task"]
    if (result.status.value != "completed" or not stage["replayable"]
            or stage["payload"] != result.model_dump(mode="json")):
        raise ValueError("result does not match the committed stage")
    gate = validate_synthesis_input(result.evidence_cards, evidence=result.evidence, tasks=[request.research_task],
                                    novelty_points=[request.novelty_point], paper_id=paper,
                                    reference_store=ReferenceStore(root))
    checked, = [e for e in indexed if e["kind"] == "stage.finished" and e["stage_name"] == "validate_synthesis_input"]
    if (gate.rejected or not result.evidence_cards or gate.audit() != _read(root / "gate.json")
            or not checked["replayable"] or checked["payload"] != {"synthesis_integrity": gate.audit()}):
        raise ValueError("fixture requires at least one card and matching Gate A verification")
    role = frozen["execution_audit"]["roles"]["researcher"]
    usage = [r["metrics"] for r in final]
    cache = summarize(indexed)
    responses = [r["payload"]["response_model"] for r in parsed]
    if len(responses) != len(sends) or any(model != role["model"] for model in responses):
        raise ValueError("returned model differs from the selected deployment")
    return {
        "run_id": request.run_id, "mode": role["execution_mode"], "model": role["model"],
        "snapshot_sha256": frozen["snapshot_sha256"], "config_sha256": frozen["effective_config_sha256"],
        "input_sha256": _sha(directory / "inputs/input.json"), "request_sha256": _sha(directory / "inputs/request.json"),
        "result_sha256": _sha(result_path), "head_sha256": _read(run / "events.head")["sha256"],
        "events": len(indexed), "verified_wire_bodies": len(sends), "steps": result.steps_used,
        "routes": len(result.search_executions), "reads": len(result.read_results),
        "citations": len(result.evidence), "accepted_cards": gate.audit()["accepted_card_count"],
        "input_tokens": _total(usage, "input_tokens"), "output_tokens": _total(usage, "output_tokens"),
        "cached_input_tokens": _total(usage, "cached_input_tokens"), "cost": _total(usage, "cost"),
        "cache_samples": cache["cache_samples"], "cache_positive_fraction": cache["cache_positive_fraction_of_known"],
        "cached_fraction_of_known_input": cache["cached_fraction_of_known_input"],
        "common_messages": [r["common_messages"] for r in cache["requests"]],
        "total_model_duration_ms": _total(usage, "duration_ms"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", nargs="+", type=Path)
    rows = [verify(root) for root in parser.parse_args().runs]
    if len({(r["input_sha256"], r["request_sha256"]) for r in rows}) != 1:
        raise ValueError("fixture inputs differ")
    print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
