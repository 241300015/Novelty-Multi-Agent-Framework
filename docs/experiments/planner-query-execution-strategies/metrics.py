"""Aggregate observed strategy traces without mixing cohorts, budgets or candidate labels."""
import json
from collections import Counter, defaultdict
from functools import lru_cache
from pathlib import Path
from itertools import zip_longest

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
POS = {"direct", "component"}
KNOWN_LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")


@lru_cache(maxsize=None)
def read(path):
    return json.loads(path.read_text())


def save(name, obj):
    path = OUT / name
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")


def source_file(path):
    return read(HERE / path) if path else {}


def query_ok(q):
    return q["status"] in ("hits", "zero")


def scores(case, ids, ratings, gold):
    grades = Counter(ratings.get(case, {}).get(i, {}).get("grade", "unjudged") for i in ids)
    seeds = Counter(gold.get(case, {}).get(i) for i in ids)
    return dict(direct=grades["direct"], component=grades["component"],
                positive=grades["direct"] + grades["component"], incidental=grades["incidental"],
                unclear=grades["unclear"], unjudged=grades["unjudged"],
                known_core=seeds["core"], known_partial=seeds["partial"])


def cost(src, default_calls):
    u = src.get("usage") or {}
    return dict(calls=src.get("calls", default_calls if src else 0),
                prompt_tokens=u.get("prompt_tokens", 0), completion_tokens=u.get("completion_tokens", 0),
                seconds=round(src.get("seconds", 0), 3))


def fractions(scores_by_run):
    """Precision among adjudicable items; report uncertainty bounds when evidence is unclear."""
    pos = scores_by_run["positive"]
    known = pos + scores_by_run["incidental"]
    total = known + scores_by_run["unclear"] + scores_by_run["unjudged"]
    def ratio(n, d):
        return round(n / d, 4) if d else None
    return dict(precision_among_resolved=ratio(pos, known), lower=ratio(pos, total),
                upper=ratio(pos + total - known, total))


def summarize_run(trace, ratings, gold):
    case = trace["case"]
    ids = trace["ranked_ids"]
    assert len(ids) == len(set(ids)) and len(ids) <= 20
    plan = source_file(trace.get("planner_source"))
    decision = source_file(trace.get("decision_source"))
    versions = read(HERE / "metadata-versions.json")
    raw_plan=(plan.get("draft") or {}).get("routes") if plan.get("draft") else plan.get("routes")
    if not raw_plan and plan.get("raw_text"):
        try:
            obj=json.loads(plan["raw_text"])
            raw_plan=obj.get("routes") if isinstance(obj,dict) else None
        except ValueError:
            pass
    sizes = Counter()
    unavailable = 0
    for route in raw_plan or []:
        groups=route.get("concepts",route.get("groups")) if isinstance(route,dict) else None
        if isinstance(groups,list) and groups and all(isinstance(g,list) and g and all(isinstance(t,str) and t.strip() for t in g) for g in groups):
            sizes[str(len(groups))]+=1
        else:
            unavailable+=1
    routes = []
    surviving_routes = []
    observed = []
    for route in trace["routes"]:
        qs = route["queries"]
        successful = [q for q in qs if query_ok(q)]
        raw = [i for q in successful for i in q["hits"]]
        unique = list(dict.fromkeys(raw))
        observed.extend(raw)
        surviving_routes.append([i for i in raw if versions.get(case, {}).get(i, {}).get("post_cutoff_revision") is False])
        first_zero = bool(qs and query_ok(qs[0]) and not qs[0]["hits"])
        routes.append(dict(level=route["level"], group_count=len(route["groups"]), ids=unique,
                           queries=len(qs), zero=sum(not q["hits"] for q in successful),
                           errors=len(qs)-len(successful), first_zero=first_zero,
                           recovered=bool(first_zero and unique), any_positive=bool(scores(case, unique, ratings, gold)["positive"]),
                           raw_hits=len(raw), coverage=scores(case, unique, ratings, gold)))
    all_queries = [q for r in trace["routes"] for q in r["queries"]]
    assert all(q["status"] in {"hits","zero","error"} for q in all_queries)
    source_seconds = [q["source_seconds"] for q in all_queries if isinstance(q.get("source_seconds"), (float,int))]
    plan_valid = trace.get("plan_valid",plan.get("valid",trace["valid"]))
    decision_needed = trace.get("decision_valid") is not None or bool(trace.get("decision_source"))
    status = trace["status"]
    conservative = list(dict.fromkeys(i for wave in zip_longest(*surviving_routes) for i in wave if i is not None))[:20]
    return dict(raw_group_sizes=dict(sizes), malformed_groups=unavailable, missing_raw_routes=not raw_plan,
                conservative_rank=conservative,conservative=scores(case,conservative,ratings,gold),
                cohort=trace["cohort"], model=trace["model"], budget=trace["budget"], strategy=trace["strategy"],
                case=case, rep=trace["rep"], status=status, plan_valid=plan_valid, final_valid=plan_valid and trace["status"]!="decision_abort",
                decision_expected=decision_needed, decision_valid=trace.get("decision_valid",decision.get("valid")) if decision_needed else None,
                planner=cost(plan, 1), decision=cost(decision, 1), queries=len(all_queries),
                provider_seconds=round(sum(source_seconds),3), timed_queries=len(source_seconds),
                raw_hits=len(observed), unique_before_cap=len(set(observed)), ranking=ids,
                top={str(k):scores(case,ids[:k],ratings,gold) for k in (5,10,20)}, routes=routes)


