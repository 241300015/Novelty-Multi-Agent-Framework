"""Independently recheck the one-point synthetic PaperInput experiment without network access.

This deliberately verifies the single-record, abstract-only case. Reject other
evidence layouts rather than treating an unexamined citation as verified.
"""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.config.experiment import verify_startup_snapshot
from novelty_agent_framework.core.integrity_gates import validate_card_integrity
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.report_inputs import load_verified_report_inputs
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask, TaskResearchResult
from scripts.run_standard_paper_fixture import MODEL, sample


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return sha256(data).hexdigest()


def check_quote(text, start, end, quote):
    require(type(start) is int and type(end) is int and 0 <= start < end <= len(text)
            and text[start:end] == quote, "quote or interval differs from frozen material")


def check_recheck(proof, review, cid, ref, source, text):
    version = digest(text.encode())
    require(proof in review["review_evidence"] and proof["origin_card_id"] == cid
            and proof["artifact_id"] == ref["artifact_id"] and proof["artifact_hash"] == version
            and proof["source_record_id"] == source["source_record_id"], "review citation not bound")
    check_quote(text, proof["char_start"], proof["char_end"], proof["exact_quote"])
    read, = [r for r in review["reader_observations"] if r["read_id"] == proof["read_id"]]
    require(read["artifact_hash"] == version and read["artifact_id"] == proof["artifact_id"]
            and 0 <= read["char_start"] <= proof["char_start"] < proof["char_end"] <= read["char_end"] <= len(text)
            and digest(text[read["char_start"]:read["char_end"]].encode()) == read["text_sha256"],
            "review quote outside verified read")


def check_adoption(report, task, material, records, events):
    point, = report["conclusions"]
    card, = report["sources"]["cards"]
    review, = report["sources"]["card_reviews"]
    cid = card["card_id"]
    require(point["supporting_card_ids"] == [cid] and not point["counter_card_ids"]
            and review["card_id"] == cid and review["status"] == "completed"
            and card["novelty_point_id"] == task.novelty_point_id == point["novelty_point_id"]
            and [card] == [item.model_dump(mode="json") for item in task.evidence_cards],
            "report lacks the single adopted reviewed card")
    require(point["review_status"] == "insufficient_evidence" and point["verdict"] is None
            and point["confidence"] is None, "undated fixture must retain chronology uncertainty")
    text = material["abstract"]
    version = digest(text.encode())
    source, = records["source_records"]
    require(source["abstract"] == text and source["title"] == material["title"], "source differs")
    item, = [e.model_dump(mode="json") for e in task.evidence]
    origin = item["provenance"]
    require(card["evidence_ids"] == [item["evidence_id"]] and origin["time_relation"] == "unverified"
            and origin["source_record_id"] == source["source_record_id"], "unbound or misdated citation")
    ref, = [a for a in records["artifacts"] if a["artifact_id"] == item["artifact_id"]]
    require(ref["source_field"] == "abstract" and ref["sha256"] == version
            and ref["source_record_id"] == source["source_record_id"], "unverified artifact")
    check_quote(text, item["locator"]["char_start"], item["locator"]["char_end"], item["quote"])
    receipt = origin["receipt_id"]
    ledger = [e for e in events if e["kind"].startswith("evidence.") and e["payload"]
              and e["payload"].get("invocation_id") == origin["invocation_id"]]
    require(any(e["kind"] == "evidence.read" and e["payload"]["read_id"] == origin["read_id"]
                and origin["span_ref"] in e["payload"]["span_refs"] for e in ledger), "missing span")
    require(any(e["kind"] == "evidence.submit" and e["payload"]["receipt"]["receipt_id"] == receipt
                and e["payload"]["receipt"]["card_id"] == cid for e in ledger), "missing receipt")
    require(any(e["kind"] == "evidence.close" and e["payload"]["keep"] == [receipt] for e in ledger),
            "receipt not retained")
    cited = item["evidence_id"]
    interval = None
    if point["review_evidence"]:
        proof, = point["review_evidence"]
        check_recheck(proof, review["review"], cid, ref, source, text)
        cited = proof["evidence_id"]
        interval = [proof["char_start"], proof["char_end"]]
    comparisons = point["feature_comparisons"]
    require(comparisons and all(c["evidence_refs"] == [cited] and c["work_id"] == item["work_id"] for c in comparisons),
            "feature citation not checked")
    return {"adopted_cards": 1, "source_sha256": version, "review_interval": interval,
            "cited_features": len(comparisons), "relations": [c["relation"] for c in comparisons]}


