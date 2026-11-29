"""Check the publishable assessment tables and one positive/negative bound-quote control."""
from collections import Counter

from claim_audit import HERE, EXP, read, rows, sha, verify_evidence, physical_cells


def main():
    rubric=read(HERE/"rubric.json")
    sample=read(HERE/"sample.json")
    assert sample["rubric_sha256"]==sha((HERE/"rubric.json").read_bytes().decode())
    support=rows(HERE/"support.jsonl")
    assert len(support)==51 and sum(r["audited"] for r in support)==26
    assert set((r["case_id"],r["work_id"],r["audited"]) for r in support)==set(
        (r["case_id"],r["work_id"],r["audited"]) for r in sample["works"])
    for r in support:
        if not r["audited"]:
            assert r["grade"]=="unknown" and not r["passages"]
        assert set(r["supported_features"]+r["partial_features"]) <= set(rubric["features"][r["case_id"]])
        if r["grade"]!="unknown":assert r["passages"] and r["review_source"]=="agent-reviewed"
    choices=physical_cells().values()
    allowed={c["physical_run_id"]:set(c["selected_ids"]) for c in choices}
    labels=Counter(r["grade"] for r in support if r["audited"])
    bindings=0
    for r in rows(EXP/"evidence-audit.jsonl"):
        if r["adopted"]: assert r["work_id"] in allowed[r["physical_run_id"]]
        if r["audit_status"] in {"supported_full","supported_component"}: assert r["locator_verified"]
        bindings+=sum(s["verified"] for s in r["anchors"])
    # Calibration uses an actual returned historical abstract and explicitly reversed offsets.
    # These two controls are never written to the experiment metrics.
    controls=0
    for rf in sorted((EXP/"raw").glob("*/research-result.json")):
        rs=read(rf)
        abs_read=next((r for r in rs["read_results"] if r["role"]=="abstract" and len(r["text"])>80),None)
        if not abs_read: continue
        pool=read(EXP/"freeze/pools.json")
        pairs=[(wid,w) for case in pool.values() for strat in case.values() for wid,w in strat["works"].items()
               if w["work_id"]==abs_read["work_id"]]
        mat=read(EXP/"materials/index.json")["works"][pairs[0][0]]
        r=abs_read
        start=r["char_start"]
        e={"evidence_id":"control","work_id":r["work_id"],"artifact_id":r["artifact_id"],"read_id":r["read_id"],
           "char_start":start+3,"char_end":start+65,"quote":r["text"][3:65]}
        verify=lambda x:verify_evidence(x,{r["read_id"]:r},15,mat,{})["verified"]
        assert verify(e) and not verify({**e,"char_start":start+4}) and not verify({**e,"work_id":"different"})
        controls=3
        break
    print(dict(sampled=26,universe=51,grades=dict(labels),verified_evidence_bindings=bindings,raw_controls=controls))
if __name__=="__main__":
    main()
