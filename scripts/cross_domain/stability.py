"""Compare three planned Luna repeats in each cross-domain P2 sample.

The input is one JSONL object per physical run. Query strings and work IDs
remain in the input. The output preserves exact-string fingerprints and
ranked work fingerprints so that overlap metrics can be recomputed. P1 is
repeat 1 and P2 rows must declare repeat 2 or 3. Technical recoveries remain
separate. Exact request matches support a descriptive comparison of provider
responses. They do not establish what caused other cross-run differences.
"""

import argparse
from collections import defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


P2_SAMPLES = ("S16", "S17", "S13", "S06", "S15")
WORK_STAGES = ("candidate_works", "read_works", "adopted_works", "verified_works")
DIMENSIONS = ("novelty_features", "route_purposes", "technical_coverage", "conclusion")
JUDGMENTS = {"aligned", "minor_difference", "material_difference", "reversal", "not_assessable"}
SUCCESS_STATES = {"ok", "success", "succeeded", "completed", "zero_hits"}


def fingerprint(value):
    return sha256(value.encode("utf-8")).hexdigest()


def read_jsonl(path):
    with path.open(encoding="utf-8") as handle:
        for number, line in enumerate(handle, 1):
            if line.strip():
                row = json.loads(line)
                if not isinstance(row, dict):
                    raise ValueError(f"{path}:{number} must contain a JSON object")
                yield row


def sample_key(sample_id):
    return sample_id.casefold().removesuffix(".pdf")


def fingerprint_list(values, *, ordered=False):
    if values is None:
        return None
    if not isinstance(values, list) or any(not isinstance(value, str) for value in values):
        raise ValueError("Work IDs and queries must be arrays of strings or null")
    keys = [fingerprint(value) for value in values]
    return keys if ordered else sorted(set(keys))


def overlap(left, right):
    """Treat missing inputs separately from genuinely observed empty sets."""
    if left is None or right is None:
        return {
            "state": "unavailable",
            "left_count": len(set(left)) if left is not None else None,
            "right_count": len(set(right)) if right is not None else None,
            "shared_count": None,
            "union_count": None,
            "jaccard": None,
        }
    left_set, right_set = set(left), set(right)
    shared_count = len(left_set & right_set)
    union_count = len(left_set | right_set)
    return {
        "state": "observed" if union_count else "both_observed_empty",
        "left_count": len(left_set),
        "right_count": len(right_set),
        "shared_count": shared_count,
        "union_count": union_count,
        "jaccard": shared_count / union_count if union_count else None,
    }


def summarize_query(query, index):
    planned = query.get("planned_query")
    effective = query.get("effective_query")
    scope = query.get("request_scope")
    timestamp = query.get("timestamp")
    status = query.get("status")
    boundary = query.get("boundary") or "SearchTool.search"
    success = query.get("success")
    ranks = fingerprint_list(query.get("result_works"), ordered=True)
    if success is None:
        success = status.casefold() in SUCCESS_STATES if isinstance(status, str) else None
    if success is not True:
        ranks = None
    return {
        "dispatch_index": index,
        "boundary": boundary,
        "planned_query_sha256": fingerprint(planned) if planned is not None else None,
        "effective_query_sha256": fingerprint(effective) if effective is not None else None,
        "request_scope_sha256": fingerprint(scope) if scope is not None else None,
        "timestamp": timestamp,
        "status": status,
        "success": success,
        "ranked_works_sha256": ranks,
    }