def verify(root):
    frozen, = (root / ".startup").iterdir()
    verify_startup_snapshot(frozen)
    manifest = json.loads((frozen / "manifest.json").read_bytes())
    controls = manifest["runtime_controls"]
    paper, material = sample(expanded=controls.get("expanded_fixture", False))
    require(json.loads((frozen / "inputs/material.json").read_bytes()) == material
            and json.loads((frozen / "inputs/paper.json").read_bytes()) == paper.model_dump(mode="json"),
            "unexpected fixture")
    workspace = root / paper.paper_id
    index, files = load_verified_report_inputs(workspace)
    require(index["require_gate_b"] and all(json.loads(files[f"integrity/gate-{g}.json"])["validation_passed"]
                                           for g in ("a", "b")), "missing publication approval")
    run = workspace / "runtime" / index["run_id"]
    summary = json.loads((root / "summary.json").read_bytes())
    require(summary.get("run_id") == run.name and not summary.get("error_type")
            and not summary.get("inspection_error_type"), "runner or inspection failed")
    for record in (json.loads((run / "manifest.json").read_bytes()),
                   json.loads((run / "summary.json").read_bytes())["run"]):
        require(record.get("status") == "SUCCESS" and record.get("run_id") == run.name,
                "runtime did not finalize successfully")
    events = list(replay(run, run_id=run.name, paper_id=paper.paper_id))
    end = events[-1]
    require(end["kind"] == "run.finished" and end["status"] == "SUCCESS" and end["metrics"]["unresolved"] == 0,
            "unfinished run")
    startup = {k: v for k, v in manifest.items() if k not in {"effective_config", "snapshot_sha256", "snapshot_files"}}
    require(events[0]["payload"]["config"] == {**manifest["effective_config"], "configuration_manifest": startup},
            "startup binding differs")
    sends = [r for r in events if r["kind"] == "model.transport_invoked"]
    starts = {r["request_id"]: r["payload_sha256"] for r in events if r["kind"] == "model.request"}
    models = {r["request_id"]: r["payload"]["response_model"] for r in events if r["kind"] == "model.response_parsed"}
    actual = [json.loads(line)["request_body_sha256"] for line in (root / "dispatch.jsonl").read_bytes().splitlines()]
    require(0 < len(actual) == summary.get("dispatches") <= controls["request_cap"] and models == dict.fromkeys(starts, MODEL)
            and {r["request_id"] for r in sends} == set(starts)
            and not any(e["kind"] == "model.not_dispatched" for e in events)
            and Counter(actual) == Counter(r["payload"]["request_body_sha256"] for r in sends)
            and Counter(actual) == Counter(starts.values())
            and all(starts[r["request_id"]] == r["payload"]["request_body_sha256"] for r in sends),
            "dispatch or model mismatch")
    report = json.loads(files["report.json"])
    task, = [TaskResearchResult.model_validate_json(data) for name, data in files.items()
             if name.startswith("research-runs/") and name.endswith(".json")]
    point, = json.loads(files["novelty-points.json"])["novelty_points"]
    plan, = json.loads(files["retrieval-plans.json"])["novelty_point_plans"]
    gate = validate_card_integrity(task.evidence_cards, evidence=task.evidence,
                                   tasks=[ResearchTask.model_validate(t) for t in plan["research_tasks"]],
                                   novelty_points=[NoveltyPoint.model_validate(point)],
                                   paper_id=paper.paper_id, reference_store=ReferenceStore(root))
    require(not gate.rejected, "original card verification failed")
    detail = {"adopted_cards": 0, "cited_features": 0}
    if task.evidence_cards or report["sources"]["cards"]:
        detail = check_adoption(report, task, material, json.loads(files["references/list.json"]), events)
    else:
        conclusion, = report["conclusions"]
        require(not task.evidence and not conclusion["review_evidence"] and not conclusion["supporting_card_ids"]
                and not conclusion["counter_card_ids"] and not conclusion["feature_comparisons"]
                and conclusion["review_status"] == "insufficient_evidence" and conclusion["verdict"] is None,
                "unchecked citation or verdict in empty report")
    require(summary["report_with_card"] is bool(detail["adopted_cards"]), "runner and approved report disagree")
    return {"run_id": run.name, "live": controls["live"], "index": controls.get("fixture_index", "phrase"),
            "expanded": controls.get("expanded_fixture", False), "requests": len(actual), "events": len(events),
            "snapshot_sha256": manifest["snapshot_sha256"], "head_sha256": json.loads((run / "events.head").read_bytes())["sha256"],
            "report_sha256": digest(files["report.json"]), "report_failures": [f["code"] for f in report["execution_failures"]],
            **detail}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runs", nargs="+", type=Path)
    print(json.dumps([verify(path) for path in parser.parse_args().runs], indent=2))
