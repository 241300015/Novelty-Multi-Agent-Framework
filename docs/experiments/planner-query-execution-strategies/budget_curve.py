"""Post-hoc replay of natural execution prefixes; no additional model or provider requests."""
import json
from collections import defaultdict
from itertools import zip_longest
from pathlib import Path

HERE=Path(__file__).resolve().parent
POSITIVE={"direct","component"}
def load(p):
    return json.loads(p.read_text())

def curve():
    ratings=load(HERE/"ratings.json")
    buckets=defaultdict(list)
    records=[]
    for path in sorted((HERE/"execution/system").glob("*/*-natural.json")):
        r=load(path)
        for cap in range(3,13):
            by_route=[]
            count=0
            for route in r["routes"]:
                included=[q for q in route["queries"] if q["order"]<=cap]
                by_route.append([work for q in included for work in q["hits"]])
                count+=len(included)
            ranking=list(dict.fromkeys(i for group in zip_longest(*by_route) for i in group if i))[:20]
            if cap==12:
                assert ranking==r["ranked_ids"]
            if cap==4:
                paired=load(path.with_name(path.name.replace("-natural.json","-equal.json")))
                assert ranking==paired["ranked_ids"]
            grades=[ratings.get(r["case"],{}).get(i,{}).get("grade","unjudged") for i in ranking]
            buckets[r["model"],r["strategy"],cap].append((count,ranking,grades))
    for (model,strategy,cap),runs in sorted(buckets.items()):
        records.append(dict(model=model,strategy=strategy,query_cap=cap,starts=len(runs),
            starts_with_positive=sum(any(g in POSITIVE for g in grades) for _,_,grades in runs),
            logical_queries=sum(n for n,_,_ in runs),read_slots=sum(len(items) for _,items,_ in runs),
            positive_slots=sum(sum(g in POSITIVE for g in grades) for _,_,grades in runs),
            ungraded_slots=sum(grades.count("unjudged") for _,_,grades in runs)))
    return records

if __name__=="__main__":
    (HERE/"results/budget-curve.json").write_text(json.dumps(curve(),indent=2)+"\n")