def summarize_run(row):
    depth = row.get("read_depth")
    queries = row.get("provider_queries")
    planned = row.get("planned_queries")
    return {
        "physical_id": row["physical_id"],
        "sample_id": row["sample_id"],
        "phase": row["phase"],
        "status": row["status"],
        "max_calls": row.get("max_calls"),
        "planner_policy": row.get("planner_policy", "A"),
        "budget_condition": row.get("budget_condition"),
        "novelty_point_count": row.get("novelty_point_count"),
        "works_sha256": {field: fingerprint_list(row.get(field)) for field in WORK_STAGES},
        "read_depth_by_work_sha256": (
            {
                fingerprint(work_id): {
                    "characters": measure.get("characters"),
                    "materials": measure.get("materials"),
                    "full_text": measure.get("full_text"),
                    "body_materials": measure.get("body_materials"),
                    "abstract_materials": measure.get("abstract_materials"),
                }
                for work_id, measure in sorted(depth.items())
            }
            if depth is not None
            else None
        ),
        "planned_queries_sha256": fingerprint_list(planned, ordered=True),
        "provider_queries": (
            [summarize_query(query, index) for index, query in enumerate(queries, start=1)]
            if queries is not None
            else None
        ),
    }


def query_values(queries, field):
    if queries is None or any(query[field] is None for query in queries):
        return None
    return [query[field] for query in queries]


def query_key(query):
    effective = query["effective_query_sha256"]
    if effective is None:
        return None
    return effective, query["request_scope_sha256"], query["boundary"]


def group_effective_requests(queries):
    groups = defaultdict(list)
    for query in queries:
        key = query_key(query)
        if key is not None:
            groups[key].append(query)
    return groups


def aligned_provider_receipts(left, right):
    if left is None or right is None:
        return None
    left_groups = group_effective_requests(left)
    right_groups = group_effective_requests(right)
    aligned = []
    for key, left_queries in left_groups.items():
        # Repeated requests are paired by dispatch occurrence, including failed
        # attempts so a failure cannot shift the alignment of later occurrences.
        for occurrence, (left_query, right_query) in enumerate(
            zip(left_queries, right_groups.get(key, ())), start=1
        ):
            left_ranks = left_query["ranked_works_sha256"]
            right_ranks = right_query["ranked_works_sha256"]
            both_ranked = left_ranks is not None and right_ranks is not None
            aligned.append(
                {
                    "effective_query_sha256": key[0],
                    "request_scope_sha256": key[1],
                    "boundary": key[2],
                    "occurrence": occurrence,
                    "left_dispatch_index": left_query["dispatch_index"],
                    "right_dispatch_index": right_query["dispatch_index"],
                    "left_timestamp": left_query["timestamp"],
                    "right_timestamp": right_query["timestamp"],
                    "left_status": left_query["status"],
                    "right_status": right_query["status"],
                    "result_set_overlap": overlap(left_ranks, right_ranks),
                    "identical_ranked_response": left_ranks == right_ranks if both_ranked else None,
                }
            )
    return aligned


def compare_queries(left, right):
    left_queries, right_queries = left["provider_queries"], right["provider_queries"]
    left_planned = left["planned_queries_sha256"]
    right_planned = right["planned_queries_sha256"]
    plans_present = left_planned is not None and right_planned is not None
    aligned = aligned_provider_receipts(left_queries, right_queries)
    comparable = (
        [pair for pair in aligned if pair["identical_ranked_response"] is not None]
        if aligned is not None
        else None
    )
    shared_left = {pair["left_dispatch_index"] for pair in aligned or []}
    shared_right = {pair["right_dispatch_index"] for pair in aligned or []}
    left_keys = [query_key(query) for query in left_queries] if left_queries is not None else None
    right_keys = [query_key(query) for query in right_queries] if right_queries is not None else None
    effective_order_observed = (
        left_keys is not None and right_keys is not None and None not in left_keys + right_keys
    )
    return {
        "planned_queries": overlap(left_planned, right_planned),
        "identical_planned_query_order": left_planned == right_planned if plans_present else None,
        "identical_effective_request_order": (
            left_keys == right_keys if effective_order_observed else None
        ),
        "dispatched_planned_queries": overlap(
            query_values(left_queries, "planned_query_sha256"),
            query_values(right_queries, "planned_query_sha256"),
        ),
        "dispatched_effective_query_texts": overlap(
            query_values(left_queries, "effective_query_sha256"),
            query_values(right_queries, "effective_query_sha256"),
        ),
        "left_unpaired_dispatch_indices": (
            [query["dispatch_index"] for query in left_queries if query["dispatch_index"] not in shared_left]
            if aligned is not None
            else None
        ),
        "right_unpaired_dispatch_indices": (
            [query["dispatch_index"] for query in right_queries if query["dispatch_index"] not in shared_right]
            if aligned is not None
            else None
        ),
        "aligned_request_occurrences": aligned,
        "comparable_ranked_responses": len(comparable) if comparable is not None else None,
        "changed_ranked_responses": (
            sum(not pair["identical_ranked_response"] for pair in comparable)
            if comparable is not None
            else None
        ),
    }


