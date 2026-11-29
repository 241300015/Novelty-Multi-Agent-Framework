"""Post-hoc, route-level diagnostic of blinded choices among three existing archived pairs.

The best of three is an outcome-dependent reference bound, unavailable at decision time.
Only compares the *first* chosen pair of G; subsequent-query benefits belong to the run
analysis. Positives here are frozen direct/component judgments. Unknowns remain explicit.
"""
from collections import Counter, defaultdict
from itertools import combinations
from model_runtime import NEW, OLD, load, save

PAIRS = list(combinations(range(3), 2))


def receipt(refs, variants, pages, labels, case, keep):
    variant = "original" if len(keep)==3 else "drop_"+str(next(i for i in range(3) if i not in keep)+1)
    ref = refs[variants,variant]
    page = pages[ref["page"]]
    if "error" in page or page.get("http_status")!=200 or ref["notes"]:
        raise ValueError("Outcome-incomparable receipt "+ref["page"])
    hits=[h["id"] for h in page["hits"]]
    grades={work:labels[case].get(work,{}).get("grade","unjudged") for work in hits}
    return dict(keep=list(keep), page=ref["page"], count=len(hits),
                direct=[w for w in hits if grades[w]=="direct"],
                positive=[w for w in hits if grades[w] in ("direct","component")],
                unknown=[w for w in hits if grades[w] in ("unjudged","unclear")])


def analyze(model):
    data=OLD/("data" if model=="luna" else "local-data")
    labels=load(data/"screening.json")
    pages={p.stem:load(p) for p in (data/"pages").glob("*.json")}
    refs={((r["case"],r["rep"],r["level"]),r["variant"]):r for r in load(data/"routes.json") if r["arm"]=="B"}
    detail=[]
    for stage in ("D","G"):
        for f in sorted((NEW/"model-runs"/model/stage).glob("*.json")):
            row=load(f)
            for level in row["eligible_levels"]:
                key=(row["case"],row["rep"],level)
                get=lambda keep:receipt(refs,key,pages,labels,row["case"],keep)
                full=get((0,1,2))
                pairs=[get(p) for p in PAIRS]
                sel=next((r for r in row["routes"] if r["level"]==level),None) if row["valid"] else None
                choice=sel["options"][0] if sel and sel["options"] else None
                out=dict(stage=stage,case=row["case"],rep=row["rep"],level=level,full=full,pairs=pairs,
                         status="selected" if choice else "stopped" if sel else "invalid",
                         option_count=len(sel["options"]) if sel is not None else None,
                         reason=sel["reason"] if sel else None)
                if choice:
                    scored=pairs[PAIRS.index(tuple(choice["keep"]))]
                    baseline=pairs[0]
                    n=len(scored["positive"])
                    refbest=max(len(p["positive"]) for p in pairs)
                    out.update(choice=choice,positive=n,direct=len(scored["direct"]),unknown=len(scored["unknown"]),
                               matches_first_two=scored["keep"]==baseline["keep"],
                               positive_delta_vs_first_two=n-len(baseline["positive"]),
                               positives_at_best_pair=refbest,headroom=refbest-n,
                               positive_missing_from_full=sorted(set(full["positive"])-set(scored["positive"])),
                               direct_missing_from_full=sorted(set(full["direct"])-set(scored["direct"])))
                detail.append(out)
    metrics={}
    for stage in ("D","G"):
        part=[d for d in detail if d["stage"]==stage]
        sels=[d for d in part if d["status"]=="selected"]
        metrics[stage]=dict(eligible=len(part),status=dict(Counter(d["status"] for d in part)),
             option_count_distribution=dict(Counter(d["option_count"] for d in part if d["option_count"] is not None)),
             selection_counts=dict(Counter("".join(map(str,d["choice"]["keep"])) for d in sels)),
             positive_win_vs_first_two=sum(d["positive_delta_vs_first_two"]>0 for d in sels),
             positive_tie_vs_first_two=sum(d["positive_delta_vs_first_two"]==0 for d in sels),
             positive_loss_vs_first_two=sum(d["positive_delta_vs_first_two"]<0 for d in sels),
             positive_slots_first_two=sum(len(d["pairs"][0]["positive"]) for d in sels),
             positive_slots_selected=sum(d["positive"] for d in sels),
             positive_slots_at_best=sum(d["positives_at_best_pair"] for d in sels),
             selected_pair_tied_for_best=sum(d["headroom"]==0 for d in sels),
             routes_with_different_pair_yields=sum(len({len(p["positive"]) for p in d["pairs"]})>1 for d in sels),
             routes_with_some_positive=sum(d["positives_at_best_pair"]>0 for d in sels),
             full_positive_rank_slots_missing_in_selected=sum(len(d["positive_missing_from_full"]) for d in sels),
             full_direct_rank_slots_missing_in_selected=sum(len(d["direct_missing_from_full"]) for d in sels))
    return dict(summary=metrics,routes=detail)


if __name__=="__main__":
    for model in ("luna","qwen"):
        result=analyze(model)
        save(NEW/"diagnostics"/f"{model}-pair-choice.json",result)
        print(model,result["summary"])
