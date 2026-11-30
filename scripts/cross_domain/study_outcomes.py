"""Public-record cross-domain stage, coverage, and matched-model analysis. No live providers.

python -m scripts.cross_domain.study_outcomes [--data-dir PATH] [--output-dir PATH]
"""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import combinations
import csv
from hashlib import sha256
import json
from pathlib import Path
from statistics import median

DEFAULT = Path(__file__).resolve().parents[2] / "docs/experiments/cross-domain-generalization"
PHASES = ("P1", "P2", "P3")
STAGES = ("plan", "extract_points", "dispatch_planning_tasks", "plan_research_task",
          "dispatch_research_tasks", "run_research_task", "validate_evidence", "review_evidence",
          "validate_synthesis_input", "check_final_evidence_sufficiency", "plan_supplement",
          "synthesize_report", "render_report", "validate_report_integrity", "persist_report")
NONTERMINAL = {"not_started", "running", "started", "queued", "pending"}
NONEXECUTED_STAGE = {"NOT_RUN", "SKIPPED", "PENDING", "NOT_STARTED"}
FAILURE_STAGE = {"FAILED", "FAILURE", "ERROR", "TIMEOUT", "CANCELLED", "INTERRUPTED"}

def parse_rows(body):
    return [json.loads(s) for s in body.splitlines() if s.strip()]

def by_key(rows, key):
    by = {}
    for row in rows:
        if row[key] in by:
            raise ValueError(f"Duplicate {key}: {row[key]}")
        by[row[key]] = row
    return by

def receipt(row):
    # A scheduler-level blocked decision is distinct from an actual worker terminal record.
    return bool(row and (row.get("ended_at") or row.get("metrics") or row.get("started_at")
                         or row.get("stop_reason") == "worker_exited_without_terminal")
                and row.get("status") not in NONTERMINAL)

def stage_signals(run, stage):
    trace = run.get("metrics", {}).get("stages", {}).get(stage)
    if not trace:
        return None
    statuses = {s.upper(): n for s,n in trace.get("statuses", {}).items() if n > 0}
    executed = {s:n for s,n in statuses.items() if s not in NONEXECUTED_STAGE}
    return {"observed": bool(statuses), "attempted":bool(executed), "failed":bool(executed.keys() & FAILURE_STAGE),
            "successful":bool(executed.get("SUCCESS")), "events":statuses, "elapsed_ms_sum":trace.get("elapsed_ms_sum")}

def numbers(values):
    observed = [x for x in values if x is not None]
    return {"observed_n":len(observed), "positive_n":sum(x>0 for x in observed),
            "sum":sum(observed) if observed else None, "median":median(observed) if observed else None}

def quoted_count(evaluated, field):
    value = evaluated.get(field)
    return len(set(value)) if isinstance(value, list) else None

