"""Apply all four validators to each unchanged raw draft, without new model calls."""
from collections import Counter
import re
from plan import HERE, P, contract, task_for, save, load

def raw_groups(draft):
    for route in (draft or {}).get("routes",[]):
        groups=route.get("concepts") if isinstance(route,dict) else None
        if isinstance(groups,list) and groups and all(isinstance(g,list) and g and all(isinstance(t,str) and t.strip() for t in g) for g in groups):
            yield groups

def audit(data):
    rows=[]
    for path in sorted((data/"plans").glob("*.json")):
        item=load(path); raw=item.get("draft")
        results={}
        for a,cap in P["caps"].items():
            try:
                contract(cap).model_validate(raw).bind(task_for(item["case"]))
                results[a]=dict(valid=True)
            except Exception as exc:
                results[a]=dict(valid=False,reason=str(exc))
        assert results[item["arm"]]["valid"]==item["valid"]
        groups=list(raw_groups(raw))
        rows.append(dict(case=item["case"],arm=item["arm"],rep=item["replicate"],under_caps=results,
                    oversized_routes=sum(len(g)>2 for g in groups),
                    embedded_boolean_routes=sum(any(re.search(r"\b(?:AND|OR|ANDNOT)\b",s) for group in g for s in group) for g in groups),
                    malformed_routes=len((raw or {}).get("routes",[]))-len(groups)))
    matrix={a:{v:sum(r["under_caps"][v]["valid"] for r in rows if r["arm"]==a) for v in P["caps"]} for a in P["caps"]}
    save(data/"validator-replay.json",dict(counts=matrix,runs=rows))
    print(data.name,matrix)
if __name__=="__main__":
    for folder in ("data","local-data"):audit(HERE/folder)
