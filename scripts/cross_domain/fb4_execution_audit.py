"""Export FB4 execution decisions without private queries, PDF text, or identifiers."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import json
import re


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))



def strict_increments(path):
    """Count strict-query candidates absent from that route's preceding broad result."""
    groups = defaultdict(list)
    search_path = path / "search-executions.private.jsonl"
    if not search_path.is_file():
        return {}
    for line in search_path.read_text(encoding="utf-8").splitlines():
        event = json.loads(line)
        fields = event["parameters"]
        if event["source_id"] != "arxiv" or "base_strategy" not in fields:
            continue
        key = (fields["novelty_point_id"], fields["task_id"], fields["base_strategy"])
        groups[key].append(event)
    counts = Counter()
    across_run = set()
    selected_across_run = set()
    for group in groups.values():
        prior = None
        for event in sorted(group, key=lambda item: item["started_at"]):
            parameters = event["parameters"]
            if parameters["variant_id"].endswith("-fb4-pair"):
                prior = event
                continue
            if prior is None:
                continue
            pair_hits = prior["parameters"].get("observed_hits", [])
            strict_hits = parameters.get("observed_hits")
            prior = None
            counts["strict_after_pair_receipts"] += 1
            if not pair_hits or strict_hits is None:
                continue
            counts["strict_receipts_with_observed_hit_count"] += 1
            broad = {hit["candidate_key"] for hit in pair_hits}
            fresh = {hit["candidate_key"] for hit in strict_hits} - broad
            selected = {hit["candidate_key"] for hit in strict_hits if hit["selection"] == "selected"} & fresh
            counts["strict_with_any_increment"] += bool(fresh)
            counts["strict_with_any_selected_increment"] += bool(selected)
            counts["strict_increment_sum_across_queries"] += len(fresh)
            counts["strict_selected_increment_sum_across_queries"] += len(selected)
            across_run.update(fresh)
            selected_across_run.update(selected)
    return {**counts, "unique_increment_candidates_within_run": len(across_run),
            "unique_selected_increment_candidates_within_run": len(selected_across_run)}


def summarize_run(path):
    decisions = defaultdict(list)
    error_notes = Counter()
    provider_failure_classes = Counter()
    root = path / "workflow" / path.name / "runtime"
    for event_path in sorted(root.glob("*/retrieval_events/*.json")):
        event = read(event_path)
        if event.get("phase") == "provider_query" and event.get("status") == "FAILED":
            error_type = str(event.get("error", "")).partition(":")[0]
            provider_failure_classes[error_type if re.fullmatch(r"[A-Za-z][A-Za-z0-9_]{0,80}", error_type)
                                     else "unclassified"] += 1
        if event.get("phase") != "fb4_decision":
            continue
        if event.get("source_id") != "arxiv" or event.get("policy") != "FB4":
            raise ValueError(f"Invalid FB4 scoped event: {path.name}")
        key = (event_path.parent.parent.name, event["parent_stage_id"], event["task_id"], event["route"])
        decisions[key].append(event)
    summary = Counter()
    route_summary = defaultdict(Counter)
    for key, events in decisions.items():
        route = key[-1]
        positive_pair = False
        requested = False
        for event in events:
            stage, reason = event["stage"], event["reason"]
            if event["request_count"] < 0:
                raise ValueError(f"Invalid FB4 request count: {path.name}")
            summary[f"{stage}/{reason}"] += 1
            route_summary[route][f"{stage}/{reason}"] += 1
            if stage == "pair":
                positive_pair = reason == "positive" and event.get("hits", 0) > 0
                requested = False
            elif stage == "deepening":
                if reason == "positive_pair":
                    if not positive_pair:
                        raise ValueError(f"Deepening was triggered without broad hits: {path.name}")
                    requested = True
                elif reason in {"positive", "empty", "provider_error"}:
                    if not requested:
                        raise ValueError(f"Unexpected deepening execution: {path.name}")
                    requested = False
            if reason == "provider_error":
                error_notes[event.get("provider_reason") or event.get("provider_status") or "unknown"] += 1
    return {"run_id": path.name, "phase": read(path / "terminal.json")["phase"],
            "decisions": dict(summary), "decisions_per_route": route_summary,
            "provider_error_or_refusal_reasons": dict(error_notes),
            "provider_failure_classes": dict(provider_failure_classes),
            "strict_increment": strict_increments(path)}


def audit(root):
    runs = [summarize_run(path.parent) for path in sorted(root.glob("*/terminal.json"))
            if read(path).get("planner_policy") == "FB4"]
    totals = Counter()
    increments = Counter()
    provider_failure_classes = Counter()
    route_totals = defaultdict(Counter)
    for row in runs:
        totals.update(row["decisions"])
        increments.update(row["strict_increment"])
        provider_failure_classes.update(row["provider_failure_classes"])
        for route, counts in row["decisions_per_route"].items():
            route_totals[route].update(counts)
    return {"terminal_fb4_runs": len(runs),
            "runs_with_fb4_decisions": sum(bool(row["decisions"]) for row in runs),
            "decision_event_counts": totals, "decision_event_counts_per_route": route_totals,
            "strict_increment_sums_over_runs": increments,
            "provider_failure_classes": provider_failure_classes, "runs": runs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    args.output.write_text(json.dumps(audit(args.runs), sort_keys=True, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
