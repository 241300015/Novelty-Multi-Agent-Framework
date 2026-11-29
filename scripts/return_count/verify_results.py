"""Read-only final verification of published return-count data, including technical replacements.

Run from any checkout with Python 3.10+. Writes only the independent verification summary.
"""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
from decimal import Decimal
import gzip
import hashlib
import json
from pathlib import Path


DEFAULT = Path(__file__).resolve().parents[2] / "docs/experiments/retrieval-return-count"
TOKEN_FIELDS = ("input_tokens", "output_tokens", "cached_input_tokens", "cache_write_input_tokens", "reasoning_tokens")
ACCEPTED = {"supported_full", "supported_component"}


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def records(path):
    if not path.is_file():
        return []
    opener = gzip.open if path.suffix == ".gz" else open
    with opener(path, "rt", encoding="utf8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def table(path):
    with path.open(encoding="utf8", newline="") as stream:
        return list(csv.DictReader(stream))


def hfile(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical_hash(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def money(value):
    return Decimal(str(value))


def require(ok, problem):
    if not ok:
        raise ValueError(problem)


def unique(rows, key):
    items = {r[key]:r for r in rows}
    require(len(items) == len(rows), "Duplicate key " + key)
    return items


def group(rows, field):
    items = defaultdict(list)
    for r in rows:
        items[r[field]].append(r)
    return items


def reviewer_observations(tree):
    if isinstance(tree,dict):
        required={"read_id","work_id","artifact_id","artifact_hash","char_start","char_end","text_sha256"}
        if required.issubset(tree):
            yield tree
        for v in tree.values():
            yield from reviewer_observations(v)
    elif isinstance(tree,list):
        for v in tree:
            yield from reviewer_observations(v)


def metrics(calls):
    dispatched = [x for x in calls if x["transport_invoked"]]
    known = [money(x["usage_estimated_charge"]) for x in dispatched if x["usage_estimated_charge"] is not None]
    counts = dict(calls_dispatched=len(dispatched), calls_prevented=len(calls)-len(dispatched),
                  retries=sum(bool(x["retry_of"]) for x in dispatched),
                  known_charge_rmb=sum(known,Decimal(0)), unpriced_calls=len(dispatched)-len(known),
                  reserved_rmb=sum((money(x["reserved_charge"]) for x in calls),Decimal(0)))
    for k in TOKEN_FIELDS:
        vals=[x[k] for x in dispatched if x[k] is not None]
        counts[k+"_known"] = sum(vals) if vals or not dispatched else None
        counts[k+"_unreported_calls"]=len(dispatched)-len(vals)
    return counts


def match_costs(row, expected, context):
    for key, value in expected.items():
        actual = row[key]
        if value is None:
            require(not actual, f"{context}/{key}: unknown became {actual}")
        else:
            require(actual != "" and money(actual)==value, f"{context}/{key}: {actual!r} vs {value!r}")


def check_calls(root, calls, ownership, protocol):
    preflight=read(root/"channel-preflight.json")["pricing"]
    published=protocol["prices_usd_per_million"]
    for tier,reference in [("default",preflight),("long",preflight["long_context"])]:
        for column,key in (("input","uncached_input"),("output","output"),("read","cached_input"),("write","cache_write_input")):
            require(money(published[tier][column])==money(reference[key]),"Rate differs from public price snapshot")
    require(preflight["long_context"]["input_tokens_strictly_above"]==272000 and
            money(protocol["usd_to_rmb"])==money("7.2"),"Long context tier or frozen exchange unit changed")
    table_hash = protocol["pricing_hash"]
    rates = protocol["prices_usd_per_million"]
    fors = set()
    for index, row in enumerate(calls.values()):
        cid, rid = row["call_id"], row["physical_run_id"]
        standard = row["service_tier"] in (None,"default","standard")
        require(rid in ownership and set(row["nominal_cell_ids"])==ownership[rid], f"{cid} cell mapping")
        require(row["actual_bill"] is None and row["pricing_hash"]==table_hash, f"{cid} fee provenance")
        require(row["model"]=="gpt-6-luna" and row["requested_service_tier"]=="default",
                f"{cid} deployment")
        require(not row["retry_of"] or (row["retry_of"] in calls and
            calls[row["retry_of"]]["physical_run_id"]==rid and row["retry_of"]!=cid), f"{cid} retry ancestry")
        usage = row["raw_usage"] or {}
        inputs=usage.get("prompt_tokens_details") or usage.get("input_tokens_details") or {}
        outputs=usage.get("completion_tokens_details") or usage.get("output_tokens_details") or {}
        tokens=[usage.get("prompt_tokens",usage.get("input_tokens")),usage.get("completion_tokens",usage.get("output_tokens")),
                inputs.get("cached_tokens"),inputs.get("cache_write_tokens"),outputs.get("reasoning_tokens")]
        require([row.get(k) for k in TOKEN_FIELDS]==tokens, f"{cid} exposed token counters differ from raw response")
        if row["transport_invoked"]:
            require(row["request_archive"] and money(row["reserved_charge"])>0, f"{cid} missing reservation")
        total_in,total_out,rd,wr,_=tokens
        if total_in is None or total_out is None or not standard:
            require(row["usage_estimated_charge"] is None,f"{cid} unpriced usage carries charge")
        else:
            rate=rates["long" if total_in>272000 else "default"]
            cached=min(rd or 0,total_in)
            write=min(wr or 0,total_in-cached)
            usd=(money(rate["input"])*(total_in-cached-write)+money(rate["read"])*cached+
                 money(rate["write"])*write+money(rate["output"])*total_out)/1_000_000
            charge=(usd*money(protocol["usd_to_rmb"])).quantize(Decimal(".00000001"))
            require(row["usage_estimated_charge"] is not None and money(row["usage_estimated_charge"])==charge,
                    f"{cid} expected RMB {charge}, got {row['usage_estimated_charge']}")
        fors.add(row["phase"])
    sums=metrics(list(calls.values()))
    budget_limit=money(protocol["active_reservation_cap"])
    require(sums["reserved_rmb"]<=budget_limit,"Reservations exceed active protocol ceiling")
    if protocol["user_cap"]!="absent":
        require(sums["reserved_rmb"]<=money(protocol["user_cap"]),"Reservations exceed user cap")
    return sums,sorted(fors)


def verify(root, partial):
    planned=records(root/"cells.jsonl")
    cells=unique(planned,"nominal_cell_id")
    manifest=read(root/"manifest.json")
    budget=read(root/"budget_protocol.json")
    pools=read(root/"freeze/pools.json")
    material=read(root/"materials/index.json")["works"]
    parsed=read(root/"materials/reader-verification.json")
    require(material.keys()==parsed.keys(),"A frozen original is missing its material verification")
    for work,row in material.items():
        if row["body_status"]=="available":
            require(row["version"]=="v1" and min(row["cutoffs"].values())>=row["body_date"] and
                    parsed[work]["raw_sha256"]==row["sha256"],"Wrong original for "+work)
        else:
            require(row["sha256"] is None and row["body_date"] is None and
                    parsed[work]["status"]=="no_eligible_original","Unavailable original was counted as readable: "+work)
    runs=unique(records(root/"runs.jsonl"),"physical_run_id")
    calls=unique(records(root/"calls.jsonl"),"call_id")
    per_run=group(calls.values(),"physical_run_id")
    recovery=records(root/"recovery.jsonl")
    original, active, aliases, views = set(),set(),defaultdict(set),{}
    require(len(cells)==48 and len(pools)==4,"Matrix count")
    amendment = root/"amendment"
    proposals=unique(records(amendment/"proposed-cells.jsonl"),"nominal_cell_id")
    stored_cells=cells
    old_list=records(amendment/"v1-cells.jsonl")
    v1=unique(old_list,"nominal_cell_id") if old_list else cells
    expected_unamended = set(v1)
    amended_bases={}
    if (amendment/"corrected-materials.json").is_file():
        corrected=read(amendment/"corrected-materials.json")["works"]
        require(set(corrected)=={"1310.8211","1902.11274","1905.02793","2005.12991"},"Amendment scope")
        for ident,revised in corrected.items():
            previous=material[ident]
            require(previous.keys()==revised.keys() and {k for k in revised if revised[k]!=previous[k]}=={"authors"},
                    "Amendment includes changes beyond author byline")
            require([a.encode("latin1").decode("utf8") for a in previous["authors"]]==revised["authors"],
                    "Amendment does not reverse historical byte decoding")
        expected_amended={c["nominal_cell_id"] for c in v1.values() if set(c["selected_ids"])&corrected.keys()}
        require(len(expected_amended)==6 and all(v1[k]["requested_K"]==16 for k in expected_amended),
                "Affected materials do not determine exactly six previously frozen cells")
        if proposals:
            require(set(proposals)==expected_amended,"Amendment changed the wrong cells")
            expected_unamended-=set(proposals)
            for n in expected_unamended:
                require(cells[n]==v1[n],"Unrelated nominal binding changed")
    # Bind original physical attempts exclusively to the original execution manifest.
    for row in v1.values():
        case,strategy,k,repeat=[row[key] for key in ("case_id","strategy","requested_K","downstream_repeat")]
        require(strategy in ("A","FB4") and k in (4,8,16) and repeat in (1,2), "Unexpected factor")
        require(row["nominal_cell_id"]==f"{case}-{strategy}-k{k}-r{repeat}", "Invalid nominal ID")
        frozen=manifest["verification"][f"{case}:{strategy}:{k}"]
        fp=frozen["fingerprint"]
        base=f"{case}-{strategy}-{fp[:12]}-r{repeat}"
        prefix=pools[case][strategy]["ranked"][:k]
        require(row["selected_ids"]==prefix and row["actual_n"]==len(prefix)
                and row["input_fingerprint"]==fp and row["planner_rep"]==1, "Historical view changed")
        require(row.get("planned_physical_run_id",base)==base,"Wrong original physical run")
        require(frozen["observation"]["observed_works"]==prefix,"Formal discovery changed")
        aliases[base].add(row["nominal_cell_id"])
        original.add(base)
        views[base] = (case,strategy,repeat,fp,prefix)
    require(len(original)==30 and manifest["physical_count"]==30,"Duplicate original physical input")
    for cid, revised in proposals.items():
        old=v1[cid]
        for key in ("selected_ids","actual_n","nominal_cell_id","case_id","strategy","downstream_repeat","requested_K","summary_input_date"):
            require(revised[key]==old[key],"Corrected byline changed "+key)
        case,strategy,repeat,fp=revised["case_id"],revised["strategy"],revised["downstream_repeat"],revised["input_fingerprint"]
        label=f"{case}:{strategy}:{revised['requested_K']}"
        spec=read(amendment/"protocol.json")
        verification=read(amendment/"verification.json")[label]
        orig=manifest["verification"][label]["observation"]
        updated=verification["corrected_observation"]
        require(set(verification["changed_arxiv_ids"])==set(old["selected_ids"])&corrected.keys(), "Incorrect amended byline list")
        require(orig["observed_works"]==updated["observed_works"] and orig["candidate_menu_sha256"]==updated["candidate_menu_sha256"]
                and orig["executable_sha256"]==updated["executable_sha256"] and
                orig["projected_discovery_sha256"]!=updated["projected_discovery_sha256"], "Byline substitution altered other model-visible boundaries")
        require(verification["original_fingerprint"]==old["input_fingerprint"] and fp==verification["corrected_fingerprint"]
                and fp==canonical_hash({"amendment":canonical_hash(spec),"view":updated["fingerprint"],
                "base":manifest["source_hash"],"case":case,"strategy":strategy}), "Corrected fingerprint mismatch")
        ref=f"{case}-{strategy}-v2-{fp[:12]}-r{repeat}"
        require(revised["physical_run_id"]==ref and fp!=old["input_fingerprint"],"Corrected input lacks fresh fingerprint")
        amended_bases[cid]=ref
        aliases[ref].add(cid)
        views[ref]=(case,strategy,repeat,fp,revised["selected_ids"])
    latest={base:base for base in views}
    base_of_id=dict(latest)
    for item in recovery:
        before,after=item["failed_physical_run_id"],item["next_physical_run_id"]
        require(before in base_of_id and after not in base_of_id,"Recovery edge missing parent or duplicated")
        base=base_of_id[before]
        require(latest[base]==before and runs[before]["status"] in {"provider_failure","execution_error"}
                and views[base][3]==item["input_fingerprint"],"Recovery altered inputs or replaced a successful run")
        require(bool(per_run[before]) and len(per_run[before])==item.get("failed_attempt_calls",len(per_run[before])) and after==base+"-t"+str(item["physical_attempt"]),
                "Unaccounted previous calls or wrongly numbered recovery")
        digest=hashlib.sha256(json.dumps(read(root/"technical-recovery-policy.json"),ensure_ascii=False,
                                        sort_keys=True,separators=(",",":")).encode()).hexdigest()
        require(item["policy_sha256"]==digest,"Recovery policy changed")
        latest[base]=after
        base_of_id[after]=base
    restored=amendment/"restored1"
    restored_bindings=unique(records(restored/"bindings.jsonl"),"nominal_cell_id")
    if (restored/"protocol.json").is_file():
        episode=read(restored/"protocol.json")
        probes=records(restored/"probes.jsonl")
        probe_times=sorted(datetime.fromisoformat(p["ended_at"]) for p in probes if
            p["http_status"]==200 and p["returned_id"]=="gpt-6-luna" and p["client"]=="urllib.request"
            and p["method"]=="GET" and p["url"]=="https://api.openai.com/v1/models/gpt-6-luna")
        require(len(probe_times)>=2 and (probe_times[-1]-probe_times[0]).total_seconds()>=30,
                "Confirmed endpoint recovery is missing")
        require(episode["max_additional_runs"]==6 and set(episode["applies_to"])==set(proposals)
                and episode["probes_sha256"]==hfile(restored/"probes.jsonl") and
                episode["prior_cells_sha256"]==hfile(restored/"outage-cells.jsonl"), "Recovery episode provenance")
        outage=unique(records(restored/"outage-cells.jsonl"),"nominal_cell_id")
        prebind=unique(records(restored/"outage-bindings.jsonl"),"nominal_cell_id")
        require(set(prebind)==set(proposals) and set(outage)==set(v1),"Incomplete outage snapshot")
        for cid,base in amended_bases.items():
            failed=latest[base]
            fourth=base+"-restored1"
            require(outage[cid]["physical_run_id"]==prebind[cid]["corrected_physical_run_id"]==failed
                    and failed==base+"-t3", "Recovery must follow three documented failures")
            history=[base,base+"-t2",failed]
            for attempt in history:
                cs=per_run.get(attempt,[])
                failed_calls=[c for c in cs if c["transport_invoked"] and c["status"]=="failed"
                              and c["usage_estimated_charge"] is None and not c["response_id"]]
                require(runs[attempt]["status"]=="provider_failure" and failed_calls,
                        "Missing failed dispatch within TLS-interrupted attempt")
            base_of_id[fourth]=base
            if fourth in runs:
                fresh=runs[fourth]
                require(fresh["input_fingerprint"]==views[base][3] and fresh["physical_attempt"]==4
                        and fresh["restored_from"]==failed, "Recovered input identity changed")
                if per_run.get(fourth):
                    first=min(per_run[fourth],key=lambda x:x["started_at"])
                    require(all(per_run[p][0]["request_hash"]==first["request_hash"] for p in history),
                            "Recovered first wire payload differs from outage attempts")
            if cid in restored_bindings:
                binding=restored_bindings[cid]
                require(binding["corrected_physical_run_id"]==fourth and binding["restored_from"]==failed and
                        binding["corrected_terminal_status"]==runs[fourth]["status"],"Recovered terminal binding mismatch")
                latest[base]=fourth
        require(set(restored_bindings)<=set(proposals),"Restoration targeted additional inputs")
    cells={}
    for cid,saved in stored_cells.items():
        prior=v1[cid]
        prev=prior.get("planned_physical_run_id",prior["physical_run_id"])
        if cid in proposals:
            base=amended_bases[cid]
            require(saved["physical_run_id"] in {latest[prev],latest[base]}, "Unexpected byline binding")
            # Keep pending amendments visible without treating the old run as a corrected result.
            cells[cid]=dict(proposals[cid],physical_run_id=latest[base])
        else:
            require(saved["physical_run_id"]==latest[prev],"Active mapping does not agree with retry journal")
            cells[cid]=saved
    if proposals:
        rebound=unique(records(amendment/"bindings.jsonl"),"nominal_cell_id")
        disposition=unique(records(amendment/"v1-disposition.jsonl"),"nominal_cell_id")
        if disposition:
            require(set(disposition)==set(proposals),"Incomplete pre-correction attempt dispositions")
            require(Counter(x["status"] for x in disposition.values())=={"completed_original_pilot":2,
                    "not_dispatched_superseded_before_start":4},"Original corrected slots counted twice")
            for cid,rec in disposition.items():
                prev=v1[cid]["physical_run_id"]
                require(rec["original_planned_id"]==prev,"Wrong superseded assignment")
                if rec["status"]=="completed_original_pilot":
                    require(rec["superseded_physical_run_id"]==prev and runs[prev]["status"]=="completed","Missing original pilot")
                else:
                    require(rec["superseded_physical_run_id"] is None and prev not in runs and not per_run.get(prev),
                            "Undispatched original has a charge")
        for cid,record in rebound.items():
            require(cid in proposals and record["corrected_fingerprint"]==proposals[cid]["input_fingerprint"] and
                    record["original_fingerprint"]==v1[cid]["input_fingerprint"], "Byline mapping lacks provenance")
            rid=record["corrected_physical_run_id"]
            require(rid in runs and cells[cid]["physical_run_id"]==rid and stored_cells[cid]["physical_run_id"]==rid and
                    record["corrected_terminal_status"]==runs[rid]["status"] and
                    stored_cells[cid]["supersedes_v1_assignment"]==v1[cid]["physical_run_id"],"Byline rebound lacks terminal evidence")
        if not partial and set(rebound)!=set(proposals):
            state=read(amendment/"status.json")
            require("budget" in str(state.get("status","")), "Unexplained outstanding byline assignments")
    active={row["physical_run_id"] for row in cells.values()}
    require(len(active)==30,"Fewer than 30 independent physical inputs after amendments")
    ownership={pid:aliases[base] for pid,base in base_of_id.items()}
    for cid,c in cells.items():
        require(cid in ownership[c["physical_run_id"]],"Alias maps to another frozen input")
    for rid,r in runs.items():
        require(rid in ownership and ownership[rid]==set(r["nominal_cell_ids"])
                and r["input_fingerprint"]==views[base_of_id[rid]][3], f"{rid} input/alias drift")
    require(set(per_run).issubset(runs), "Unowned real calls")
    sums,stages=check_calls(root,calls,ownership,budget)
    cal=budget.get("calibration")
    if cal:
        pilots=cal["pilot"]
        require(len(pilots)==6 and cal["margin"]==1.25, "Pilot calibration basis")
        for pid,saved in pilots.items():
            seen=metrics(per_run[pid])
            require(runs[pid]["status"]=="completed" and money(saved["known_charge"])==seen["known_charge_rmb"] and
                    money(saved["reserved_charge"])==seen["reserved_rmb"] and saved["dispatched"]==seen["calls_dispatched"],
                    "Pilot run changed after calibration: "+pid)
        n=cal["remaining_runs"]
        past=cal["prior_actual"]
        predicted_reserved=(money(past["reserved_charge"])+n*max(money(v["reserved_charge"]) for v in pilots.values()))*money("1.25")
        predicted_usage=(money(past["known_charge"])+money(past["unknown_charge_reserve"])+n*max(
                    money(v["known_charge"])+money(v["unknown_charge_reserve"]) for v in pilots.values()))*money("1.25")
        require(predicted_reserved==money(cal["predicted_total_reservations_rmb"]) and
                predicted_usage==money(cal["predicted_total_usage_rmb"]),"Calibration projections cannot be reproduced")
    checks_lagging=[]
    def derived(condition,detail):
        if condition:return
        if partial:checks_lagging.append(detail)
        else:raise ValueError(detail)
    def source_dir(rid):
        public = root/"traces/runs"/rid
        private = root/"raw"/rid
        return private if partial and (private/"research-result.json").is_file() else public
    # Each raw record and read belongs to this candidate scope. Both namespaces use production Work IDs.
    evidence=group(records(root/"evidence-audit.jsonl"),"physical_run_id")
    claim_totals=read(root/"evaluation/audit-completeness.json")
    decision_values={"supported_full","supported_component","qualified_uncertainty","accurate_nonfeature",
                     "unsupported","contradiction","unknown"}
    for rid,audit in claim_totals.items():
        derived(audit["required"]==audit["checked"],"undecided point/card claims: "+rid)
    derived(all(claim["audit_status"] in decision_values for rows in evidence.values() for claim in rows),
            "pending/unrecognized per-claim assessment")
    loss=group(records(root/"evaluation/loss-audit.jsonl"),"physical_run_id")
    support=group(records(root/"evaluation/support.jsonl"),"case_id")
    rows_csv=unique(table(root/"results.csv"),"nominal_cell_id")
    physical=unique(table(root/"physical-attempts.csv"),"physical_run_id")
    phases=unique(table(root/"usage-by-phase.csv"),"phase")
    require(set(rows_csv)==set(cells),"Missing nominal CSV rows")
    terminal={rid for rid,r in runs.items() if r["status"]!="started"}
    trace_index=read(root/"traces/index.json")
    derived(set(trace_index["physical_run_ids"])==terminal,"public terminal trace export pending")
    derived(set(physical)==set(runs),"physical-attempts export pending")
    work_read_rows=0
    positives=0
    for rid, r in runs.items():
        case, strategy, repeat, fp, selected = views[base_of_id[rid]]
        permitted = {pools[case][strategy]["works"][w]["work_id"]:w for w in selected}
        out=source_dir(rid)
        if r["status"]=="started":continue
        if (out/"outcome.json").is_file():
            finalized=read(out/"outcome.json")
            require((finalized["status"],finalized["input_fingerprint"])==(r["status"],fp),rid+" final outcome")
        else:
            derived(False,"terminal outcome pending: "+rid)
        if (out/"research-result.json").is_file():
            research=read(out/"research-result.json")
            for field in ("read_results","evidence","candidate_audit"):
                for item in research[field]:
                    require(item["work_id"] in permitted, f"{rid}/{field}: work outside K")
                    if field=="read_results":
                        require(item["char_end"]>=item["char_start"],rid+" invalid read range")
                        work_read_rows+=1
            for bundle in research["research_bundles"]:
                require(all(w["work_id"] in permitted for w in bundle["works"]),rid+" discovery exceeded K")
                require(all(a["work_id"] in permitted for a in bundle["artifacts"]),rid+" artifact escaped K")
            positive_sample={s["work_id"] for s in support[case] if s["audited"] and s["grade"] in {"submechanism","full_support"}}
            matches=loss[rid]
            derived({s["work_id"] for s in matches}==positive_sample,"omission assessment pending: "+rid)
            for s in matches:
                require((s["work_id"] not in selected)==(s["status"]=="outside_prefix"),rid+" omission classification")
        if (out/"adjudication.json").is_file():
            a=read(out/"adjudication.json")["metrics"]
            require(0<=a["reviewer_adopted_cards"]<=a["validator_accepted_cards"]<=a["built_cards"],rid+" invalid phase counts")
            require(all(w in permitted for w in a["reviewer_read_work_ids"]+a["gate_accepted_adopted_work_ids"]),
                    rid+" Reviewer input escaped K")
            adopted={permitted[w] for w in a["gate_accepted_adopted_work_ids"]}
            checked=set()
            for claim in evidence[rid]:
                w=claim.get("work_id")
                if w:require(w in selected,rid+" audited work outside K")
                if claim["adopted"] and w:
                    require(w in adopted,rid+" audit refers to an unadopted work")
                    checked.add(w)
                    if claim["audit_status"] in ACCEPTED:
                        require(claim["locator_verified"] is True,rid+" supported without verified locator")
                        positives+=1
            derived(adopted<=checked,"adopted works awaiting claim adjudication: "+rid)
        if rid in physical:
            row = physical[rid]
            derived((row["selected_in_current_matrix"]=="True")== (rid in active),"physical selection lag: "+rid)
            cost=metrics(per_run[rid])
            if not partial or (r["status"]!="started" and row["status"]==r["status"] and
                               row["calls_dispatched"]==str(cost["calls_dispatched"])):
                match_costs(row,cost,rid)
    for cid,c in cells.items():
        row=rows_csv[cid]
        rid=c["physical_run_id"]
        target=runs.get(rid)
        expected=target["status"] if target else "not_started"
        derived(row["physical_run_id"]==rid and row["status"]==expected,"nominal CSV lag: "+cid)
        if not partial and target:
            match_costs(row,metrics(per_run[rid]),cid)
        if expected=="completed" and row["status"]==expected:
            if row.get("audit_complete")=="True":
                count={e["work_id"] for e in evidence[rid] if e.get("adopted") and e["audit_status"] in ACCEPTED and e["locator_verified"]}
                derived(row.get("valid_works_n")==str(len(count)),"adopted semantic count: "+cid)
        if not partial and not target:
            require(row["valid_works_n"]=="",cid+" unrun cell treated as zero")
    if not partial:
        require(set(stages).issubset(phases),"Missing phase total")
        for phase in stages:
            match_costs(phases[phase],metrics([r for r in calls.values() if r["phase"]==phase]),phase)
        match_costs(phases["ALL"],sums,"ALL (each call_id counted once)")
        require(not any(r["status"]=="started" for r in runs.values()),"Open execution in final delivery")
        require(not any(r["transport_invoked"] and not r["ended_at"] for r in calls.values()),"Open transport")
        coords=records(root/"traces/reader-coordinates.jsonl.gz")
        for item in coords:
            rid=item["physical_run_id"]
            case,strategy,_,_,prefix=views[base_of_id[rid]]
            allowed={pools[case][strategy]["works"][w]["work_id"] for w in prefix}
            require(item["work_id"] in allowed,rid+" public coordinate outside K")
        coord_by_read=defaultdict(list)
        for c in coords:
            coord_by_read[(c["physical_run_id"],c["read_id"])].append(c)
        # Reviewer rereads can have hashed observations instead of an inline text payload.
        # A quote's evidence pointer alone is insufficient for this cross-check.
        for rid in terminal:
            artifact=source_dir(rid)/"adjudication.json"
            if not artifact.exists():continue
            case,strategy,_,_,prefix=views[base_of_id[rid]]
            allowed={pools[case][strategy]["works"][w]["work_id"] for w in prefix}
            for observation in reviewer_observations(read(artifact)):
                require(observation["work_id"] in allowed,rid+" Reviewer recovery outside K")
                coord_by_read[rid,observation["read_id"]].append(observation)
        for rid,claims in evidence.items():
            if rid not in terminal:
                continue
            case,strategy,_,_,prefix=views[base_of_id[rid]]
            for claim in claims:
                if not (claim["adopted"] and claim["audit_status"] in ACCEPTED):
                    continue
                work=pools[case][strategy]["works"][claim["work_id"]]["work_id"]
                verified=[a for a in claim["anchors"] if a["verified"] and a["work_handle"]==work]
                require(bool(verified),rid+" positive claim lacks verifiable in-scope anchor")
                for anchor in verified:
                    by_id=coord_by_read[(rid,anchor["read_id"])]
                    require(anchor["version"]=="v1" and anchor["source_date"]<=pools[case][strategy]["last_day"],
                            rid+" positive anchor date or version mismatch")
                    require(any(c["work_id"]==work and c["artifact_id"]==anchor["artifact_id"] and
                                c["char_start"]<=anchor["char_start"]<anchor["char_end"]<=c["char_end"] for c in by_id),
                            rid+" positive claim is outside its archived read coordinates: "+str(anchor["read_id"]))
    # Count unique selected physical inputs with a conclusive post-gate evidence estimate.
    # For live reports the derived CSV may lag, so only incorporate rows matching the designated attempt.
    assessed={}
    for cid,c in cells.items():
        row=rows_csv[cid]
        rid=c["physical_run_id"]
        if row["physical_run_id"]!=rid or row.get("valid_works_n","")=="":
            continue
        n=int(row["valid_works_n"])
        require(rid not in assessed or assessed[rid]==n,rid+" alias evidence did not match")
        assessed[rid]=n
    semantics={"unique_active_inputs_answered":len(assessed),"unique_active_inputs_pending_or_indeterminate":30-len(assessed),
               "answered_with_at_least_one_supported_work":sum(n>0 for n in assessed.values()),
               "answered_with_zero_supported_works":sum(n==0 for n in assessed.values())}
    status_counts=Counter(runs[r]["status"] if r in runs else "not_started" for r in active)
    recovered_spend=metrics([r for r in calls.values() if r["physical_run_id"] not in active])
    return {"mode":"partial" if partial else "final", "nominal_count":len(cells),"original_physical_inputs":len(original),
            "active_physical_inputs":len(active),"physical_attempts_observed":len(runs),"transport_retry_attempts":len(recovery),"byline_amended_cells":len(proposals),"restored_endpoint_bindings":len(restored_bindings),
            "active_results":dict(sorted(status_counts.items())), "semantic_answers_by_active_input":semantics,
            "confirmed_supported_adopted_claim_occurrences_including_superseded":positives,
            "researcher_read_rows_checked":work_read_rows,"derived_items_awaiting_refresh":len(checks_lagging),
            "waiting_examples":checks_lagging[:5],"dispatched_calls_including_failed":sums["calls_dispatched"],
            "priced_usage_rmb":str(sums["known_charge_rmb"]),"unpriced_calls":sums["unpriced_calls"],
            "reserved_rmb":str(sums["reserved_rmb"]),"unreported_cache_write_calls":sums["cache_write_input_tokens_unreported_calls"],
            "superseded_attempts_dispatched":recovered_spend["calls_dispatched"],
            "superseded_known_rmb":str(recovered_spend["known_charge_rmb"]),"user_cap":budget["user_cap"],
            "material_body_status":dict(Counter(w["body_status"] for w in material.values())),
            "model_calls_dispatched_by_verifier":0,"cell_map_sha256":hfile(root/"cells.jsonl")}


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=DEFAULT)
    parser.add_argument("--partial",action="store_true",help="Verify live ledger; tolerate pending derived archives")
    args=parser.parse_args()
    summary=verify(args.root,args.partial)
    name="partial-pack-verification.json" if args.partial else "final-pack-verification.json"
    (args.root/name).write_bytes((json.dumps(summary,ensure_ascii=False,indent=2)+"\n").encode("utf8"))
    print(json.dumps(summary,ensure_ascii=False))
