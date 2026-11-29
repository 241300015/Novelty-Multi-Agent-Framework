"""Export one row per case/work with ranks, blinded grades, and provenance."""
import csv
from collections import defaultdict
from plan import HERE, load
from evaluate import candidates, load_data

def export(data):
    _,refs,pages=load_data(data)
    pool=candidates(refs,pages)
    metric=load(data/"metrics.json")
    labels=load(data/"screening.json")
    known=load(HERE/"inputs/judgments.json")
    ranks=defaultdict(lambda: defaultdict(list))
    for run in metric["runs"]:
        for rank,work in enumerate(run["ranking"],1):
            ranks[run["case"],work][run["arm"]].append((run["rep"],rank))
    with (data/"candidates.tsv").open("w",newline="") as f:
        out=csv.writer(f,delimiter="\t",lineterminator="\n",quoting=csv.QUOTE_ALL)
        out.writerow(["case","arxiv_id","title","arxiv_url","seed_grade","abstract_grade","reason","verified_quote",
                      "A_rep:rank","B_rep:rank","C_rep:rank","D_rep:rank","new_in_vs_A"])
        for (case,work),hit in sorted(pool.items()):
            l=labels[case][work]; rs=ranks[case,work]
            seed=next((x["grade"] for x in known.get(case,{}).get("papers",[]) if x["arxiv_id"].split("v")[0]==work),"")
            out.writerow([case,work,hit["title"],"https://arxiv.org/abs/"+work,seed,l["grade"],l["reason"],
                          l["quote"] if l.get("quote_verified") else "",
                          *[",".join(f"{rep}:{rank}" for rep,rank in sorted(rs[a])) for a in "ABCD"],
                          ",".join(a for a in "BCD" if rs[a] and not rs["A"])])
if __name__=="__main__":
    for name in ("data","local-data"):
        export(HERE/name)
