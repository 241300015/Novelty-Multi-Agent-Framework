"""Offline audit of already-executed E/F/G histories (system cohort only).

Usage: python audit_legacy.py /path/to/old/docs/experiments/planner-query-execution-strategies
The adjacent old planner-group-ablation folder is required for planner source receipts.
"""
import argparse
import json
from collections import Counter, defaultdict
from itertools import zip_longest
from pathlib import Path
from statistics import median

HERE = Path(__file__).resolve().parent
POS = {"direct","component"}


def read(path):
    return json.loads(path.read_text())


def model_cost(record):
    return {"model_calls":1,"input_tokens":record["usage"].get("prompt_tokens",0),
            "output_tokens":record["usage"].get("completion_tokens",0),
            "model_seconds":record["seconds"]}


def run_cost(old, natural, equal, ratings):
    routes=natural["routes"]
    plan=model_cost(read(old/natural["planner_source"]))
    decision_row=read(old/natural["decision_source"]) if natural["decision_source"] else None
    decision=model_cost(decision_row) if decision_row else {}
    decision_options={r["level"]:r["options"] for r in (decision_row or {}).get("routes",[])}
    rank_at_four=equal["ranked_ids"]
    work_grades={w:r["grade"] for w,r in ratings.get(natural["case"],{}).items()}
    levels=[rt["level"] for rt in routes]
    rows=sorted(((q["order"],rt["level"],q) for rt in routes for q in rt["queries"]),key=lambda t:t[0])
    prefix_sources=sorted((q["order"],q["page_key"]) for rt in equal["routes"] for q in rt["queries"])
    assert prefix_sources==[(j,q["page_key"]) for j,_,q in rows if j<=4]
    seen=set()
    seen_by_route={r:[] for r in levels}
    events=[]
    first={}
    provider_seconds=0.0
    for j,level,q in rows:
        provider_seconds+=q["source_seconds"] or 0
        additions=[w for w in dict.fromkeys(q["hits"]) if w not in seen]
        seen.update(additions)
        seen_by_route[level].extend(q["hits"])
        ranked=list(dict.fromkeys(i for tt in zip_longest(*seen_by_route.values()) for i in tt if i))[:20]
        if j==4:
            assert ranked==rank_at_four
        counts=Counter(work_grades.get(w,"unjudged") for w in additions)
        # Model receives all genuine primary zeros together after the three primary queries.
        # Do not charge the extra G call to a milestone already found at a primary query.
        active=Counter(plan)
        if j>3:
            active.update(decision)
        cost=dict(active,provider_queries=j,provider_source_seconds=round(provider_seconds,3))
        event=dict(order=j,level=level,query=q["query"],page_key=q["page_key"],selected=q["selected"],
                   trigger=q["trigger"],status=q["status"],hits=q["hits"],new_ids=additions,
                   new_positive=sum(counts[g] for g in POS),new_direct=counts["direct"],
                   new_unknown=counts["unclear"]+counts["unjudged"],cost=cost)
        for label,grades in [("positive",POS),("direct",{"direct"})]:
            if label not in first and any(work_grades.get(w) in grades for w in ranked):
                first[label]=dict(cost,first_route=level,
                                  ids=[w for w in ranked if work_grades.get(w) in grades])
        events.append(event)
    if rows:
        assert ranked==natural["ranked_ids"]
    else:
        assert natural["ranked_ids"]==rank_at_four==[]
    def reading(ids):
        counts=Counter(work_grades.get(w,"unjudged") for w in ids)
        return dict(total=len(ids),direct=counts["direct"],positive=sum(counts[g] for g in POS),
                    uncertain=counts["unclear"]+counts["unjudged"])
    full=natural["ranked_ids"]
    at4=[]
    for route in routes:
        all_allowed=[a["keep"] for a in route["alternatives"]]
        if len(route["groups"])==3 and natural["strategy"]=="E":
            all_allowed=[[0,1],[0,2],[1,2]]
        if natural["strategy"]=="G":
            all_allowed=[a["keep"] for a in decision_options.get(route["level"],[])]
        now=[q for q in route["queries"] if q["order"]<=4]
        issued=[q["selected"] for q in now if q["trigger"]!="primary"]
        pending=[a for a in all_allowed if a not in issued]
        at4.append(dict(level=route["level"],last_state=now[-1]["status"] if now else None,
             observed_primary=any(q["trigger"]=="primary" for q in now),
             pairs_available_unexecuted=pending,
             actionable_if_zero=bool(now and now[-1]["status"]=="zero" and pending),
             subsequently_executed=[q["order"] for q in route["queries"] if q["order"]>4]))
    return dict(model=natural["model"],case=natural["case"],rep=natural["rep"],strategy=natural["strategy"],
                status=natural["status"],valid=natural["valid"],events=events,first=first,at_four=at4,
                equal=reading(rank_at_four),natural=reading(full),
                new_read_ids_after_four=[w for w in full if w not in rank_at_four],
                displaced_after_four=[w for w in rank_at_four if w not in full])


