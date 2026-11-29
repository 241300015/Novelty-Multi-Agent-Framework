"""Run only the six inputs whose author lists differed from their UTF-8 source receipts."""
from __future__ import annotations

import argparse
import asyncio
from collections import Counter
from decimal import Decimal
from pathlib import Path
import sys
import time

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from run_return_count_experiment import (
    ROOT, append, credentials, execution_sources, file_sha, hash_data, locked, now,
    read, record_run, recover_rows, rows, write,
)
from return_count import budget, downstream


NAME = "byline-v2"
VIEWS = {("dev-01","A",16),("dev-01","FB4",16),("sketch-dbh","FB4",16)}
AUTHOR_IDS = {"1310.8211","1902.11274","1905.02793","2005.12991"}
CONTROLLED_KEYS = ("case_id","strategy","requested_K","actual_n","selected_ids","planner_rep",
                   "downstream_repeat","nominal_cell_id","batch","summary_input_date")
TERMINAL = {"completed","budget_truncated","context_limited","model_error","execution_error","provider_failure"}


def keep(path,obj,*,lines=False):
    if path.exists():
        previous = rows(path) if lines else read(path)
        if previous != obj:
            raise ValueError(f"Existing protocol artifact differs: {path.name}")
    else:
        write(path,obj,lines=lines)


def view(cell):
    return (cell["case_id"],cell["strategy"],cell["requested_K"])


def overlay(root):
    source=read(root/"materials/index.json")["works"]
    patch=read(root/"amendment/corrected-materials.json")["works"]
    findings=read(root/"materials/encoding-audit.json")["changed"]
    if set(patch)!=AUTHOR_IDS or set(findings)!=AUTHOR_IDS:
        raise ValueError("Changed works do not match the preregistered byline defect")
    for ident,new in patch.items():
        old=source[ident]
        fields=findings[ident]["fields"]
        if (new.keys()!=old.keys() or {k for k in old if old[k]!=new[k]}!={"authors"}
                or set(fields)!={"authors"} or fields["authors"]!={"original":old["authors"],"utf8":new["authors"]}
                or new["metadata_sha256"]!=findings[ident]["metadata_sha256"]):
            raise ValueError("Correction must change only the byline attached to the same source bytes")
    return {**source,**patch}


async def prepare(root):
    directory=root/"amendment"
    old=read(root/"manifest.json")
    if hash_data(execution_sources(root))!=old["source_hash"]:
        raise RuntimeError("Original executable, protocol or material bytes changed")
    material=overlay(root)
    pools=read(root/"freeze/pools.json")
    if (directory/"v1-cells.jsonl").exists():
        cells=rows(directory/"v1-cells.jsonl")
    else:
        cells=rows(root/"cells.jsonl")
    if {view(c) for c in cells if set(c["selected_ids"])&AUTHOR_IDS}!=VIEWS:
        raise ValueError("Unexpected changed candidate prefix")
    affected=[c for c in cells if view(c) in VIEWS]
    if len(cells)!=48 or len(affected)!=6 or Counter(view(c) for c in affected)!=Counter({v:2 for v in VIEWS}):
        raise RuntimeError("Expected exactly three affected paired inputs")
    protocol={"amendment":NAME, "previous_source_hash":old["source_hash"],
        "changed_field":"authors", "material_overlay_sha256":file_sha(directory/"corrected-materials.json"),
        "input_order":"original frozen order, repeat 1 then repeat 2",
        "nominal_cells":6,"unaffected_nominal_cells":42,
        "eligibility":"All and only prefixes containing a byline corrected from the immutable source metadata.",
        "superseded":"Retain both original ViT K16 repeat-1 pilots. Skip all four other affected v1 assignments before dispatch.",
        "cost_guard":"Use the same cumulative ledger and ceiling. For N outstanding corrected slots, require previous total plus N × 1.25 × largest completed comparable K16 attempt to fit both reservation and estimated-charge ceilings. Recheck before every physical attempt; unknown charges retain their reservation.",
        "retry_policy_sha256":file_sha(root/"technical-recovery-policy.json"),
        "controller_sha256":file_sha(Path(__file__)),
        "replacement":"A terminal corrected run replaces exactly one nominal assignment. Preserve original mappings, all attempts, technical outcomes and shared costs."}
    keep(directory/"protocol.json",protocol)
    checks={}
    proposed=[]
    for cell in affected:
        case,arm,k=view(cell)
        label=f"{case}:{arm}:{k}"
        if label not in checks:
            pool=pools[case][arm]
            original=old["verification"][label]["observation"]
            verified=await downstream.verify(pool,cell["selected_ids"],material,cell["summary_input_date"])
            if (original["observed_works"]!=verified["observed_works"]
                or original["candidate_menu_sha256"]!=verified["candidate_menu_sha256"]
                or original["executable_sha256"]!=verified["executable_sha256"]
                or original["projected_discovery_sha256"]==verified["projected_discovery_sha256"]):
                raise RuntimeError("Amended view did not isolate the intended metadata change")
            checks[label]={"original_fingerprint":old["verification"][label]["fingerprint"],
                "corrected_fingerprint":hash_data({"amendment":hash_data(protocol),"view":verified["fingerprint"],
                                                   "base":old["source_hash"],"case":case,"strategy":arm}),
                "corrected_observation":verified,
                "changed_arxiv_ids":sorted(set(cell["selected_ids"])&AUTHOR_IDS)}
        fp=checks[label]["corrected_fingerprint"]
        key=f"{case}-{arm}-v2-{fp[:12]}-r{cell['downstream_repeat']}"
        proposed.append({**{k:cell[k] for k in CONTROLLED_KEYS}, "amendment":NAME,
            "input_fingerprint":fp,"physical_run_id":key,"planned_physical_run_id":key,"physical_attempt":1})
    keep(directory/"verification.json",checks)
    keep(directory/"proposed-cells.jsonl",proposed,lines=True)
    return proposed,material


