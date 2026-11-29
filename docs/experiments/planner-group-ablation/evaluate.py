"""Offline scoring. No model or provider calls."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import zip_longest
from pathlib import Path
from plan import HERE, P, CASES, load, save
from inputs.score import score_case

def load_data(data):
    plans=[load(p) for p in sorted((data/"plans").glob("*.json"))]
    refs=load(data/"routes.json")
    pages={p.stem:load(p) for p in sorted((data/"pages").glob("*.json"))}
    return plans, refs, pages

def candidates(refs,pages):
    pool={}
    for r in refs:
        for hit in pages.get(r["page"],{}).get("hits",[]):
            pool[(r["case"],hit["id"])]=hit
    return pool

def blind_pool(data):
    _,refs,pages=load_data(data)
    pool=candidates(refs,pages)
    return [dict(case=c,**pool[c,i]) for c,i in sorted(pool,key=lambda k:sha256(repr(k).encode()).digest())]

def ids(page):
    return [h["id"] for h in page["hits"]]

def merged(pages):
    interleaved=[i for row in zip_longest(*(ids(p) for p in pages)) for i in row if i]
    return list(dict.fromkeys(interleaved))[:P["ranking_depth"]]

def summarize(data):
    plans, refs, pages=load_data(data)
    assert {r["page"] for r in refs}==set(pages),"Retrieval still incomplete"
    known=load(HERE/"inputs/judgments.json")
    labels=load(data/"screening.json") if (data/"screening.json").exists() else {}
    def positive(c, paper):
        return labels.get(c,{}).get(paper,{}).get("grade") in {"direct","component"}
    def judged(c, paper):
        return paper in labels.get(c,{})
    queries=defaultdict(list)
    matched=defaultdict(dict)
    for r in refs:
        key=(r["case"],r["arm"],r["rep"])
        if r["primary"]:queries[key].append(r)
        if len(r["groups"])>2:matched[(*key,r["level"])][r["variant"]]=r
    runs=[]
    for row in plans:
        c,a,rep=row["case"],row["arm"],row["replicate"]
        routes=queries[c,a,rep]
        routes.sort(key=lambda r:["direct_precedent","similar_mechanism","similar_effect"].index(r["level"]))
        receipts=[pages[r["page"]] for r in routes]
        successful=[p for p in receipts if "hits" in p]
        ranking=merged(successful)
        seen={i for p in successful for i in ids(p)}
        scores=score_case(ranking,known[c]["papers"]) if c in known else None
        raw_routes=(row.get("draft") or {}).get("routes",[])
        groups=[len(t["concepts"]) for t in raw_routes if isinstance(t,dict) and
                isinstance(t.get("concepts"),list) and t["concepts"] and
                all(isinstance(g,list) and g and all(isinstance(v,str) and v.strip() for v in g)
                    for g in t["concepts"])]
        runs.append(dict(case=c,arm=a,rep=rep,valid=row["valid"],failure=row.get("error"),
            tokens=row.get("usage",{}),groups=groups,malformed_routes=len(raw_routes)-len(groups),queries=len(receipts),ok=len(successful),
            zero=sum(not p["hits"] for p in successful),raw_hits=sum(len(p["hits"]) for p in successful),
            unique_hits=len(seen),ranking=ranking,known=scores,
            unclear=sum(labels.get(c,{}).get(i,{}).get("grade")=="unclear" for i in ranking),
            screened=sum(judged(c,i) for i in ranking),positive=sum(positive(c,i) for i in ranking)))
    by_arm={}
    pools={}
    for arm in P["caps"]:
        arm_runs=[r for r in runs if r["arm"]==arm]
        pools[arm]={(r["case"],i) for r in arm_runs for i in r["ranking"]}
        by_arm[arm]=dict(valid=sum(r["valid"] for r in arm_runs),total=len(arm_runs),
            group_distribution=dict(Counter(n for r in arm_runs for n in r["groups"])),
            tokens={k:sum(r["tokens"].get(k,0) for r in arm_runs) for k in ("prompt_tokens","completion_tokens","total_tokens")},
            **{k:sum(r[k] for r in arm_runs) for k in ("queries","ok","zero","raw_hits","unique_hits","screened","unclear","positive")})
        by_arm[arm]["known"]={c:{k:sum(r["known"][k] for r in arm_runs if r["case"]==c)
              for k in ("core_hits","partial_hits")} for c in known}
    additions={}
    for a,pool in pools.items():
        added=pool-pools["A"]
        additions[a]=[dict(case=c,id=i,grade=labels.get(c,{}).get(i,{}).get("grade","unjudged"))
                      for c,i in sorted(added)]
        by_arm[a]["unique_pool"]=len(pool)
        by_arm[a]["new_vs_A"]=len(added)
        by_arm[a]["new_vs_A_positive"]=sum(positive(c,i) for c,i in added)
    pairs=[]
    for (c,a,rep,level),variants in matched.items():
        original=variants["original"]
        for v,r in variants.items():
            if v=="original":continue
            l,p=pages[original["page"]],pages[r["page"]]
            if "hits" not in l or "hits" not in p or original["notes"] or r["notes"]:
                pairs.append(dict(case=c,arm=a,rep=rep,level=level,variant=v,comparable=False));continue
            before,after=set(ids(l)),set(ids(p))
            known_ids={x["arxiv_id"].split("v")[0] for x in known.get(c,{}).get("papers",[])}
            pairs.append(dict(case=c,arm=a,rep=rep,level=level,variant=v,comparable=True,removed=r["removed"],
                original_page=original["page"],reduced_page=r["page"],before=len(before),after=len(after),
                gained=sorted(after-before),lost=sorted(before-after),
                positive_before=sum(positive(c,i) for i in before),positive_after=sum(positive(c,i) for i in after),
                judged_before=sum(judged(c,i) for i in before),judged_after=sum(judged(c,i) for i in after),
                known_before=len(before & known_ids),known_after=len(after & known_ids)))
    route_counts=defaultdict(Counter)
    for r in refs:
        if not r["primary"]:
            continue
        p=pages[r["page"]]
        for axis,value in (("level",r["level"]),("count",str(len(r["groups"]))),("case",r["case"])):
            bucket=route_counts[r["arm"]+"/"+axis+"/"+value]
            bucket["queries"]+=1
            if "hits" not in p:continue
            ranked=ids(p)
            bucket.update(ok=1,zero=int(not ranked),candidates=len(ranked),
                          positive=sum(positive(r["case"],i) for i in ranked))
    save(data/"route-metrics.json",dict(sorted(route_counts.items())))
    save(data/"metrics.json",dict(arms=by_arm,runs=runs,additions=additions,pairs=pairs,
         unique_pages=len(pages),page_errors=sum("error" in p for p in pages.values()),blind_pool_size=len(candidates(refs,pages))))
    return by_arm

if __name__=="__main__":
    import json
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=HERE/"data")
    parser.add_argument("--pool",action="store_true")
    args=parser.parse_args()
    if args.pool:
        save(args.output/"blind-pool.json",blind_pool(args.output))
    else:
        print(json.dumps(summarize(args.output),indent=2))
