"""Post hoc conservative prefix robustness: remove later displayed versions, hold past decisions fixed."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
import sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE/"feedback"))
from summarize import ranking, sources, POS


def main(root):
    root=root.resolve()
    latest=json.loads((root/"planner-query-execution-strategies/metadata-versions.json").read_text())
    dates={(c,i):v for c,w in latest.items() for i,v in w.items()}
    primary=set(dates)
    for d in ("data","local-data"):
        earlier=json.loads((root/"planner-group-ablation"/d/"version-audit.json").read_text())["works"]
        for c,w in earlier.items():
            for i,v in w.items(): dates.setdefault((c,i),v)
    labels,_=sources(root)
    traces=[json.loads(s) for s in (HERE/"feedback/traces.jsonl").read_text().splitlines()]
    fb5={(r["model"],r["case"],r["rep"]):len(r["queries"]) for r in traces if r["cohort"]=="fixed" and r["strategy"]=="FB5"}
    summary=defaultdict(Counter)
    docs=set()
    all_docs={(r["case"],i) for r in traces for q in r["queries"] for i in q["hits"]}
    for r in traces:
        if r["cohort"]!="fixed" or r["strategy"] not in {"H1-strict-first","H1-broad-first","FB5","H2-fixed-all"}:continue
        cap=3 if r["strategy"].startswith("H1") else fb5[r["model"],r["case"],r["rep"]]
        selected=r["queries"][:cap]
        docs.update((r["case"],i) for q in selected for i in q["hits"])
        for mode in ("original","displayed_by_cutoff"):
            qs=[dict(q,hits=[i for i in q["hits"] if mode=="original" or
                             ((r["case"],i) in dates and dates[r["case"],i]["post_cutoff_revision"] is False)])
                for q in selected]
            pool=ranking(qs)
            grades=[labels.get((r["case"],i),"unjudged") for i in pool]
            bucket=summary[(r["model"],r["strategy"],mode)]
            positive=sum(g in POS for g in grades)
            bucket.update(starts=1,queries=len(qs),ranked_slots=len(pool),positive_slots=positive,
                          positive_starts=int(positive>0),direct_slots=grades.count("direct"),
                          direct_starts=int("direct" in grades),ungraded=grades.count("unjudged"))
    def coverage(items):
        return dict(case_work_pairs=len(items),from_execution_metadata=len(items & primary),from_original_ablation=len((items & set(dates))-primary),
            unknown_vintage=len(items-set(dates)),later_displayed=sum(dates[k]["post_cutoff_revision"] for k in items & set(dates)))
    result=dict(design="Post hoc: H1 cap 3; H2 per-start exact FB5 natural cost. Drop dated-late and unknown from each archived top-8, then repeat route merge to top-20. Decisions frozen. No historical version content reconstruction.",
                included_prefixes=coverage(docs),whole_feedback_experiment=coverage(all_docs),
                results=[dict(model=m,strategy=s,variant=v,**b) for (m,s,v),b in sorted(summary.items())])
    (HERE/"feedback-vintage.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("archive",type=Path)
    main(parser.parse_args().archive)
