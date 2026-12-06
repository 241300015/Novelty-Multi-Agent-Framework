"""Recompute this report from saved artifacts only; no application imports or API calls."""
from __future__ import annotations

import argparse
import collections
import csv
import hashlib
import json
from pathlib import Path
import statistics
import subprocess
import xml.etree.ElementTree as ET


RUN_PATH = Path("outputs/openai-main-fixed-20261116/runs/0001")
FREEZE_REF = "freeze/context-management-tools-20261116"
COMPRESSOR_DOCS = "docs/experiments/20261116_context_compressor/"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, required=True)
    parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    repo = args.repo_root.resolve()
    run = repo / RUN_PATH
    provenance = {}

    def read(path):
        path = Path(path)
        data = path.read_bytes()
        label = str(path.relative_to(repo)) if path.is_relative_to(repo) else str(path)
        provenance[label] = {"sha256": sha256(data), "bytes": len(data)}
        return data

    def load(path):
        return json.loads(read(path))

    def frozen(path):
        data = subprocess.check_output(["git", "-C", str(repo), "show", f"{FREEZE_REF}:{path}"])
        provenance[f"git:{FREEZE_REF}:{path}"] = {"sha256": sha256(data), "bytes": len(data)}
        return data

    meta = load(run / "run.json")
    assert meta["runtime_run_id"] == "run-919a3d7d488f4150a50db36d3b408890"
    runtime = run / "MF2033k6lC/runtime" / meta["runtime_run_id"]
    summary = load(runtime / "summary.json")
    config = load(run / "effective-config.json")
    startup = load(run / "startup/manifest.json")
    result = load(run / "result.json")
    read(run / "MF2033k6lC/report/MF2033k6lC-concise.md")
    canonical_config = json.dumps(config, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()
    assert sha256(canonical_config) == meta["effective_config_sha256"]
    assert startup["code"]["commit"] == meta["git_commit"]
    assert summary["environment"]["git_branch"] == "main"
    snapshot_files = startup["code"]["source_snapshot"]["source_files"]
    for name, expected in snapshot_files.items():
        assert sha256(read(run / "startup/source" / name)) == expected, name
    compressor_present = any("context_compressor" in p or "context_session.py" in p for p in snapshot_files)
    assert not compressor_present

    rows = []
    for path in sorted((runtime / "llm_calls").glob("*.json")):
        call = load(path)
        tokens, payload, usage = call["tokens"], call["request_payload"], call["provider_usage"]
        assert call["status"] == "SUCCESS" and tokens["available"] and call["chat_transport_invoked"]
        assert tokens["input_tokens"] == usage["prompt_tokens"]
        assert tokens["output_tokens"] == usage["completion_tokens"]
        assert tokens["total_tokens"] == tokens["input_tokens"] + tokens["output_tokens"]
        reserve = payload.get("max_completion_tokens", payload.get("max_tokens", 0))
        messages = payload["messages"]
        assert all(isinstance(m.get("content"), str) for m in messages)
        rows.append({
            "call_id": call["llm_call_id"], "file": str(path.relative_to(repo)),
            "stage": call["stage_name"], "parent_stage_id": call["parent_stage_id"],
            "scope": call["scope"], "model": call["model"], "input_tokens": tokens["input_tokens"],
            "output_tokens": tokens["output_tokens"], "output_reserved": reserve,
            "input_plus_reservation": tokens["input_tokens"] + reserve,
            "message_count": len(messages), "message_content_chars": sum(len(m["content"]) for m in messages),
            "cached_input_tokens": tokens.get("cached_input_tokens", 0),
            "cache_write_input_tokens": tokens.get("cache_write_input_tokens", 0),
            "reasoning_tokens": tokens.get("reasoning_tokens", 0),
            "reasoning_effort": payload.get("reasoning_effort"), "temperature": payload.get("temperature"),
            "context_admission": call["context_admission"],
            "context_measurement_requests": call["context_measurement_requests"],
            "duration_ms": call["duration_ms"],
            "response_schema": payload.get("response_format", {}).get("json_schema", {}).get("name"),
        })
    totals = summary["llm_usage"]["totals"]
    assert len(rows) == totals["calls"] == 198
    for key in ["input_tokens", "output_tokens", "cached_input_tokens", "cache_write_input_tokens", "reasoning_tokens"]:
        assert sum(row[key] for row in rows) == totals[key], key
    assert {row["model"] for row in rows} == {"gpt-6-luna"}
    assert {row["reasoning_effort"] for row in rows} == {"none"}
    assert all(row["context_admission"] is None and row["context_measurement_requests"] == 0 for row in rows)

    stages = {}
    for stage in dict.fromkeys(row["stage"] for row in rows):
        group = [row for row in rows if row["stage"] == stage]
        stages[stage] = {
            "calls": len(group), "input_tokens": sum(r["input_tokens"] for r in group),
            "output_tokens": sum(r["output_tokens"] for r in group),
            "input_median": statistics.median(r["input_tokens"] for r in group),
            "peak_input": max(group, key=lambda r: r["input_tokens"]),
            "peak_reserved_total": max(r["input_plus_reservation"] for r in group),
            "input_over_32768": sum(r["input_tokens"] > 32768 for r in group),
            "input_plus_reservation_over_32768": sum(r["input_plus_reservation"] > 32768 for r in group),
        }

    references = run / "MF2033k6lC/references"
    manifest = load(references / "list.json")
    artifacts = {a["artifact_id"]: a for a in manifest["artifacts"]}
    tasks, evidence_checks, material_checks = [], [], []
    final_evidence_ids = {eid for card in result["evidence_cards"] for eid in card["evidence_ids"]}
    for path in sorted((run / "MF2033k6lC/research-runs").glob("*/*/*.json")):
        task = load(path)
        reads = task["read_results"]
        matching = [r for r in rows if r["stage"] == "run_research_task"
                    and r["scope"].get("point_id") == task["novelty_point_id"]
                    and r["scope"].get("task_id") == task["task_id"]]
        for reading in reads:
            artifact = artifacts[reading["artifact_id"]]
            data = read(references / artifact["relative_path"])
            assert sha256(data) == artifact["sha256"] == reading["sha256"]
            text = data.decode("utf-8")
            assert text[reading["char_start"]:reading["char_end"]] == reading["text"]
            material_checks.append({"read_id": reading["read_id"], "artifact_id": reading["artifact_id"],
                                    "file_sha256_match": True, "slice_match": True})
        for evidence in task["evidence"]:
            artifact = artifacts[evidence["artifact_id"]]
            original = read(references / artifact["relative_path"]).decode("utf-8")
            loc = evidence["locator"]
            exact = original[loc["char_start"]:loc["char_end"]] == evidence["quote"]
            assert exact, evidence["evidence_id"]
            evidence_checks.append({"evidence_id": evidence["evidence_id"], "exact_quote": exact,
                                    "used_in_final_cards": evidence["evidence_id"] in final_evidence_ids})
        tasks.append({
            "file": str(path.relative_to(repo)), "point_id": task["novelty_point_id"],
            "task_id": task["task_id"], "status": task["status"], "steps_used": task["steps_used"],
            "calls": len(matching), "first_call": matching[0], "last_call": matching[-1],
            "peak_call": max(matching, key=lambda r: r["input_tokens"]),
            "read_calls": len(reads), "read_chars_including_repeats": sum(len(r["text"]) for r in reads),
            "read_roles": dict(collections.Counter(r["role"] for r in reads)),
            "cards": len(task["evidence_cards"]), "evidence": len(task["evidence"]),
            "read_artifacts": [{k: r[k] for k in ["artifact_id", "role", "char_start", "char_end", "sha256"]} for r in reads],
        })
    assert final_evidence_ids == {e["evidence_id"] for e in evidence_checks}

    freeze_commit = subprocess.check_output(["git", "-C", str(repo), "rev-parse", f"{FREEZE_REF}^{{commit}}"], text=True).strip()
    compact_cases = []
    for filename in ["case-audit.json", "indexed-case-audit.json"]:
        for case in json.loads(frozen(COMPRESSOR_DOCS + filename)):
            contexts = case.get("context", [])
            compact_cases.append({
                **{k: case.get(k) for k in ["case", "mode", "status", "prefix_turns", "steps_used", "wall_seconds", "read_chars", "cards", "evidence", "usage", "offline_boundary"]},
                "read_count": len(case.get("reads", [])),
                "source_sha256": sorted({r["sha256"] for r in case.get("reads", [])}),
                "preservation": {k: v for k, v in case.items() if "unchanged" in k or "preserved" in k or "retained" in k},
                "live_calls": case.get("calls", []),
                "sessions": [{
                    **{k: c[k] for k in ["compactions", "attempts", "stopped", "hashes_valid", "processed_end", "cutoff", "raw_history_length"]},
                    "measurements": c["measurements"],
                    "commits": [{"snapshot": m["snapshot"], "cutoff": m["cutoff"],
                                 "measurement": m["measurement"], "anchors_match_original_ranges": m["anchors_match_original_ranges"]}
                                for m in c["memories"]],
                } for c in contexts],
            })
    retention = json.loads(frozen(COMPRESSOR_DOCS + "indexed-retention.json"))
    retention_rows = [{"case": item["case"], "method": item["method"],
                       "commits": [{k: c[k] for k in ["snapshot", "notes_hits", "bound_original_hits", "total", "checks"]}
                                   for c in item["commits"]]} for item in retention]
    suite = ET.fromstring(frozen(COMPRESSOR_DOCS + "indexed-regression.xml")).find("testsuite")
    historical_reports = {name: frozen(COMPRESSOR_DOCS + name).decode("utf-8")
                          for name in ["README.md", "indexed-trial.md", "FREEZE.md"]}
    for name in ["agents/context_compressor.py", "core/context_session.py", "core/indexed_memory.py", "schemas/context_memory.py"]:
        frozen("backend/src/novelty_agent_framework/" + name)

    qwen_run = repo.parent / "Novelty-Multi-Agent-Framework-reviewer-rebuild/outputs/reviewer-downstream-validation-20261116/full-runs/0002"
    qwen_meta = load(qwen_run / "run.json")
    assert qwen_meta["paper_sha256"] == meta["paper_sha256"]
    qwen_runtime = qwen_run / "MF2033k6lC/runtime" / qwen_meta["runtime_run_id"]
    qwen_failure = load(qwen_runtime / "llm_calls/0088_local-qwen2.5-7b.json")
    compressor = {
        "freeze_ref": FREEZE_REF, "freeze_commit": freeze_commit,
        "original_run": qwen_meta, "original_failure": {
            k: qwen_failure.get(k) for k in ["llm_call_id", "scope", "status", "message_count", "error", "chat_transport_invoked", "tokens"]},
        "historical_cost": json.loads(frozen(COMPRESSOR_DOCS + "cost-audit.json")),
        "cases": compact_cases, "retention_checks": retention_rows,
        "historical_regression": dict(suite.attrib),
        "historical_reports_at_freeze": historical_reports,
    }
    audit = {
        "method": "Offline reconstruction from the user-selected run only; no model calls, no replay, no retokenization.",
        "selected_run": str(RUN_PATH), "run": meta, "environment": summary["environment"],
        "startup": {"dirty": startup["code"]["dirty"], "commit": startup["code"]["commit"],
                    "snapshot_sha256": startup["snapshot_sha256"], "verified_source_files": len(snapshot_files),
                    "compressor_in_startup_source": compressor_present},
        "model_config": config["models"][config["researcher"]["model"]["alias"]],
        "researcher_config": {k: config["researcher"][k] for k in ["model", "harness"]},
        "reader_config": config["researcher"]["tools"]["reader"], "reviewer_config": config["reviewer"],
        "usage": totals, "stages": stages, "tasks": tasks,
        "threshold_note": "32768 comparisons use Luna provider token counts plus requested output reservations; they are not Qwen retokenization or proof of a Qwen failure.",
        "calls_over_32768_with_reservation": [r for r in rows if r["input_plus_reservation"] > 32768],
        "result": {"rounds": result["rounds"], "final_cards": len(result["evidence_cards"]),
                   "cards_by_point": dict(collections.Counter(c["novelty_point_id"] for c in result["evidence_cards"])),
                   "final_evidence_ids": sorted(final_evidence_ids),
                   "insufficient_final_evidence_points": result["insufficient_final_evidence_points"],
                   "review_statuses": [{k: v[k] for k in ["novelty_point_id", "status"]} for v in result["novelty_reviews"]]},
        "material_checks": material_checks, "evidence_checks": evidence_checks,
        "existing_diagnostics": summary["diagnostics"],
        "calls": rows,
    }
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for name, value in [("audit.json", audit), ("compressor-evidence.json", compressor), ("source-hashes.json", provenance)]:
        (args.output_dir / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    fields = [k for k in rows[0] if k not in ["scope", "context_admission"]]
    with (args.output_dir / "luna-calls.csv").open("w", encoding="utf-8", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields + ["point_id", "task_id", "attempt"], extrasaction="ignore")
        writer.writeheader()
        writer.writerows({**r, **r["scope"]} for r in rows)
    print(json.dumps({"run": str(RUN_PATH), "calls": len(rows), "verified_snapshot_files": len(snapshot_files),
                      "verified_read_results": len(material_checks), "verified_quotes": len(evidence_checks),
                      "input_tokens": totals["input_tokens"], "output_tokens": totals["output_tokens"],
                      "calls_over_32768_with_reservation": len(audit["calls_over_32768_with_reservation"]),
                      "freeze_commit": freeze_commit, "output_dir": str(args.output_dir)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