def aggregate(rows, ratings, gold, comparisons):
    hits = {(r["case"], i) for r in rows for i in r["ranking"]}
    positive_ids = {(c,i) for c,i in hits if ratings.get(c,{}).get(i,{}).get("grade") in POS}
    specific_ids = {(c,i) for c,i in hits if ratings.get(c,{}).get(i,{}).get("grade") == "direct"}
    b_pos = comparisons.get("B",set())
    others = set().union(*(p for s,p in comparisons.items() if s != rows[0]["strategy"]))
    routes = [route for r in rows for route in r["routes"]]
    def route_summary(part):
        return dict(routes=len(part), queries=sum(x["queries"] for x in part),
                    zero=sum(x["zero"] for x in part), errors=sum(x["errors"] for x in part),
                    first_zero=sum(x["first_zero"] for x in part), recovered=sum(x["recovered"] for x in part),
                    has_positive=sum(x["any_positive"] for x in part),
                    raw_hits=sum(x["raw_hits"] for x in part),
                    positive_route_slots=sum(x["coverage"]["positive"] for x in part))
    pooled = Counter(scores("",[],{},{}))
    for c,i in hits:
        pooled.update(scores(c, [i], ratings, gold))
    top = {}
    for k in (5,10,20):
        summed = Counter()
        for r in rows:
            summed.update(r["top"][str(k)])
        top[str(k)] = dict(**summed, returned=sum(min(k,len(r["ranking"])) for r in rows),
                           occupied_of_available_slots=sum(min(k,len(r["ranking"])) for r in rows)/(k*len(rows)),
                           **fractions(summed))
    sums = {}
    for role in ("planner","decision"):
        sums[role] = {k:round(sum(r[role][k] for r in rows),3) for k in rows[0][role]}
    has_positive = sum(bool(r["top"]["20"]["positive"]) for r in rows)
    raw_group_sizes=Counter()
    for r in rows:raw_group_sizes.update(r["raw_group_sizes"])
    return dict(raw_group_distribution=dict(raw_group_sizes), malformed_group_routes=sum(r["malformed_groups"] for r in rows),
                missing_raw_plans=sum(r["missing_raw_routes"] for r in rows), attempts=len(rows), first_planner_valid=sum(r["plan_valid"] for r in rows),
                final_valid=sum(r["final_valid"] for r in rows), aborted_plans=sum(not r["plan_valid"] for r in rows),
                status_counts=dict(Counter(r["status"] for r in rows)),
                decision_expected=sum(r["decision_expected"] for r in rows),
                decision_valid=sum(r["decision_valid"] is True for r in rows),
                starts_with_positive=has_positive,
                conservative_starts_with_positive=sum(bool(r["conservative"]["positive"]) for r in rows), starts_without_confirmed_positive=len(rows)-has_positive,
                starts_only_incidental=sum(bool(r["ranking"]) and r["top"]["20"]["incidental"]==len(r["ranking"]) for r in rows),
                starts_indeterminate=sum(not r["top"]["20"]["positive"] and bool(r["top"]["20"]["unclear"]+r["top"]["20"]["unjudged"]) for r in rows),
                starts_empty=sum(not r["ranking"] for r in rows), raw_hits=sum(r["raw_hits"] for r in rows),
                per_plan_unique_before_cap=sum(r["unique_before_cap"] for r in rows),
                unique_pool=len(hits), pooled={**pooled, **fractions(pooled)},top=top,
                exclusive_positive=sorted(positive_ids-others), new_positive_vs_B=sorted(positive_ids-b_pos),
                lost_positive_vs_B=sorted(b_pos-positive_ids),
                lost_direct_vs_B=sorted((c,i) for c,i in b_pos-specific_ids if ratings[c][i]["grade"]=="direct"),
                model_cost=sums, logical_provider_seconds=round(sum(r["provider_seconds"] for r in rows),3),
                routes=route_summary(routes), by_level={l:route_summary([x for x in routes if x["level"]==l]) for l in KNOWN_LEVELS},
                by_group_count={n:route_summary([x for x in routes if x["group_count"]==n]) for n in sorted({x["group_count"] for x in routes})})