def capture_baseline(root):
    """Snapshot only after v1 execution relinquishes its lock and all unaffected runs are terminal."""
    directory=root/"amendment"
    existing=directory/"v1-cells.jsonl"
    cells=rows(existing if existing.exists() else root/"cells.jsonl")
    if len(cells)!=48 or any(row.get("amendment")==NAME for row in cells):
        raise ValueError("A complete pre-amendment v1 mapping is required")
    outcomes=recover_rows(root)
    if any(r["status"]=="started" for r in outcomes.values()):
        raise RuntimeError("An open physical execution must be reconciled before resuming")
    unaffected={c["physical_run_id"] for c in cells if view(c) not in VIEWS}
    if len(unaffected)!=24 or not all(outcomes.get(k,{}).get("status") in TERMINAL for k in unaffected):
        raise RuntimeError("Twenty-four distinct unaffected v1 inputs must reach terminal state first")
    notices=[]
    for c in cells:
        if view(c) not in VIEWS:
            continue
        run=outcomes.get(c["physical_run_id"])
        pilot=(c["case_id"]=="dev-01" and c["downstream_repeat"]==1)
        if (pilot and (not run or run["status"]!="completed")) or (not pilot and run is not None):
            raise RuntimeError("Unexpected physical dispatch of an original affected assignment")
        notices.append({"nominal_cell_id":c["nominal_cell_id"],"original_planned_id":c["physical_run_id"],
            "superseded_physical_run_id":c["physical_run_id"] if run else None,
            "status":"completed_original_pilot" if run else "not_dispatched_superseded_before_start"})
    keep(existing,cells,lines=True)
    keep(directory/"v1-disposition.jsonl",notices,lines=True)
    return {c["nominal_cell_id"]:c for c in cells},outcomes


