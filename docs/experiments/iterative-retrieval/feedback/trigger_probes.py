"""Offline matched intervention after the three original primary opportunities."""
import argparse
from collections import Counter
from pathlib import Path
import json
from replay import HERE, read, ranked, write, signals, next_reason

POS = {"direct","component"}


def main(archive):
    labels={}
    for label_file in [archive/"planner-group-ablation"/d/"screening.json" for d in ("data","local-data")]+[archive/"planner-query-execution-strategies/ratings.json"]:
        for case,works in read(label_file).items():
            labels.setdefault(case,{}).update({i:v["grade"] for i,v in works.items()})
    with (HERE/"traces.jsonl").open() as f:
        runs=[r for line in f if (r:=json.loads(line))["cohort"]=="fixed" and r["strategy"]=="H2-fixed-all"]
    examples=[]
    for r in runs:
        case=r["case"]
        initial=r["queries"][:3]
        start={i for q in initial for i in q["hits"]}
        before=ranked(initial)
        for q,route in zip(initial,r["routes"]):
            if len(route["groups"])!=3:continue
            options=[o for o in r["queries"][3:] if o["level"]==q["level"]]
            assert len(options)==3
            new_after=[]
            for o in options:
                after=ranked(initial+[o]); previously_unseen=set(o["hits"])-start
                new_after.append(dict(selected=o["selected"],page_key=o["page_key"],hits=o["hits"],
                    fresh_ids=sorted(previously_unseen),
                    fresh_direct=sum(labels[case].get(i)=="direct" for i in previously_unseen),
                    fresh_related=sum(labels[case].get(i) in POS for i in previously_unseen),
                    unjudged=sum(i not in labels[case] for i in previously_unseen),
                    lost_ranked_related=sum(labels[case].get(i) in POS for i in set(before)-set(after)),
                    gained_ranked_related=sum(labels[case].get(i) in POS for i in set(after)-set(before))))
            examples.append(dict(model=r["model"],case=case,rep=r["rep"],level=q["level"],primary_page=q["page_key"],
                                 primary_n=len(q["hits"]),signals=q["signals"],baseline_top20=before,
                                 independent_single_query_interventions=new_after))
    panel=[]
    for run in runs:
        seen=set()
        for j,q in enumerate(run["queries"]):
            seen.update(q["hits"])
            next_own=next((later for later in run["queries"][j+1:] if q["level"]==later["level"]),None)
            if not next_own: continue
            additions=set(next_own["hits"])-seen
            panel.append(dict(model=run["model"],case=run["case"],rep=run["rep"],position=j+1,level=q["level"],
                signals=q["signals"],current=q["page_key"],hypothetical_next=next_own["page_key"],
                additions=sorted(additions),related=sum(labels[run["case"]].get(i) in POS for i in additions)))
    exploratory={}
    for model in ("luna","qwen"):
        for flag in ("zero","low","duplicates","declining"):
            block=[e for e in panel if e["model"]==model and e["signals"][flag]]
            exploratory[model+"/"+flag]=dict(exposures=len(block),with_new_related=sum(bool(e["related"]) for e in block),
                total_related=sum(e["related"] for e in block))
    counts={}
    for model in ("luna","qwen"):
        for flag in ("zero","low","duplicates","declining"):
            group=[x for x in examples if x["model"]==model and x["signals"][flag]]
            options=[x["independent_single_query_interventions"][0] for x in group]
            counts[model+"/"+flag]=dict(exposed=len(group),denominator=sum(e["model"]==model for e in examples),
                positive_yield=sum(o["fresh_related"]>0 for o in options),new_related=sum(o["fresh_related"] for o in options),
                new_direct=sum(o["fresh_direct"] for o in options),unjudged=sum(o["unjudged"] for o in options),
                lost_ranked_related=sum(o["lost_ranked_related"] for o in options))
    errors=signals("error",[],[],None)
    assert not any(errors.values())
    for strategy in ("FB3","FB4","FB5","FB6-original","FB6-new","H1-broad-first","H2-fixed-all","LOW_ONLY","DUP_ONLY","DECLINE_ONLY"):
        assert next_reason(strategy,dict(status="error",signals=errors)) is None
    write(HERE/"trigger-probes.json",dict(summary=counts,examples=examples,exploratory_after_forced_query_prefixes=exploratory,forced_prefix_panel=panel,control="An HTTP/parse/rate/quota error stops this route for every tested continuation policy."))
    print(json.dumps(counts,indent=1))


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--archive-root",type=Path,required=True)
    main(p.parse_args().archive_root)
