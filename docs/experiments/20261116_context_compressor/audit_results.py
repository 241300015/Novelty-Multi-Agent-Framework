"""Offline audit of the saved experiment; never issues model/search requests."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / "backend/src"), str(ROOT)]
from novelty_agent_framework.core.context_session import digest, message_from_json, validate_transactions

OUTPUTS = ROOT / "outputs/context-compressor-20261116"


def read(path):
    return json.loads(path.read_text())


def save(name, data):
    (HERE / name).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def check_worktrees():
    reports = []
    for tree in read(HERE / "original-worktrees.json"):
        root = Path(tree["root"])
        bad = [e["path"] for e in tree["entries"]
               if not (root / e["path"]).is_file() or sha(root / e["path"]) != e["sha256"]]
        head = subprocess.check_output(["git", "-C", str(root), "rev-parse", "HEAD"], text=True).strip()
        branch = subprocess.check_output(["git", "-C", str(root), "branch", "--show-current"], text=True).strip()
        reports.append({"root": str(root), "original_entries": len(tree["entries"]),
            "dirty_tracked": sum(e["status"] != "??" for e in tree["entries"]),
            "untracked": sum(e["status"] == "??" for e in tree["entries"]),
            "unchanged": not bad, "changed_original_paths": bad,
            "head": head, "branch": branch,
            "head_and_branch_unchanged": head == tree["head"] and branch == tree["branch"]})
    for entry in read(HERE / "primary-researcher-materials.json"):
        entry["unchanged"] = sha(Path(entry["path"])) == entry["sha256"]
        reports.append({k: entry[k] for k in ("path", "sha256", "unchanged")})
    return reports


def audit_case(case):
    events = ([json.loads(line) for line in (case / "model-events.jsonl").read_text().splitlines()]
              if (case / "model-events.jsonl").exists() else [])
    manifest = read(case / "replay-manifest.json") if (case / "replay-manifest.json").exists() else {}
    summary = read(case / "summary.json") if (case / "summary.json").exists() else {}
    result = read(case / "result.json") if (case / "result.json").exists() else {}
    invocations = []
    prompt_observations = []
    for start in (e for e in events if e["phase"] == "START"):
        group = [e for e in events if e["call_id"] == start["call_id"]]
        final = next((e for e in reversed(group) if e["phase"] in {"COMPLETE", "CANCELLED"}), {})
        admission = next((e["details"] for e in group if e["phase"] == "CONTEXT_ADMISSION"), {})
        response = final.get("response") or {}
        invocations.append({"alias": start["alias"], "call_id": start["call_id"],
            "input_tokens": admission.get("input_tokens"),
            "output_reserved": admission.get("output_tokens_reserved"),
            "total_reserved": admission.get("requested_total_tokens"),
            "with_safety_margin": admission.get("requested_total_tokens", 0) + 1024,
            "exact": admission.get("exact"), "decision": admission.get("decision"),
            "payload_sha256": admission.get("payload_sha256"),
            "chat_transport_invoked": any(e["phase"] == "TRANSPORT_INVOKED" for e in group),
            "usage": response.get("usage"), "duration_ms": final.get("duration_ms"),
            "finish_reason": (response.get("raw") or {}).get("choices", [{}])[0].get("finish_reason"),
            "error": final.get("error"), "main_response": response.get("content")
            if start["alias"] == "replay-main" else None})
        if start["alias"] == "context-compressor":
            prompt_observations.append({"call_id": start["call_id"],
                "system": start["request_payload"]["messages"][0]["content"],
                "response_content": response.get("content")})
    usage = {}
    for alias in ("replay-main", "context-compressor"):
        calls = [v for v in invocations if v["alias"] == alias]
        usage[alias] = {"attempts": len(calls),
            "provider_usage_missing": sum(not c["usage"] for c in calls),
            "known_input_tokens": sum((c["usage"] or {}).get("prompt_tokens", 0) for c in calls),
            "known_output_tokens": sum((c["usage"] or {}).get("completion_tokens", 0) for c in calls),
            "duration_ms": sum(c["duration_ms"] or 0 for c in calls)}
    snapshots = []
    context = None
    for pointer_path in (case / "workspace/context-sessions").glob("*/active.json"):
        directory = pointer_path.parent
        pointer = read(pointer_path)
        active = read(directory / pointer["file"])
        context = active["data"]
        assert pointer["sha256"] == active["sha256"] == digest(context)
        bad_records = []
        memories = []
        for path in sorted(directory.glob("[0-9]*-*.json")):
            record = read(path)
            if record["sha256"] != digest(record["data"]):
                bad_records.append(path.name)
            data = record["data"]
            if data["phase"] == "validated-candidate":
                candidate = data["candidate"]
                sources = data["frame"]["sources"]
                anchors_valid = all(
                    sources[a["source_ref"]]["text"][r["char_start"] - sources[a["source_ref"]]["binding"]["char_start"]:
                        r["char_end"] - sources[a["source_ref"]]["binding"]["char_start"]] == a["text"]
                    for a in candidate["anchors"] for r in a["matching_ranges"])
                assert anchors_valid
                memories.append({"snapshot": str(path.relative_to(ROOT)), **candidate,
                    "source_bindings": {ref: source["binding"] for ref, source in sources.items()},
                    "anchors_match_original_ranges": anchors_valid})
        frame = context.get("frame")
        if frame:
            validate_transactions([message_from_json(m) for m in frame["history"]])
        snapshots.append({"directory": str(directory.relative_to(ROOT)),
            "hashes_valid": not bad_records, "bad_records": bad_records,
            "compactions": context["compactions"], "attempts": context["attempts"],
            "stopped": context["stopped"], "processed_end": context["processed_end"],
            "cutoff": context["cutoff"], "raw_history_length": len(context["raw_history"]),
            "state": frame["state"] if frame else None,
            "measurements": context["requests"], "memories": memories})
    reads = result.get("read_results", [])
    if context:
        trusted = {s["binding"]["read_id"]: s for s in context["frame"]["sources"].values()}
        assert all(trusted[r["read_id"]]["text"] == r["text"] for r in reads)
    source = Path(manifest["source_run"]) if manifest else None
    original_unchanged = all(sha(source / "MF2033k6lC/references" / name) == h
        for name, h in manifest.get("fixed_material_hashes", {}).items()) if source else None
    copied_unchanged = all(sha(case / "workspace/MF2033k6lC/references" / name) == h
        for name, h in manifest.get("fixed_material_hashes", {}).items()) if source else None
    trace_unchanged = None
    if source:
        runtime = next((source / "MF2033k6lC/runtime").glob("run-*"))
        trace_unchanged = True
        for folder, key in (("llm_calls", "source_call_hashes"), ("tools", "source_tool_hashes")):
            records = [read(p) for p in sorted((runtime / folder).glob("*.json"))]
            selected = [v for v in records if v["scope"] == manifest["scope"] and v["parent_stage_id"] == "stage_0021"]
            trace_unchanged &= [digest(v) for v in selected] == manifest[key]
    return {"case": case.name, "mode": manifest.get("mode"),
        "prefix_turns": manifest.get("prefix_turns"), "prefix_exact_matches": summary.get("prefix_exact_matches"),
        "status": result.get("status"), "steps_used": result.get("steps_used"),
        "wall_seconds": summary.get("wall_seconds"), "usage": usage,
        "calls": invocations, "context": snapshots,
        "original_materials_unchanged": original_unchanged, "copied_materials_unchanged": copied_unchanged,
        "original_model_and_tool_trace_unchanged": trace_unchanged,
        "offline_boundary": read(case / "offline-boundary.json") if (case / "offline-boundary.json").exists() else None,
        "reads": [{k: v for k, v in r.items() if k != "text"} for r in reads],
        "read_chars": sum(len(r["text"]) for r in reads),
        "cards": len(result.get("evidence_cards", [])), "evidence": len(result.get("evidence", [])),
        "warnings": result.get("warnings"), "prompt_observations": prompt_observations}


if __name__ == "__main__":
    preservation = check_worktrees()
    save("preservation-check.json", preservation)
    cases = [audit_case(p) for p in sorted(OUTPUTS.iterdir()) if p.is_dir()]
    baseline_reads = next(c for c in cases if c["case"] == "baseline-replay-03")["reads"]
    manual = next(c for c in cases if c["case"] == "manual-07")
    manual["original_13_read_bindings_preserved"] = manual["reads"][:len(baseline_reads)] == baseline_reads
    before = read(OUTPUTS / "baseline-replay-03/result.json")["read_results"]
    after = read(OUTPUTS / "manual-07/result.json")["read_results"]
    manual["original_13_reads_and_text_preserved"] = before == after[:len(before)]
    save("case-audit.json", cases)
    baseline = next(c for c in cases if c["case"] == "baseline-replay-03")
    manifest = read(OUTPUTS / baseline["case"] / "replay-manifest.json")
    runtime = next((Path(manifest["source_run"]) / "MF2033k6lC/runtime").glob("run-*"))
    original = [read(p) for p in sorted((runtime / "llm_calls").glob("*.json"))]
    original = [c for c in original if c["scope"] == manifest["scope"] and c["parent_stage_id"] == "stage_0021"]
    prefix = original[:19]
    cost = {"historical": {"calls": len(original), "successful": sum(c["status"] == "SUCCESS" for c in original),
        "input_tokens": sum(c["tokens"]["input_tokens"] for c in original),
        "output_tokens": sum(c["tokens"]["output_tokens"] for c in original),
        "duration_ms": sum(c["duration_ms"] for c in original), "failed_usage_unknown": True},
        "replayed_19_prefix": {"input_tokens": sum(c["tokens"]["input_tokens"] for c in prefix),
            "output_tokens": sum(c["tokens"]["output_tokens"] for c in prefix),
            "duration_ms": sum(c["duration_ms"] for c in prefix)},
        "all_new_experiments": {"attempts": sum(u["attempts"] for c in cases for u in c["usage"].values()),
            "known_input_tokens": sum(u["known_input_tokens"] for c in cases for u in c["usage"].values()),
            "known_output_tokens": sum(u["known_output_tokens"] for c in cases for u in c["usage"].values()),
            "provider_usage_missing": sum(u["provider_usage_missing"] for c in cases for u in c["usage"].values()),
            "model_duration_ms": sum(u["duration_ms"] for c in cases for u in c["usage"].values())}}
    save("cost-audit.json", cost)
    print(json.dumps({"preservation": preservation, "cost": cost, "cases": [{
        "case": c["case"], "status": c["status"], "usage": c["usage"], "read_chars": c["read_chars"],
        "stop": c["context"][0]["stopped"] if c["context"] else None} for c in cases]}, ensure_ascii=False, indent=2))
