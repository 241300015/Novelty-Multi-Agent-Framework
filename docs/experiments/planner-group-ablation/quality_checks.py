"""Describe blind-screen calibration, exposure, missing fields and within-route deletion effects."""
from collections import Counter, defaultdict
from evaluate import candidates, load_data
from plan import HERE, load, save

def evaluate(data):
    plans,refs,pages=load_data(data); pool=candidates(refs,pages)
    labels=load(data/"screening.json"); seeds=load(HERE/"inputs/judgments.json")
    m=load(data/"metrics.json")
    matches=[]
    for case, catalog in seeds.items():
        for paper in catalog["papers"]:
            key=paper["arxiv_id"].split("v")[0]
            if key in labels[case]:
                matches.append(dict(case=case,id=key,benchmark=paper["grade"],screen=labels[case][key]["grade"]))
    pair_counts={}
    for name in ("first_two","leave_one"):
        groups=defaultdict(Counter)
        for p in m["pairs"]:
            if p["arm"]=="historical" or not p["comparable"]:continue
            if (name=="first_two")!=(p["variant"]=="first_two"):continue
            bucket=groups[p["case"]]
            bucket["pairs"]+=1
            for metric,left,right in (("candidates","before","after"),("screen_positive","positive_before","positive_after"),
                                      ("known","known_before","known_after")):
                delta=p[right]-p[left]
                bucket[metric+("_up" if delta>0 else "_down" if delta<0 else "_flat")]+=1
            bucket["new_positives_at_window"]=bucket.get("new_positives_at_window",0)+sum(
                labels[p["case"]][i]["grade"] in {"direct","component"} for i in p["gained"])
            bucket["lost_positives_at_window"]=bucket.get("lost_positives_at_window",0)+sum(
                labels[p["case"]][i]["grade"] in {"direct","component"} for i in p["lost"])
        pair_counts[name]=groups
    unresolved=[dict(case=c,id=i) for c,i in pool if not labels[c][i].get("quote_verified")]
    missing_abstract=[dict(case=c,id=i) for (c,i),h in pool.items() if not h["abstract"].strip()]
    result=dict(seed_screen_checks=matches,paired_changes=pair_counts,quote_unverified=unresolved,
                missing_abstracts=missing_abstract,page_errors=[k for k,v in pages.items() if "error" in v],
                provider_translation_notes=sum(bool(x["notes"]) for x in refs))
    save(data/"quality-checks.json",result)

if __name__=="__main__":
    for folder in ("data","local-data"):evaluate(HERE/folder)
