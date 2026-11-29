"""Read-only audit of the fixed 2026-11-15 run; writes a derived JSON record."""
import hashlib
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / "outputs/reviewer-runtime-acceptance-20261115"
RUN = BASE / "full-runs/0002"


def read(path):
    return json.loads(path.read_text())


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


meta = read(RUN / "run.json")
runtime = RUN / "MF2033k6lC/runtime" / meta["runtime_run_id"]
result = read(RUN / "result.json")
stage = read(runtime / "stages/0027_review_evidence/output.json")
cards = {row["card_id"]: row for row in stage["review_card_results"]}
calls = [read(f) for f in sorted((runtime / "llm_calls").glob("*.json"))]


def check_strict_schema(node):
    if isinstance(node, dict):
        if node.get("type") == "object" or "properties" in node:
            assert set(node.get("required", [])) == set(node.get("properties", {}))
            assert node.get("additionalProperties") is False
        for value in node.values():
            check_strict_schema(value)
    elif isinstance(node, list):
        for value in node:
            check_strict_schema(value)


reviewer_schema_count = 0
for call in calls:
    if call["stage_name"] == "review_evidence":
        contract = call["request_payload"]["response_format"]["json_schema"]
        assert contract["strict"] is True
        check_strict_schema(contract["schema"])
        reviewer_schema_count += 1
tools = [read(f) for f in (runtime / "tools").glob("*.json")]
read_results = {
    x["normalized_result"]["read_result"]["read_id"]:
    x["normalized_result"]["read_result"]
    for x in tools
    if isinstance(x.get("normalized_result"), dict)
    and isinstance(x["normalized_result"].get("read_result"), dict)
}
points = []
for review in result["novelty_reviews"]:
    state = review["summary_harness_state"]
    comparisons = [
        comparison
        for card_id in state["adopted_card_ids"]
        for comparison in cards[card_id]["review"]["feature_comparisons"]
    ]
    assert comparisons == review["feature_comparisons"]
    conclusion = next(c for c in result["report"]["conclusions"]
                      if c["novelty_point_id"] == review["novelty_point_id"])
    for field in ("verdict", "verdict_reason", "confidence", "highly_relevant_works",
                  "review_evidence", "feature_comparisons", "incomplete_reason"):
        assert conclusion[field] == review[field], field
    assert conclusion["review_status"] == review["status"]
    points.append({
        "point_id": review["novelty_point_id"], "status": review["status"],
        "verdict": review["verdict"], "incomplete_reason": review["incomplete_reason"],
        "comparison_count": len(comparisons), "harness": state,
        "inherited_comparisons_unchanged": True, "report_authority_unchanged": True,
    })

readings = []
for card_id, row in cards.items():
    review = row["review"]
    assert row["status"] == "completed" and review["status"] == "reviewed"
    for obs in review["reader_observations"]:
        tool_read = read_results[obs["read_id"]]
        quote = tool_read["text"]
        assert hashlib.sha256(quote.encode()).hexdigest() == obs["text_sha256"]
        for field in ("artifact_id", "char_start", "char_end", "namespace"):
            assert obs[field] == tool_read[field]
        evidence = next(e for e in review["review_evidence"] if e["read_id"] == obs["read_id"])
        assert evidence["exact_quote"] == quote
        assert evidence["origin_card_id"] == card_id
        assert evidence["work_id"] == obs["work_id"]
        assert len(quote) == obs["char_end"] - obs["char_start"]
        readings.append({**obs, "card_id": card_id, "role": tool_read["role"],
                         "characters": len(quote), "evidence_id": evidence["evidence_id"],
                         "tool_observation_evidence_match": True})

provider = [read(f) for f in (runtime / "provider_requests").glob("*.json")]
physical = {p["physical_request_id"]: p for p in provider
            if p.get("event_type") == "physical_request"}
frozen = read(BASE / "outcome-fix/source-hashes.json")
changed = [name for name, sha in frozen.items() if digest(ROOT / name) != sha]
assert not changed, changed
events = [read(f) for f in (runtime / "reviewer_events").glob("*.json")]
summary_events = [{
    "point_id": e["point_id"], "stage": e["parent_stage_id"],
    "draft_status": e["raw_draft"]["status"], "draft_verdict": e["raw_draft"]["verdict"],
    "validated_status": e["review"]["status"], "validated_verdict": e["review"]["verdict"],
    "targeted_verifications": e["targeted_verifications"],
} for e in events if e.get("phase") == "summary_result"]
audit = {
    "run": meta, "rounds": result["rounds"], "model_calls": len(calls),
    "call_statuses": dict(Counter(c["status"] for c in calls)),
    "call_stages": dict(Counter(c["stage_name"] for c in calls)),
    "actual_reviewer_strict_schemas_checked": reviewer_schema_count,
    "model_endpoints": sorted({c["request_options"]["endpoint"] for c in calls}),
    "tokens": {k: sum(c["tokens"][k] for c in calls)
               for k in ("input_tokens", "output_tokens")},
    "cards_completed": len(cards), "points": points, "summary_events": summary_events,
    "reader_new_reads": readings,
    "reader_characters": sum(x["characters"] for x in readings),
    "reader_roles": dict(Counter(x["role"] for x in readings)),
    "gate_a": read(runtime / "stages/0028_validate_synthesis_input/output.json")["synthesis_integrity"],
    "gate_b": read(runtime / "stages/0031_validate_report_integrity/output.json")["report_integrity"],
    "failure_event_counts": dict(Counter(x["code"] for x in result["failure_events"])),
    "issue_counts": dict(Counter(x["code"] for x in result["issues"])),
    "provider_event_counts": dict(Counter(x["event_type"] for x in provider)),
    "provider_physical_count": len(physical),
    "provider_physical_outcomes": dict(Counter(str(x.get("status_code") or x.get("error_type"))
                                               for x in physical.values())),
    "provider_count_scope": "Instrumented provider events only; metadata warnings counted separately above.",
    "runtime_error_files": len(list((runtime / "errors").glob("*.json"))),
    "source_hashes_changed_during_live_runs": changed,
    "report_hashes": {kind: digest(Path(path)) for kind, path in meta["rendered_report_paths"].items()},
    "coverage_limits": ["No OCR or parsing rerun", "No reference body reading in this full run",
                        "No point-level targeted verification or discard selected",
                        "Reviewed/not_novel selected in round 1 but rejected by semantic guard",
                        "Quality observations not fixed; no OpenAI backend verification"],
}
destination = Path(__file__).with_name("full-workflow-audit.json")
destination.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n")
print(json.dumps({k: audit[k] for k in ("model_calls", "call_statuses", "call_stages", "tokens",
                                      "cards_completed", "reader_roles", "reader_characters",
                                      "provider_physical_outcomes", "source_hashes_changed_during_live_runs")},
                 ensure_ascii=False))
