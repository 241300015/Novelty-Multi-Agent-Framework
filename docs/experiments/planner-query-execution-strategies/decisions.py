"""D: blinded semantic selection; G: model choice after verified primary-query zero.

One complete decision per affected plan, batched across its eligible routes. The model
may stop a G route, pick one pair, or preauthorize other pairs on subsequent real zeros.
No label, retrieved paper or downstream summary is sent to either model.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
from pathlib import Path

from model_runtime import NEW, OLD, call, configure, load, plan, save


def eligible(model, case, rep, strategy, receipt_index=None):
    folder = OLD / ("data" if model=="luna" else "local-data")
    src = folder/"plans"/f"{case}-B-{rep}.json"
    draft = load(src)
    if not draft["valid"]:
        return [], {}
    routes, evidence = [], {}
    for r in draft["draft"]["routes"]:
        if len(r["concepts"]) != 3:
            continue
        item = dict(level=r["level"], purpose=r["purpose"], verify_on_read=r["verify_on_read"],
                    groups=r["concepts"])
        if strategy == "G":
            ref = receipt_index[case,rep,r["level"]]
            p = folder/"pages"/(ref["page"]+".json")
            page = load(p)
            if page.get("http_status") != 200 or page.get("hits") != [] or page.get("error") or ref["notes"]:
                continue
            item["observed"] = dict(query=ref["query"], hit_count=0, provider_status="success",
                                    cutoff=plan.CASES[case]["last_day"])
            evidence[r["level"]] = dict(page=ref["page"], sha256=sha256(p.read_bytes()).hexdigest())
        routes.append(item)
    return routes,evidence


def messages(case, routes, strategy):
    intro = ("You are selecting search groups in advance, before any retrieval. For EACH input route choose exactly "
             "one unordered pair of group indices. Prioritize technically informative and searchable conditions "
             "for this route's purpose. Use meaning, not just position. Preserve the remaining group's meaning "
             "as a verification question for document reading.")
    if strategy == "G":
        intro = ("You are deciding how to respond to a verified real zero-hit search. For EACH provided route, "
                 "use the primary query and its observed zero to decide whether to stop or try a pair of groups. "
                 "You may authorize up to three distinct two-group queries in priority order. A later query will "
                 "only execute if the previous query had a confirmed zero and budget remains. Return an empty "
                 "options list to stop. Explain your decision using this route's actual concepts and search feedback.")
    schema = {"routes":[{"level":"<same as input>","reason":"<route-specific rationale>",
                         "options":[{"keep":[0,1],"purpose":"<why search this pair>",
                                     "check":"<concrete reading question about omitted group>"}]}]}
    system = (intro+" Each input route has exactly three groups, with zero-based indices 0, 1, 2. "
              "Copy its level exactly once. Each keep must be a JSON array of two distinct integers in [0,2]. "
              "Use only the provided concepts. An unmentioned feature in an abstract is unknown. "
              "Return only one JSON object following this structural example (indices illustrative): "
              +json.dumps(schema))
    user = json.dumps(dict(research_input=plan.CASES[case]["payload"],routes=routes),ensure_ascii=False)
    return [dict(role="system",content=system),dict(role="user",content=user)]


def nonempty(obj, k):
    if not isinstance(obj.get(k),str) or not obj[k].strip():
        raise ValueError(f"Missing or invalid {k}")
    return obj[k].strip()


def normalize(raw, source, strategy):
    parsed=json.loads(raw)["routes"]
    levels=[r["level"] for r in source]
    if not isinstance(parsed,list) or sorted(r["level"] for r in parsed)!=sorted(levels):
        raise ValueError("Must cover all and only the submitted route levels exactly once")
    result=[]
    for entry in parsed:
        choices=entry["options"]
        if not isinstance(choices,list) or len(choices)>3 or (strategy=="D" and len(choices)!=1):
            raise ValueError("Unexpected number of query options")
        used=set()
        options=[]
        for choice in choices:
            keep=choice["keep"]
            if (not isinstance(keep,list) or len(keep)!=2 or any(type(i)!=int or i not in range(3) for i in keep)
                or keep[0]==keep[1]):
                raise ValueError(f"Invalid 0-based pair {keep!r}")
            pair=tuple(sorted(keep))
            if pair in used:
                raise ValueError("Repeated pair")
            used.add(pair)
            options.append(dict(keep=list(pair),purpose=nonempty(choice,"purpose"),check=nonempty(choice,"check")))
        result.append(dict(level=entry["level"],reason=nonempty(entry,"reason"),options=options))
    return result


def run(model, case, rep, strategy, refs):
    dst=NEW/"model-runs"/model/strategy/f"{case}-{rep}.json"
    if dst.exists():
        return
    eligible_routes,receipts=eligible(model,case,rep,strategy,refs)
    if not eligible_routes:
        return
    row=call(model,messages(case,eligible_routes,strategy))
    row.update(strategy=strategy,case=case,rep=rep,source=f"{case}-B-{rep}.json",
               eligible_levels=[r["level"] for r in eligible_routes],receipts=receipts,routes=[])
    if not row.get("error"):
        try:
            row["routes"]=normalize(row["raw_text"],eligible_routes,strategy)
            row["valid"]=True
        except (KeyError,ValueError,TypeError,AttributeError) as exc:
            row["error"]={"type":type(exc).__name__,"message":str(exc)}
    save(dst,row)
    print(strategy,model,case,rep,row['valid'],flush=True)


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--model",choices=["luna","qwen"],required=True)
    parser.add_argument("--strategy",choices=["D","G"],required=True)
    parser.add_argument("--env-file",type=Path)
    parser.add_argument("--workers",type=int,default=2)
    args=parser.parse_args()
    configure(args.env_file)
    index=None
    if args.strategy=="G":
        folder=OLD/("data" if args.model=="luna" else "local-data")
        index={(r["case"],r["rep"],r["level"]):r for r in load(folder/"routes.json")
               if r["arm"]=="B" and r["primary"]}
    jobs=[(args.model,c,rep,args.strategy,index) for c,a,rep in plan.schedule() if a=="B"]
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        list(pool.map(lambda job:run(*job),jobs))

if __name__=="__main__":
    main()
