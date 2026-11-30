"""Compare separately accounted raised-budget runs with their frozen baseline cells."""
from __future__ import annotations

from collections import Counter
import json

from . import report
from .raised_schedule import EXP, PUBLIC


def generate():
    actual, _, _ = report.assemble(PUBLIC)
    baseline, _, _ = report.assemble(EXP)
    original = report.index(baseline, "nominal_cell_id")
    register = report.index(report.lines(PUBLIC / "cells.jsonl"), "nominal_cell_id")
    manifest = report.read(PUBLIC / "manifest.json", {})
    proofs = {item["fingerprint"]: item["material_permissions_sha256"]
              for item in manifest.get("boundary_proofs", [])}
    comparisons = []
    for row in actual:
        assigned = register[row["nominal_cell_id"]]
        old = original[assigned["baseline_nominal_cell_id"]]
        row["baseline_nominal_cell_id"] = old["nominal_cell_id"]
        row["baseline_physical_run_id"] = old["physical_run_id"]
        row["budget_protocol"] = assigned["budget_protocol"]
        row["material_fingerprint"] = proofs.get(row["input_fingerprint"])
        if (old["physical_run_id"] != assigned["baseline_physical_run_id"]
                or old["input_fingerprint"] != assigned["baseline_input_fingerprint"]
                or old["selected_ids"] != row["selected_ids"]
                or old["material_fingerprint"] != row["material_fingerprint"]):
            raise ValueError("Raised-budget result has changed a frozen material boundary")
        comparisons.append(report.pair_row("budget", old, row))

    report.append_efficiency(actual)
    report.csv_write(PUBLIC / "results.csv", actual, report.CORE_FIELDS)
    report.csv_write(PUBLIC / "comparisons.csv", comparisons + report.compare(actual, []))
    physical = {row["physical_run_id"]: row for row in actual}
    physical_pairs = {(p["left_run_id"], p["right_run_id"]): p for p in comparisons}
    switches = Counter(f'{p["left_status"]}→{p["right_status"]}' for p in physical_pairs.values())
    summary = {
        "nominal_runs": len(actual),
        "physical_runs": len(physical),
        "physical_statuses": dict(Counter(row["status"] for row in physical.values())),
        "distinct_paired_status_transitions": dict(switches),
        "independently_comparable_budget_pairs": sum(
            p["comparison_status"] == "complete_pair" for p in physical_pairs.values()
        ),
        "actual_admitted_calls_greater_than_original_400": sum(
            (row.get("logical_calls_admitted") or 0) > 400 for row in physical.values()
        ),
        "known_usage": report.read(PUBLIC / "budget-reconciliation.json", {}).get("total"),
    }
    report.write(PUBLIC / "summary.json", json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
    return summary


if __name__ == "__main__":
    result = generate()
    print(json.dumps({key: value for key, value in result.items() if key != "known_usage"}, ensure_ascii=False))