def public_metrics(run, evidence):
    m = run.get("metrics", {})
    searches=m.get("searches", {})
    query_n=searches.get("logical_count")
    e=evidence or {}
    ledger=m.get("ledger", {})
    research=stage_signals(run,"run_research_task") or {}
    validator=stage_signals(run,"validate_evidence") or {}
    reviewer=stage_signals(run,"review_evidence") or {}
    search_out=searches.get("statuses", {})
    query_observed = bool(query_n)
    read_n=quoted_count(e,"read_works")
    parse_status = run.get("pdf",{}).get("parse_status")
    parsed = int(parse_status=="parsed") if parse_status else None
    if run.get("failed_stage") == "parse_paper" or run.get("stop_reason") == "pdf_parse":
        parsed = 0
    return {
        "pdf_parsed":parsed,
        "extracted_points":e.get("novelty_point_count") if e.get("novelty_point_count") is not None else m.get("novelty_points"),
        "logical_queries":query_n if query_observed or research.get("attempted") else None,
        "query_work_count":searches.get("observed_unique_works") if
            search_out.get("successful_nonempty") or search_out.get("successful_empty") else None,
        "candidate_resolved_work_count":quoted_count(e,"candidate_works") if research.get("attempted") or query_observed else None,
        "read_resolved_work_count":read_n if research.get("attempted") or read_n else None,
        "built_cards":m.get("research",{}).get("built_card_count_across_attempts") if research.get("attempted") else None,
        "validator_passed_cards":m.get("accepted_cards") if validator.get("attempted") else None,
        "point_review_records":m.get("reviews") if reviewer.get("attempted") else None,
        "final_adopted_cards":e.get("adopted_card_count"),
        "adopted_resolved_work_count":quoted_count(e,"adopted_works"),
        "candidate_unresolved_work_count":e.get("unresolved_candidate_works") if e.get("candidate_works") is not None else None,
        "read_unresolved_work_count":e.get("unresolved_read_works") if e.get("read_works") is not None else None,
        "adopted_unresolved_work_count":e.get("unresolved_adopted_works") if e.get("adopted_works") is not None else None,
        "verified_work_count":quoted_count(e,"verified_works"),
        "eligible_supported_features":e.get("eligible_supported_feature_count"),
        "report_present":int(bool(run["reports"].get("primary"))) if isinstance(run.get("reports"),dict)
                         else int(e["report_present"]) if isinstance(e.get("report_present"),bool) else None,
        "real_model_dispatches":ledger.get("real_dispatches"), "unknown_usage_calls":ledger.get("unknown_or_incomplete_usage"),
        "complete_input_tokens":complete_tokens(ledger,"input_tokens"), "complete_output_tokens":complete_tokens(ledger,"output_tokens"),
        "run_wall_seconds":run.get("run_wall_seconds"),
    }

def complete_tokens(ledger, field):
    item=ledger.get("reported_token_subtotals",{}).get(field,{})
    if item.get("reporting_dispatches") is not None and item["reporting_dispatches"] == ledger.get("real_dispatches"):
        return item.get("tokens")
    return None

def stage_summary(physical, stage):
    counts=Counter()
    events=Counter()
    for item in physical:
        signal=stage_signals(item["run"],stage)
        if signal is None:continue
        counts.update({k:int(signal[k]) for k in ("observed","attempted","failed","successful")})
        events.update(signal["events"])
    return {"stage":stage,"terminal_runs":len(physical),
            **{k:counts[k] for k in ("observed","attempted","failed","successful")},"events":dict(events)}

def phase_summary(group, stage_names):
    physical=[x for x in group if x["terminal"]]
    failure=Counter()
    for x in physical:
        r=x["run"]
        if r["status"]!="completed":
            failure[(r["status"],r.get("stop_reason") or "unspecified",r.get("failure_type") or "unspecified")]+=1
    stopped=Counter(x["run"].get("stop_reason") for x in physical if x["run"].get("stop_reason"))
    search=Counter()
    for x in physical:
        s=x["run"].get("metrics",{}).get("searches",{})
        search["logical_queries"]+=s.get("logical_count",0)
        search.update(s.get("statuses",{}))
    success=search["succeeded"]
    classified=search["successful_empty"]+search["successful_nonempty"]
    if classified>success: raise ValueError("Classified successful queries exceed succeeded status")
    outcomes=Counter(x["run"].get("status","unpublished") for x in group)
    health_codes=Counter()
    incident_runs=Counter()
    for x in physical:
        reasons=x["run"].get("health",{}).get("model_failure_reasons",{})
        health_codes.update(reasons)
        incident_runs.update(reason for reason,n in reasons.items() if n>0)
    health_n=sum(isinstance(x["run"].get("health",{}).get("model_failure_reasons"),dict) for x in physical)
    return {"assigned":len(group),"unique_samples":len({x["spec"]["sample_id"] for x in group}),
            "model_failure_reason_runs":{"runs_with_ledger_health":health_n,"runs_by_reason":dict(incident_runs),
                "event_counts_by_reason":dict(health_codes)},
            "terminal_physical":len(physical),"terminal_noncompleted":sum(failure.values()),
            "dispositions":dict(outcomes),"terminal_stop_reasons":dict(stopped),
            "failures":[{"status":s,"reason":r,"exception":t,"count":n} for (s,r,t),n in sorted(failure.items())],
            "stages":[stage_summary(physical,s) for s in stage_names],
            "retrieval":{"logical":search["logical_queries"],"succeeded":success,
                         "succeeded_with_classified_hit_count":classified,"successful_empty":search["successful_empty"],
                         "successful_nonempty":search["successful_nonempty"],"success_without_hit_count":success-classified,
                         "failed_queries":search["failed"],"partial_queries":search["partial"],
                         "not_run_queries":search["not_run"],"requires_human_queries":search["requires_human"],
                         "raw_query_statuses":{k:v for k,v in search.items() if k not in {
                             "logical_queries","successful_empty","successful_nonempty","observed_hit_rows"}}},
            "metrics":{k:numbers(x["metrics"][k] for x in physical) for k in public_metrics({}, {})}}

