"""Replay frozen, matched planning drafts with a shared, budgeted arXiv executor."""
import argparse
import gzip
import hashlib
import re
import json
import os
import sys
from functools import lru_cache
from datetime import datetime
from itertools import zip_longest
from pathlib import Path

STUDY = Path(__file__).resolve().parent
ARCHIVE = STUDY.parent / "planner-group-ablation"
OUT = STUDY / "execution"
sys.path.insert(0, str(ARCHIVE))
from plan import CASES, P, load
from search import compile_groups, Capture, ArxivWebSearchTool, build_arxiv_web_session, stamp, translate_arxiv_query

LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
MODELS = {"luna": "data", "qwen": "local-data"}
PAIRS = ((0, 1), (0, 2), (1, 2))
@lru_cache(maxsize=None)
def verified_empty(path):
    markup = gzip.decompress(path.read_bytes()).decode()
    headings = re.findall(r"<h1\b[^>]*>(.*?)</h1>", markup, re.S | re.I)
    return any(" ".join(heading.split()).casefold() == "sorry, your query returned no results" for heading in headings)



def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(path)


def relative(path):
    return os.path.relpath(path, STUDY)


def request(case, groups):
    query = compile_groups(groups)
    web = translate_arxiv_query(query, page_size=P["web_page_size"])
    if web.notes:
        raise ValueError(f"Unexpected change in arXiv translation: {web.notes}")
    params = dict(web.params, **{"date-filter_by": "date_range", "date-from_date": "1991-01-01",
                                 "date-to_date": CASES[case]["last_day"], "date-date_type": "submitted_date_first"})
    key = hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()[:24]
    return key, dict(case=case, query=query, params=params, notes=[])


class Receipts:
    def __init__(self, online):
        self.paths = {}
        for directory in [ARCHIVE/v/"pages" for v in MODELS.values()] + [OUT/"pages"]:
            for path in directory.glob("*.json"):
                self.paths[path.stem] = path
        self.session = build_arxiv_web_session({"web_min_interval_seconds":8, "web_max_retries":1}) if online else None
        self.used = set()

    def get(self, case, groups, fresh_allowed):
        key, job = request(case, groups)
        if key not in self.paths:
            if not fresh_allowed:
                raise ValueError(f"Frozen query missing in original experiment {key}")
            if not self.session:
                raise MissingReceipt(key)
            path = OUT/"pages"/(key+".json")
            path.parent.mkdir(exist_ok=True, parents=True)
            capture = Capture(self.session, job, path.with_suffix(".html.gz"))
            row = dict(**job, started=stamp())
            previous_events = len(self.session.stats()["events"])
            try:
                results = ArxivWebSearchTool(session=capture, page_size=P["web_page_size"]).search(
                    job["query"], limit=P["per_query_limit"])
                if capture.status != 200 or (not results and not verified_empty(path.with_suffix(".html.gz"))):
                    raise ValueError("No verified HTTP-200 result page or zero-hit marker")
                row["hits"] = [dict(id=h.document_id, version=h.external_id, title=h.title,
                                    abstract=h.abstract, year=h.year) for h in results]
            except Exception as exc:
                row["error"] = str(exc)
            row.update(finished=stamp(), url=getattr(capture, "url", None), http_status=getattr(capture, "status", None))
            row["provider_events"] = self.session.stats()["events"][previous_events:]
            save(path, row)
            self.paths[key] = path
            print("arXiv", key, row.get("error", len(row.get("hits", []))), flush=True)
        row = load(self.paths[key])
        assert row["params"] == job["params"]
        if row.get("hits") == [] and not verified_empty(self.paths[key].with_suffix(".html.gz")):
            raise ValueError(f"Archive lacks a verified zero-result heading: {key}")
        self.used.add(key)
        return key, row

    def manifest(self):
        save(OUT/"sources.json", {k: relative(self.paths[k]) for k in sorted(self.used)})
        fresh = list((OUT/"pages").glob("*.json"))
        rows={f.stem: load(f) for f in fresh}
        events=[e for row in rows.values() for e in row.get("provider_events", []) if e["event_type"]=="physical_request"]
        legacy=OUT/"initial-session.json"
        prior_keys=set(load(legacy)["keys"]) if legacy.exists() else set()
        uninstrumented={key for key,row in rows.items() if "provider_events" not in row}
        verified_prior=uninstrumented and uninstrumented==prior_keys
        attempts=len(events)+(len(prior_keys) if verified_prior else 0)
        save(OUT/"physical.json", dict(
            new_page_acquisitions=len(fresh), new_page_errors=sum("error" in row for row in rows.values()),
            archived_keys_used=sum(self.paths[k].parent != OUT/"pages" for k in self.used),
            event_instrumented_acquisitions=len(rows)-len(uninstrumented),
            event_observed_physical_attempts=len(events),
            inferred_http200_first_session=len(prior_keys) if verified_prior else 0,
            physical_http_attempts=attempts if verified_prior or not uninstrumented else None,
            retries=sum(e["attempt"]>1 for e in events) if verified_prior or not uninstrumented else None,
            logical_limit_per_route=P["per_query_limit"], physical_retry_limit=1,
            note="First-session retry inference is in initial-session.json. Later physical attempts have provider_events. Origin time includes scheduler wait and any internal retries."))


