"""Verify completed NOVELTY-P2 paired observations and aggregate descriptive scores."""
from __future__ import annotations

import argparse
from collections import Counter
import json
from itertools import groupby
from pathlib import Path

from novelty_p2_status_experiment import digest, study


def _tokens(rows, key):
    values = [row[key] for row in rows if row[key] is not None]
    return {"observed_rows": len(values), "sum": sum(values) if values else None}


def summarize(path, *, partial=False):
    cases, conditions, rubric, input_sha256 = study()
    manifest = json.loads(path.with_suffix(".manifest.json").read_text(encoding="utf-8"))
    rows = [json.loads(row) for row in path.read_text(encoding="utf-8").splitlines()]
    dispatches = [json.loads(row) for row in path.with_suffix(".dispatch.jsonl").read_text(encoding="utf-8").splitlines()]
    fingerprint = manifest["study_fingerprint"]
    assert input_sha256 == manifest["input_sha256"]
    assert all(row["study_fingerprint"] == fingerprint for row in [*rows, *dispatches])
    receipts = {row["decision_id"]: row for row in dispatches}
    by_id = {row["decision_id"]: row for row in rows}
    assert len(receipts) == len(dispatches) <= manifest["approved_dispatch_cap"]
    assert len(by_id) == len(rows)
    expected = {f"{case['case_id']}/{condition.name}/{repeat}"
                for case in cases for condition in conditions for repeat in range(1, manifest["repetitions"] + 1)}
    assert set(by_id) <= expected and set(receipts) <= expected
    if not partial:
        assert set(by_id) == expected and set(receipts) == expected
    case_info = {item["case_id"]: item for item in cases}
    condition_info = {item.name: item for item in conditions}

    for row in rows:
        assert row["rubric_version"] == rubric["rubric_version"]
        if row["request_payload"] is not None:
            assert digest(row["request_payload"]) == row["request_sha256"]
        if row["transport_dispatched"]:
            assert receipts[row["decision_id"]]["request_sha256"] == row["request_sha256"]
        assert row["protocol"] == condition_info[row["condition"]].protocol
        assert row["agent_role"] == case_info[row["case_id"]]["agent_role"]
        snapshot = row["projection"]
        assert bool(snapshot) == bool(condition_info[row["condition"]].fields)
        if snapshot:
            fields = set(snapshot) & {"progress", "search", "evidence", "semantics"}
            assert fields == set(condition_info[row["condition"]].fields)
    paired = {(row["case_id"], row["repeat"], row["condition"]): row for row in rows}

    for key in [(case["case_id"], rep) for case in cases for rep in range(1, manifest["repetitions"] + 1)]:
        pair = [paired.get((*key, name)) for name in ("F0", "F-All", "P1")]
        if not all(pair):
            continue
        baseline, full, state_only = pair
        assert full["projection"] == state_only["projection"]
        if not all(row["request_payload"] for row in pair):
            continue
        wires = [row["request_payload"] for row in pair]
        assert all({k: v for k, v in w.items() if k != "messages"} ==
                   {k: v for k, v in wires[0].items() if k != "messages"} for w in wires[1:])
        base, with_protocol, without_protocol = (w["messages"] for w in wires)
        assert base[:-1] == with_protocol[:-1] == without_protocol[:-1]
        assert without_protocol[-1]["content"].startswith(base[-1]["content"] + "\n\n")
        assert with_protocol[-1]["content"].startswith(without_protocol[-1]["content"] + "\n\n")

    def contrast(left, right):
        comparisons = Counter()
        for case in cases:
            for repeat in range(1, manifest["repetitions"] + 1):
                key = case["case_id"], repeat
                a, b = paired.get((*key, left)), paired.get((*key, right))
                if a is not None and b is not None:
                    score_a, score_b = (row["grade"] == "acceptable" for row in (a, b))
                    comparisons["better" if score_a > score_b else "worse" if score_a < score_b else "tied"] += 1
        return {key: comparisons[key] for key in ("better", "worse", "tied")}

    groups = {}
    for condition in conditions:
        selected = [r for r in rows if r["condition"] == condition.name]
        groups[condition.name] = {
            "decisions": len(selected), "grades": dict(Counter(r["grade"] for r in selected)),
            "by_role": {role: dict(Counter(r["grade"] for r in grouped))
                        for role, grouped in groupby(sorted(selected, key=lambda r: r["agent_role"]),
                                                     key=lambda r: r["agent_role"])},
            "prompt_tokens": _tokens(selected, "prompt_tokens"), "output_tokens": _tokens(selected, "completion_tokens"),
            "cached_tokens": _tokens(selected, "cached_tokens"),
            "elapsed_sum_seconds": round(sum(r["elapsed_seconds"] for r in selected), 2),
        }
    return {
        "study_fingerprint": fingerprint, "conditions": groups, "physical_dispatches": len(dispatches),
        "total": len(rows), "prompt_tokens": _tokens(rows, "prompt_tokens"),
        "output_tokens": _tokens(rows, "completion_tokens"), "cached_tokens": _tokens(rows, "cached_tokens"),
        "failures": [{"decision_id": row["decision_id"], "reason": row["reason"], "grade": row["grade"]}
                     for row in rows if row["grade"] != "acceptable"],
        "contrasts": {f"{item.name}-F0": contrast(item.name, "F0") for item in conditions if item.name != "F0"}
        | {"P2-P1": contrast("F-All", "P1")},
        "elapsed_sum_seconds": round(sum(row["elapsed_seconds"] for row in rows), 2),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("results", type=Path)
    parser.add_argument("--partial", action="store_true", help="read a checkpoint before the full matrix ends")
    args = parser.parse_args()
    print(json.dumps(summarize(args.results, partial=args.partial), ensure_ascii=False, indent=2))
