"""Freeze cohorts from the published keyword experiment before acquiring citation materials."""
import argparse
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
LEVELS=("direct_precedent","similar_mechanism","similar_effect")


def read(path):
    return json.loads(path.read_text())


def freeze(old):
    baseline=old.parent/"planner-group-ablation"
    cases=read(baseline/"inputs/fixed.json")
    catalog=read(baseline/"inputs/judgments.json")
    ratings=read(old/"ratings.json")
    versions=read(old/"metadata-versions.json")
    result={}
    for case,spec in cases.items():
        seed_set=catalog.get(case,{})
        veto={p["arxiv_id"].split("v")[0] for p in seed_set.get("papers",[]) if p["grade"]=="core"}
        target=seed_set.get("target",{}).get("arxiv_id")
        if target:veto.add(target.split("v")[0])
        proposals=[]
        for rep in (1,2,3):
            for strategy in ("E","A","C","D","F","G","B"):
                run=read(old/"execution/system/luna"/f"{case}-{strategy}-{rep}-natural.json")
                for rank,i in enumerate(run["ranked_ids"],1):
                    if i in veto:continue
                    route=next(r for r in run["routes"] if any(i in q["hits"] for q in r["queries"]))
                    if any(p["id"]==i for p in proposals):continue
                    proposals.append(dict(id=i,source_strategy=strategy,rep=rep,rank=rank,
                        route=route["level"],grade=ratings[case][i]["grade"], first=versions[case][i]["first"],
                        revision_after_cutoff=versions[case][i]["post_cutoff_revision"]))
        controlled=[]
        for grade in ("direct","component"):
            eligible=[p for p in proposals if p["grade"]==grade and not p["revision_after_cutoff"]]
            eligible.sort(key=lambda p:p["route"] in {c["route"] for c in controlled})
            if eligible:controlled.append(eligible[0])
        if len(controlled)<2:
            extras=[p for p in proposals if p not in controlled and p["grade"] in {"direct","component"} and not p["revision_after_cutoff"]]
            extras.sort(key=lambda p:p["route"] in {c["route"] for c in controlled})
            controlled.extend(extras[:2-len(controlled)])
        natural=[p for p in proposals if p["source_strategy"]=="E" and p["rep"]==1][:2]
        result[case]=dict(cutoff=spec["last_day"],controlled=controlled,natural=natural)
    (HERE/"seeds-input.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    freeze(p.parse_args().archive)