class MissingReceipt(Exception):
    pass


def rank(routes):
    # Earlier successful queries take priority within their own route; preserve natural route interleaving.
    by_route = [[work for q in route["queries"] for work in q["hits"]] for route in routes]
    interleaved = (work for triplet in zip_longest(*by_route) for work in triplet if work is not None)
    return list(dict.fromkeys(interleaved))[:P["ranking_depth"]]


def decode_routes(row, strategy):
    if strategy == "F":
        original = row["routes"]
    else:
        original = row["draft"]["routes"]
    normalized = []
    for r in sorted(original, key=lambda r: LEVELS.index(r["level"])):
        normalized.append(dict(level=r["level"], purpose=r.get("purpose", ""),
            groups=r.get("groups", r.get("concepts")), verify_on_read=r.get("verify_on_read", " ".join(r.get("checks", []))),
            alternatives=r.get("alternatives", []), queries=[]))
    assert tuple(r["level"] for r in normalized) == LEVELS
    return normalized


def send_query(receipts, run, route, selected, purpose, check, trigger):
    all_groups = route["groups"]
    selected = sorted(selected)
    assert len(set(selected)) == len(selected) and all(0 <= i < len(all_groups) for i in selected)
    key, page = receipts.get(run["case"], [all_groups[i] for i in selected], run["strategy"]=="F")
    hits = [h["id"] for h in page.get("hits", [])]
    if "error" in page or page.get("http_status") != 200:
        status = "error"
    else:
        assert "hits" in page
        status = "hits" if hits else "zero"
    omitted = [i for i in range(len(all_groups)) if i not in selected]
    elapsed = (datetime.fromisoformat(page["finished"])-datetime.fromisoformat(page["started"])).total_seconds()
    q = dict(order=1+sum(len(r["queries"]) for r in run["routes"]), selected=selected,
             check_indices=omitted, check=check, purpose=purpose, trigger=trigger, hits=hits,
             page_key=key, query=page["query"], url=page["url"], status=status,
             source_started=page["started"], source_finished=page["finished"], source_seconds=elapsed)
    if status == "error":
        q["error"] = page.get("error", "Unrecognized provider response")
    route["queries"].append(q)
    return status


def selected_option(route, keep):
    omitted = [group for i,group in enumerate(route["groups"]) if i not in keep]
    return dict(keep=keep, purpose=route["purpose"],
                check="; ".join(" OR ".join(group) for group in omitted) if omitted else route["verify_on_read"])


def load_decision(run, wanted):
    if not wanted:
        return {}
    name=f"{run['case']}-{run['rep']}.json"
    path=STUDY/"model-runs"/run["model"]/run["strategy"]/name
    if not path.exists():
        raise MissingReceipt(relative(path))
    obj=load(path)
    run["decision_source"]=relative(path)
    run["decision_valid"]=obj["valid"]
    if not obj["valid"]:
        run["status"]="decision_abort"
        return {}
    decisions={r["level"]:r for r in obj["routes"]}
    assert wanted<=set(decisions), (path,wanted,decisions)
    return decisions