def paired(rows, ratings, gold):
    lookup = {(r["cohort"],r["model"],r["case"],r["rep"],r["budget"],r["strategy"]):r for r in rows}
    results = []
    for r in rows:
        if r["cohort"]!="fixed" or r["strategy"]=="B": continue
        ref = lookup.get((r["cohort"],r["model"],r["case"],r["rep"],r["budget"],"B"))
        if ref is None: continue
        baseline = {x["level"]:x for x in ref["routes"]}
        for route in r["routes"]:
            b = baseline.get(route["level"])
            if not b: continue
            x,y=set(b["ids"]),set(route["ids"])
            c=r["case"]
            results.append(dict(model=r["model"], budget=r["budget"], case=c, rep=r["rep"], strategy=r["strategy"],
                level=route["level"], groups=route["group_count"], b_query_ok=b["queries"]>0 and not b["errors"],
                b_zero=bool(b["first_zero"]), comparable_route=route["queries"]>0 and not route["errors"],
                found=bool(y), positive=bool(route["coverage"]["positive"]), added=scores(c,y-x,ratings,gold),
                lost=scores(c,x-y,ratings,gold), lost_positive_ids=sorted(i for i in x-y if ratings[c][i]["grade"] in POS)))
    return results


def rank_displacement(rows, ratings):
    """Compare final rankings on the very same fixed draft and date, including direct papers."""
    indexed = {(r["model"],r["case"],r["rep"],r["budget"],r["strategy"]):r for r in rows if r["cohort"]=="fixed"}
    result=[]
    for key,r in sorted(indexed.items()):
        if r["strategy"]=="B": continue
        b=indexed.get((*key[:4],"B"))
        if not b: continue
        old,new=set(b["ranking"]), set(r["ranking"])
        queried={i for t in r["routes"] for i in t["ids"]}
        def describe(i):
            return dict(id=i, grade=ratings.get(r["case"],{}).get(i,{}).get("grade","unjudged"),
                        b_rank=b["ranking"].index(i)+1, retrieved_by_strategy=i in queried)
        result.append(dict(model=r["model"],budget=r["budget"],case=r["case"],rep=r["rep"],strategy=r["strategy"],
                           original=len(old),retained=len(old&new),lost=[describe(i) for i in sorted(old-new)]))
    return result


def main():
    OUT.mkdir(exist_ok=True)
    ratings = read(HERE/"ratings.json")
    seed = read(HERE.parent/"planner-group-ablation"/"inputs"/"judgments.json")
    gold = {c:{p["arxiv_id"].split("v")[0]:p["grade"] for p in spec["papers"]} for c,spec in seed.items()}
    rows = [summarize_run(read(HERE / p),ratings,gold) for p in read(HERE/"execution"/"index.json")]
    save("runs.json",rows)
    save("paired-routes.json",paired(rows,ratings,gold))
    save("displacement.json",rank_displacement(rows,ratings))
    blocks = defaultdict(list)
    for r in rows:
        for c in ("all",r["case"]):
            blocks[r["cohort"],r["model"],r["budget"],c].append(r)
    aggregate_rows = []
    for (cohort,model,budget,case),block in sorted(blocks.items()):
        by_strategy = defaultdict(list)
        for r in block: by_strategy[r["strategy"]].append(r)
        pmap = {s:{(r["case"],i) for r in group for i in r["ranking"] if ratings.get(r["case"],{}).get(i,{}).get("grade") in POS}
                for s,group in by_strategy.items()}
        for s,group in sorted(by_strategy.items()):
            aggregate_rows.append(dict(cohort=cohort, model=model,budget=budget,case=case,strategy=s,
                                       **aggregate(group,ratings,gold,pmap)))
    save("aggregates.json",aggregate_rows)
    observed=[]
    for f in sorted((HERE/"model-runs").glob("*/*/*.json")):
        if f.parent.name not in {"D","F","G"}: continue
        row=read(f)
        past=row.get("prior_auth_failures",[])
        for index,item in enumerate([*past,row]):
            observed.append(dict(source=str(f.relative_to(HERE)),index=index,model=f.parent.parent.name,
                strategy=f.parent.name,case=row["case"],rep=row.get("replicate", row.get("rep",int(f.stem.rsplit("-",1)[1]))),succeeded=item.get("valid",False),
                http_response_received=bool(item.get("response")),error_type=(item.get("error") or {}).get("type"),
                archived_transport_failure=index<len(past), **cost(item,1)))
    save("live-model-costs.json",observed)


if __name__=="__main__":
    main()