def actual_cap(run):
    """A registered ceiling can differ from the ceiling used after the amendment."""
    value = run.get("max_calls")
    if value is None or not (receipt(run) or run.get("started_at")):
        return None
    if type(value) is not int or value <= 0:
        raise ValueError(f"Invalid physical request ceiling on {run.get('run_id')}: {value}")
    return value


def pair_budget(left, right):
    if left is None or right is None:
        return {"budget_pair_status":"unknown_actual_cap", "cross_budget":None}
    return {"budget_pair_status":"equal_actual_cap" if left == right else "unequal_actual_cap",
            "cross_budget":left != right}


def pair_policy(a, b):
    left, right = a.get("planner_policy"), b.get("planner_policy")
    status = "unknown_policy" if not (left and right) else "same_policy" if left == right else "changed_policy"
    return {"left_planner_policy": left, "right_planner_policy": right, "planner_policy_pair_status": status}


def pair_effects(rows, delta):
    """Restrict inferential comparisons to the same observed cap and search policy."""
    summary = {}
    for metric in dict.fromkeys(row["measure"] for row in rows):
        eligible = [row for row in rows if row["measure"] == metric]
        observed = [row for row in eligible if row["both_observed"]]
        same_cap = [row for row in observed if row["budget_pair_status"] == "equal_actual_cap"]
        paired = [row for row in same_cap if row["planner_policy_pair_status"] == "same_policy"]
        strata = {}
        keys = {(row["left_max_calls"], row["left_planner_policy"]) for row in paired}
        for cap, policy in sorted(keys):
            deltas = [row[delta] for row in paired if row["left_max_calls"] == cap and row["left_planner_policy"] == policy]
            strata[f"{cap}/{policy}"] = {"pairs":len(deltas), "ties":sum(d == 0 for d in deltas),
                                "right_larger":sum(d > 0 for d in deltas), "left_larger":sum(d < 0 for d in deltas),
                                "median_right_minus_left":median(deltas)}
        summary[metric] = {"assigned_pairs":len(eligible), "observed_pairs":len(observed),
            "same_cap_observed_pairs":len(same_cap), "unequal_cap_observed_pairs":sum(row["cross_budget"] is True for row in observed),
            "unknown_cap_observed_pairs":sum(row["cross_budget"] is None for row in observed),
            "same_cap_and_policy_observed_pairs":len(paired),
            "mixed_policy_observed_pairs":sum(row["planner_policy_pair_status"] == "changed_policy" for row in observed),
            "unverified_policy_observed_pairs":sum(row["planner_policy_pair_status"] == "unknown_policy" for row in observed),
            "by_equal_actual_max_calls_and_policy":strata}
    return summary


def repeat_pairs(group):
    """First Luna run and each of its two independent repeats on the preregistered repeated PDFs."""
    repeated = {x["spec"]["sample_id"] for x in group if x["spec"]["phase"] == "P2"}
    rows = []
    for sid in sorted(repeated):
        runs = sorted((x for x in group if x["spec"]["phase"] in {"P1","P2"} and x["spec"]["sample_id"] == sid),
                      key=lambda x:x["spec"]["repeat"])
        if [x["spec"]["repeat"] for x in runs] != [1,2,3] or len({x["spec"]["pdf_sha256"] for x in runs}) != 1:
            raise ValueError(f"Unexpected planned repeat set for {sid}")
        for a,b in combinations(runs,2):
            if a["spec"]["model_family"] != b["spec"]["model_family"]:
                raise ValueError(f"Different models in a repeat pair: {sid}")
            for metric, left in a["metrics"].items():
                right=b["metrics"][metric]
                observed=left is not None and right is not None
                rows.append({"sample_id":sid,"measure":metric,"left_repeat":a["spec"]["repeat"],"right_repeat":b["spec"]["repeat"],
                    "left_run":a["spec"]["run_id"],"right_run":b["spec"]["run_id"], "left_max_calls":a["max_calls"],
                    "right_max_calls":b["max_calls"], **pair_budget(a["max_calls"],b["max_calls"]), **pair_policy(a, b),
                    "both_observed":observed, "left":left, "right":right,
                    "right_minus_left":right-left if observed else None})
    return rows