def execute(receipts, model, case, strategy, rep, budget):
    path = (STUDY/"model-runs"/model/"F"/f"{case}-{rep}.json" if strategy=="F" else
            ARCHIVE/MODELS[model]/"plans"/f"{case}-{'A' if strategy=='A' else 'B'}-{rep}.json")
    if not path.exists():
        raise MissingReceipt(relative(path))
    row=load(path)
    valid=row["valid"]
    out=dict(model=model,case=case,strategy=strategy,rep=rep,budget=budget,plan_valid=valid,valid=valid,
             status="completed" if valid else "planner_abort",decision_valid=None,
             planner_source=relative(path),decision_source=None,ranked_ids=[],routes=[])
    if not valid:
        return out
    routes=out["routes"]=decode_routes(row,strategy)
    triples={r["level"] for r in routes if len(r["groups"])==3}
    decisions=load_decision(out, triples) if strategy=="D" else {}
    if out["status"]=="decision_abort":
        return out
    for r in routes:
        keep=list(range(len(r["groups"])))
        option=selected_option(r, keep)
        if len(keep)==3 and strategy=="D":
            option=decisions[r["level"]]["options"][0]
        elif len(keep)==3 and strategy=="C":
            option=selected_option(r,[0,1])
        send_query(receipts,out,r,option["keep"],option["purpose"],option["check"],"primary")
    if strategy=="G":
        zeros={r["level"] for r in routes if r["level"] in triples and r["queries"][0]["status"]=="zero"}
        decisions=load_decision(out,zeros)
    alternatives={}
    for r in routes:
        if len(r["groups"])!=3 or r["queries"][0]["status"]!="zero":
            continue
        if strategy=="E":
            alternatives[r["level"]]=[selected_option(r,list(pair)) for pair in PAIRS]
        elif strategy=="F":
            alternatives[r["level"]]=r["alternatives"]
        elif strategy=="G" and out["decision_valid"]:
            alternatives[r["level"]]=decisions[r["level"]]["options"]
    # One step per still-zero route per round, preserving route priority at the budget boundary.
    limit=4 if budget=="equal" else 12
    for step in range(3):
        for r in routes:
            options=alternatives.get(r["level"],[])
            if step>=len(options) or r["queries"][-1]["status"]!="zero":
                continue
            if sum(len(r["queries"]) for r in routes)>=limit:
                break
            option=options[step]
            assert len(option["keep"])==2
            send_query(receipts,out,r,option["keep"],option["purpose"],option["check"],"verified_zero")
    out["ranked_ids"]=rank(routes)
    if any(q["status"]=="error" for r in routes for q in r["queries"]):
        out["status"]="provider_error"
    return out


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--online",action="store_true",help="Acquire previously unseen F queries from arXiv.")
    parser.add_argument("--strategies",default="ABCDEFG")
    args=parser.parse_args()
    receipts=Receipts(args.online)
    pending=[]
    for rep in range(1,4):
        for case in CASES:
            for model in MODELS:
                for strategy in args.strategies:
                    for budget in ("equal","natural"):
                        try:
                            result=execute(receipts,model,case,strategy,rep,budget)
                        except MissingReceipt as exc:
                            pending.append([model,case,strategy,rep,budget,str(exc)])
                            continue
                        for cohort in ("fixed","system"):
                            if cohort=="fixed" and (strategy not in "BCDEG" or not result["plan_valid"]):
                                continue
                            path=OUT/cohort/model/f"{case}-{strategy}-{rep}-{budget}.json"
                            save(path,dict(cohort=cohort,**result))
    previous_pending=load(OUT/"pending.json") if (OUT/"pending.json").exists() else []
    pending.extend(row for row in previous_pending if row[2] not in args.strategies)
    unresolved={tuple(row[:5]) for row in pending}
    traces=[]
    for trace_path in sorted(p for part in ("fixed","system") for p in (OUT/part).glob("*/*.json")):
        run=load(trace_path)
        if (run["model"],run["case"],run["strategy"],run["rep"],run["budget"]) in unresolved:
            continue
        traces.append(trace_path)
        receipts.used.update(q["page_key"] for route in run["routes"] for q in route["queries"])
    receipts.manifest()
    save(OUT/"index.json", [relative(p) for p in traces])
    save(OUT/"pending.json",pending)
    print("traces",len(load(OUT/"index.json")),"pending",len(pending),flush=True)


if __name__=="__main__":
    main()
