"""Recompute formal-workflow reports from published frozen and observed records."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
import csv
from decimal import Decimal
import io
import json
from pathlib import Path
import subprocess


REPO = Path(__file__).resolve().parents[2]
ROOT = REPO / "docs/experiments/formal-workflow-revalidation"
OLD_REV = "470da7c40117eaaa17e020bfbd9619af1c29b834"
OLD_RESULTS = "docs/experiments/retrieval-return-count/results.csv"
OLD_EVALUATION = "docs/experiments/retrieval-return-count/evaluation/benchmark-known.json"
OLD_POOLS = "docs/experiments/retrieval-return-count/freeze/pools.json"
EXPECTED = {"P1": 2, "P2": 48, "P3": 12}
COMPLETE = {"completed", "complete", "success", "succeeded", "ok"}
PENDING = {"unrun", "not_started", "planned", "queued", "blocked", "running", "started"}
TOKENS = ("input_tokens", "output_tokens", "cached_input_tokens", "cache_write_input_tokens", "reasoning_tokens")
CORE_FIELDS = (
    "phase", "model", "case_id", "strategy", "requested_K", "actual_n", "downstream_repeat",
    "nominal_cell_id", "physical_run_id", "input_fingerprint", "status", "stop_reason",
    "calls_dispatched", "calls_prevented", "input_tokens_known", "output_tokens_known",
    "known_charge_rmb", "unpriced_calls", "elapsed_seconds", "verified_works_n",
    "verified_lower_bound_n", "audit_complete",
)
PAIR_FIELDS = ("kind", "phase", "model", "case_id", "strategy", "downstream_repeat", "left_cell_id",
               "right_cell_id", "left_run_id", "right_run_id", "comparison_status", "delta_verified_works")


def read(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def lines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.is_file() else []


def write(path, contents):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".report.tmp")
    temporary.write_text(contents, encoding="utf-8")
    temporary.replace(path)


def csv_write(path, rows, first_fields=()):
    fields = tuple(dict.fromkeys([*first_fields, *(key for row in rows for key in row)]))
    stream = io.StringIO(newline="")
    writer = csv.DictWriter(stream, fields, lineterminator="\n")
    writer.writeheader()
    for row in rows:
        writer.writerow({key: json.dumps(value, ensure_ascii=False, sort_keys=True)
                         if isinstance(value, (list, dict)) else value for key, value in row.items()})
    write(path, stream.getvalue())


def index(rows, key):
    indexed = {}
    for row in rows:
        value = row[key]
        if value in indexed:
            raise ValueError(f"Duplicate {key}: {value}")
        indexed[value] = row
    return indexed


def group(rows, key):
    found = defaultdict(list)
    for row in rows:
        found[row[key]].append(row)
    return found


def pick(mapping, *keys, default=None):
    return next((mapping[key] for key in keys if mapping.get(key) is not None), default)


def integer(value):
    return None if value in (None, "") else int(value)


def money(value):
    return None if value in (None, "") else Decimal(str(value))


def phase_of(row, default=None):
    phase = str(row.get("experiment_phase") or row.get("phase") or "").upper()
    return phase if phase in EXPECTED else default


def model_of(value, phase):
    name = str(value or "").lower()
    if "qwen" in name:
        return "qwen"
    if "luna" in name:
        return "luna"
    return name or ("qwen" if phase == "P3" else "luna")


def capture_historical(root):
    """Pin historical selected terminal records without requiring private old data."""
    def archive(path):
        return subprocess.check_output(["git", "-C", str(REPO), "show", f"{OLD_REV}:{path}"], text=True)
    archive_csv = archive(OLD_RESULTS)
    known = json.loads(archive(OLD_EVALUATION))
    previous = json.loads(archive(OLD_POOLS))
    known["frozen_full_pool_membership"] = {
        case_id: {name: sorted(set(details["ranked"]) & set(labels["core"] + labels["partial"]))
                  for name, details in previous[case_id].items()}
        for case_id, labels in known["cases"].items()
    }
    write(root / "evaluation/benchmark-known.json", json.dumps(known, ensure_ascii=False, indent=2) + "\n")
    rows = []
    for item in csv.DictReader(io.StringIO(archive_csv)):
        row = {key: item[key] for key in (
            "nominal_cell_id", "physical_run_id", "case_id", "strategy", "status", "stop_reason",
            "known_charge_rmb",
        )}
        for key in ("actual_n", "built_cards", "validator_accepted_cards", "reviewer_adopted_cards",
                    "calls_dispatched", "unpriced_calls", "input_tokens_known", "output_tokens_known",
                    "researcher_read_chars"):
            row[key] = integer(item[key])
        row["verified_technical_false_exclusions"] = json.loads(item["verified_technical_false_exclusions"])
        row.update(phase="history", model="luna", requested_K=int(item["requested_K"]),
                   downstream_repeat=int(item["downstream_repeat"]), selected_ids=json.loads(item["selected_ids"]),
                   verified_works_n=integer(item["valid_works_n"]), source_commit=OLD_REV,
                   verified_lower_bound_n=integer(item["bounded_valid_works_n"]),
                   verified_work_ids=json.loads(item["reviewed_supported_ids"]) if item["reviewed_supported_ids"] else None)
        rows.append(row)
    if len(index(rows, "nominal_cell_id")) != 48:
        raise ValueError("The pinned historical matrix must have 48 nominal assignments")
    write(root / "historical-reference.jsonl", "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows))


def normalize_cell(item, default_phase="P2"):
    phase = phase_of(item, default_phase)
    run_id = pick(item, "physical_run_id", "run_id")
    selected = pick(item, "selected_ids", "candidate_ids")
    n = integer(pick(item, "actual_n", "candidate_count"))
    k = integer(pick(item, "requested_K", "K"))
    if selected is not None and (len(set(selected)) != len(selected) or (n is not None and len(selected) != n)):
        raise ValueError(f"Invalid selected prefix for {run_id}")
    if selected is not None and n is None:
        n = len(selected)
    if phase != "P1" and n is not None and k is not None and n > k:
        raise ValueError(f"Selected prefix exceeds K for {run_id}")
    return dict(phase=phase, model=model_of(pick(item, "model", "model_alias"), phase),
                case_id=pick(item, "case_id", "paper_id", "sample_id"), strategy=item.get("strategy"),
                requested_K=k, actual_n=n, selected_ids=selected,
                downstream_repeat=integer(pick(item, "downstream_repeat", "repeat")),
                nominal_cell_id=pick(item, "nominal_cell_id", "cell_id", default=run_id),
                physical_run_id=run_id, input_fingerprint=pick(item, "input_fingerprint", "input_sha256"),
                material_fingerprint=pick(item, "material_fingerprint", "materials_sha256"))


def cells_for(root, runs):
    candidates = lines(root / "cells.jsonl")
    if not candidates:
        candidates = read(root / "manifest.json", {}).get("cells", [])
    materials = {item["fingerprint"]: item["material_permissions_sha256"] for item in
                 read(root / "frozen-manifest.json", {}).get("offline_verification", [])}
    cells = [normalize_cell(item) for item in candidates]
    for cell in cells:
        if cell["material_fingerprint"] is None:
            cell["material_fingerprint"] = materials.get(cell["input_fingerprint"])
    by_run = {row["physical_run_id"] for row in cells}
    p1_samples = read(root / "p1-inputs.json", {}).get("samples", [])
    p1_by_sample = {sample["sample_id"]: sample for sample in p1_samples}
    for sample in p1_samples:
        if sample["physical_run_id"] not in by_run:
            cells.append(normalize_cell(sample, "P1"))
            by_run.add(sample["physical_run_id"])
    for key, run in runs.items():
        phase = phase_of(run)
        if key not in by_run and phase:
            source = p1_by_sample.get(run.get("sample_id"), {}) if phase == "P1" else {}
            cells.append(normalize_cell({**source, **run}, phase))
    if any(not row["nominal_cell_id"] or not row["physical_run_id"] for row in cells):
        raise ValueError("Every frozen cell needs both identifiers")
    index(cells, "nominal_cell_id")
    for key, aliases in group(cells, "physical_run_id").items():
        signatures = {json.dumps([row["phase"], row["model"], row["case_id"], row["strategy"], row["downstream_repeat"],
                                  row["selected_ids"], row["input_fingerprint"], row["material_fingerprint"]])
                      for row in aliases}
        if len(signatures) != 1 or (len(aliases) > 1 and not aliases[0]["input_fingerprint"]):
            raise ValueError(f"Unverified sharing across nominal assignments for {key}")
    return cells


def accumulate_usage(rows):
    sent = [row for row in rows if row.get("transport_invoked") is True]
    costs = [money(row["usage_estimated_charge_cny"]) for row in sent
             if row.get("usage_estimated_charge_cny") is not None]
    usd_costs = [money(row["usage_estimated_charge"]) for row in sent
                 if row.get("cost_currency") == "USD" and row.get("usage_estimated_charge") is not None]
    elapsed = [row["latency_ms"] for row in sent if row.get("latency_ms") is not None]
    result = dict(
        model_transport_elapsed_seconds=round(sum(elapsed) / 1000, 6) if elapsed else None,
        dispatched_outcomes=dict(Counter(row.get("outcome", "unreported") for row in sent)),
        journaled_model_attempts=len(rows), calls_dispatched=len(sent),
        calls_prevented=sum(row.get("transport_invoked") is False for row in rows),
        calls_dispatch_unknown=sum(row.get("transport_invoked") is None for row in rows),
        retries=sum(bool(row.get("retry_of")) for row in sent),
        unknown_usage_calls=sum(row.get("usage_state") in {None, "unknown", "incomplete"} for row in sent),
        usage_unreported_calls=sum(row.get("usage_state") in {None, "unknown"} for row in sent),
        usage_incomplete_calls=sum(row.get("usage_state") == "incomplete" for row in sent),
        unpriced_calls=len(sent) - len(costs), known_charge_rmb=sum(costs) if costs else None,
        known_charge_usd=sum(usd_costs) if usd_costs else None,
        logical_model_calls=len(rows), logical_calls_admitted=sum(row.get("admitted") is True for row in rows),
        model_ids=sorted({str(pick(row, "response_model", "model")) for row in sent
                          if pick(row, "response_model", "model")}),
    )
    bills = [money(row["actual_bill"]) for row in sent
             if row.get("actual_bill") is not None and row.get("bill_currency") == "CNY"]
    result["billed_rmb"] = sum(bills) if sent and len(sent) == len(bills) else None
    for key in TOKENS:
        known = [row[key] for row in sent if row.get(key) is not None]
        result[key + "_known"] = sum(known) if known else None
        result[key + "_unreported_calls"] = len(sent) - len(known)
    return result


def normalize_metrics(run):
    metrics = dict(run.get("metrics") or {})
    for key, source in {
        "researcher_abstract_read_n": "researcher_abstract_read_ids",
        "researcher_body_read_n": "researcher_body_read_ids",
        "gate_accepted_adopted_work_n": "gate_accepted_adopted_work_ids",
    }.items():
        if metrics.get(source) is not None:
            metrics.setdefault(key, len(set(metrics[source])))
    allowed = {
        "draft_cards", "correction_draft_cards", "built_cards", "validator_accepted_cards",
        "reviewer_adopted_cards", "card_attempts", "card_skips", "card_unattempted", "card_errors",
        "builder_rejections", "researcher_steps", "researcher_status", "researcher_read_segments",
        "researcher_read_chars", "reviewer_read_segments", "reviewer_read_chars", "reviewer_status",
        "reviewer_adoption_status", "reviewer_incomplete_reason", "gate_accepted_adopted_work_n",
        "researcher_abstract_read_ids", "researcher_abstract_read_n", "researcher_body_read_ids",
        "researcher_body_read_n", "researcher_read_work_ids", "gate_accepted_adopted_work_ids",
        "provider_physical_requests", "provider_logical_queries", "provider_report", "phase_statuses",
        "report_rendered", "report_sha256", "report_citations_checked", "report_citations_valid",
        "report_validation_status", "extracted_points", "novelty_points_count", "planner_calls",
        "discovery_observed", "formal_cli_status", "steps_used", "card_generation_audit_counts",
        "gate_accepted_adopted_card_ids", "reviewer_read_work_ids", "reviewer_read_work_n", "stages", "result_list_sizes",
        "runtime_summary_path", "report_files", "configuration_sha256", "paper_sha256",
        "provider_receipts", "metadata_receipts", "query_execution", "actual_query_count",
        "metadata_sources", "precise_arxiv_version_checks", "terminal_failure_code",
        "model_http_status", "model_provider_error_code", "provider_http_statuses",
        "validation_http_statuses", "logical_searches_by_source", "provider_http_receipts_sha256",
        "arxiv_exact_version_http_statuses", "runtime_status", "runtime_summary_sha256",
        "prompt_fingerprints_sha256", "experiment_manifest_sha256", "provider_http_receipts_path", "result_sha256",
    }
    return {key: value for key, value in metrics.items() if key in allowed}


def assessment_metrics(row, assessment):
    if not assessment:
        # A recorded final gate zero on a completed run is sufficient to establish zero adoption.
        if row.get("gate_accepted_adopted_work_n") == 0 and row["status"] in COMPLETE:
            return dict(audit_complete=True, verified_works_n=0, verified_lower_bound_n=0, verified_work_ids=[])
        return {}
    ids = pick(assessment, "verified_adopted_work_ids", "verified_work_ids")
    observed = pick(assessment, "verified_adopted_work_ids_observed", default=ids)
    complete = pick(assessment, "claim_review_complete", "audit_complete", default=False) is True
    lower = len(set(observed)) if observed or assessment.get("stages") or complete else None
    if complete and lower is None:
        raise ValueError("A complete assessment requires explicit verified work IDs")
    cards = assessment.get("fully_correct_card_ids")
    return dict(
        audit_complete=complete, verified_work_ids=sorted(set(ids)) if ids is not None else None,
        verified_lower_bound_n=lower, verified_works_n=lower if complete and row["status"] in COMPLETE else None,
        strict_correct_cards=len(set(cards)) if cards is not None else None,
        verified_features=assessment.get("supported_features"),
        pending_claims=assessment.get("pending_count"), semantic_wrong_count=assessment.get("semantic_wrong_count"),
        binding_failure_count=assessment.get("binding_failure_count"),
        report_audit_status=assessment.get("report_audit_status"), independently_reviewed_stages=assessment.get("stages"),
        report_audit=assessment.get("report_audit"),
        report_citations_checked=(assessment.get("report_audit") or {}).get("citations_checked"),
        report_citations_valid=(assessment.get("report_audit") or {}).get("citations_with_verified_locator"),
        required_claim_count=assessment.get("required_claim_count"),
        dated_binding_unavailable_count=assessment.get("dated_binding_unavailable_count"),
        verified_work_ids_observed=observed if lower is not None else None,
    )


def runtime_elapsed(run):
    saved = pick(run, "elapsed_seconds", default=(run.get("metrics") or {}).get("run_wall_seconds"))
    if saved is not None:
        return saved
    if run.get("started_at") and run.get("ended_at"):
        start = datetime.fromisoformat(run["started_at"])
        end = datetime.fromisoformat(run["ended_at"])
        return round((end - start).total_seconds(), 6)
    return None


def assemble(root):
    runs = index(lines(root / "runs.jsonl"), "physical_run_id")
    calls = lines(root / "calls.jsonl")
    if calls and all("call_id" in row for row in calls):
        call_keys = {(row["physical_run_id"], row["call_id"]) for row in calls}
        if len(call_keys) != len(calls):
            raise ValueError("Duplicate physical run/call ledger records")
    calls_by_run = group(calls, "physical_run_id")
    cells = cells_for(root, runs)
    reviews = read(root / "evaluation/metrics.json", {})
    aliases = Counter(cell["physical_run_id"] for cell in cells)
    rows = []
    for cell in cells:
        key = cell["physical_run_id"]
        run = runs.get(key)
        row = {**cell, "status": (run.get("status") or "missing_status") if run else "unrun",
               "stop_reason": run.get("stop_reason") if run else None, "nominal_cells_sharing_run": aliases[key]}
        if run:
            row.update(normalize_metrics(run), elapsed_seconds=runtime_elapsed(run))
        if calls_by_run[key]:
            row.update(accumulate_usage(calls_by_run[key]))
        row.update(assessment_metrics(row, reviews.get(key)))
        rows.append(row)
    return rows, runs, calls


def delta(left, right, metric):
    a, b = money(left.get(metric)), money(right.get(metric))
    return b - a if a is not None and b is not None else None


def pair_row(kind, left, right):
    same_pool = left["selected_ids"] == right["selected_ids"] if (
        left.get("selected_ids") is not None and right.get("selected_ids") is not None) else None
    same_run = left["physical_run_id"] == right["physical_run_id"]
    same_material = left["material_fingerprint"] == right["material_fingerprint"] if (
        left.get("material_fingerprint") and right.get("material_fingerprint")) else None
    left_n, right_n = left.get("verified_works_n"), right.get("verified_works_n")
    incomparable = kind in {"historical", "model"} and (same_pool is not True or same_material is False)
    if same_run:
        state = "shared_input"
    elif incomparable:
        state = "different_or_unverified_pool"
    elif left["status"] in PENDING or right["status"] in PENDING:
        state = "unrun_or_pending"
    elif left["status"] not in COMPLETE or right["status"] not in COMPLETE:
        state = "technical_or_partial"
    elif left_n is None or right_n is None:
        state = "independent_review_pending"
    else:
        state = "complete_pair"
    eligible = state == "complete_pair"
    left_ids, right_ids = left.get("verified_work_ids"), right.get("verified_work_ids")
    have_sets = eligible and left_ids is not None and right_ids is not None
    cost_complete = all(row.get("unpriced_calls") == 0 and row.get("calls_dispatch_unknown", 0) == 0
                        and row.get("known_charge_rmb") is not None for row in (left, right))
    compare_costs = not same_run and not incomparable
    return dict(
        kind=kind, phase=right["phase"], model=right["model"], case_id=right["case_id"],
        strategy=left["strategy"] if left["strategy"] == right["strategy"] else "A→FB4",
        downstream_repeat=right["downstream_repeat"],
        left_cell_id=left["nominal_cell_id"], right_cell_id=right["nominal_cell_id"],
        left_run_id=left["physical_run_id"], right_run_id=right["physical_run_id"],
        left_status=left["status"], right_status=right["status"], comparison_status=state,
        left_K=left["requested_K"], right_K=right["requested_K"], left_n=left.get("actual_n"),
        right_n=right.get("actual_n"), pool_equal=same_pool, material_hash_equal=same_material,
        left_verified_works=left_n, right_verified_works=right_n,
        left_lower_bound=left.get("verified_lower_bound_n"), right_lower_bound=right.get("verified_lower_bound_n"),
        delta_verified_works=right_n - left_n if eligible else None,
        gained_verified_ids=sorted(set(right_ids) - set(left_ids)) if have_sets else None,
        lost_verified_ids=sorted(set(left_ids) - set(right_ids)) if have_sets else None,
        delta_built_cards=delta(left, right, "built_cards") if compare_costs else None,
        delta_validator_accepted_cards=delta(left, right, "validator_accepted_cards") if compare_costs else None,
        delta_calls=delta(left, right, "calls_dispatched") if compare_costs else None,
        delta_input_tokens=delta(left, right, "input_tokens_known") if compare_costs else None,
        delta_output_tokens=delta(left, right, "output_tokens_known") if compare_costs else None,
        delta_known_charge_rmb=delta(left, right, "known_charge_rmb") if compare_costs else None,
        cost_coverage_complete=cost_complete and compare_costs,
    )


def match_key(row):
    return (row["case_id"], row["strategy"], row["requested_K"], row["downstream_repeat"])


def compare(rows, reference):
    output, partitions = [], defaultdict(list)
    for row in rows:
        if row["phase"] in {"P2", "P3"}:
            partitions[(row["phase"], row["model"], row["case_id"], row["downstream_repeat"])].append(row)
    for partition in partitions.values():
        grid = {(row["strategy"], row["requested_K"]): row for row in partition}
        if len(grid) != len(partition):
            raise ValueError("Duplicate model/case/repeat/strategy/K assignment")
        for strategy in ("A", "FB4"):
            for lo, hi in ((4, 8), (8, 16)):
                if (strategy, lo) in grid and (strategy, hi) in grid:
                    output.append(pair_row("K", grid[(strategy, lo)], grid[(strategy, hi)]))
        for k in (4, 8, 16):
            if ("A", k) in grid and ("FB4", k) in grid:
                output.append(pair_row("strategy", grid[("A", k)], grid[("FB4", k)]))
    old = {match_key(row): row for row in reference}
    luna = {match_key(row): row for row in rows if row["phase"] == "P2"}
    for row in rows:
        key = match_key(row)
        if row["phase"] == "P2" and key in old:
            output.append(pair_row("historical", old[key], row))
        if row["phase"] == "P3" and key in luna:
            output.append(pair_row("model", luna[key], row))
    return output


def append_efficiency(rows):
    def ratio(value, denominator):
        return None if value is None or not denominator else (
            money(value) / denominator).quantize(Decimal("0.000001"))
    for row in rows:
        for kind, n in (("verified_work", row.get("verified_works_n")),
                        ("strict_correct_card", row.get("strict_correct_cards") if row.get("audit_complete") else None)):
            row[f"calls_per_{kind}"] = ratio(row.get("calls_dispatched"), n)
            for field in ("input_tokens", "output_tokens"):
                amount = row.get(field + "_known") if row.get(field + "_unreported_calls") == 0 else None
                row[f"{field}_per_{kind}"] = ratio(amount, n)
            amount = row.get("known_charge_rmb") if row.get("unpriced_calls") == 0 else None
            row[f"known_charge_rmb_per_{kind}"] = ratio(amount, n)


def summarize(root, rows, runs, calls, pairs):
    selected = group(rows, "physical_run_id")
    phase_by_run = {key: aliases[0]["phase"] for key, aliases in selected.items()}
    subtotals = defaultdict(list)
    for call in calls:
        phase = phase_by_run.get(call["physical_run_id"]) or phase_of(call, "unknown")
        model = model_of(call.get("model"), phase)
        subtotals[(phase, model, str(pick(call, "stage", "phase", default="unknown")))].append(call)
    usage = [{"study_phase": p, "model": m, "stage": s, **accumulate_usage(attempts)}
             for (p, m, s), attempts in sorted(subtotals.items())]
    stages = {}
    for phase in EXPECTED:
        requested = [row for row in rows if row["phase"] == phase]
        physical = {row["physical_run_id"]: row for row in requested}
        complete = [row for row in physical.values() if row.get("verified_works_n") is not None]
        stages[phase] = dict(
            planned_nominal_minimum=EXPECTED[phase],
            nominal_mapped=len({row["case_id"] for row in requested}) if phase == "P1" else len(requested),
            physical_selected=len(physical),
            distinct_input_cases=len({row["case_id"] for row in physical.values()}),
            recorded_attempts=sum((phase_by_run.get(key) or phase_of(run)) == phase for key, run in runs.items()),
            physical_statuses=dict(Counter(row["status"] for row in physical.values())),
            nominal_statuses=dict(Counter(row["status"] for row in requested)),
            complete_review_runs=len(complete), verified_run_work_pairs=(sum(row["verified_works_n"] for row in complete)
                                                                         if complete else None),
            verified_unique_case_work_pairs=len({(r["case_id"], work) for r in complete
                                                 for work in (r.get("verified_work_ids") or [])}) if complete else None,
        )
    checklist = defaultdict(Counter)
    paired_runs = defaultdict(set)
    for row in pairs:
        kind = row["kind"]
        label = (f'{row["phase"]}:K{row["left_K"]}→{row["right_K"]}' if kind == "K" else
                 f'{row["phase"]}:{kind}')
        item = checklist[label]
        item[row["comparison_status"]] += 1
        delta_works = row["delta_verified_works"]
        evidence_pair = (row["left_run_id"], row["right_run_id"])
        if delta_works is not None and evidence_pair not in paired_runs[label]:
            paired_runs[label].add(evidence_pair)
            item["unique_complete_run_pairs"] += 1
            item["gain" if delta_works > 0 else "loss" if delta_works < 0 else "tie"] += 1
    event_counts = defaultdict(Counter)
    original_events = Counter()
    for row in lines(root / "evaluation/historical-events.jsonl"):
        category = row.get("event_source", "unknown")
        original_events[category] += 1
        if row.get("is_distdgl") and row.get("classification") == "drafted_builder_rejected":
            original_events["distdgl_rewritten_quote"] += 1
        evaluations = row.get("current_run_evaluations", [])
        if not evaluations:
            event_counts[category]["no_current_run_mapping"] += 1
        for entry in evaluations:
            status = pick(entry, "disposition", "status", default="unknown")
            event_counts[category][f"{entry.get('phase', 'unknown')}:{status}"] += 1
    known = read(root / "evaluation/benchmark-known.json", {})
    absent_core = {case: sorted(set(labels["core"]).difference(*known["frozen_full_pool_membership"][case].values()))
                   for case, labels in known.get("cases", {}).items()}
    return dict(stages=stages, known_core_outside_all_frozen_pools={k: v for k, v in absent_core.items() if v}, pairs=dict(checklist), historical_event_mapping=dict(event_counts),
                historical_distinct_events=dict(original_events),
                distdgl_offline=(root / "evaluation/distdgl-offline.json").is_file(),
                real_usage=accumulate_usage(calls) if calls else {},
                dispatch_status=read(root / "dispatch-status.json", {}),
                unattributed_transport_rows=sum(call["physical_run_id"] not in phase_by_run for call in calls)), usage


STATUS_TEXT = {
    "complete_pair": "两端完成复核",
    "shared_input": "共用物理运行",
    "different_or_unverified_pool": "冻结候选不匹配",
    "unrun_or_pending": "未执行或尚在执行",
    "technical_or_partial": "技术未完成或仅有部分结果",
    "independent_review_pending": "独立复核未完成",
}
PAIR_TEXT = {"strategy": "A→FB4", "historical": "旧版→新版", "model": "Luna→Qwen"}


def present(value):
    if value is None:
        return "缺测"
    if isinstance(value, list):
        return "、".join(str(item) for item in value) or "无"
    if isinstance(value, dict):
        return "、".join(f"{key} {item}" for key, item in value.items()) or "无"
    return str(value)


def provider_totals(row):
    sources = row.get("provider_http_statuses")
    if sources is None:
        return None
    return {source: sum(count for outcomes in operations.values() for count in outcomes.values())
            for source, operations in sources.items()}


def display_row(values):
    clean = [present(value).replace("|", "／").replace("\n", " ") for value in values]
    return "| " + " | ".join(clean) + " |"


def render(summary, rows, pairs, findings):
    stages = summary["stages"]
    pair_counts = summary["pairs"]
    usage = summary["real_usage"]
    full = [row for row in rows if row["phase"] == "P1"]
    unique_complete = {row["physical_run_id"] for row in rows if row.get("verified_works_n") is not None}
    complete_by_run_pair = {(row["kind"], row["left_run_id"], row["right_run_id"]): row for row in pairs
                            if row["comparison_status"] == "complete_pair"}
    non_shared_pairs = list(complete_by_run_pair.values())
    paragraphs = ["# Novelty 正式工作流与检索返回数量复验", "", "## 结论与完成范围", ""]
    auth = [row for row in full if row.get("model_provider_error_code") == "expired_secret_key"]
    if auth:
        paragraphs.append(f"P1 有 {len(auth)} 次物理运行收到 OpenAI HTTP 401，错误码为 "
                          "expired_secret_key。认证失败均留在调用账本和阶段状态中。")
    if not unique_complete:
        paragraphs.append("当前归档没有完成独立证据复核的运行。缺测项保留为空，尚不能据此判断新版的证据质量、候选上限或模型差异。")
    else:
        paragraphs.append(f"{len(unique_complete)} 个物理运行已有完整证据复核，{len(non_shared_pairs)} 项配对具备两端证据。"
                          "以下按阶段和实际候选分别汇报，重复之间保留各自的结果。")
    if findings:
        paragraphs.extend(("", findings.strip()))
    paragraphs.extend([
        "", "| 阶段 | 计划名义单元 | 已映射 | 物理单元 | 已记录运行 | 物理状态 | 完成独立复核 | 有效运行—作品对 | 去重案例—作品对 |",
        "| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |",
    ])
    for phase, stage in stages.items():
        paragraphs.append(display_row((phase, stage["planned_nominal_minimum"], stage["nominal_mapped"],
            stage["physical_selected"], stage["recorded_attempts"], stage["physical_statuses"],
            stage["complete_review_runs"], stage["verified_run_work_pairs"], stage["verified_unique_case_work_pairs"])))
    lab = summary.get("qwen_lab_8000")
    if lab:
        paragraphs.extend([
            "",
            f'原 P3 工作站记录见上表。实验室 8000 对照另登记 {lab["nominal_runs"]} 个单元，'
            f'物理状态为 {present(lab["physical_statuses"])}，有 {lab["verified_served_token_counts"]} 条生成响应'
            '通过派发前精确分词与返回用量核对。[实验室结果](qwen/lab-8000-v1/)',
        ])
    paragraphs.extend(["", "## P1 完整工作流与报告", ""])
    if not full:
        paragraphs.append("尚无已登记的 P1 样例。")
    else:
        paragraphs.extend([
            "| 样例 | 物理编号 | 运行状态 | 实际墙钟秒数 | 提取查新点数 | 已独立验证的采用作品 | 报告审计 |",
            "| --- | --- | --- | ---: | ---: | ---: | --- |",
        ])
        for row in full:
            point_count = pick(row, "novelty_points_count", "extracted_points", default=
                               (row.get("result_list_sizes") or {}).get("novelty_points"))
            if isinstance(point_count, list):
                point_count = len(point_count)
            paragraphs.append(display_row((row["case_id"], row["physical_run_id"], row["status"], row.get("elapsed_seconds"), point_count,
                row.get("verified_works_n"), pick(row, "report_audit_status", "report_validation_status"))))
        for row in full:
            fields = []
            sources = provider_totals(row)
            if sources is not None:
                for source in ("arxiv", "springer"):
                    fields.append(f"{source} 物理请求 {sources.get(source, 0)}")
                validation = row.get("validation_http_statuses") or {}
                observed = [source for source in ("doi_org", "crossref", "datacite", "arxiv") if source in validation]
                fields.append(f"实际身份核验来源 {present(observed)}")
                exact = (validation.get("arxiv") or {}).get("exact_edition_request") or {}
                fields.append(f"arXiv 精确版本核验物理请求 {sum(exact.values())}")
            for key, label in (("stop_reason", "停止原因"), ("model_http_status", "模型 HTTP 状态"),
                               ("model_provider_error_code", "模型服务错误码"),
                               ("provider_logical_queries", "逻辑检索式"),
                               ("provider_physical_requests", "Provider 物理请求"),
                               ("metadata_sources", "实际核验来源"), ("precise_arxiv_version_checks", "arXiv 精确版本核验")):
                if row.get(key) is not None:
                    fields.append(f"{label} {present(row[key])}")
            audit = row.get("report_audit") or {}
            if audit.get("citations_checked") is not None:
                fields.append(f"引用定位核验 {present(audit.get('citations_with_verified_locator'))}"
                              f" / {audit['citations_checked']}")
            if audit.get("point_attributions_checked") is not None:
                fields.append(f"查新点归属核验 {present(audit.get('point_attributions_valid'))}"
                              f" / {audit['point_attributions_checked']}")
            if fields:
                paragraphs.extend(["", f"- `{row['physical_run_id']}` {'，'.join(fields)}。"])
    paragraphs.extend(["", "逐阶段回执、双 Provider 覆盖、身份核验及引用审计见 [完整工作流索引](full-workflow/) 和 [逐运行表](results.csv)。"
                      "只在确有独立证据时给出报告可信度判断。"])
    paragraphs.extend(["", "## P2 冻结候选与 P3 模型对照", ""])
    if not pair_counts:
        paragraphs.append("尚未形成可统计的名义配对。")
    else:
        paragraphs.extend([
            "| 配对 | 两端有完整复核的名义配对 / 去重后 | 增加 / 相同 / 减少 | 同一物理运行 | 其余缺测和不匹配 |",
            "| --- | ---: | --- | ---: | --- |",
        ])
        for key, count in pair_counts.items():
            phase, kind = key.split(":", 1)
            other = {STATUS_TEXT[state]: num for state, num in count.items()
                     if state in STATUS_TEXT and state not in {"complete_pair", "shared_input"}}
            effect = (f'{count.get("gain", 0)} / {count.get("tie", 0)} / {count.get("loss", 0)}'
                      if count.get("complete_pair") else "缺测")
            paragraphs.append(display_row((f"{phase} {PAIR_TEXT.get(kind, kind)}",
                                           f'{count.get("complete_pair", 0)} / {count.get("unique_complete_run_pairs", 0)}',
                                           effect, count.get("shared_input", 0), other)))
        meaningful = [row for row in non_shared_pairs if row["kind"] in {"K", "strategy", "model"}]
        if meaningful:
            paragraphs.extend(["", "| 配对 | 案例 | 策略 | 重复 | K | 有效采用作品 | 已知输入 / 输出 Token 增量 | 调用增量 |",
                               "| --- | --- | --- | ---: | --- | --- | --- | ---: |"])
            for row in meaningful:
                paragraphs.append(display_row((
                    f'{row["phase"]} {PAIR_TEXT.get(row["kind"], row["kind"])}', row["case_id"], row["strategy"],
                    row["downstream_repeat"], f'{row["left_K"]}→{row["right_K"]}',
                    f'{row["left_verified_works"]}→{row["right_verified_works"]}',
                    f'{present(row["delta_input_tokens"])} / {present(row["delta_output_tokens"])}', row["delta_calls"],
                )))
    if summary["known_core_outside_all_frozen_pools"]:
        paragraphs.extend(["", "冻结 A 与 FB4 的已归档候选中缺少 ViT 与 LoRA 各自的核心基准前作。"
                      "这两项遗漏在下游前已发生，扩大本次冻结候选的 K 无法补回。"
                      "原有标签和各运行遗漏链见 [基准前作阶段表](return-count/benchmark-coverage.csv)。"])
    paragraphs.extend(["", "[完整配对表](comparisons.csv) 保留全部名义配对，包括技术未完成时已验证的证据下界。"
                      "名义 K 变化但共用物理运行的配对不计为独立增量。"
                      "旧版对照固定到历史提交，差异同时包含制卡、路线信息和身份核验的变化。"])
    history = summary["historical_event_mapping"]
    paragraphs.extend(["", "## 历史证据损失与错误主张", ""])
    if history:
        paragraphs.extend(["| 历史事件类别 | 原有事件 | 新版映射状态 |", "| --- | ---: | --- |"])
        event_text = {"no_successful_card": "已读相关信息却无成功卡片", "identity_audit": "身份误排除"}
        disposition_text = {"awaiting_run_or_receipts": "等待运行或回执", "not_in_frozen_head": "冻结前缀未包含",
                            "independently_verified_adoption": "经独立复核的采纳",
                            "adopted_independent_grade_pending_or_not_supported": "已采纳，独立核验待定或缺少支持",
                            "validated_not_finally_adopted": "通过核验但未最终采纳",
                            "built_not_validated": "已建卡，核验未通过或未完成",
                            "read_without_built_card": "有读取而未建卡", "no_read_observation": "无读取记录",
                            "no_current_run_mapping": "缺少现行运行映射"}
        for event, counts in sorted(history.items()):
            human = {}
            for label, count in counts.items():
                phase, sep, status = label.partition(":")
                human[f"{phase} {disposition_text.get(status, status)}" if sep else
                      disposition_text.get(label, label)] = count
            paragraphs.append(display_row((event_text.get(event, event),
                                           summary["historical_distinct_events"].get(event), human)))
        paragraphs.extend(["", "历史映射按原运行、案例、作品和当前运行连接，每个事件在状态表中按实际映射记录计数。",
                           "原文定位及拒绝原因见 [历史事件映射](evaluation/historical-events.jsonl)。"])
        if summary["historical_distinct_events"].get("distdgl_rewritten_quote"):
            paragraphs.append("DistDGL 引文改写是上述未成卡事件中的具体个案。归档保留此前原文定位和 Builder 拒绝原因。")
    else:
        paragraphs.append("尚未归档逐事件结果。历史的 35 条漏卡、7 条身份误排除和 DistDGL 引文改写仍待核对。")
    if summary.get("distdgl_offline"):
        paragraphs.extend(["", "DistDGL 的冻结原文已通过确定性路径复核。旧版研究档案中的 v1 有效身份与上线较晚的展示版本分开，"
                          "受脚本控制的逐作品制卡、Builder 和 Validator 链路能够接受真实定位的原文。"
                          "该检查的模型调用数为零，正式 Researcher 生成与 Reviewer 是否采纳仍以真实运行观测为准。"
                          "见 [离线核验](evaluation/distdgl-offline.json)。"])
    audited = {row["physical_run_id"]: row for row in rows if row.get("audit_complete") is not None}
    if audited:
        paragraphs.extend(["", "| 项目 | 公开逐运行指标 |", "| --- | --- |"])
        for key, label in (("strict_correct_cards", "严格全卡正确"),
                           ("verified_features", "有支持的技术特征"),
                           ("semantic_wrong_count", "语义错误"),
                           ("binding_failure_count", "证据绑定失败"),
                           ("pending_claims", "尚待复核的主张")):
            measured = [row[key] for row in audited.values() if row.get(key) is not None]
            if measured and all(isinstance(value, int) for value in measured):
                entry = f"合计 {sum(measured)}，{len(measured)} 个物理运行有观察"
            elif measured:
                entry = f"{len(measured)} 个物理运行有记录，详见逐运行表"
            else:
                entry = "缺测"
            paragraphs.append(display_row((label, entry)))
    paragraphs.extend(["", "有效采用作品按同一运行内的唯一 Work 计数，至少一项最终采用的技术关系经原文、归属与定位复核成立。"
                           "作品有正确的局部主张时仍会逐项记录同卡的错误主张。"
                           "严格全卡正确、技术特征和作品各用各自分母。",
                       "", "## 资源、故障与未完成项", ""])
    if usage:
        paragraphs.extend(["| 全部实际模型调用 | 汇总 |", "| --- | --- |"])
        for key, label in (
            ("logical_model_calls", "逻辑调用"), ("calls_dispatched", "物理派发"),
            ("calls_prevented", "派发前拦截"), ("calls_dispatch_unknown", "派发状态未知"), ("retries", "重试"),
            ("input_tokens_known", "已知输入 Token"), ("cached_input_tokens_known", "已知缓存读取 Token"),
            ("cache_write_input_tokens_known", "已知缓存写入 Token"), ("output_tokens_known", "已知输出 Token"),
            ("reasoning_tokens_known", "已知 reasoning Token"), ("unknown_usage_calls", "无用量回执的派发"),
            ("unpriced_calls", "无法估价的派发"), ("known_charge_usd", "可估部分费用 USD"),
            ("known_charge_rmb", "可估部分按 1 USD = 7.2 CNY 折算"), ("billed_rmb", "实付 CNY"),
        ):
            paragraphs.append(display_row((label, usage.get(key))))
    else:
        paragraphs.append("尚无可汇总的真实模型调用账本。")
    if summary["dispatch_status"]:
        paragraphs.extend(["", "批次终态与未执行原因见 [派发表](dispatch-status.json)。"])
    paragraphs.extend(["", "成本按物理运行去重。reasoning 单独展示并沿用回执中的输出 Token 口径。"
                      "缓存计量分项不另加到总输入 Token。单位有效作品或全卡正确证据的成本在有完整分母和对应计量时才计算。"
                      "各阶段消耗见 [用量分项](usage-by-stage.csv)，精确金额与缺失对账见 [预算账本](budget-reconciliation.json)。",
                      "", "## 复算与决策", "",
                      "在仓库根目录执行 `python3 scripts/formal_revalidation/report.py`，从公开运行、调用、冻结输入及独立复核记录重建结果表。",
                      "历史快照由 `--capture-historical` 从 `470da7c4` 提取，复算时直接使用已登记的 JSONL。",
                      "正式基线、P0 变更、当前限制与运行方式见 [任务审阅](TASK-REVIEW.md) 和 [协议](protocol.json)。"])
    if not findings:
        paragraphs.extend(["", "当前结果不足以调整正式的 Planner 策略或默认 K。待补齐独立复核与对应配对后再判断。"])
    return "\n".join(paragraphs) + "\n"




def isolate_phases(root, rows, pairs, summary):
    assessments = read(root / "evaluation/metrics.json", {})
    known = read(root / "evaluation/benchmark-known.json", {})
    labels = known.get("cases", {})
    memberships = known.get("frozen_full_pool_membership", {})
    freeze = read(root / "frozen-manifest.json", {})
    unavailable = set(freeze.get("historical_originals_unavailable", []))
    for phase, dirname in (("P1", "full-workflow"), ("P2", "return-count"), ("P3", "qwen")):
        folder = root / dirname
        in_phase = [row for row in rows if row["phase"] == phase]
        unique = {row["physical_run_id"]: row for row in in_phase}
        csv_write(folder / "runs.csv", in_phase, CORE_FIELDS)
        if phase != "P1":
            csv_write(folder / "comparisons.csv", [row for row in pairs if row["phase"] == phase], PAIR_FIELDS)
        observations, target_statuses = [], []
        for run_id, run in unique.items():
            review = assessments.get(run_id, {})
            traces = review.get("by_work") or {}
            ranks = {work_id: rank for rank, work_id in enumerate(run.get("selected_ids") or [], start=1)}
            if phase != "P1":
                for grade, ids in labels.get(run["case_id"], {}).items():
                    for work_id in ids:
                        in_pool = work_id in memberships[run["case_id"]][run["strategy"]]
                        trace = traces.get(work_id) or {}
                        if not in_pool:
                            stage = "absent_from_frozen_pool"
                        elif work_id not in ranks:
                            stage = "omitted_by_K"
                        elif work_id in (run.get("verified_work_ids_observed") or []):
                            stage = "verified_adoption"
                        elif trace.get("adopted_card_ids"):
                            stage = "adopted_review_pending_or_unsupported"
                        elif trace.get("valid_card_ids"):
                            stage = "validated_not_adopted"
                        elif trace.get("built_card_ids"):
                            stage = "built_not_validated"
                        elif trace.get("read_ids"):
                            stage = "read_without_built_card"
                        elif review.get("stages"):
                            stage = "no_read_record"
                        else:
                            stage = "missing_runtime_receipts"
                        target_statuses.append(dict(phase=phase, physical_run_id=run_id, case_id=run["case_id"],
                                                   strategy=run["strategy"], benchmark_grade=grade, work_id=work_id,
                                                   full_pool=in_pool, frozen_rank=ranks.get(work_id), last_stage=stage))
            for work_id in dict.fromkeys([*ranks, *traces]):
                trace = traces.get(work_id)
                work = dict(phase=phase, physical_run_id=run_id, case_id=run["case_id"],
                            status=run["status"], frozen_rank=ranks.get(work_id), work_id=work_id,
                            original_document_unavailable=work_id in unavailable if phase != "P1" else None,
                            receipt_trace_observed=trace is not None,
                            independent_verification_observed=(work_id in (run.get("verified_work_ids_observed") or [])
                                                              if run.get("verified_lower_bound_n") is not None else None))
                if trace:
                    work.update(trace)
                observations.append(work)
        csv_write(folder / "work-stages.csv", observations,
                  ("phase", "physical_run_id", "case_id", "status", "frozen_rank", "work_id"))
        if phase != "P1":
            csv_write(folder / "benchmark-coverage.csv", target_statuses,
                      ("phase", "physical_run_id", "case_id", "strategy", "benchmark_grade", "work_id"))
        status = summary["stages"][phase]
        titles = {"P1": "真实完整工作流", "P2": "Luna 冻结候选对照", "P3": "Qwen 模型敏感性验证"}
        stage_text = [
            f"# {phase} {titles[phase]}", "",
            f"名义登记 {status['nominal_mapped']}，物理登记 {status['physical_selected']}，"
            f"已有 {status['recorded_attempts']} 条运行终态记录。物理状态为 {present(status['physical_statuses'])}。",
            "", "- [逐运行表](runs.csv) 保留名义分组、独立证据结果、计量和回执字段。",
            "- [逐作品阶段表](work-stages.csv) 在物理运行内去重，保留候选位置和已观测的阅读、建卡、核验、采纳记录。",
            "- [调用账本](../calls.jsonl) 提供各次实际派发和用量。",
        ]
        if phase == "P1":
            stage_text.extend(["- [运行和故障记录](RUNBOOK.md) 保存四个已注册的物理运行编号和恢复原因。",
                               "- [样例注册](../p1-inputs.json) 保存完整 PaperInput 及其原始文件指纹。",
                               "- [正式运行配置](luna-profile.json) 记录模型、Provider 和各类预算范围。",
                               "- [结论与引用审计](../evaluation/claim-audit.jsonl) 按运行编号关联，"
                               "引用范围和素材版本由本机正式产物中的回执重放。"])
        else:
            stage_text.extend(["- [基准前作阶段表](benchmark-coverage.csv) 使用原有 ViT、LoRA 基准标签，记录冻结池、K、阅读、制卡、核验及终审各环节。",
                               "- [逐运行配对](comparisons.csv) 区分等价输入、完整配对、技术未完成与复核欠缺。",
                               "- [冻结清单](../frozen-manifest.json) 说明已归档的候选排序、原件修订与缺件，"
                               "本阶段的发现及论文材料均来自该固定范围。"])
        if phase == "P3":
            stage_text.extend([
                "- [实验室 8000](lab-8000-v1/) 是现行模型对照。",
                "- 当前目录运行表保留原工作站条件。[工作站预检](../QWEN-PREFLIGHT.md) · [中断与归档](compatibility-v1/STOPPED.md)",
            ])
        write(folder / "README.md", "\n".join(stage_text) + "\n")


def qwen_variant(root, baseline, variant):
    study = root / "qwen" / variant
    manifest = read(study / "manifest.json")
    if manifest is None:
        return None
    rows, _, calls = assemble(study)
    by_run = group(calls, "physical_run_id")
    originals = index(baseline, "nominal_cell_id")
    register = index(lines(study / "cells.jsonl"), "nominal_cell_id")
    luna = {match_key(row): row for row in baseline if row["phase"] == "P2"}
    proof = {item["fingerprint"]: item["material_permissions_sha256"]
             for item in manifest["boundary_proofs"]}
    pairs = []
    for row in rows:
        cell = register[row["nominal_cell_id"]]
        old = originals[cell["baseline_nominal_cell_id"]]
        remote = luna[match_key(row)]
        row["compatibility_protocol"] = cell["compatibility_protocol"]
        row["original_p3_physical_run_id"] = old["physical_run_id"]
        row["material_fingerprint"] = proof[row["input_fingerprint"]]
        if (row["selected_ids"] != old["selected_ids"] or row["selected_ids"] != remote["selected_ids"]
                or row["material_fingerprint"] != old["material_fingerprint"]
                or row["material_fingerprint"] != remote["material_fingerprint"]
                or old["input_fingerprint"] != cell["baseline_input_fingerprint"]):
            raise ValueError("Local compatibility recovery changed the frozen model comparison input")
        sent = [receipt for receipt in by_run.get(row["physical_run_id"], ())
                if receipt.get("transport_invoked") is True]
        verified = sum(
            (admission := receipt.get("context_admission") or {}).get("exact") is True
            and admission.get("effective_context_window") == manifest.get("expected_context_window")
            and admission.get("input_tokens") is not None
            and admission["input_tokens"] == receipt.get("input_tokens")
            and any(mark.get("event") == "CONTEXT_MEASUREMENT_VERIFIED"
                    for mark in receipt.get("milestones", ()))
            for receipt in sent
        )
        row["verified_served_token_counts"] = verified
        row["all_dispatched_served_token_counts_verified"] = bool(sent) and verified == len(sent)
        comparison = pair_row("model", remote, row)
        comparison["comparison_scope"] = (
            "observed_lab_deployments_with_exact_token_counts"
            if row["all_dispatched_served_token_counts_verified"]
            else "observed_deployments_token_integrity_unverified_or_partial"
        )
        if comparison["comparison_status"] == "complete_pair":
            comparison["comparison_status"] = "observed_deployment_pair"
        pairs.append(comparison)
    append_efficiency(rows)
    csv_write(study / "results.csv", rows, CORE_FIELDS)
    csv_write(study / "comparisons.csv", pairs, PAIR_FIELDS)
    return {
        "nominal_runs": len(rows),
        "physical_statuses": dict(Counter(row["status"] for row in {r["physical_run_id"]: r for r in rows}.values())),
        "comparison_statuses": dict(Counter(row["comparison_status"] for row in pairs)),
        "verified_served_token_counts": sum(row["verified_served_token_counts"] for row in rows),
        "runs_with_all_served_token_counts_verified": sum(
            row["all_dispatched_served_token_counts_verified"] for row in rows
        ),
        "real_usage": read(study / "budget-reconciliation.json", {}).get("total"),
    }


def generate(root):
    rows, runs, calls = assemble(root)
    reference = lines(root / "historical-reference.jsonl")
    pairs = compare(rows, reference)
    append_efficiency(rows)
    summary, usage = summarize(root, rows, runs, calls, pairs)
    for key, variant in (("qwen_compatibility", "compatibility-v1"), ("qwen_lab_8000", "lab-8000-v1")):
        outcome = qwen_variant(root, rows, variant)
        if outcome is not None:
            summary[key] = outcome
    csv_write(root / "results.csv", rows, CORE_FIELDS)
    csv_write(root / "comparisons.csv", pairs, PAIR_FIELDS)
    csv_write(root / "usage-by-stage.csv", usage, ("study_phase", "model", "stage", "calls_dispatched"))
    write(root / "report-summary.json", json.dumps(summary, ensure_ascii=False, indent=2, default=str) + "\n")
    findings_path = root / "FINDINGS.md"
    findings = findings_path.read_text(encoding="utf-8") if findings_path.is_file() else ""
    write(root / "REPORT.md", render(summary, rows, pairs, findings))
    isolate_phases(root, rows, pairs, summary)
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Directory with public experiment inputs")
    parser.add_argument("--capture-historical", action="store_true", help="Refresh pinned historical CSV extraction via Git")
    options = parser.parse_args()
    if options.capture_historical:
        capture_historical(options.root)
    summary = generate(options.root)
    for phase, stage in summary["stages"].items():
        print(phase, stage["physical_statuses"], stage["complete_review_runs"])


if __name__ == "__main__":
    main()
