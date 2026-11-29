"""Trace sampled support and text actually exposed in each physical run, including no-card outcomes."""
import json
from claim_audit import EXP, HERE, read, rows, read_index, write_rows, physical_cells

def main():
    if not (EXP/"raw").is_dir():
        raise SystemExit("Private raw receipts are required; keeping the published loss audit.")
    support=rows(HERE/"support.jsonl")
    pools=read(EXP/"freeze/pools.json")
    cells=physical_cells()
    out=[]
    for pid,cell in cells.items():
        d=EXP/"raw"/pid
        if not (d/"research-result.json").exists(): continue
        case=cell["case_id"]
        pool=pools[case][cell["strategy"]]
        result=read(d/"research-result.json")
        adj=read(d/"adjudication.json") if (d/"adjudication.json").exists() else {}
        traces=read_index(result,d)
        folded=lambda t:" ".join(t.casefold().split())
        facts={c["work_id"]:c for c in result.get("candidate_audit",[])}
        metrics=adj.get("metrics",{})
        gate=set(metrics.get("gate_accepted_adopted_work_ids",[]))
        for s in support:
            if s["case_id"]!=case or not s["audited"] or s["grade"] not in {"submechanism","full_support"}:
                continue
            wid=s["work_id"]
            allowed=wid in cell["selected_ids"]
            handle=pool["works"].get(wid,{}).get("work_id")
            rr=[r for r in traces.values() if r.get("work_id")==handle and r.get("text")]
            read_roles=sorted({r.get("role","unspecified") for r in rr})
            evidence_hits=[dict(read_id=r["read_id"],role=r.get("role"),independent_locator=p["locator"],
                                anchor=p["quote"]) for p in s["passages"] for r in rr
                                if folded(p["quote"]) in folded(r["text"])]
            built=facts.get(handle,{}).get("card_ids",[])
            if not allowed: status="outside_prefix"
            elif handle in gate:status="adopted_check_claim_audit"
            elif built:status="card_not_in_final_adoption"
            elif not rr:status="allowed_not_read"
            elif evidence_hits:status="independent_passage_read_no_card"
            else:status="work_read_no_card_support_visibility_unconfirmed"
            out.append(dict(physical_run_id=pid,case_id=case,work_id=wid,status=status,read_roles=read_roles,
                historical_body_available=s["body_date"] is not None,
                independent_grade=s["grade"],support_matches=evidence_hits,read_ids=[r["read_id"] for r in rr],
                built_card_ids=built,final_gate_available=bool(adj),researcher_status=result["status"],
                run_status=cell.get("status"),
                researcher_warnings=result["warnings"],reviewer_incomplete_reason=metrics.get("reviewer_incomplete_reason")))
    write_rows(HERE/"loss-audit.jsonl",out)
if __name__=="__main__":
    main()
