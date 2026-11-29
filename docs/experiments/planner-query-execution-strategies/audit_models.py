"""Offline controls for D's blind prompt, G's feedback and reported costs."""
import hashlib
import json
from collections import Counter, defaultdict

from audit_receipts import BASE, HERE, READ, CUT


def decision_payloads():
    inputs=READ(BASE/"inputs/fixed.json")
    counts=Counter()
    prompt_texts=defaultdict(set)
    local_cases=("luna","data"),("qwen","local-data")
    for model,directory in local_cases:
        lookup={(r["case"],r["rep"],r["level"]):r for r in READ(BASE/directory/"routes.json")
                if r["arm"]=="B" and r["primary"]}
        for f in sorted((HERE/"model-runs"/model).glob("*/*.json")):
            src=READ(f)
            arm = f.parent.name
            if arm not in {"D","G","F"}:
                continue
            counts[f"{model}/{arm}"]+=1
            assert src["calls"]==1 and src["seconds"]>=0
            if src.get("usage"):
                u=src["usage"]
                assert u["prompt_tokens"]+u["completion_tokens"]==u["total_tokens"]
            assert len(src["messages"])==2
            prompt_texts[arm].add(src["messages"][0]["content"])
            if arm=="F":
                continue
            case,rep=src["case"],src["rep"]
            original=READ(BASE/directory/"plans"/f"{case}-B-{rep}.json")
            assert original["valid"]
            expected=[]
            for route in original["draft"]["routes"]:
                groups=route["concepts"]
                if len(groups)!=3:
                    continue
                level=route["level"]
                item=dict(level=level,purpose=route["purpose"],verify_on_read=route["verify_on_read"],groups=groups)
                if arm=="G":
                    ref=lookup[case,rep,level]
                    path=BASE/directory/"pages"/(ref["page"]+".json")
                    receipt=READ(path)
                    if receipt.get("http_status")!=200 or receipt.get("error") or receipt["hits"]:
                        continue
                    item["observed"]=dict(query=ref["query"],hit_count=0,provider_status="success",cutoff=CUT[case])
                    assert src["receipts"][level]==dict(page=ref["page"],sha256=hashlib.sha256(path.read_bytes()).hexdigest())
                expected.append(item)
            assert expected
            if arm=="D":
                assert src["receipts"]=={}
            sent=json.loads(src["messages"][1]["content"])
            assert sent==dict(routes=expected,research_input=inputs[case]["payload"]),f
    assert all(len(variants)==1 for variants in prompt_texts.values())
    return dict(counts)


def metric_joins(runs, early):
    labels=READ(HERE/"ratings.json")
    result=READ(HERE/"results/runs.json")
    assert len(result)==len(runs)
    for r in result:
        k=tuple(r[v] for v in ("cohort","model","case","rep","strategy","budget"))
        trace=runs[k]
        assert r["ranking"]==trace["ranked_ids"]
        assert r["conservative_rank"]==early[k]
        c=r["case"]
        for depth in (5,10,20):
            counts=Counter(labels.get(c,{}).get(i,{}).get("grade","unjudged") for i in r["ranking"][:depth])
            for grade in ("direct","component","incidental","unclear","unjudged"):
                assert r["top"][str(depth)][grade]==counts[grade]
        for k in ("planner","decision"):
            path=trace.get(k+"_source")
            src=READ(HERE/path) if path else {}
            cost=r[k]
            expected_tokens=src.get("usage",{}) or {}
            for token in ("prompt_tokens","completion_tokens"):
                assert cost[token]==expected_tokens.get(token,0)
            assert cost["calls"]==src.get("calls",int(bool(src)))
        queries=[q for route in trace["routes"] for q in route["queries"]]
        assert r["queries"]==len(queries)
        assert r["raw_hits"]==sum(len(q["hits"]) for q in queries)
    return len(result)
