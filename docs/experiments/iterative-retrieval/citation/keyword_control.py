"""Replay a frozen keyword widening control over archived, dated arXiv receipts."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
QUERY_CAP = READ_CAP = 8


def read(path):
    return json.loads(path.read_text())


def schedule(case, archive, records):
    def trace(rep):
        return read(archive/"execution/system/luna"/f"{case}-E-{rep}-natural.json")
    initial = trace(1)
    used = {q["page_key"] for r in initial["routes"] for q in r["queries"]}
    queue = []
    def add(key, level, rep, selected, phase):
        if key in used:
            return
        used.add(key)
        queue.append(dict(page_key=key, route=level, replicate=rep, selected=selected, phase=phase))
    # Preserve E's round-robin traversal across routes, and its lexicographic pair order.
    for drop in (3, 2, 1):
        for level in LEVELS:
            for row in records:
                if (row["case"],row["arm"],row["rep"],row["level"],row["variant"]) != (
                         case,"B",1,level,f"drop_{drop}"):
                    continue
                if len(row["groups"])==3:
                    add(row["page"],level,1,[j for j in range(3) if j!=drop-1],"unused_rep1_pair")
    for rep in (2, 3):
        queries = sorted(((q,r["level"]) for r in trace(rep)["routes"] for q in r["queries"]),
                         key=lambda item:item[0]["order"])
        for q, level in queries:
            add(q["page_key"],level,rep,q["selected"],"replicated_keyword_route")
    return initial, queue


def run(archive, recover_v1=False):
    ablation=archive.parent/"planner-group-ablation"
    records=read(ablation/"data/routes.json")
    seeds=read(HERE/"seeds-input.json")
    ratings=read(archive/"ratings.json"); versions=read(archive/"metadata-versions.json")
    labels=read(ablation/"inputs/judgments.json")
    sources=read(archive/"execution/sources.json")
    result={}
    pooled={}
    for case, spec in seeds.items():
        initial,queue=schedule(case,archive,records)
        assert [p["id"] for p in spec["natural"]]==initial["ranked_ids"][:2]
        metadata={}
        def receipt(key):
            path=ablation/"data/pages"/(key+".json")
            if not path.exists():
                path=archive/sources[key]
            data=read(path)
            assert data["case"]==case and data["params"]["date-to_date"]==spec["cutoff"]
            for h in data.get("hits",[]):
                metadata[h["id"]]=h
            return data,path
        for r in initial["routes"]:
            for q in r["queries"]:
                receipt(q["page_key"])
        for seed in spec["controlled"]:
            src=read(archive/"execution/system/luna"/f'{case}-{seed["source_strategy"]}-{seed["rep"]}-natural.json')
            for r in src["routes"]:
                for q in r["queries"]:
                    if seed["id"] in q["hits"]:
                        key=q["page_key"]
                        path=archive/sources[key]
                        for h in read(path)["hits"]:
                            if h["id"]==seed["id"]:metadata[h["id"]]=h
        def annotated(work):
            v=versions[case][work]; ref=metadata[work]
            assert v["v1_within_cutoff"], (case,work)
            core=next((p["grade"] for p in labels.get(case,{}).get("papers",[])
                      if p["arxiv_id"].split("v")[0]==work),None)
            grade=ratings.get(case,{}).get(work,{}).get("grade","unjudged")
            # ID matches use dated v1 provenance. Technical judgments require a dated abstract.
            dated=not v["post_cutoff_revision"]
            pooled[case,work]=dict(case=case,work_id=work,arxiv_id=work,title=ref["title"],
                                   abstract=ref["abstract"] if dated else "",first_date=v["first"],
                                   cutoff=spec["cutoff"],latest=v["latest"],
                                   evidence_version="archive_pre_cutoff" if dated else "post_cutoff_revision")
            return dict(id=work,title=ref["title"],url="https://arxiv.org/abs/"+work,
                        first=v["first"],latest=v["latest"],post_cutoff_revision=not dated,
                        grade=grade if dated else "unknown_version",benchmark_by_id=core,
                        grade_source="frozen local title/abstract" if dated else "displayed version postdates cutoff")
        cohorts={}
        for cohort in ("controlled","natural"):
            starting=initial["ranked_ids"] if cohort=="natural" else [p["id"] for p in spec["controlled"]]
            seen=set(starting)
            added=[]; traces=[]; seconds=0
            for item in queue:
                if len(traces)>=QUERY_CAP or len(added)>=READ_CAP:break
                row, path=receipt(item["page_key"])
                status=("error" if "error" in row or row.get("http_status")!=200 else
                        "hits" if row["hits"] else "zero")
                hits=[h["id"] for h in row.get("hits",[])] if status=="hits" else []
                entered=[]; duplicate=[]; over_budget=[]
                for work in hits:
                    if work in seen:duplicate.append(work)
                    elif len(added)==READ_CAP:over_budget.append(work)
                    else:added.append(work);entered.append(work);seen.add(work)
                seconds+=(datetime.fromisoformat(row["finished"])-datetime.fromisoformat(row["started"])).total_seconds()
                traces.append(dict(**item,order=len(traces)+1,status=status,query=row["query"],
                                   url=row["url"],started=row["started"],finished=row["finished"],
                                   receipt=str(path.relative_to(ablation.parent)),
                                   receipt_sha256=sha256(path.read_bytes()).hexdigest(),
                                   retrieved=hits,added=entered,duplicate=duplicate,unread_over_budget=over_budget))
            cohorts[cohort]=dict(seed_ids=[p["id"] for p in spec[cohort]],ct0=[annotated(i) for i in starting],
                ct1_added=[annotated(i) for i in added],combined_ids=starting+added,queries=traces,
                unissued=queue[len(traces):],query_cap=QUERY_CAP,read_cap=READ_CAP,
                cached_source_seconds=round(seconds,3),live_provider_calls=0,
                stop=("read_cap" if len(added)==READ_CAP else "query_cap" if len(traces)==QUERY_CAP else "schedule_exhausted"))
        result[case]=cohorts
    v1file=HERE/"keyword-v1.json"
    v1=read(v1file) if v1file.exists() else {}
    for (case,i),record in sorted(pooled.items()):
        if record["evidence_version"]!="post_cutoff_revision":
            record["abstract_date"]=record["latest"]
            continue
        if recover_v1 and i not in v1:
            from adapter import read_arxiv
            v1[i]=read_arxiv(i)
        verified=v1.get(i,{})
        dated=verified.get("abstract_date") or verified.get("first_date")
        if (verified.get("arxiv_id")!=i or verified.get("identity_status")!="resolved" or
            not verified.get("abstract") or not dated or dated>record["cutoff"]):
            continue
        record.update(title=verified["title"],abstract=verified["abstract"],first_date=verified["first_date"],
                      abstract_date=dated,evidence_version="arxiv_v1",version_url=verified["version_url"],
                      provenance=verified["provenance"])
        for cells in result[case].values():
            for doc in cells["ct0"]+cells["ct1_added"]:
                if doc["id"]==i:
                    doc.update(grade="pending_v1_review",title=verified["title"],
                               grade_source="v1 evidence available for pooled screening",abstract_date=dated)
    if recover_v1:
        v1file.write_text(json.dumps(v1,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    (HERE/"keyword-screen-input.json").write_text(json.dumps(
        [pooled[k] for k in sorted(pooled)],ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    out=HERE/"controls.json"
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2,sort_keys=True)+"\n")

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("archive",type=Path,help="docs/experiments/planner-query-execution-strategies from 7892cacb7")
    ap.add_argument("--recover-v1",action="store_true",help="Acquire version-one abstracts for post-cutoff revisions")
    args=ap.parse_args()
    run(args.archive.resolve(),args.recover_v1)
