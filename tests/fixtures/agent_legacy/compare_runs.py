"""Export this one synthetic success pair. Requires the two approved pytest run directories."""

from __future__ import annotations

import argparse
from collections import Counter
import json
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "tests"), str(ROOT / "backend/src"), str(ROOT)]

import test_agent_legacy_replay as legacy
import test_standard_workflow as standard
from novelty_agent_framework.config.experiment import verify_startup_snapshot
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.experiments.agent_evaluation import evaluate
from novelty_agent_framework.experiments.agent_study import CONTRACTS, Study, Trial, digest


def usage(events):
    sent = Counter(e["request_id"] for e in events if e["kind"] == "model.transport_invoked")
    responses = [e for e in events if e["kind"] == "model.response"]
    assert sent and sent == Counter(e["request_id"] for e in responses)
    assert all(n == 1 for n in sent.values())
    observed = [e["metrics"] for e in responses]
    assert all(m["cost"] is None for m in observed)
    return {
        "physical_requests": len(responses),
        "input_tokens": sum(m["input_tokens"] for m in observed),
        "output_tokens": sum(m["output_tokens"] for m in observed),
        "peak_input_tokens": max(m["input_tokens"] for m in observed),
    }


def inspect(run: Path, arm: str, paper: dict):
    workspace = run.parents[1]
    snapshot, = (workspace.parent / ".startup").iterdir()
    verify_startup_snapshot(snapshot)
    assert (snapshot / "inputs/input.json").read_bytes() == (legacy.FIXTURE / "input.json").read_bytes()
    assert (snapshot / "inputs/replay.json").read_bytes() == (legacy.FIXTURE / "replay.json").read_bytes()
    frozen = legacy.read(snapshot / "manifest.json")
    # The generated per-condition example configuration lives under source/
    # too. Compare only the immutable source inventory and verify each entry.
    source_files = frozen["code"]["source_snapshot"]["source_files"]
    assert source_files and all(frozen["snapshot_files"]["source/" + k] == v
                                for k, v in source_files.items())
    controls = frozen["runtime_controls"]
    assert controls.get("synthetic_target_year") is None and controls.get("scenario", "normal") == "normal"
    source = legacy.latest_reading_reference(workspace)
    index = workspace / source.index_path
    assert source.run_id == run.name and legacy.sha(index.read_bytes()) == source.sha256
    artifact, = legacy.read(index)["artifacts"]
    original = index.parent / artifact["relative_path"]
    assert legacy.sha(original.read_bytes()) == artifact["sha256"]
    assert legacy.PaperInput.model_validate(legacy.read(original)) == legacy.PAPER
    manifest = legacy.read(run / "manifest.json")
    config = manifest["runtime_config"]
    config_hash = frozen["effective_config_sha256"]
    assert config_hash == config["configuration_manifest"]["effective_config_sha256"]
    assert all(config[r]["execution_mode"] == arm for r in standard.ROLES)
    assert manifest["status"] == "SUCCESS" and manifest["run_id"] == run.name
    events = list(replay(run, run_id=run.name, paper_id=legacy.PAPER.paper_id))
    assert events[-1]["kind"] == "run.finished" and events[-1]["status"] == "SUCCESS"
    assert all(legacy.read(workspace / f"integrity/gate-{g}.json")["validation_passed"] for g in "ab")
    # Reuse the tests' exact source, version, offset, reference and point checks.
    if arm == "legacy":
        legacy.check_citations(workspace, run.name)
    else:
        standard.check_citations(workspace, events)
    report = legacy.read(workspace / "report.json")
    cards = len(report["sources"]["cards"])
    assert cards == len(report["conclusions"]) == 2
    assert all(not c["counter_card_ids"] for c in report["conclusions"])
    tasks = {}
    paths = [run / name for name in ("manifest.json", "events.head", "events.jsonl")]
    paths.extend([index, original])
    paths += [workspace / name for name in ("report.json", "references/list.json",
                                           "integrity/gate-a.json", "integrity/gate-b.json")]
    for task in sorted((workspace / "research-runs").glob("*/*/attempt-*.json")):
        paths.append(task)
        point, task_id = task.parts[-3:-1]
        assert task.name == "attempt-1.json" and legacy.read(task)["status"] == "completed"
        scoped = [e for e in events if (e.get("point_id"), e.get("task_id"), e.get("attempt"))
                  == (point, task_id, 1)]
        tasks[f"{point}/{task_id}/1"] = {"status": "completed", "usage": usage(scoped)}
    assert set(tasks) == {"NP-1/T-1/1", "NP-2/T-1/1"}
    record = {
        "run_id": run.name, "start_time": manifest["start_time"],
        "startup_sha256": frozen["snapshot_sha256"],
        "python_sources_sha256": frozen["code"]["python_sources_sha256"],
        "shared_source_sha256": digest(source_files),
        "conclusions": [{k: c[k] for k in ("novelty_point_id", "review_status", "verdict",
                                          "incomplete_reason", "supporting_card_ids")}
                        for c in report["conclusions"]],
        "files": {p.relative_to(workspace).as_posix(): legacy.sha(p.read_bytes()) for p in paths},
    }
    return record, {
        "run_id": run.name, "phase": "offline", "paper": legacy.PAPER.paper_id, "repeat": 1,
        "arm": arm, "status": "completed", "config_sha256": config_hash,
        "input_sha256": paper["input_sha256"], "material_sha256": paper["material_sha256"],
        "artifact_sha256": digest(record), "cards": cards,
        "citation_checks": {
            c["novelty_point_id"]: {
                "source_ref": f"report.json#{c['supporting_card_ids'][0]} → references/list.json",
                "exact": True, "version": True, "locator": True, "chain": True,
            } for c in report["conclusions"]
        },
        "unresolved_writes": events[-1]["metrics"]["unresolved"], "tasks": tasks,
        "usage": {**usage(events), "elapsed_ms": manifest["duration_ms"]},
    }


