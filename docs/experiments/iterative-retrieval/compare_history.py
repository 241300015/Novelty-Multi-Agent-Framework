"""Outcome-only comparison against all seven historical keyword arms. Never imported by traversal."""
from collections import Counter, defaultdict
import json
from pathlib import Path
import unicodedata

HERE=Path(__file__).resolve().parent
POS={"direct","component"}
def read(p):
    return json.loads((HERE/p).read_text())
def text_key(title):
    return "".join(c for c in unicodedata.normalize("NFKC",title or "").casefold() if c.isalnum())

def compare(prior):
    works=read("citation/works.json")
    runs=read("citation/runs.json")
    by_title=defaultdict(set)
    for case,rows in prior.items():
        for key,w in rows.items():
            by_title[case,text_key(w["title"])].add(key)
    out=[]
    for r in runs:
        if r["strategy"] not in {"CT2","CT3","CT4","CT5"}:continue
        case=r["case"]
        hits={}
        for rec in r["discoveries"]:
            i=rec["work_id"]
            if i in r["initial_ids"] or rec["grade"] not in POS:continue
            if i in hits:
                hits[i]["minimum_depth"]=min(hits[i]["minimum_depth"],rec["depth"])
                continue
            w=works[i]
            ids={x for x in [i,w.get("arxiv_id")] if x in prior[case]}
            title=text_key(w["title"])
            if title:ids |= by_title.get((case,title),set())
            outcome="ranked" if any(prior[case][x]["best_plan_rank"] is not None for x in ids) else (
                "retrieved_only" if ids else "not_found_by_id_or_title")
            hits[i]=dict(work_id=i,title=w["title"],grade=rec["grade"],minimum_depth=rec["depth"],
                matched_keyword_ids=sorted(ids),historical_outcome=outcome)
        out.append(dict(case=case,cohort=r["cohort"],strategy=r["strategy"],
                        counts=dict(Counter(v["historical_outcome"] for v in hits.values())),works=list(hits.values())))
    return out

if __name__=="__main__":
    save=HERE/"citation-vs-keyword-history.json"
    save.write_text(json.dumps({name:compare(index) for name,index in read("prior-keyword-works.json").items()},ensure_ascii=False,indent=2)+"\n")