def budget_check(root,remaining):
    current=budget.initialize(root)
    calls=budget.load_rows(root)
    outcomes=rows(root/"runs.jsonl")
    comparable=[r for r in outcomes if view(r) in VIEWS and r["status"]=="completed"]
    if not comparable:
        raise ValueError("No completed K16 source run for cost calibration")
    amounts=[]
    for r in comparable:
        subset=[c for c in calls if c["physical_run_id"]==r["physical_run_id"]]
        measure=budget.measures(subset)
        if not measure["dispatched"]:
            raise RuntimeError("Completed historical cost sample has no dispatched model calls")
        amounts.append(measure)
    paid=budget.measures(calls)
    dec=lambda v:Decimal(str(v))
    extra_res=remaining*Decimal("1.25")*max(dec(m["reserved_charge"]) for m in amounts)
    extra_usage=remaining*Decimal("1.25")*max(dec(m["known_charge"])+dec(m["unknown_charge_reserve"]) for m in amounts)
    cap=dec(current["active_reservation_cap"])
    expected_res=dec(paid["reserved_charge"])+extra_res
    expected_usage=dec(paid["known_charge"])+dec(paid["unknown_charge_reserve"])+extra_usage
    return {"checked_at":now(),"outstanding":remaining,"prior_totals":paid,"sample_size":len(amounts),
            "active_cap_rmb":str(cap),"projected_cumulative_reservation_rmb":str(expected_res),
            "projected_cumulative_usage_plus_unknown_rmb":str(expected_usage),
            "allowed":max(expected_res,expected_usage)<=cap}


def retryable(root,outcome):
    if outcome.get("status")!="provider_failure" or outcome.get("stop_reason")!="model.transport":
        return False
    data=root/outcome["raw_dir"]/"research-result.json"
    if not data.is_file():
        return False
    signal=" ".join(read(data).get("warnings",[])).lower()
    policy=read(root/"technical-recovery-policy.json")
    if not any(s.lower() in signal for s in policy["transport_signals"]):
        return False
    calls=budget.load_rows(root)
    return any(c["physical_run_id"]==outcome["physical_run_id"] and c["transport_invoked"]
               and c["status"]=="failed" for c in calls)


def binding(root,cell,v1,chosen,reason):
    # Rewrite one cell atomically and rebuild the correspondence table; either side is resumable.
    directory=root/"amendment"
    cells=rows(root/"cells.jsonl")
    old=v1[cell["nominal_cell_id"]]
    terminal=chosen["status"]
    new={**cell,"physical_run_id":chosen["physical_run_id"],"physical_attempt":chosen["physical_attempt"],
         "supersedes_v1_assignment":old["physical_run_id"]}
    idx=next(i for i,r in enumerate(cells) if r["nominal_cell_id"]==new["nominal_cell_id"])
    if cells[idx] not in (old,new):
        raise ValueError("Unexpected competing nominal cell mapping")
    cells[idx]=new
    write(root/"cells.jsonl",cells,lines=True)
    path=directory/"bindings.jsonl"
    bindings={r["nominal_cell_id"]:r for r in rows(path)}
    disposition=next(r for r in rows(directory/"v1-disposition.jsonl") if r["nominal_cell_id"]==new["nominal_cell_id"])
    record={**disposition,"nominal_cell_id":cell["nominal_cell_id"],"corrected_physical_run_id":chosen["physical_run_id"],
        "original_fingerprint":old["input_fingerprint"],"corrected_fingerprint":cell["input_fingerprint"],
        "corrected_terminal_status":terminal,"reason":reason}
    if bindings.get(record["nominal_cell_id"],record)!=record:
        raise ValueError("Existing amendment binding mutated")
    bindings[record["nominal_cell_id"]]=record
    write(path,list(bindings.values()),lines=True)