def compare_read_depth(left, right):
    left_reads = left["works_sha256"]["read_works"]
    right_reads = right["works_sha256"]["read_works"]
    if left_reads is None or right_reads is None:
        return None
    left_depth = left["read_depth_by_work_sha256"] or {}
    right_depth = right["read_depth_by_work_sha256"] or {}
    return [
        {
            "work_sha256": work,
            "left": left_depth.get(work),
            "right": right_depth.get(work),
        }
        for work in sorted(set(left_reads) & set(right_reads))
    ]


def independent_judgments(rows):
    ratings = {}
    for row in rows:
        pair = tuple(sorted((row["left_physical_id"], row["right_physical_id"])))
        dimension = row["dimension"]
        judgment = row["judgment"]
        if pair[0] == pair[1] or dimension not in DIMENSIONS or judgment not in JUDGMENTS:
            raise ValueError(f"Invalid stability judgment for {pair}, {dimension}")
        key = (*pair, dimension)
        if key in ratings:
            raise ValueError(f"Duplicate stability judgment for {pair}, {dimension}")
        ratings[key] = judgment
    return ratings


def compare_repeats(left_slot, right_slot, runs, ratings):
    left = runs.get(left_slot)
    right = runs.get(right_slot)
    pair = {
        "left_repeat": left_slot,
        "right_repeat": right_slot,
        "left_physical_id": left["physical_id"] if left else None,
        "right_physical_id": right["physical_id"] if right else None,
        "left_status": left["status"] if left else None,
        "right_status": right["status"] if right else None,
        "eligibility": "missing_repeat",
        "complete_pair": False,
        "budget_comparability": "missing_repeat",
        "planner_policy_comparability": "missing_repeat",
        "planner_policies": [item["planner_policy"] if item else None for item in (left, right)],
        "max_calls": [left["max_calls"] if left else None, right["max_calls"] if right else None],
        "work_overlap": None,
        "read_depth": None,
        "query_comparison": None,
        "independent_semantic_judgments": {dimension: "missing_repeat" for dimension in DIMENSIONS},
    }
    if left is None or right is None:
        return pair
    pair_key = tuple(sorted((left["physical_id"], right["physical_id"])))
    complete = left["status"] == right["status"] == "completed"
    caps = left["max_calls"], right["max_calls"]
    budget_match = "unknown" if any(cap is None for cap in caps) else "equal_cap" if caps[0] == caps[1] else "cross_cap"
    pair.update(
        {
            "eligibility": "complete_pair" if complete else "partial_or_failed_pair",
            "complete_pair": complete,
            "budget_comparability": budget_match,
            "planner_policy_comparability": "same_policy" if left["planner_policy"] == right["planner_policy"] else "changed_policy",
            "work_overlap": {
                field: overlap(left["works_sha256"][field], right["works_sha256"][field])
                for field in WORK_STAGES
            },
            "read_depth": compare_read_depth(left, right),
            "query_comparison": compare_queries(left, right),
            "independent_semantic_judgments": {
                dimension: ratings.get((*pair_key, dimension), "not_rated")
                for dimension in DIMENSIONS
            },
        }
    )
    return pair