def long_paired(group, samples, stage_names):
    sides={}
    for x in group:
        a=x["spec"]
        if a["phase"] not in {"P1","P3"} or a["repeat"]!=1:continue
        sid=a["sample_id"]
        if (sid,a["phase"]) in sides: raise ValueError(f"Duplicate model side for {sid}")
        sides[sid,a["phase"]]=x
    roles={"extractor","planner","researcher","reviewer","coordinator"}
    for x in sides.values():
        roles.update(x["run"].get("metrics",{}).get("ledger",{}).get("by_role",{}))
    out=[]
    for sid,sample in sorted(samples.items()):
        a,b=(sides.get((sid,p)) for p in ("P1","P3"))
        if not (a and b) or {a["spec"]["pdf_sha256"],b["spec"]["pdf_sha256"]}!={sample["sha256"]}:
            raise ValueError(f"Unmatched planned original PDF for {sid}")
        def add(k,av,bv):
            paired=av is not None and bv is not None
            out.append({"sample_id":sid,"topic":sample["topic_evaluator_only"],"language":sample["language"],"measure":k,
                        "p1_run":a["spec"]["run_id"],"p3_run":b["spec"]["run_id"],
                        "left_max_calls":a["max_calls"],"right_max_calls":b["max_calls"],
                        **pair_budget(a["max_calls"],b["max_calls"]), **pair_policy(a, b),
                        "p1_terminal_status":a["run"].get("status"),"p3_terminal_status":b["run"].get("status"),
                        "p1":av,"p3":bv,"both_observed":paired,"p3_minus_p1":bv-av if paired else None})
        for k in a["metrics"]:
            add(k,a["metrics"][k],b["metrics"][k])
        # The model pipelines can terminate at different stages. Role comparisons require
        # both models to have actually dispatched that role, independent of total run length.
        ledgers=[x["run"].get("metrics",{}).get("ledger",{}).get("by_role",{}) if x["terminal"] else {} for x in (a,b)]
        for role in sorted(roles):
            sides_role=[l.get(role,{}) for l in ledgers]
            def role_measure(data,key):
                if not data.get("real_dispatches"):return None
                return complete_tokens(data,key) if key in ("input_tokens","output_tokens") else data.get(key)
            for key in ("real_dispatches","input_tokens","output_tokens","unknown_or_incomplete_usage"):
                add(f"role.{role}.{key}",*(role_measure(x,key) for x in sides_role))
        for stage in stage_names:
            arms=[]
            for x in (a,b):
                st=stage_signals(x["run"],stage) if x["terminal"] else None
                arms.append(st)
            add(stage+".attempted",*(int(t["attempted"]) if t and t["observed"] else None for t in arms))
            add(stage+".failed_among_attempts",*(int(t["failed"]) if t and t["attempted"] else None for t in arms))
            add(stage+".elapsed_ms_sum_among_attempts",*(t["elapsed_ms_sum"] if t and t["attempted"] else None for t in arms))
    return out

def write_csv(path, rows, fields=None):
    with path.open("w",encoding="utf8",newline="") as fd:
        w=csv.DictWriter(fd,fieldnames=fields or list(rows[0]),lineterminator="\n")
        w.writeheader()
        w.writerows(rows)

