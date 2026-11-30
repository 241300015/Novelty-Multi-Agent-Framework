"""Reconcile laboratory context admission counts against recorded provider usage."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from .frozen_archive import EXP


def summarize(rows):
    counts = Counter(dict.fromkeys((
        "call_attempts", "tokenizer_protocol_requests", "context_rejections_before_transport",
        "rejections_with_transport", "generation_transports", "exact_context_admissions",
        "unverified_transports", "provider_input_usage_missing", "provider_input_counts_matched",
        "provider_input_counts_mismatched",
    ), 0))
    maximum_input = maximum_total = None
    for row in rows:
        counts["call_attempts"] += 1
        admission = row.get("context_admission") or {}
        events = Counter(event["event"] for event in row.get("milestones", ()))
        counts["tokenizer_protocol_requests"] += events["CONTEXT_MEASUREMENT_REQUEST"]
        if admission.get("decision") == "reject":
            counts["context_rejections_before_transport"] += not row.get("transport_invoked")
            counts["rejections_with_transport"] += bool(row.get("transport_invoked"))
        if not row.get("transport_invoked"):
            continue
        counts["generation_transports"] += 1
        exact = admission.get("decision") == "allow" and admission.get("exact") is True
        counts["exact_context_admissions"] += exact
        if exact:
            maximum_input = max(maximum_input or 0, admission["input_tokens"])
            maximum_total = max(maximum_total or 0, admission.get("requested_total_tokens", 0))
        if admission.get("server_context_window") is not None:
            counts[f"server_window_{admission['server_context_window']}"] += 1
        if not exact or not events["CONTEXT_MEASUREMENT_VERIFIED"]:
            counts["unverified_transports"] += 1
            continue
        if row.get("input_tokens") is None:
            counts["provider_input_usage_missing"] += 1
        elif admission["input_tokens"] == row["input_tokens"]:
            counts["provider_input_counts_matched"] += 1
        else:
            counts["provider_input_counts_mismatched"] += 1
    return {**counts, "maximum_measured_input_tokens": maximum_input,
            "maximum_reserved_total_tokens": maximum_total}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default = EXP / "qwen" / "lab-8000-v1"
    parser.add_argument("--calls", type=Path, default=default / "calls.jsonl")
    parser.add_argument("--output", type=Path, default=default / "context-admission.json")
    args = parser.parse_args()
    rows = [json.loads(line) for line in args.calls.read_text(encoding="utf-8").splitlines() if line]
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["physical_run_id"]].append(row)
    summary = {
        "scope": "lab vLLM 8000 generations; read-only preflight requests are counted separately",
        "total": summarize(rows),
        "by_physical_run": {key: summarize(value) for key, value in sorted(grouped.items())},
    }
    temp = args.output.with_suffix(".tmp")
    temp.write_text(json.dumps(summary, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    temp.replace(args.output)
    print(json.dumps(summary["total"], sort_keys=True))


if __name__ == "__main__":
    main()