def stability_report(rows, judgment_rows=(), samples=P2_SAMPLES):
    by_sample = {sample_key(sample): {} for sample in samples}
    if len(by_sample) != len(samples):
        raise ValueError("Duplicate stability sample")
    seen_physical_ids = set()
    excluded_recovery_ids = []
    recoveries_by_sample = defaultdict(list)
    for row in rows:
        physical_id = row["physical_id"]
        if physical_id in seen_physical_ids:
            raise ValueError(f"Duplicate physical run {physical_id}")
        seen_physical_ids.add(physical_id)
        sample = sample_key(row["sample_id"])
        phase = row["phase"].upper()
        if phase not in {"P1", "P2"} or sample not in by_sample:
            continue
        if row.get("recovery_of") is not None or row.get("role") == "recovery":
            excluded_recovery_ids.append(physical_id)
            recoveries_by_sample[sample].append((row.get("recovery_of"), row.get("repeat"), summarize_run(row)))
            continue
        slot = row.get("repeat")
        if slot is None and phase == "P1":
            slot = 1
        if type(slot) is not int or slot not in (1, 2, 3) or (phase == "P1") != (slot == 1):
            raise ValueError(f"Invalid repeat slot {slot!r} for {phase} run {physical_id}")
        if slot in by_sample[sample]:
            raise ValueError(f"Duplicate {sample} repeat {slot}; mark technical recoveries explicitly")
        by_sample[sample][slot] = summarize_run(row)

    ratings = independent_judgments(judgment_rows)
    cohorts = []
    for sample_name in samples:
        sample = sample_key(sample_name)
        runs = by_sample[sample]
        pairs = [compare_repeats(left, right, runs, ratings) for left, right in combinations((1, 2, 3), 2)]
        sensitivity_pairs = []
        for original_id, replaced_slot, replacement in recoveries_by_sample[sample]:
            if replaced_slot not in runs or runs[replaced_slot]["physical_id"] != original_id:
                continue
            snapshot = {**runs, replaced_slot: replacement}
            for other in sorted(set(runs).difference({replaced_slot})):
                pair = compare_repeats(*sorted((replaced_slot, other)), snapshot, ratings)
                if pair["budget_comparability"] == "equal_cap":
                    sensitivity_pairs.append({**pair, "supplements_original": original_id,
                                              "supplement_physical_id": replacement["physical_id"]})
        cohorts.append({
            "sample_id": sample_name,
            "repeat_runs": [{"repeat": slot, "run": runs.get(slot)} for slot in (1, 2, 3)],
            "pairwise": pairs,
            "primary_pair_budget_counts": {
                state: sum(pair["budget_comparability"] == state for pair in pairs)
                for state in ("equal_cap", "cross_cap", "unknown", "missing_repeat")
            },
            "primary_pair_policy_counts": {
                state: sum(pair["planner_policy_comparability"] == state for pair in pairs)
                for state in ("same_policy", "changed_policy", "missing_repeat")
            },
            "supplemental_equal_cap_pairs": sensitivity_pairs,
        })
    return {
        "schema_version": 1,
        "excluded_recovery_ids": sorted(excluded_recovery_ids),
        "cohorts": cohorts,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True, help="Private per-physical evidence JSONL")
    parser.add_argument("--judgments", type=Path, help="Independent pairwise semantic judgments JSONL")
    parser.add_argument("--sample", action="append", help="Explicit sample ID, repeat for multiple samples")
    parser.add_argument("--output", type=Path, help="Destination JSON, default stdout")
    args = parser.parse_args()

    judgment_rows = read_jsonl(args.judgments) if args.judgments else ()
    report = stability_report(read_jsonl(args.runs), judgment_rows, args.sample or P2_SAMPLES)
    serialized = json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False) + "\n"
    if args.output:
        args.output.write_text(serialized, encoding="utf-8")
    else:
        print(serialized, end="")


if __name__ == "__main__":
    main()
