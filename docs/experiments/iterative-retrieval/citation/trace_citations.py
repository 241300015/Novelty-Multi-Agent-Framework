"""Execute budgeted backward citation policies. No benchmark judgments enter traversal."""
import argparse
import json
import re
from hashlib import sha256
from itertools import zip_longest
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(name, default=None):
    path = HERE/name
    return json.loads(path.read_text()) if path.exists() else default


def save(name, obj):
    path=HERE/name
    tmp=path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+"\n")
    tmp.replace(path)


def identifier(row):
    if row.get("arxiv_id"):return re.sub(r"v\d+$","",row["arxiv_id"].removeprefix("arXiv:"))
    if row.get("doi"):return "doi:"+row["doi"].casefold().removeprefix("https://doi.org/").removeprefix("doi:")
    return None


def ctx_score(ref,cues):
    return max((sum(bool(re.search(c,t.get("text",""),re.I)) for c in cues) for t in ref.get("contexts",[])),default=0)


class Experiment:
    def __init__(self, controls, policy, labels, existing, rounds, offline):
        from adapter import load_paper, resolve_reference
        self.load_paper=load_paper
        self.resolve_reference=resolve_reference
        self.controls=controls
        self.policy=policy
        self.labels=labels
        self.expansion_labels=read("wave1-ratings.json",labels)
        self.works={i["work_id"]:i for i in existing}
        self.screen={(i["case"],i["work_id"]):i for i in existing}
        self.rounds=rounds
        self.offline=offline
        evidence=read("replay-inputs.json",{}) if offline else {}
        self.material=evidence.get("materials",{})
        self.identity=evidence.get("identities",{})

    def grade(self,case,work):
        obj=self.labels.get(case,{}).get(work,{})
        return obj.get("grade","unjudged")

    def materialize(self,i,cutoff):
        k=cutoff+"/"+i
        if k not in self.material:
            if self.offline:raise KeyError("Missing frozen material "+k)
            if i.startswith("doi:"):
                meta=self.works[i]
                self.material[k]=dict(id=i,identity_status="resolved",references=[],first_date=meta.get("first_date"),
                    version_url=meta.get("version_url"),materials_status="identified_doi_no_date_pinned_fulltext",
                    provenance=meta.get("provenance",[]))
            else:
                self.material[k]=self.load_paper(i,cutoff=cutoff)
        original=self.material[k].get("arxiv_first_date") or self.material[k].get("first_date")
        if original and self.material[k].get("identity_status")=="resolved" and i in self.works:
            self.works[i]["source_v1_date"]=original
            self.works[i]["source_v1_url"]=self.material[k].get("version_url")
            if self.works[i].get("date_source") is None:
                self.works[i].setdefault("archive_date",self.works[i].get("first_date"))
                self.works[i]["first_date"]=original
        return self.material[k]

    def resolve(self,r,cutoff):
        k=cutoff+"/"+sha256(json.dumps([r.get(key) for key in ("raw","title","arxiv_id","doi")],ensure_ascii=False).encode()).hexdigest()
        if k not in self.identity:
            if self.offline:raise KeyError("Missing frozen identity "+k)
            self.identity[k]=self.resolve_reference(r,cutoff=cutoff)
        return self.identity[k]

    def add(self,case,meta,cutoff):
        i=identifier(meta)
        if not i:return None
        evidence=meta.get("evidence_version") or ("arxiv_v1" if meta.get("arxiv_id") else "metadata_only")
        if meta.get("arxiv_id") and meta.get("abstract_date"):evidence="arxiv_v1"
        record=dict(case=case,work_id=i,title=meta.get("title",""),abstract=meta.get("abstract") or "",
                    arxiv_id=meta.get("arxiv_id"),doi=meta.get("doi"),first_date=meta.get("first_date"),
                    eligible=meta.get("eligible"),source_date=meta.get("first_date"),evidence_version=evidence,
                    identity_status=meta.get("identity_status"),date_source=meta.get("date_source"),
                    abstract_date=meta.get("abstract_date"),match_method=meta.get("match_method"),provenance=meta.get("provenance",[]),
                    version_url=meta.get("version_url"),cutoff=cutoff)
        if not record["eligible"] or evidence=="metadata_only" or (meta.get("abstract_date") or meta.get("first_date") or "9999")>cutoff:
            record["abstract"]=""
        self.works[i]=record
        prior=self.screen.get((case,i))
        if record["eligible"] and (not prior or record["abstract"] or not prior.get("abstract")):
            self.screen[case,i]=record
        return i

    def run(self,case,spec,cohort,strategy,initial):
        edges=[]
        discoveries=[]
        reasons=[]
        status={}
        seed_ids=[x["id"] for x in spec[cohort]]
        paths={i:[[i]] for i in seed_ids}
        ranking=list(initial)
        any_prior=set(initial)
        expanded=set()
        parents=seed_ids
        is_context=strategy in ("CT3","CT5")
        limits=self.policy["depth_two"] if strategy in ("CT4","CT5") else self.policy["depth_one"]
        cutoff=spec["cutoff"]
        for depth,cap in enumerate(limits,1):
            if depth>self.rounds:break
            lists=[]
            for parent in parents:
                if parent in expanded:continue
                expanded.add(parent)
                doc=self.materialize(parent,cutoff)
                refs=doc.get("references") or []
                source=doc.get("version_url")
                items=[(i,r,ctx_score(r,self.policy["cues"][case])) for i,r in enumerate(refs,1)]
                if is_context:
                    items=sorted((t for t in items if any(c.get("text","").strip() for c in t[1].get("contexts",[]))),key=lambda t:(-t[2],t[0]))
                lists.append((parent,items))
                status[parent]=dict(depth=depth-1,materials_status=doc.get("materials_status"),references=len(refs),
                           ordered_indices=[i for i,_,_ in items],visited=[],version_url=source,
                           unavailable_context=[i for i,r in enumerate(refs,1) if not r.get("contexts")],
                           unvisited=list(range(1,len(refs)+1)))
            selected=[]
            for row in zip_longest(*(items for _,items in lists)):
                for n,item in enumerate(row):
                    if item is not None:selected.append((lists[n][0],*item))
            next_candidates=[]
            for parent,ordinal,ref,score in selected[:cap]:
                state=status[parent]
                state["visited"].append(ordinal)
                state["unvisited"].remove(ordinal)
                meta=self.resolve(ref,cutoff)
                child=self.add(case,meta,cutoff)
                date=meta.get("first_date")
                eligible=bool(child and date and date<=cutoff and meta.get("eligible"))
                ref_hash=sha256(ref.get("raw","").encode()).hexdigest()[:16]
                edge_id=parent+"=>"+(child or "unresolved:"+ref_hash)
                edge=dict(edge_id=edge_id,case=case,parent=parent,child=child,depth=depth,ordinal=ordinal,raw=ref.get("raw",""),
                          marker=ref.get("ref_id"),contexts=ref.get("contexts",[]),source=state["version_url"],
                          context_score=score,identity_status=meta.get("identity_status"),first_date=date,eligible=eligible)
                edges.append(edge)
                if not eligible:continue
                oldpaths=list(paths.get(parent,[[parent]]))
                for path in oldpaths:
                    newpath=path+[child]
                    if newpath in paths.get(child,[]):continue
                    paths.setdefault(child,[]).append(newpath)
                    discoveries.append(dict(work_id=child,seed=newpath[0],path=newpath,depth=depth,
                                method="body_context" if is_context else "bibliography_order",grade=self.grade(case,child)))
                if child not in ranking:ranking.append(child)
                if child not in next_candidates:next_candidates.append(child)
            next_parents=[]
            for i in next_candidates:
                grade=(self.expansion_labels.get(case,{}).get(i,{}) if depth<len(limits) else self.labels.get(case,{}).get(i,{})).get("grade","unjudged")
                if depth>=len(limits):why="depth_limit"
                elif i in expanded:why="already_expanded"
                elif i in any_prior:why="already_in_initial_pool"
                elif grade not in ("direct","component"):why="no_confirmed_relevance"
                elif len(next_parents)>=self.policy["parents_per_wave"]:why="parent_budget"
                else:
                    why="eligible_relevant"
                    next_parents.append(i)
                reasons.append(dict(work_id=i,depth=depth,continue_expansion=why=="eligible_relevant",reason=why,grade=grade))
            parents=next_parents
        return dict(case=case,cohort=cohort,strategy=strategy,seeds=seed_ids,initial_ids=list(initial),ranking=ranking,
                    discoveries=discoveries,edges=edges,sources=status,decisions=reasons,
                    costs=dict(material_attempts=len(expanded),identity_attempts=len(edges),
                               unique_edges=len({e["edge_id"] for e in edges}),new_reading_items=len(set(ranking)-set(initial))))


