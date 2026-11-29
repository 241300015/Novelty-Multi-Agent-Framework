"""Score frozen feedback traces without access to model or provider networks."""
import argparse
import json
import os
import statistics
from collections import Counter, defaultdict
from itertools import zip_longest
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
POS = {"direct", "component"}
BUDGETS = [*range(1, 13), "natural"]


def read(path):
    return json.loads(path.read_text())


def write_jsonl(file, records):
    with (OUT / file).open("w") as f:
        for row in records:
            f.write(json.dumps(row, ensure_ascii=False, separators=(",", ":"))+"\n")


def sources(root):
    prior = root / "planner-group-ablation"
    labels = {}
    for f in (prior/"data/screening.json", prior/"local-data/screening.json",
              root/"planner-query-execution-strategies/ratings.json"):
        for case, work in read(f).items():
            for i, r in work.items():
                key = case, i
                if key in labels:
                    assert labels[key] == r["grade"], key
                labels[key] = r["grade"]
    gold = {(case, p["arxiv_id"].split("v")[0]):p["grade"]
            for case, row in read(prior/"inputs/judgments.json").items() for p in row["papers"]}
    return labels, gold


def ranking(queries):
    route_hits = defaultdict(list)
    for q in queries:
        route_hits[q["level"]].extend(q["hits"])
    interleaved = zip_longest(*(route_hits[name] for name in LEVELS))
    return list(dict.fromkeys(i for row in interleaved for i in row if i is not None))[:20]


def ratio(n,d):
    return round(n / d, 6) if d else None


def score_trace(t, labels, gold):
    case, qs = t["case"], t["queries"]
    ident = {k:t[k] for k in ("model","case","rep","cohort","strategy")}
    def grade(i):
        return labels.get((case,i), "unjudged")
    rows, increments = [], []
    seen, prev_rank = set(), []
    first = {"positive":None,"direct":None}
    for j,q in enumerate(qs, 1):
        after = ranking(qs[:j])
        new = set(q["hits"]) - seen
        gained = set(after) - set(prev_rank)
        lost = set(prev_rank) - set(after)
        seen.update(q["hits"])
        gnew = Counter(grade(i) for i in new)
        for pred, yes in (("positive", any(grade(i) in POS for i in after)),
                          ("direct", any(grade(i)=="direct" for i in after))):
            if first[pred] is None and yes:
                first[pred] = j
        increments.append(dict(**ident,order=j,level=q["level"],kind=q["kind"],status=q["status"],
            page_key=q["page_key"],new_to_start=sorted(new),new_direct=gnew["direct"],
            new_component=gnew["component"],new_unjudged=gnew["unjudged"],top20_added=sorted(gained),
            top20_lost=sorted(lost),top20_direct_lost=sorted(i for i in lost if grade(i)=="direct"),
            zero=q["status"]=="zero"))
        prev_rank=after
    for cap in BUDGETS:
        sub=qs if cap=="natural" else qs[:cap]
        ids=ranking(sub)
        g=Counter(grade(i) for i in ids)
        by_route=Counter(q["level"] for q in sub)
        seen_keys={q["page_key"] for q in sub}
        universe={u["page_key"] for r in t["routes"] for u in r["universe"]}
        planned={q["page_key"] for q in qs}
        valid=t["plan_valid"]
        rows.append(dict(**ident,cap=cap,plan_valid=valid,executed=len(sub),http_zero=sum(q["status"]=="zero" for q in sub),
            errors=sum(q["status"]=="error" for q in sub),source_seconds=round(sum(q.get("source_seconds",0) for q in sub),4),
            model_calls=t["model_calls"],input_tokens=t["input_tokens"],output_tokens=t["output_tokens"],
            plan_seconds=t["plan_seconds"],ranked=ids,read_slots=len(ids),
            direct=g["direct"],component=g["component"],incidental=g["incidental"],unclear=g["unclear"],unjudged=g["unjudged"],
            gold_core=sum(gold.get((case,i))=="core" for i in ids),gold_partial=sum(gold.get((case,i))=="partial" for i in ids),
            first_positive_query=first["positive"] if first["positive"] and first["positive"]<=len(sub) else None,
            first_direct_query=first["direct"] if first["direct"] and first["direct"]<=len(sub) else None,
            first_cost={typ:dict(provider_queries=step,model_calls=t["model_calls"],input_tokens=t["input_tokens"],
                output_tokens=t["output_tokens"],plan_seconds=t["plan_seconds"],
                provider_source_seconds=round(sum(q.get("source_seconds",0) for q in qs[:step]),4))
                if step and step<=len(sub) else None for typ,step in first.items()},
            distinct_routes=len(by_route),distinct_returned=len({i for q in sub for i in q["hits"]}),
            raw_returned=sum(len(q["hits"]) for q in sub),reached_all_routes=len(by_route)==3,
            unseen_levels=[l for l in LEVELS if l not in by_route] if valid else [],
            pending_natural_queries=sorted(planned-seen_keys),remaining_eligible_expressions=sorted(universe-seen_keys)))
    return rows,increments


