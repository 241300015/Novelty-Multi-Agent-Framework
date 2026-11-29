"""Identify every title and identifier actually observed in the prior seven-strategy experiment."""
from collections import defaultdict
import io
import json
from pathlib import Path
import posixpath
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
REV = "7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6"
OLD = "docs/experiments/planner-query-execution-strategies"
FIRST = "docs/experiments/planner-group-ablation"

def historical_index():
    repo = subprocess.check_output(["git", "rev-parse", "--show-toplevel"], cwd=HERE, text=True).strip()
    data = subprocess.check_output(["git","-C",repo,"archive",REV,OLD,FIRST])
    works = defaultdict(dict)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        def read(name):
            return json.load(archive.extractfile(name))
        sources = read(f"{OLD}/execution/sources.json")
        for path in read(f"{OLD}/execution/index.json"):
            if not path.startswith("execution/system/"):
                continue
            run = read(f"{OLD}/{path}")
            group = works[run["case"]]
            for route in run["routes"]:
                for query in route["queries"]:
                    page = read(posixpath.normpath(f'{OLD}/{sources[query["page_key"]]}'))
                    for hit in page.get("hits", []):
                        row = group.setdefault(hit["id"], {"title":hit["title"],"best_plan_rank":None})
                        assert row["title"] == hit["title"]
            for rank, ident in enumerate(run["ranked_ids"],1):
                row=group[ident]
                row["best_plan_rank"]=min(rank,row["best_plan_rank"] or rank)
        pages = json.loads((HERE/"feedback/source-index.json").read_text())
        feedback = defaultdict(dict)
        for line in (HERE/"feedback/traces.jsonl").read_text().splitlines():
            run=json.loads(line)
            if run["cohort"]!="system":continue
            group=feedback[run["case"]]
            for q in run["queries"]:
                page=read("docs/experiments/"+pages[q["page_key"]])
                for h in page.get("hits",[]):
                    group.setdefault(h["id"],{"title":h["title"],"best_plan_rank":None})
        for line in (HERE/"feedback/results/prefix-runs.jsonl").read_text().splitlines():
            ob=json.loads(line)
            if ob["cohort"]!="system":continue
            for rank,ident in enumerate(ob["ranked"],1):
                row=feedback[ob["case"]][ident]
                row["best_plan_rank"]=min(rank,row["best_plan_rank"] or rank)
    return {"previous_seven":dict(works),"current_feedback":dict(feedback)}

if __name__=="__main__":
    rows=historical_index()
    (HERE/"prior-keyword-works.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    for study,cases in rows.items():
        for case, mapped in sorted(cases.items()):
            print(study,case,len(mapped),sum(r["best_plan_rank"] is not None for r in mapped.values()))
