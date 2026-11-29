"""Budget-oblivious offline simulation with the two earlier studies' real arXiv receipts."""
import argparse
from collections import Counter, defaultdict
from datetime import datetime
from functools import lru_cache
from itertools import zip_longest
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
CONFIG = json.loads((HERE / "protocol.json").read_text())
LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
PAIR_ORDER = ((0,1),(0,2),(1,2))
DIRECT = ("FB0","FB1","FB2")
NATIVE_B = ("FB1","FB2","FB3","FB4","FB5","H1-strict-first","H1-broad-first",
            "H2-fixed-all","LOW_ONLY","DUP_ONLY","DECLINE_ONLY")
F_VARIANTS = ("FB6-original","FB6-new")


def read(path):
    return json.loads(path.read_text())


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2)+"\n")


def ranked(rows, depth=20):
    routes = [[i for q in rows if q["level"] == level for i in q["hits"]] for level in LEVELS]
    return list(dict.fromkeys(i for group in zip_longest(*routes) for i in group if i))[:depth]


class Archive:
    def __init__(self, root):
        self.root = root.resolve()
        self.old = self.root / "planner-group-ablation"
        self.prev = self.root / "planner-query-execution-strategies"
        sys.path.insert(0, str(self.prev))
        sys.path.insert(1, str(self.old))
        from execute import request, verified_empty
        self.request = request
        self.verified_empty = verified_empty
        self.files = {p.stem:p for folder in (self.old/"data/pages", self.old/"local-data/pages",
                                                self.prev/"execution/pages") for p in folder.glob("*.json")}
        self.used = set()

    @lru_cache(maxsize=None)
    def page(self, key):
        p=self.files[key]
        row=read(p)
        status="error"
        if row.get("http_status")==200 and "hits" in row and "error" not in row:
            if row["hits"]:
                status="hits"
            elif self.verified_empty(p.with_suffix(".html.gz")):
                status="zero"
        self.used.add(key)
        ids=[h["id"] for h in row["hits"]] if status=="hits" else []
        elapsed=(datetime.fromisoformat(row["finished"])-datetime.fromisoformat(row["started"])).total_seconds()
        return status, ids, elapsed, row


def groups_and_options(draft, strategy):
    is_f=strategy in F_VARIANTS
    raw=draft["routes"] if is_f else draft["draft"]["routes"]
    routes=[]
    for r in sorted(raw,key=lambda r:LEVELS.index(r["level"])):
        groups=r["groups"] if is_f else r["concepts"]
        full=tuple(range(len(groups)))
        opts=[full]
        if len(groups)==3:
            if strategy=="FB2":
                opts=[PAIR_ORDER[0]]
            elif strategy in ("H1-strict-first",):
                opts=[full,PAIR_ORDER[0]]
            elif strategy in ("H1-broad-first","FB4"):
                opts=[PAIR_ORDER[0],full]
            elif strategy in F_VARIANTS:
                opts += [tuple(a["keep"]) for a in r["alternatives"]]
            elif strategy not in DIRECT:
                opts += list(PAIR_ORDER)
        assert len(set(opts)) == len(opts)
        routes.append((r, groups, opts))
    return routes


def signals(status, hits, fresh, previous):
    return dict(zero=status=="zero",low=status=="hits" and 1<=len(hits)<=2,
                duplicates=status=="hits" and len(hits)>=2 and (len(hits)-len(fresh))*4>=3*len(hits),
                declining=status=="hits" and previous is not None and len(fresh)<=1 and len(fresh)<previous)


def next_reason(strategy, q):
    if q["status"]=="error": return None
    if strategy=="FB4": return "positive_pair" if q["status"]=="hits" else None
    if strategy in ("H1-strict-first","H1-broad-first","H2-fixed-all"): return "scheduled"
    field={"LOW_ONLY":"low","DUP_ONLY":"duplicates","DECLINE_ONLY":"declining"}.get(strategy,"zero")
    return field if q["signals"][field] else None


def address(root, model, case, rep, strategy):
    native = strategy=="FB0" and "A" or "B"
    return (root.prev/"model-runs"/model/"F"/f"{case}-{rep}.json" if strategy in F_VARIANTS else
            root.old/("data" if model=="luna" else "local-data")/"plans"/f"{case}-{native}-{rep}.json")


