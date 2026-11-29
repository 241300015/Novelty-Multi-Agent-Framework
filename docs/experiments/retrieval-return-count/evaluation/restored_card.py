"""Trace the post-Validator interrupted Reviewer card separately from adopted evidence."""
import json
from claim_audit import EXP, HERE, read, read_index, verify_evidence

def main():
    pid="sketch-dbh-FB4-v2-cffdf998c39a-r2-restored1"
    raw=EXP/"raw"/pid
    a=read(raw/"adjudication.json")
    r=read(raw/"research-result.json")
    rank_pool=read(EXP/"freeze/pools.json")["sketch-dbh"]["FB4"]
    m=read(EXP/"materials/index.json")["works"]
    vr=read(EXP/"materials/reader-verification.json")
    reads=read_index(r,raw)
    failures=[]
    for row in a["review_card_results"]:
        issue=[i for i in (row.get("review") or {}).get("execution_issues",[]) if i["code"]=="model.transport"]
        if issue: failures.append((row,issue))
    assert len(failures)==1
    row,issues=failures[0]
    c=next(c for c in a["validator_accepted_cards"] if c["card_id"]==row["card_id"])
    e=[i for i in r["evidence"] if i["evidence_id"] in c["evidence_ids"]]
    ids={i["work_id"] for i in e}
    assert len(ids)==1 and c["card_id"] not in a["metrics"]["gate_accepted_adopted_card_ids"]
    wid=next(k for k,w in rank_pool["works"].items() if w["work_id"] in ids)
    anchors=[verify_evidence(i,reads,12,m[wid],vr[wid]) for i in e]
    assert wid=="1902.01543" and all(x["verified"] for x in anchors)
    report={"physical_run_id":pid,"case_id":"sketch-dbh","work_id":wid,"rank":rank_pool["ranked"].index(wid)+1,
            "card_id":c["card_id"],"title":m[wid]["title"],"abstract_url":m[wid]["abstract_url"],
            "version_date":m[wid]["abstract_date"],"validator_accepted":True,
            "review_issues":issues,"reviewer_status":row["review"]["support_status"],
            "reviewer_reason":row["review"]["support_reason"],"gate_adopted":False,
            "source_bindings":[{k:v for k,v in s.items() if k not in {"full_quote","context"}} for s in anchors],
            "source_assessment":"WStream allocates streamed vertices using a window and reports balancing while lowering edge cut. This gives a bounded comparison on online graph partitioning and balancing, not degree-based placement of incoming edges, Count-Min, a heap, or missing-edge recovery.",
            "inference":"Potential additional component-level retained work if review had finished; the counterfactual adoption decision is unknown.",
            "review_source":"agent-reviewed after observed failure; outside the preregistered omission sample, not counted as an adopted work or added to its denominator"}
    (HERE/"restored-card-check.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")

if __name__=="__main__":
    main()