def bound_attempt(spec, run, evaluation, samples):
    rid=spec["run_id"]
    if spec["phase"] not in PHASES or spec["pdf_sha256"] != samples[spec["sample_id"]]["sha256"]:
        raise ValueError(f"Unmatched phase or PDF for {rid}")
    if run and any(run.get(k)!=spec[k] for k in ("run_id","phase","repeat","sample_id","model_family")):
        raise ValueError(f"Mismatched physical identity: {rid}")
    identities = (run.get("pdf_sha256"), (run.get("pdf") or {}).get("sha256"))
    if any(value is not None and value != spec["pdf_sha256"] for value in identities):
        raise ValueError(f"Mismatched physical PDF identity: {rid}")
    if run.get("status") == "completed" and not any(identities):
        raise ValueError(f"No PDF identity on a completed run: {rid}")
    terminal=receipt(run)
    if terminal and evaluation and (evaluation.get("status")!=run.get("status") or
            any(evaluation.get(k)!=spec[k] for k in ("phase","sample_id","repeat"))):
        raise ValueError(f"Stale evaluator binding: {rid}")
    return {"spec":spec,"run":run,"terminal":terminal,"max_calls":actual_cap(run),
            "metrics":public_metrics(run,evaluation) if terminal else public_metrics({}, {})}


