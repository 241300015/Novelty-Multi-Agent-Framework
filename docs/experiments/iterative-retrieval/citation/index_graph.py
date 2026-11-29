"""Index unique directed Work→Work edges without losing partial identities, raw variants, or paths."""
import json
from collections import defaultdict
from pathlib import Path

ROOT=Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT/name).read_text())


def build():
    nodes = load("works.json")
    runs = load("runs.json")
    study_pool = load("screen-input.json")
    per_case={(p["case"],p["work_id"]):p for p in study_pool}
    edges={}
    paths=defaultdict(set)
    provenance={}
    works_by_case={}
    for r in runs:
        case=r["case"]
        variant=f'{case}/{r["cohort"]}/{r["strategy"]}'
        for i in r["ranking"]:
            meta=per_case.get((case,i),nodes.get(i))
            assert meta and meta.get("first_date"),(case,i)
            works_by_case.setdefault(case,{})[i]=dict(meta)
        for edge in r["edges"]:
            key=edge["edge_id"]
            variant_id=(key,edge["ordinal"],edge["raw"],edge["source"])
            record=edges.setdefault(key,dict(parent=edge["parent"],child=edge["child"],instances=[]))
            if variant_id not in provenance:
                obj=dict(ordinal=edge["ordinal"],raw=edge["raw"],marker=edge["marker"],contexts=edge["contexts"],
                         source=edge["source"],identity_status=edge["identity_status"],appearances=[])
                provenance[variant_id]=obj
                record["instances"].append(obj)
            provenance[variant_id]["appearances"].append(dict(variant=variant,depth=edge["depth"],eligible=edge["eligible"]))
        for d in r["discoveries"]:
            if d.get("seed") is not None:
                paths[case,d["work_id"]].add(tuple(d["path"]))
    graph=dict(works_by_case=works_by_case,edges=edges,paths=[dict(case=c,work_id=i,paths=sorted(ps)) for (c,i),ps in sorted(paths.items())])
    (ROOT/"graph.json").write_text(json.dumps(graph,ensure_ascii=False,indent=2)+"\n")
    print(len(nodes),"unique identities;",len(edges),"directed edges;",sum(len(v) for v in paths.values()),"distinct paths")


if __name__=="__main__":
    build()