def aggregate(rows, labels, gold):
    pools={(r["case"],i) for r in rows for i in r["ranked"]}
    grades=Counter(labels.get(k, "unjudged") for k in pools)
    total=Counter({f:sum(r[f] for r in rows) for f in ("executed","plan_valid","read_slots","http_zero","errors","direct","component",
        "incidental","unclear","unjudged","raw_returned","distinct_returned","gold_core","gold_partial","input_tokens","output_tokens",
        "model_calls","source_seconds","plan_seconds","distinct_routes","reached_all_routes")})
    pos=total["direct"]+total["component"]
    n=len(rows)
    output=dict(starts=n,**total,starts_positive=sum(r["direct"]+r["component"]>0 for r in rows),
        starts_without_confirmed_positive=sum(r["direct"]+r["component"]==0 for r in rows),
        starts_empty=sum(not r["ranked"] for r in rows),
        starts_direct=sum(bool(r["direct"]) for r in rows),pool=len(pools),
        pool_direct=grades["direct"],pool_component=grades["component"],pool_incidental=grades["incidental"],
        pool_unknown=grades["unclear"]+grades["unjudged"],pool_known_core=sum(gold.get(k)=="core" for k in pools),
        pool_known_partial=sum(gold.get(k)=="partial" for k in pools),
        confirmed_fraction_of_returned=ratio(pos,total["read_slots"]),
        precision_among_resolved=ratio(pos,pos+total["incidental"]),
        positive_per_20_available_slots=ratio(pos,20*n),
        starts_with_unvisited_route=sum(bool(r["unseen_levels"]) for r in rows),
        starts_with_budgeted_continuation=sum(bool(r["pending_natural_queries"]) for r in rows))
    for kind in ("positive","direct"):
        obs=[r["first_"+kind+"_query"] for r in rows if r["first_"+kind+"_query"] is not None]
        output["first_"+kind+"_median_if_reached"]=statistics.median(obs) if obs else None
        output["first_"+kind+"_reached"]=len(obs)
        output["first_"+kind+"_unreached"]=n-len(obs)
    for f in ("source_seconds","plan_seconds"):
        output[f]=round(output[f],3)
    return output


def compare(rows, labels):
    by_id={(r["cohort"],r["model"],r["case"],r["rep"],r["strategy"],r["cap"]):r for r in rows}
    out=[]
    for r in rows:
        if r["cohort"]!="fixed" or r["strategy"]=="FB1":continue
        key=(r["cohort"],r["model"],r["case"],r["rep"])
        base=by_id.get((*key,"FB1",r["cap"]))
        if not base: continue
        diff=set(base["ranked"])-set(r["ranked"])
        gained=set(r["ranked"])-set(base["ranked"])
        out.append(dict(cohort=r["cohort"],model=r["model"],case=r["case"],rep=r["rep"],strategy=r["strategy"],
            cap=r["cap"],lost_positive=sorted(i for i in diff if labels.get((r["case"],i)) in POS),
            lost_direct=sorted(i for i in diff if labels.get((r["case"],i))=="direct"),
            gained_positive=sorted(i for i in gained if labels.get((r["case"],i)) in POS),
            gained_direct=sorted(i for i in gained if labels.get((r["case"],i))=="direct")))
    return out


def matched_h2(rows, labels, gold):
    data=[r for r in rows if r["cohort"]=="fixed"]
    others={(r["model"],r["case"],r["rep"],r["strategy"],r["cap"]):r for r in data}
    out=[]
    for r in data:
        if r["strategy"]!="FB5" or not r["executed"]:continue
        base=others.get((r["model"],r["case"],r["rep"],"H2-fixed-all",r["executed"]))
        if base is None:continue
        assert base["executed"]==r["executed"]
        out.append(dict(model=r["model"],case=r["case"],rep=r["rep"],cap=r["cap"],queries=r["executed"],
            pos_feedback=r["direct"]+r["component"],pos_fixed=base["direct"]+base["component"],
            direct_feedback=r["direct"],direct_fixed=base["direct"],
            feedback_ranking=r["ranked"],fixed_ranking=base["ranked"]))
    return out


def main(archive):
    labels,gold=sources(archive)
    OUT.mkdir(exist_ok=True)
    traces=[json.loads(line) for line in (HERE/"traces.jsonl").read_text().splitlines() if line.strip()]
    rows=[];incs=[]
    for t in traces:
        single,steps=score_trace(t,labels,gold)
        rows.extend(single);incs.extend(steps)
    write_jsonl("prefix-runs.jsonl",rows)
    write_jsonl("query-increments.jsonl",incs)
    write_jsonl("displacement.jsonl",compare(rows,labels))
    write_jsonl("h2-matched-cost.jsonl",matched_h2(rows,labels,gold))
    groups=defaultdict(list)
    for r in rows:
        for case in (r["case"],"all"):
            groups[r["cohort"],r["model"],case,r["strategy"],r["cap"]].append(r)
    agg=[dict(cohort=k[0],model=k[1],case=k[2],strategy=k[3],cap=k[4],**aggregate(v,labels,gold)) for k,v in groups.items()]
    write_jsonl("aggregates.jsonl",agg)
    print(f"{len(traces)} traces; {len(rows)} run prefixes; {len(incs)} query increments; {len(agg)} aggregates")


if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path, help="Directory containing the two historical experiment folders")
    main(ap.parse_args().archive)