def summarize_recoveries(snapshots, originals, original_runs, samples):
    specs=by_key(parse_rows(snapshots.get("budget-recovery-assignments.jsonl",b"")),"run_id")
    runs=by_key(parse_rows(snapshots.get("budget-recovery-runs.jsonl",b"")),"run_id")
    evaluations=by_key(parse_rows(snapshots.get("evidence-supplement-runs.jsonl",b"")),"physical_id")
    if (specs.keys() & originals.keys()) or ((runs.keys() | evaluations.keys())-specs.keys()):
        raise ValueError("A recovery reused an original ID or has no registered recovery assignment")
    out=[]
    for new_id, spec in specs.items():
        old=spec["recovery_of"]
        if old not in originals:
            raise ValueError(f"Unknown original for {new_id}: {old}")
        original=originals[old]
        fields=("sample_id","phase","repeat","pdf_sha256","model_family")
        if any(k in spec and spec[k]!=original[k] for k in fields):
            raise ValueError(f"Recovery changed parent condition: {new_id}")
        run=runs.get(new_id,{})
        if "recovery_of" in run and run["recovery_of"] != old:
            raise ValueError(f"Mismatched recovery parent: {new_id}")
        evaluation=evaluations.get(new_id,{})
        if evaluation and evaluation.get("recovery_of")!=old:
            raise ValueError(f"Mismatched recovery evaluator parent: {new_id}")
        item=bound_attempt({**original, **spec},run,evaluation,samples)
        previous=original_runs.get(old,{})
        original_cap=actual_cap(previous)
        if (item["max_calls"] is not None and spec.get("max_calls")!=item["max_calls"]) or (
                run.get("original_max_calls") is not None and original_cap is not None and run["original_max_calls"]!=original_cap):
            raise ValueError(f"Mismatched physical recovery ceiling: {new_id}")
        out.append({"run_id":new_id,"recovery_of":old, "nominal_cell_id":run.get("nominal_cell_id",spec.get("nominal_cell_id")),
                    "budget_condition":run.get("budget_condition",spec.get("budget_condition")),**{k:original[k] for k in fields},
                    "original_status":previous.get("status"),"original_stop_reason":previous.get("stop_reason"),
                    "original_max_calls":original_cap,"recovery_registered_max_calls":spec.get("max_calls"),
                    "max_calls":item["max_calls"],"physical_terminal":item["terminal"],
                    "status":run.get("status","unpublished"),"stop_reason":run.get("stop_reason"),**item["metrics"]})
    return out

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir",type=Path,default=DEFAULT)
    parser.add_argument("--output-dir",type=Path)
    args=parser.parse_args()
    base=args.data_dir.resolve()
    dest=(args.output_dir or base/"quantitative").resolve()
    dest.mkdir(parents=True,exist_ok=True)
    names=("sample-manifest.json","assignments.jsonl","runs.jsonl")
    snapshots={name:(base/name).read_bytes() for name in names}
    for opt in ("evidence-runs.jsonl","budget-adjustments.jsonl","budget-recovery-assignments.jsonl","budget-recovery-runs.jsonl",
                "evidence-supplement-runs.jsonl","strategy-adjustments.jsonl"):
        if (base/opt).is_file():
            snapshots[opt]=(base/opt).read_bytes()
    samples=by_key(json.loads(snapshots["sample-manifest.json"])["samples"],"sample_id")
    planned=by_key(parse_rows(snapshots["assignments.jsonl"]),"run_id")
    runs=by_key(parse_rows(snapshots["runs.jsonl"]),"run_id")
    evaluations=by_key(parse_rows(snapshots.get("evidence-runs.jsonl",b"")),"physical_id")
    adjustments=by_key(parse_rows(snapshots.get("budget-adjustments.jsonl",b"")),"run_id")
    for rid,adjusted in adjustments.items():
        if rid not in planned or any(adjusted.get(k)!=planned[rid][k] for k in ("phase","sample_id","repeat","pdf_sha256","model_family")):
            raise ValueError(f"Budget adjustment changed the nominal cell: {rid}")
    policies=by_key(parse_rows(snapshots.get("strategy-adjustments.jsonl",b"")),"run_id")
    for rid, policy in policies.items():
        if (rid not in adjustments or policy.get("planner_policy") != "FB4"
                or any(policy.get(k) != value for k, value in adjustments[rid].items())):
            raise ValueError(f"Unexpected strategy assignment: {rid}")
    study=[bound_attempt(a,runs.get(rid,{}),evaluations.get(rid),samples) for rid,a in planned.items()]
    for x in study:
        rid=x["spec"]["run_id"]
        adjusted=adjustments.get(rid,{})
        original=x["spec"].get("max_calls")
        effective=adjusted.get("max_calls",original)
        claimed_prior=x["run"].get("original_max_calls",original)
        if claimed_prior!=original or (x["max_calls"] is not None and x["max_calls"]!=effective):
            raise ValueError(f"Published physical ceiling disagrees with registered amendment: {rid}")
        policy = policies.get(rid, {}).get("planner_policy", "A")
        executed = x["run"].get("planner_policy", "A") if x["terminal"] else None
        if executed is not None and executed != policy:
            raise ValueError(f"Published terminal strategy disagrees with amendment: {rid}")
        x["planner_policy"] = executed
        x["registered_budget"]={"registered_planner_policy":policy,"planner_policy":executed,
            "initially_registered_max_calls":original,"effective_registered_max_calls":effective,
            "max_calls":x["max_calls"],"budget_condition":x["run"].get("budget_condition",adjusted.get("budget_condition")),
            "replaces_unstarted":x["run"].get("replaces_unstarted",adjusted.get("replaces_unstarted"))}
    recoveries=summarize_recoveries(snapshots,planned,runs,samples)
    names=list(dict.fromkeys([*STAGES,*sorted({s for x in study for s in x["run"].get("metrics",{}).get("stages",{})})]))
    by_phase={p:phase_summary([x for x in study if x["spec"]["phase"]==p],names) for p in PHASES}
    comparison=long_paired(study,samples,names)
    repeats=repeat_pairs(study)
    phase_budget={}
    phase_conditions={}
    for phase in PHASES:
        strata={}
        for x in study:
            if x["spec"]["phase"]==phase:
                strata.setdefault(str(x["max_calls"]) if x["max_calls"] is not None else "unknown",[]).append(x)
        phase_budget[phase]={cap:phase_summary(group,names) for cap,group in strata.items()}
        phase_conditions[phase] = {
            f"{cap}/{policy}": phase_summary([row for row in group if row["planner_policy"] == policy], names)
            for cap, group in strata.items()
            for policy in sorted({row["planner_policy"] or "unknown" for row in group})
            if policy != "unknown"
        }
    sample_rows=[]
    for x in study:
        s=samples[x["spec"]["sample_id"]]
        sample_rows.append({**{k:x["spec"][k] for k in ("run_id","phase","sample_id","repeat","model_family")},
                            "language":s["language"],"topic":s["topic_evaluator_only"],"physical_terminal":x["terminal"],
                            **x["registered_budget"],
                            "status":x["run"].get("status","unpublished"),"stop_reason":x["run"].get("stop_reason"),
                            **x["metrics"]})
    language_phase={l:{p:phase_summary([x for x in study if x["spec"]["phase"]==p
                            and samples[x["spec"]["sample_id"]]["language"]==l],[]) for p in PHASES}
                    for l in sorted({s["language"] for s in samples.values()})}
    outside_ids=sorted((runs.keys()|evaluations.keys())-planned.keys())
    data={"phases":by_phase,"by_language_and_phase":language_phase,"by_phase_and_actual_max_calls":phase_budget,
          "by_phase_actual_cap_and_planner_policy":phase_conditions,
          "matched_p1_p3":pair_effects(comparison,"p3_minus_p1"),"p2_repeat_pairs":pair_effects(repeats,"right_minus_left"),
          "budget_recoveries":{"assigned":len(recoveries),"terminal_physical":sum(x["physical_terminal"] for x in recoveries),
                               "dispositions":dict(Counter(x["status"] for x in recoveries))},
          "physical_ids_outside_initial_assignments":outside_ids,
          "evaluator_records_without_published_terminal":[k for k in sorted(evaluations) if k in planned and not receipt(runs.get(k))],
          "notes":["Physical originals only. P2 repeats are not additional independent PDFs. Outside-assignment receipts are disclosed separately.",
                   "Stage failure rate uses attempted physical runs. Stages may have both a successful and a failed per-task event.",
                   "Successful-empty uses only successful queries with observed hit counts. An empty arXiv window does not decide relevance.",
                   "Measured zero and missing are distinct. Per-metric summaries give observed denominator. No quality score is imputed for unexecuted stages.",
                   "Matched original PDFs compare P1 Luna repeat 1 to P3 lab repeat 1. Deltas exclude missing sides. Role costs require both roles to dispatch. Stage elapsed sums may include concurrent tasks; token counts follow each model tokenizer.",
                   "Mixed or unverified physical ceilings and Planner policies are flagged in paired CSVs. Only pairs sharing both controls enter each model or repeat stratum.",
                   "The policy changed at the end of P1. P1 to P3 compares different models and strategies jointly. Within P2 only the two FB4 repeats per PDF share both controls.",
                   "Supplemental budget recoveries have new IDs and do not contribute metrics to any original sample, phase, model or stability comparison.",
                   "Cross-domain strata are the frozen sample labels; language group counts and repeated observations are descriptive."],
          "input_sha256":{name:sha256(body).hexdigest() for name,body in snapshots.items()}}
    per_stage=[]
    for x in study:
        row=x["spec"]
        for stage in names:
            signal=stage_signals(x["run"],stage) if x["terminal"] else None
            per_stage.append({"run_id":row["run_id"],"sample_id":row["sample_id"],"phase":row["phase"],"repeat":row["repeat"],
                "topic":samples[row["sample_id"]]["topic_evaluator_only"],"stage":stage,"physical_terminal":x["terminal"],
                **x["registered_budget"],
                "stage_receipt":bool(signal and signal["observed"]),
                "attempted":signal["attempted"] if signal and signal["observed"] else None,
                "any_successful_event":signal["successful"] if signal and signal["attempted"] else None,
                "any_failed_event":signal["failed"] if signal and signal["attempted"] else None,
                "event_counts":json.dumps(signal["events"],sort_keys=True) if signal else None})
    write_csv(dest/"stages-by-run.csv",per_stage)
    write_csv(dest/"sample-outcomes.csv",sample_rows)
    write_csv(dest/"matched-models.csv",comparison)
    write_csv(dest/"matched-luna-repeats.csv",repeats,["sample_id","measure","left_repeat","right_repeat","left_run","right_run",
              "left_max_calls","right_max_calls","budget_pair_status","cross_budget",
              "left_planner_policy","right_planner_policy","planner_policy_pair_status","both_observed","left","right","right_minus_left"])
    write_csv(dest/"budget-recovery-outcomes.csv",recoveries,["run_id","recovery_of","nominal_cell_id","budget_condition","sample_id","phase","repeat","pdf_sha256",
              "model_family","original_status","original_stop_reason","original_max_calls","recovery_registered_max_calls","max_calls",
              "physical_terminal","status","stop_reason",*public_metrics({}, {})])
    (dest/"study-outcomes.json").write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    print(" | ".join(f"{p} {v['terminal_physical']}/{v['assigned']} terminal" for p,v in by_phase.items()))

if __name__=="__main__":
    main()