def simulate(archive, model, case, rep, strategy):
    path=address(archive, model, case, rep, strategy)
    draft=read(path)
    usage=draft.get("usage",{})
    out=dict(model=model,case=case,rep=rep,strategy=strategy,plan_valid=draft["valid"],
             planner_source=str(path.relative_to(archive.root)),model_calls=draft.get("calls",1),
             historical_auth_retries=draft.get("retries",0),input_tokens=usage.get("prompt_tokens",0),
             output_tokens=usage.get("completion_tokens",0),plan_seconds=draft["seconds"],
             queries=[],routes=[],physical_model_calls=0,physical_provider_calls=0)
    if not draft["valid"]:
        out["status"]="planner_abort"
        return out
    routes=groups_and_options(draft,strategy)
    choices=[]
    for r,g,opts in routes:
        options=[]
        for ids in opts:
            key,job=archive.request(case,[g[i] for i in ids])
            options.append(dict(selected=list(ids),page_key=key,query=job["query"]))
        out["routes"].append(dict(level=r["level"],groups=g,universe=options))
        choices.append(options)
    order=range(len(routes))
    if strategy in ("FB3","FB4","FB6-new"):
        steps=[(i,j) for i in order for j in range(len(choices[i]))]
    else:
        steps=[(i,j) for j in range(4) for i in order if j<len(choices[i])]
    seen=set()
    previous=None
    reasons=["initial"]*len(routes)
    for index,j in steps:
        reason=reasons[index]
        if not reason: continue
        opt=choices[index][j]
        key=opt["page_key"]
        status,hits,elapsed,page=archive.page(key)
        assert opt["query"]==page["query"] or opt["query"].casefold()==page["query"].casefold()
        fresh=[i for i in hits if i not in seen]
        q=dict(level=routes[index][0]["level"],kind="full" if len(opt["selected"])==len(routes[index][1]) else "pair",
               **opt, hits=hits,status=status,source_seconds=elapsed,trigger=reason,order=len(out["queries"])+1,
               prior_overlap=len(hits)-len(fresh),new_ids=fresh,previous_success_new=previous,
               signals=signals(status,hits,fresh,previous),origin_started=page["started"],origin_finished=page["finished"])
        seen.update(hits)
        if status!="error": previous=len(fresh)
        reasons[index]=next_reason(strategy,q)
        out["queries"].append(q)
    out["status"]="provider_error" if any(q["status"]=="error" for q in out["queries"]) else "completed"
    return out


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--archive-root",type=Path,required=True,help="Historical checkout docs/experiments directory")
    args=p.parse_args()
    archive=Archive(args.archive_root)
    logs=[]
    checks=Counter()
    for model in CONFIG["models"]:
        for case in CONFIG["cases"]:
            for rep in CONFIG["replicates"]:
                for strategy in ("FB0",*NATIVE_B,*F_VARIANTS):
                    run=simulate(archive,model,case,rep,strategy)
                    if strategy.startswith("FB"):
                        logs.append(dict(cohort="system",**run))
                    if strategy in NATIVE_B and run["plan_valid"]:
                        logs.append(dict(cohort="fixed",**run))
                    old_letter={"FB0":"A","FB1":"B","FB2":"C","FB5":"E","FB6-original":"F"}.get(strategy)
                    if not old_letter: continue
                    for budget in ("equal","natural"):
                        legacy=read(archive.prev/"execution/system"/model/f"{case}-{old_letter}-{rep}-{budget}.json")
                        observed=run["queries"][:4 if budget=="equal" else 12]
                        archived=sorted([q for route in legacy["routes"] for q in route["queries"]], key=lambda q:q["order"])
                        assert [q["page_key"] for q in observed]==[q["page_key"] for q in archived], (model,case,rep,strategy,budget)
                        assert ranked(observed)==legacy["ranked_ids"]
                        checks[f"{old_letter}-{budget}"]+=1
    with (HERE/"traces.jsonl").open("w") as f:
        for run in logs: f.write(json.dumps(run,ensure_ascii=False,separators=(",",":"))+"\n")
    write(HERE/"source-index.json",{key:str(archive.files[key].relative_to(archive.root)) for key in sorted(archive.used)})
    write(HERE/"verification.json",dict(
        old_prefix_queries_and_rankings_reproduced=checks,
        distinct_receipts=len(archive.used),receipt_status=Counter(archive.page(k)[0] for k in archive.used),
        counts=Counter(r["cohort"] for r in logs),logical_cases=CONFIG["cases"],new_provider_calls=0,new_model_calls=0))


if __name__=="__main__":main()
