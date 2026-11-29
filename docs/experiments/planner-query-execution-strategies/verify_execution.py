"""Independent offline verification. Run with plain Python; no third-party/network imports."""
import argparse
from collections import Counter
from datetime import datetime
from itertools import combinations, product
import json

from audit_models import decision_payloads, metric_joins
from audit_receipts import BASE, CUT, HERE, READ, check_receipt, verify_slots

LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
MODELS = {"luna":"data", "qwen":"local-data"}


def merged(routes):
    depth = max(map(len, routes), default=0)
    ranked = {}
    for i in range(depth):
        for seq in routes:
            if i < len(seq):
                ranked.setdefault(seq[i], None)
    return list(ranked)[:20]


def expected_primary(route, strategy, decision):
    n = len(route["groups"])
    if strategy == "C" and n == 3:
        return [0,1]
    if strategy == "D" and n == 3:
        return sorted(decision[route["level"]]["options"][0]["keep"])
    return list(range(n))


def verify_run(run, raw, checked, physical):
    case, arm = run["case"], run["strategy"]
    source = HERE / run["planner_source"]
    plan = READ(source)
    expected = (HERE/"model-runs"/run["model"]/"F"/f"{case}-{run['rep']}.json" if arm=="F" else
                BASE/MODELS[run["model"]]/"plans"/f"{case}-{'A' if arm=='A' else 'B'}-{run['rep']}.json")
    assert source.resolve() == expected.resolve()
    assert run["plan_valid"] == plan["valid"]
    routes = run["routes"]
    if not plan["valid"]:
        assert not routes and not run["ranked_ids"] and run["status"]=="planner_abort"
        return []
    original = plan["routes"] if arm == "F" else plan["draft"]["routes"]
    by_level = {r["level"]: r for r in original}
    assert tuple(r["level"] for r in routes) == LEVELS
    for r in routes:
        base = by_level[r["level"]]
        assert r["groups"] == base.get("groups",base.get("concepts"))
    decision = {}
    if run["decision_source"]:
        obj = READ(HERE / run["decision_source"])
        assert obj["valid"] == run["decision_valid"]
        decision = {r["level"]:r for r in obj.get("routes", [])}
    if arm=="D" and run["decision_valid"] is False:
        assert all(not r["queries"] for r in routes) and not run["ranked_ids"]
        return []
    flattened, advances = [], {}
    pools, fresh = [], []
    for r in routes:
        level = r["level"]
        qs = r["queries"]
        assert qs
        primary = qs[0]
        assert primary["order"] == LEVELS.index(level)+1
        assert primary["selected"] == expected_primary(r,arm,decision)
        pool, early = [], []
        visited = set()
        for i,q in enumerate(qs):
            pos = tuple(q["selected"])
            assert len(set(pos)) == len(pos) and pos not in visited
            visited.add(pos)
            assert q["check_indices"] == [j for j in range(len(r["groups"])) if j not in pos]
            key = q["page_key"]
            assert key in raw
            if (key,case) not in checked:
                checked[key,case] = check_receipt(physical[key],key,case)
            p = raw[key]
            verify_slots(p,r["groups"],pos)
            assert q["hits"] == [h["id"] for h in p.get("hits", [])]
            assert q["source_started"] == p["started"] and q["source_finished"] == p["finished"]
            duration=(datetime.fromisoformat(p["finished"])-datetime.fromisoformat(p["started"])).total_seconds()
            assert abs(q["source_seconds"]-duration)<0.00001
            expected_status = "error" if checked[key,case]["error"] else ("hits" if q["hits"] else "zero")
            assert q["status"] == expected_status
            if i:
                assert arm in "EFG" and len(r["groups"])==3 and len(pos)==2
                assert qs[i-1]["status"]=="zero" and q["trigger"]=="verified_zero"
            else:
                assert q["trigger"]=="primary"
            flattened.append((q["order"],level,i,pos))
            pool.extend(q["hits"])
            dates = checked[key,case]["id_dates"]
            early.extend(work for work in q["hits"] if dates[work][1] <= CUT[case])
        pools.append(pool)
        fresh.append(early)
        if len(r["groups"])==3 and primary["status"]=="zero":
            if arm=="E":
                advances[level] = list(combinations(range(3), 2))
            elif arm=="F":
                advances[level] = [tuple(sorted(o["keep"])) for o in by_level[level]["alternatives"]]
            elif arm=="G" and run["decision_valid"]:
                advances[level] = [tuple(sorted(o["keep"])) for o in decision[level]["options"]]
    by_step = {(level,i):(order,pos) for order,level,i,pos in flattened}
    budget = 4 if run["budget"]=="equal" else 12
    count = 3
    for step in (1,2,3):
        for r in routes:
            level, qs = r["level"], r["queries"]
            opts = advances.get(level, [])
            if step>len(opts) or len(qs)<step or qs[step-1]["status"]!="zero" or count>=budget:
                assert (level,step) not in by_step
                continue
            count += 1
            assert by_step[level,step] == (count,opts[step-1])
    assert sorted(n for n,*_ in flattened) == list(range(1,count+1))
    unique_requests = {q["page_key"] for r in routes for q in r["queries"]}
    assert len(unique_requests)==count, "Repeated identical requests in one launch"
    assert run["ranked_ids"] == merged(pools)
    return merged(fresh)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--partial", action="store_true", help="Inspect a snapshot while data is still arriving")
    args = parser.parse_args()
    root=HERE/"execution"
    paths=READ(root/"index.json")
    sources={k:HERE/p for k,p in READ(root/"sources.json").items()}
    raw={k:READ(p) for k,p in sources.items()}
    checked, runs, conservative = {}, {}, {}
    counts=Counter()
    for path in paths:
        r=READ(HERE/path)
        key=tuple(r[k] for k in ("cohort","model","case","rep","strategy","budget"))
        assert key not in runs
        runs[key]=r
        try:
            conservative[key]=verify_run(r,raw,checked,sources)
        except Exception as exc:
            raise ValueError(path) from exc
        counts[r["cohort"]]+=1
    for (c,m,x,i,a,b),r in runs.items():
        if c=="fixed":
            assert a in "BCDEG" and r["plan_valid"]
            sibling=runs["system",m,x,i,a,b]
            assert {k:v for k,v in sibling.items() if k!="cohort"}=={k:v for k,v in r.items() if k!="cohort"}
        if b=="equal":
            sib=runs.get((c,m,x,i,a,"natural"))
            if sib is None and args.partial:
                continue
            queries=lambda z: sorted((q["order"],q["page_key"]) for route in z["routes"] for q in route["queries"])
            seq=queries(r)
            assert seq==queries(sib)[:len(seq)]
    expected=set()
    for m,x,i,a,b in product(MODELS,CUT,range(1,4),"ABCDEFG",("equal","natural")):
        expected.add(("system",m,x,i,a,b))
        p=BASE/MODELS[m]/"plans"/f"{x}-B-{i}.json"
        if a in "BCDEG" and READ(p)["valid"]:
            expected.add(("fixed",m,x,i,a,b))
    if not args.partial:
        assert set(runs)==expected, sorted(expected-set(runs))
        assert not READ(root/"pending.json")
    post={(c,w) for (k,c),v in checked.items() for w,dates in v["id_dates"].items() if dates[1]>CUT[c]}
    out=dict(runs=dict(counts),expected_runs=len(expected),missing=len(expected-set(runs)),unique_pages=len({k for k,c in checked}),
             verified_empty=sum(not v["error"] and not v["id_dates"] for v in checked.values()),
             provider_errors=sum(bool(v["error"]) for v in checked.values()), version1_after_cutoff=0,
             later_revision_case_work_pairs=len(post),
             selected_groups_preserved=True,rank_recomputed=True,same_plan_and_feedback_sequence=True)
    if not args.partial:
        out["blinded_prompt_and_feedback_files_checked"] = decision_payloads()
        out["verified_metrics_rows"]=metric_joins(runs,conservative)
    print(json.dumps(out,indent=2))
    if not args.partial:
        (HERE/"audit.json").write_text(json.dumps(out,indent=2)+"\n")


if __name__=="__main__":
    main()