def summarize(rows):
    summary=[]
    grouped=defaultdict(list)
    for r in rows:grouped[r["model"],r["strategy"]].append(r)
    for (model,strategy),rr in sorted(grouped.items()):
        stats=dict(model=model,strategy=strategy,starts=len(rr),valid=sum(r['valid'] for r in rr))
        for cap,name in [(4,"equal"),(12,"natural")]:
            evs=[q for r in rr for q in r["events"] if q["order"]<=cap]
            stats[name]=dict(queries=len(evs),starts_pos=sum(r[name]["positive"]>0 for r in rr),
                             starts_direct=sum(r[name]["direct"]>0 for r in rr),
                             read=sum(r[name]["total"] for r in rr),
                             positives=sum(r[name]["positive"] for r in rr),
                             directs=sum(r[name]["direct"] for r in rr))
        suffix=[e for r in rr for e in r["events"] if e["order"]>4]
        stats["suffix"]=dict(queries=len(suffix),queries_with_hits=sum(bool(e["hits"]) for e in suffix),
              queries_with_new_positive=sum(bool(e["new_positive"]) for e in suffix),
              raw=sum(len(e["hits"]) for e in suffix),new_ids=sum(len(e["new_ids"]) for e in suffix),
              new_positives=sum(e["new_positive"] for e in suffix),new_direct=sum(e["new_direct"] for e in suffix),
              recoverable_starts=sum(r["equal"]["positive"]==0 and r["natural"]["positive"]>0 for r in rr),
              actionable_routes=sum(t["actionable_if_zero"] for r in rr for t in r["at_four"]),
              paused_starts=sum(any(t["actionable_if_zero"] for t in r["at_four"]) for r in rr))
        first={}
        for label in ("positive","direct"):
            hits=[r["first"][label] for r in rr if label in r["first"]]
            first[label]=dict(reached=len(hits),queries=sorted(v["provider_queries"] for v in hits),
                conditional_medians={k:median(v[k] for v in hits) if hits else None for k in
                   ("provider_queries","model_calls","input_tokens","output_tokens","provider_source_seconds","model_seconds")})
        stats["first"]=first
        summary.append(stats)
    return summary


def main(old):
    ratings=read(old/"ratings.json")
    rows=[]
    for p in sorted((old/"execution/system").glob("*/*-natural.json")):
        r=read(p)
        if r["strategy"] not in {"E","F","G"}:continue
        rows.append(run_cost(old,r,read(p.with_name(p.name.replace("-natural.json","-equal.json"))),ratings))
    assert len(rows)==72
    output=dict(summary=summarize(rows),runs=rows)
    (HERE/"audit-legacy.json").write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    for s in output['summary']:
        print(s["model"],s["strategy"],s["equal"],s["natural"],s["suffix"])
        print(s['first'])


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    main(p.parse_args().archive.resolve())
