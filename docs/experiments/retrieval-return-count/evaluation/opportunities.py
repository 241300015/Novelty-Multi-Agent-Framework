"""Compute descriptive lower bounds on available audited submechanisms per prefix."""
from claim_audit import EXP, HERE, rows
import json

def main():
    labels={(r["case_id"],r["work_id"]):r for r in rows(HERE/"support.jsonl")}
    out=[]
    for c in rows(EXP/"cells.jsonl"):
        if c["downstream_repeat"]!=1: continue
        case=c["case_id"]
        selected=c["selected_ids"]
        vals=[labels[(case,i)] for i in selected]
        positives=[r for r in vals if r["audited"] and r["grade"] in {"submechanism","full_support"}]
        out.append(dict(case_id=case,strategy=c["strategy"],requested_K=c["requested_K"],
                        actual_n=len(vals),audited=sum(r["audited"] for r in vals),
                        confirmed_support=[r["work_id"] for r in positives],
                        unknown_omission_value=[r["work_id"] for r in vals if not r["audited"] or r["grade"]=="unknown"],
                        supported_features=sorted({f for r in positives for f in r["supported_features"]}),
                        partial_features=sorted({f for r in positives for f in r["partial_features"]})))
    (HERE/"opportunities.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__":
    main()