async def dispatch(root):
    proposed,materials=await prepare(root)
    original,outcomes=capture_baseline(root)
    directory=root/"amendment"
    obs={r["nominal_cell_id"]:r for r in rows(directory/"v1-disposition.jsonl")}
    pools=read(root/"freeze/pools.json")
    credentials()
    policy=read(root/"technical-recovery-policy.json")
    for position,cell in enumerate(proposed):
        planned=cell["planned_physical_run_id"]
        for attempt in range(1,policy["max_attempts_per_input"]+1):
            key=planned if attempt==1 else f"{planned}-t{attempt}"
            run=outcomes.get(key)
            if run is None:
                decision=budget_check(root,len(proposed)-position)
                append(directory/"reserve-checks.jsonl",decision)
                if not (directory/"preflight.json").exists():
                    write(directory/"preflight.json",decision)
                if not decision["allowed"]:
                    write(directory/"status.json",{"status":"blocked_by_existing_budget",
                        "remaining_cells":[r["nominal_cell_id"] for r in proposed[position:]],"projection":decision})
                    return 2
                raw=root/"raw"/key
                raw.mkdir(parents=True,exist_ok=False)
                run={**cell,"physical_run_id":key,"physical_attempt":attempt,"raw_dir":str(raw.relative_to(root)),
                    "nominal_cell_ids":[cell["nominal_cell_id"]],"started_at":now(),"status":"started",
                    "supersedes_physical_run_id":obs[cell["nominal_cell_id"]]["superseded_physical_run_id"]}
                write(raw/"start.json",run)
                record_run(root,run)
                start=time.monotonic()
                print("starting corrected",key,flush=True)
                try:
                    with budget.run_budget(root,key,run["nominal_cell_ids"],cell["downstream_repeat"]):
                        result=await downstream.execute(pools[cell["case_id"]][cell["strategy"]],
                            cell["selected_ids"],materials,raw,cell["summary_input_date"])
                    if result.get("status") not in TERMINAL:
                        raise RuntimeError("Missing formal terminal status")
                    run.update(result)
                except Exception as exc:
                    run.update(status="execution_error",stop_reason=f"{type(exc).__name__}: {str(exc)[:600]}")
                run.update(ended_at=now(),elapsed_seconds=round(time.monotonic()-start,3))
                write(raw/"outcome.json",run)
                record_run(root,run)
                outcomes[key]=run
                print("finished corrected",key,run["status"],flush=True)
            if run["status"] not in TERMINAL:
                raise RuntimeError("Unclosed physical run must be reconciled manually")
            if attempt<policy["max_attempts_per_input"] and retryable(root,run):
                next_id=f"{planned}-t{attempt+1}"
                if not any(r["failed_physical_run_id"]==key for r in rows(root/"recovery.jsonl")):
                    append(root/"recovery.jsonl",{"failed_physical_run_id":key,"next_physical_run_id":next_id,
                         "amendment":NAME,"input_fingerprint":cell["input_fingerprint"],"physical_attempt":attempt+1,
                         "reason":"recorded transient TLS failure","recorded_at":now(),"policy_sha256":hash_data(policy)})
                continue
            binding(root,cell,original,run,"pre-specified UTF-8 author repair")
            break
    return verify_final(root)


def verify_final(root):
    directory=root/"amendment"
    v1=rows(directory/"v1-cells.jsonl")
    proposed={r["nominal_cell_id"]:r for r in rows(directory/"proposed-cells.jsonl")}
    bindings={r["nominal_cell_id"]:r for r in rows(directory/"bindings.jsonl")}
    current=rows(root/"cells.jsonl")
    outcomes={r["physical_run_id"]:r for r in rows(root/"runs.jsonl")}
    if len(v1)!=48 or len(current)!=48 or len(proposed)!=6 or set(bindings)!=set(proposed):
        raise ValueError("Incomplete corrected matrix")
    for old,new in zip(v1,current):
        ident=old["nominal_cell_id"]
        if ident not in proposed:
            if old!=new:
                raise ValueError("Unaffected cell mapping changed")
            continue
        binding_row=bindings[ident]
        if (any(old[k]!=new[k] for k in CONTROLLED_KEYS) or new["input_fingerprint"]!=proposed[ident]["input_fingerprint"]
                or new["physical_run_id"]!=binding_row["corrected_physical_run_id"]
                or outcomes[new["physical_run_id"]]["status"]!=binding_row["corrected_terminal_status"]):
            raise ValueError("Corrected cell and terminal result disagree")
    write(directory/"status.json",{"status":"all_corrected_inputs_terminal","nominal":48,
        "unchanged_nominal":42,"rebound_nominal":6,"original_affected_runs":2,"undispatched_originals":4,
        "corrected_statuses":dict(Counter(r["corrected_terminal_status"] for r in bindings.values()))})
    return 0


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("command",choices=["prepare","run","verify-final"])
    parser.add_argument("--root",type=Path,default=ROOT)
    opt=parser.parse_args()
    if opt.command=="prepare":
        cells,_=asyncio.run(prepare(opt.root))
        print(f"{len(cells)} corrected assignments prepared; no model requests")
    else:
        with locked():
            rc=asyncio.run(dispatch(opt.root)) if opt.command=="run" else verify_final(opt.root)
        sys.exit(rc)
