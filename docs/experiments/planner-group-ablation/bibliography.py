"""Additional exact-match reference check for both thesis cases, separate from benchmark qrels."""
import re
from plan import ROOT, HERE, load, save

def normalized(s):
    return "".join(c for c in s.casefold() if c.isalnum())

def bibliography():
    paper=ROOT/"docs/experiments/20260915_184612/input/MF2033k6lC/paper-input/others/paper.json"
    refs=load(paper)["references"]
    papers=[]
    for line in refs:
        m=re.match(r"^\s*\[(\d+)\].*?\.\s+(.+?)\s*\[(?:J/OL|J|C|M|EB/OL|D|R|A|OL)\]",line,re.S|re.I)
        if not m:raise ValueError("Unexpected bibliography syntax")
        ids=re.findall(r"arXiv\s*:\s*(\d{4}\.\d{4,5})",line[m.end():].split("致 谢")[0],re.I)
        papers.append(dict(reference=int(m[1]),title=" ".join(m[2].split()),arxiv_ids=ids))
    save(HERE/"inputs/subject-bibliography.json",papers)
    return papers

def score(data,papers):
    ids={i:ref for ref in papers for i in ref["arxiv_ids"]}
    titles={normalized(ref["title"]):ref for ref in papers}
    matches={}
    for f in (data/"pages").glob("*.json"):
        row=load(f)
        if row["case"] not in {"sketch-dbh","dsgnn"}:continue
        for h in row.get("hits",[]):
            ref=ids.get(h["id"]) or titles.get(normalized(h["title"]))
            if ref:
                matches[h["id"]]=dict(reference=ref["reference"],title=h["title"],
                                     mode="arxiv_id" if h["id"] in ids else "normalized_title")
    records=[]
    for r in load(data/"metrics.json")["runs"]:
        if r["case"] not in {"sketch-dbh","dsgnn"}:continue
        records.append(dict(case=r["case"],arm=r["arm"],rep=r["rep"],hits=[
            dict(rank=k,arxiv_id=i,**matches[i]) for k,i in enumerate(r["ranking"],1) if i in matches]))
    save(data/"bibliography-hits.json",records)
if __name__=="__main__":
    papers=bibliography()
    for name in ("data","local-data"):
        score(HERE/name,papers)