def export(old: Path, new: Path, out: Path):
    if not __debug__:
        raise ValueError("the fixture assertions require Python without -O")
    case = legacy.CASE
    paper = {
        "split": "boundary", "input_sha256": digest(case["paper"]),
        "material_sha256": digest(case["materials"]),
        "strata": dict.fromkeys(("domain", "length", "density", "availability"), "synthetic"),
        "targets": {f"NP-{i}": [m["feature"]] for i, m in enumerate(case["materials"], 1)},
    }
    records, runs = zip(*sorted([inspect(old.resolve(), "legacy", paper),
                                 inspect(new.resolve(), "standard", paper)],
                                key=lambda pair: pair[0]["start_time"]))
    if any(records[0][k] != records[1][k] for k in ("python_sources_sha256", "shared_source_sha256")):
        raise ValueError("different source snapshots; rerun both conditions on unchanged code")
    study = Study.model_validate({
        "kind": "synthetic", "protocol_sha256": legacy.sha(Path(__file__).read_bytes()),
        "comparison": "system", "reference": "legacy", "candidate": "standard",
        "configs": {r["arm"]: r["config_sha256"] for r in runs},
        "papers": {legacy.PAPER.paper_id: paper}, "phases": ["offline"], "repeats": 1,
        "seed": 42, "currency": "unpriced",
    })
    trial = Trial.model_validate({
        "study_sha256": digest(study), "contracts": dict.fromkeys(CONTRACTS, "unknown"), "runs": list(runs),
    })
    result = evaluate(study, trial, [])
    assert result["decision"] == "remain_trial"
    out.mkdir(parents=True, exist_ok=False)
    for name, obj in {"records": records, "study": study.model_dump(),
                      "trial": trial.model_dump(), "result": result}.items():
        (out / f"{name}.json").write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("legacy_run", type=Path)
    parser.add_argument("standard_run", type=Path)
    parser.add_argument("new_directory", type=Path)
    args = parser.parse_args()
    export(args.legacy_run, args.standard_run, args.new_directory)
