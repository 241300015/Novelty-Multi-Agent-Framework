"""Offline resource and Provider audit. Run from the checkout root.

python -m scripts.cross_domain.resource_audit --private-receipts
Without that flag, use only the published calls, terminal metrics and stability
comparisons. Snapshot live ledgers in read-only transactions. Output contains
aggregate counts and durations, never private source text, paths or identifiers.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from datetime import datetime
import json
import math
from pathlib import Path
from statistics import mean, median
import sqlite3

from .ledger_pricing import estimate_usage

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs/experiments/cross-domain-generalization"
TOKENS = ("input_tokens", "output_tokens", "cached_input_tokens", "cache_write_input_tokens", "reasoning_tokens")
PENDING = {None, "not_started", "running", "started"}


def rows(path):
    if not path.is_file():
        return []
    # A worker can be appending its final receipt as the snapshot is taken.
    with path.open("rb") as stream:
        return [json.loads(line) for line in stream if line.endswith(b"\n")]


def read_json(path):
    return json.loads(path.read_text()) if path.is_file() else {}


def seconds(ms):
    return round(ms / 1000, 4)


def dispatch_stats(group):
    sent = [r for r in group if r["transport_invoked"]]
    missing_usage = [r for r in sent if r["usage_state"] in {"unknown","incomplete"}]
    known_cost = [r["usage_estimated_charge"] for r in sent if r.get("usage_estimated_charge") is not None]
    latencies = [r["latency_ms"] for r in sent if r.get("latency_ms") is not None]
    return {
        "attempts":len(group), "dispatched":len(sent), "not_dispatched":len(group)-len(sent),
        "token_fields":{key:{"reported":len(vals), "missing":len(sent)-len(vals),
                             "known_subtotal":sum(vals) if vals else None}
                        for key in TOKENS for vals in ([r[key] for r in sent if r.get(key) is not None],)},
        "unknown_or_incomplete_usage":len(missing_usage),
        "missing_usage_while_call_open":sum(not r.get("finished_at") for r in missing_usage),
        "missing_usage_after_call_end":sum(bool(r.get("finished_at")) for r in missing_usage),
        "price_basis":dict(Counter(r.get("pricing_basis","unavailable") for r in sent)),
        "priced_dispatches":len(known_cost), "unpriced_dispatches":len(sent)-len(known_cost),
        "estimated_usd_known_subtotal":round(sum(known_cost),9) if known_cost else None,
        "model_latency_seconds_sum":seconds(sum(latencies)) if latencies else None,
        "model_latency_measured_dispatches":len(latencies),
        "model_latency_seconds_median":seconds(median(latencies)) if latencies else None,
    }


def private_model(folder, fallback):
    p = folder/"ledger/dispatch.sqlite3"
    if not p.is_file():
        return fallback, None
    with sqlite3.connect(f"{p.as_uri()}?mode=ro", uri=True) as db:
        db.execute("PRAGMA query_only=ON")
        stored = db.execute("SELECT manifest FROM runs").fetchall()
        if len(stored)>1:
            raise ValueError("Multiple run manifests in an isolated ledger")
        cap = json.loads(stored[0][0]).get("max_calls") if stored else None
        records = [json.loads(raw) for raw, in db.execute("SELECT receipt FROM calls")]
    for row in records:
        row.update(estimate_usage(row))
    return records, cap


def drift_summary():
    stability = read_json(DOCS/"stability.json")
    pairs = [p for group in stability.get("cohorts",[]) for p in group["pairwise"]]
    comparable = [p["query_comparison"] for p in pairs if (p.get("query_comparison") or {}).get("comparable_ranked_responses") is not None]
    n = sum(p["comparable_ranked_responses"] for p in comparable)
    return {
        "source":"published stability.json, pairwise same formal retrieval input, response order comparison",
        "repeat_pairs_planned":len(pairs), "pairs_reporting_aligned_counts":len(comparable),
        "pairs_with_positive_common_response_count":sum(p["comparable_ranked_responses"]>0 for p in comparable),
        "aligned_ranked_response_comparisons":n,
        "changed_ranked_responses":sum(p["changed_ranked_responses"] for p in comparable) if n else None,
        "interpretation":"Missing alignment cannot establish or refute drift. Pairwise comparisons can share the same execution. HTTP rate-limiting and changes of planned queries are separate measurements."
    }


def provider_stats(receipts):
    result = {}
    for key, group in receipts.items():
        sent = [r for r in group if r.get("sent")]
        queue = [r["queue_ms"] for r in sent if r.get("queue_ms") is not None]
        lat = [r["elapsed_ms"] for r in sent if r.get("elapsed_ms") is not None]
        result["/".join(key)] = {
            "sent":len(sent), "blocked":len(group)-len(sent),
            "status_counts":dict(Counter(str(r["status_code"]) if r.get("status_code") is not None else "no_response_code" for r in sent)),
            "queue_seconds_sum":seconds(sum(queue)) if queue else None,
            "queue_seconds_median":seconds(median(queue)) if queue else None,
            "http_seconds_sum":seconds(sum(lat)) if lat else None,
            "http_seconds_median":seconds(median(lat)) if lat else None,
        }
    return result


def web_planning(web, terminal_web, unopened):
    # Per-process HTTP observer records after response; subtract its measured
    # service duration to reconstruct wall-clock request start (excludes queue).
    starts = sorted(datetime.fromisoformat(r["recorded_at"]).timestamp()-r["elapsed_ms"]/1000 for r in web
                    if r.get("recorded_at") and r.get("elapsed_ms") is not None)
    gaps = [b-a for a,b in zip(starts,starts[1:])]
    span = starts[-1]-starts[0] if gaps else None
    per_second = len(gaps)/span if span and span>0 else None
    forecast = None
    if terminal_web and per_second:
        forecast = {"completed_p1_cases_with_raw_web_counts":len(terminal_web),
            "mean_web_requests_per_completed_p1":round(mean(terminal_web),3),
            "observed_unstarted_p1":unopened,
            "estimated_additional_web_requests_for_unstarted_p1":round(mean(terminal_web)*unopened,2),
            "estimated_seconds_at_observed_web_rate":round(mean(terminal_web)*unopened/per_second,2)}
    return {"sent_web_receipts":len(web),"timed_web_completions":len(starts),
            "observed_first_to_last_dispatch_seconds":round(span,2) if span else None,
            "observed_request_starts_per_minute":round(60*per_second,3) if per_second else None,
            "median_inter_start_seconds":round(median(gaps),3) if gaps else None,
            "observed_429_or_503":sum(r.get("status_code") in {429,503} for r in web),
            "scenario_seconds_for_10_additional_web_requests":round(10/per_second,2) if per_second else None,
            "conditional_p1_web_only_scenario":forecast,
            "conditions":"Starts measured across observed P1 workers only; model time, pressure from other phases, cooldowns and censoring can alter throughput. Scenario covers only web work in unopened P1 slots and assumes observed completed-case demand and measured rate persist. No forecast of completion wall time."}


LAB_GAUGES = ("num_requests_running", "num_requests_waiting", "num_requests_swapped", "gpu_cache_usage_perc")
LAB_TIMERS = ("request_queue_time_seconds", "time_to_first_token_seconds",
              "request_prefill_time_seconds", "e2e_request_latency_seconds")


def telemetry_value(sample, key):
    value = sample.get("vllm:" + key)
    return value if type(value) in (int, float) and math.isfinite(value) and value >= 0 else None


def lab_samples(path):
    if not path.is_file():
        return [], 0, 0
    samples = []
    invalid = partial = 0
    latest = None
    with path.open("rb") as stream:
        for line in stream:
            if not line.endswith(b"\n"):
                partial += 1
                continue
            try:
                row = json.loads(line)
                stamp = datetime.fromisoformat(row["observed_at_utc"])
                if stamp.tzinfo is None or (latest is not None and stamp <= latest):
                    raise ValueError("Missing timezone or non-increasing sample time")
            except (ValueError, KeyError, TypeError):
                invalid += 1
                samples.append({})
                continue
            latest = stamp
            metrics = row.get("metrics")
            ok = row.get("http_status") == 200 and not row.get("error_class") and isinstance(metrics, dict)
            samples.append(metrics if ok else {})
    return samples, invalid, partial


def interval_deltas(samples, keys):
    totals = dict.fromkeys(keys, 0)
    good = reset = unknown = 0
    for a, b in zip(samples, samples[1:]):
        endpoints = [(telemetry_value(a, key), telemetry_value(b, key)) for key in keys]
        if any(v is None or w is None for v,w in endpoints):
            unknown += 1
        elif any(w < v for v,w in endpoints):
            reset += 1
        else:
            good += 1
            for key,(v,w) in zip(keys,endpoints):
                totals[key] += w-v
    return {"observed_monotonic_intervals":good,"counter_reset_or_series_change_intervals":reset,
            "unknown_intervals":unknown,
            "observed_deltas":totals if good else dict.fromkeys(keys,None)}


def lab_telemetry(path):
    samples, invalid, partial = lab_samples(path)
    result = {
        "input_available":path.is_file(),"complete_sample_records":len(samples),
        "records_with_metrics":sum(bool(sample) for sample in samples),
        "records_without_metrics":sum(not sample for sample in samples),
        "invalid_or_out_of_order_records":invalid,"ignored_partial_tail_records":partial,
        "scope":"Service-wide vLLM counters/gauges, potentially including unrelated users. Deltas cannot be attributed exclusively to the experiment. No measurements before the first or after the last available observation.",
    }
    result["gauges"] = {}
    for name in LAB_GAUGES:
        values = [v for sample in samples if (v:=telemetry_value(sample,name)) is not None]
        result["gauges"][name] = dict(reporting_snapshots=len(values),unknown_snapshots=len(samples)-len(values),
            minimum=min(values) if values else None,maximum=max(values) if values else None,
            sample_mean=mean(values) if values else None)
    generations = "generation_tokens_total"
    result[generations] = interval_deltas(samples,(generations,))
    result["histograms"] = {}
    for name in LAB_TIMERS:
        count, seconds_sum = name+"_count", name+"_sum"
        stats = interval_deltas(samples,(count,seconds_sum))
        paired = sum(all(telemetry_value(sample,key) is not None for key in (count,seconds_sum)) for sample in samples)
        measures = stats["observed_deltas"]
        stats.update(reporting_snapshots=paired,unknown_snapshots=len(samples)-paired,
                     mean_observed_seconds=(measures[seconds_sum]/measures[count]) if measures[count] else None)
        result["histograms"][name] = stats
    return result


def cohort_summary(specs, runs, public_calls, public_caps, public_http, private_receipts, spend, combined_by_actual_cap):
    role, all_calls, per_phase, stages, observed_provider = defaultdict(list), [], defaultdict(list), defaultdict(list), defaultdict(list)
    coverage = defaultdict(Counter)
    by_cap = defaultdict(list)
    cap_sources = defaultdict(Counter)
    actual_by_cap = defaultdict(list)
    cap_http = defaultdict(list)
    cap_wall = defaultdict(list)
    web,complete_p1_web = [],[]
    for spec in specs:
        rid, cohort = spec["run_id"],spec["phase"]
        folder = ROOT/spec["run_private_root"]
        terminal = read_json(folder/"terminal.json") if private_receipts else {}
        run = terminal or runs.get(rid,{})
        calls, live_cap = private_model(folder,public_calls[rid]) if private_receipts else (public_calls[rid],None)
        # A pending register row can contain an obsolete pre-overlay cap. Only
        # a real terminal or physical ledger can establish the executed cap.
        terminal_cap = run.get("max_calls") if run.get("status") not in PENDING else None
        observed_caps = [c for c in (live_cap,public_caps.get(rid),terminal_cap) if c is not None]
        if len(set(observed_caps))>1:
            raise ValueError("Inconsistent physical-ledger and terminal call limits")
        assigned_cap = spec.get("max_calls")
        effective = str(observed_caps[0] if observed_caps else assigned_cap or "unknown")
        by_cap[effective].extend(calls)
        source = "physical_ledger_or_terminal" if observed_caps else "assignment_only" if assigned_cap else "unknown"
        cap_sources[effective][source] += 1
        if observed_caps:
            actual_by_cap[effective].extend(calls)
        elif calls:
            actual_by_cap["unverified"].extend(calls)
        spend.extend(calls)
        if calls:
            combined_by_actual_cap[effective if observed_caps else "unverified"].extend(calls)
        all_calls.extend(calls)
        per_phase[cohort].extend(calls)
        for row in calls:
            role[cohort,row.get("phase") or "unassigned"].append(row)
        http_file=folder/"provider-http.jsonl"
        http=rows(http_file) if private_receipts else public_http.get(rid,[])
        http_observed = http_file.is_file() if private_receipts else rid in public_http
        started=bool(calls or http or run.get("status") not in PENDING or run.get("started_at"))
        bucket=coverage[cohort]
        bucket["scheduled"]+=1
        bucket["observed_started"]+=int(started)
        bucket["observed_completed_report"]+=int(run.get("status")=="completed")
        bucket["observed_terminal"]+=int(run.get("status") not in PENDING)
        bucket["physical_http_logs_available"]+=int(http_observed)
        stage_map=(run.get("metrics") or {}).get("stages") or {}
        for stage, value in stage_map.items():
            if any(status!="NOT_RUN" and count for status,count in (value.get("statuses") or {}).items()) and value.get("elapsed_ms_sum") is not None:
                stages[cohort,stage].append(value["elapsed_ms_sum"])
        if run.get("run_wall_seconds") is not None:
            cap_wall[effective].append(run["run_wall_seconds"])
        if http_observed:
            cap_http[effective].append(sum(bool(r.get("sent")) for r in http))
        elif isinstance((run.get("metrics") or {}).get("provider_http"),dict):
            counts = run["metrics"]["provider_http"]
            cap_http[effective].append(sum(n for ops in counts.values() for statuses in ops.values() for n in statuses.values()))
        for receipt in http:
            observed_provider[cohort,receipt["source_id"],receipt.get("channel") or "unspecified",receipt["operation"]].append(receipt)
        if cohort=="P1" and http_observed:
            one_web=[r for r in http if r.get("sent") and r["source_id"]=="arxiv" and r["channel"]=="web"]
            web.extend(one_web)
            if run.get("status")=="completed":
                complete_p1_web.append(len(one_web))
    return {
        "scope":"Assigned physical slots only, including terminal failures. Active sources may change while the snapshot is collected.",
        "mode":"registered ledgers plus private read-only snapshots" if private_receipts else "published calls, Provider timing receipts, and terminal stage summaries",
        "coverage":coverage,"dispatch_totals":dispatch_stats(all_calls),
        "by_effective_call_cap":{cap:{"slots_by_cap_evidence":dict(cap_sources[cap]),"model":dispatch_stats(group),
            "provider_http_reporting_physical_runs":len(cap_http[cap]),
            "provider_http_sent_known_subtotal":sum(cap_http[cap]) if cap_http[cap] else None,
            "wall_seconds_reporting_physical_runs":len(cap_wall[cap]),
            "run_wall_seconds_sum":round(sum(cap_wall[cap]),3) if cap_wall[cap] else None}
            for cap,group in sorted(by_cap.items())},
        "dispatched_resources_by_observed_call_cap":{cap:dispatch_stats(group) for cap,group in sorted(actual_by_cap.items())},
        "by_phase":{key:dispatch_stats(group) for key,group in per_phase.items()},
        "by_phase_and_role":{"/".join(key):dispatch_stats(group) for key,group in sorted(role.items())},
        "observed_terminal_stage_times":{"/".join(key):{"reporting_runs":len(times),
            "sum_seconds":seconds(sum(times)),"median_per_run_summed_seconds":seconds(median(times))}
            for key,times in sorted(stages.items())},
        "time_definition":"Per-request latency and summed stage wall times can overlap within/across runs; neither is overall elapsed wall time. NOT_RUN stages excluded. Active runs may have no terminal stage summary yet.",
        "usage_definition":"Missing subfields are counted per dispatched request. Cached reads/writes are input subsets and reasoning is an output subset. USD amounts are price-table estimates, never invoices; local deployments have no API estimate.",
        "provider_receipts":provider_stats(observed_provider) if private_receipts or public_http else None,
        "web_planning":web_planning(web,complete_p1_web,coverage["P1"]["scheduled"]-coverage["P1"]["observed_started"]) if private_receipts or public_http else None,
    }


def published_provider_timing():
    index = read_json(DOCS/"provider-request-index.json")
    by_run = {run_id: [] for run_id in index}
    for entry in rows(DOCS/"provider-requests.jsonl"):
        records = by_run.get(entry["physical_run_id"])
        if records is None or entry["request_ordinal"] != len(records)+1:
            raise ValueError("Unexpected physical Provider timing receipt")
        records.append(entry)
    if any(len(entries) != index[run_id]["observed_receipts"] for run_id, entries in by_run.items()):
        raise ValueError("Provider timing receipts and public index disagree")
    return by_run


def summarize(private_receipts):
    original=rows(DOCS/"assignments.jsonl")
    overlays=rows(DOCS/"budget-adjustments.jsonl")
    supplements=rows(DOCS/"budget-recovery-assignments.jsonl")
    before={s["run_id"]:s for s in original}
    adjusted={s["run_id"]:s for s in overlays}
    recovery_ids={s["run_id"] for s in supplements}
    if len(before)!=len(original) or len(adjusted)!=len(overlays) or len(recovery_ids)!=len(supplements):
        raise ValueError("Duplicate physical slots in a register")
    if recovery_ids.intersection(before.keys()|adjusted.keys()):
        raise ValueError("Supplemental physical slots must not reuse nominal identifiers")
    for key in before.keys() & adjusted.keys():
        if adjusted[key].get("original_max_calls",before[key].get("max_calls")) != before[key].get("max_calls"):
            raise ValueError("Budget adjustment differs from the frozen original")
    nominal=[{**s,**adjusted.get(s["run_id"],{})} for s in original]
    public_calls=defaultdict(list)
    seen=set()
    for row in rows(DOCS/"calls.jsonl"):
        ident=row["physical_run_id"],row["call_id"]
        if ident in seen:
            raise ValueError("Duplicate physical model call in published ledger")
        seen.add(ident)
        public_calls[ident[0]].append(row)
    public_caps={r["physical_run_id"]:r.get("max_calls") for r in (read_json(DOCS/"dispatch-ledgers.json") or [])}
    base_runs={r["run_id"]:r for r in rows(DOCS/"runs.jsonl")}
    extra_runs={r["run_id"]:r for r in rows(DOCS/"budget-recovery-runs.jsonl")}
    public_http=published_provider_timing() if not private_receipts else {}
    spend=[]
    combined_by_actual_cap=defaultdict(list)
    base=cohort_summary(nominal,base_runs,public_calls,public_caps,public_http,private_receipts,spend,combined_by_actual_cap)
    extra=cohort_summary(supplements,extra_runs,public_calls,public_caps,public_http,private_receipts,spend,combined_by_actual_cap)
    # A partial public archive may export calls before the matching register. Keep
    # their spending without giving them a population, status, or cap assignment.
    registered=set(before)|recovery_ids
    unmatched=[r for rid,calls in public_calls.items() if rid not in registered for r in calls]
    for row in unmatched:
        cap = public_caps.get(row["physical_run_id"])
        combined_by_actual_cap[str(cap) if cap is not None else "unverified"].append(row)
    combined=dispatch_stats(spend+unmatched)
    return {**base,"provider_result_drift":drift_summary(),
        "scope":"Top-level historical fields show the nominal matrix, including its original outcomes. Supplemental recovery runs are separate physical observations. combined_spend counts every registered physical call once, plus explicitly unmatched public calls from a partial archive.",
        "budget_treatment":{
            "nominal_physical_slots":len(nominal),"nominal_slots_with_assignment_overlays":len(set(before)&set(adjusted)),
            "supplemental_physical_slots":len(supplements),
            "overlays_without_nominal_register":len(set(adjusted)-set(before)),
            "supplements_without_registered_parent":sum(s.get("recovery_of") not in before for s in supplements),
            "nominal":{key:base[key] for key in ("coverage","dispatch_totals","by_effective_call_cap","dispatched_resources_by_observed_call_cap")},
            "supplemental":extra,
            "public_calls_without_assignment":dispatch_stats(unmatched),"combined_spend":combined,
            "combined_spend_by_observed_call_cap":{cap:dispatch_stats(group) for cap,group in sorted(combined_by_actual_cap.items())},
            "cap_method":"Effective cap uses the physical ledger or terminal record in preference to the assigned cap. Actual-cap comparisons report unverified dispatches separately. Assignment-only unstarted slots do not supply observations. Known USD subtotals omit unpriced/missing-usage calls and local computation."}}



if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, help="Read an explicitly published cohort.")
    parser.add_argument("--private-receipts",action="store_true",help="Use local recorded HTTP timings and read-only SQLite snapshots.")
    parser.add_argument("--lab-telemetry",type=Path, help="Read optional local anonymized vLLM /metrics snapshot JSONL (no network).")
    args=parser.parse_args()
    if args.data_dir:
        DOCS = args.data_dir.resolve(strict=True)
    output = summarize(args.private_receipts)
    if args.lab_telemetry is not None:
        output["lab_service_telemetry"] = lab_telemetry(args.lab_telemetry)
    print(json.dumps(output,ensure_ascii=False,sort_keys=True,indent=2))