def main():
    p=argparse.ArgumentParser()
    p.add_argument("--rounds",type=int,choices=[1,2],default=2)
    p.add_argument("--offline",action="store_true",help="Replay only frozen extraction/identity records")
    args=p.parse_args()
    controls=read("controls.json",{})
    seeds=read("seeds-input.json")
    initial_docs=read("keyword-screen-input.json",[])
    exp=Experiment(controls,read("policy.json"),read("ratings.json",{}),initial_docs,args.rounds,args.offline)
    runs=[]
    for case,spec in seeds.items():
        for cohort in ("controlled","natural"):
            control=controls.get("cases",controls).get(case,{}).get(cohort,{})
            initial=[r["id"] for r in control.get("ct0",[])] or [x["id"] for x in spec[cohort]]
            for strategy in ("CT2","CT3","CT4","CT5"):
                runs.append(exp.run(case,spec,cohort,strategy,initial))
            for strategy in ("CT0","CT1"):
                if not control:continue
                rank=list(initial)
                if strategy=="CT1":rank.extend(w for w in [r["id"] for r in control["ct1_added"]] if w not in rank)
                runs.append(dict(case=case,cohort=cohort,strategy=strategy,seeds=[x["id"] for x in spec[cohort]],
                                 initial_ids=initial,ranking=rank,edges=[],sources={},decisions=[],
                                 discoveries=[dict(work_id=i,path=[i],depth=0,seed=None,method="keyword",grade=exp.grade(case,i)) for i in rank if i not in initial],
                                 costs=dict(material_attempts=0,identity_attempts=0,unique_edges=0,new_reading_items=len(rank)-len(initial),
                                            keyword_queries=len(control.get("queries",[])) if strategy=="CT1" else 0)))
            save("partial-screen-input.json",list(exp.screen.values()))
    if not args.offline:save("replay-inputs.json",dict(materials=exp.material,identities=exp.identity))
    save("screen-input.json",list(exp.screen.values()))
    save("works.json",exp.works)
    save("runs.json",runs)


if __name__=="__main__":
    main()
