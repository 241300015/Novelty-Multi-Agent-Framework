"""Score frozen citation and keyword traces offline after traversal and blind review."""
from collections import Counter, defaultdict
from datetime import datetime
import json
from pathlib import Path
import subprocess
import re
import unicodedata
from urllib.parse import urlparse

HERE=Path(__file__).resolve().parent
REF="7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6"
CASES=("sketch-dbh","dsgnn","dev-01","dev-02")
COHORTS=("controlled","natural")
STRATEGIES=tuple(f"CT{i}" for i in range(6))
GOOD={"direct","component"}
KNOWN=GOOD|{"incidental"}


def read(name):
    return json.loads((HERE/name).read_text())


def norm(title):
    return "".join(c for c in unicodedata.normalize("NFKC",title).casefold() if c.isalnum())


def unique(ranking):
    return list(dict.fromkeys(ranking))


def scored():
    cutoffs={c:r["cutoff"] for c,r in read("seeds-input.json").items()}; works=read("works.json"); runs=read("runs.json"); ratings=read("ratings.json")
    book=json.loads(subprocess.check_output(["git","show",f"{REF}:docs/experiments/planner-group-ablation/inputs/judgments.json"],cwd=HERE))
    qrels={}
    for case,row in book.items():
        qrels[case]={}
        for p in row["papers"]:
            arxiv=re.sub(r"v\d+$","",p["arxiv_id"])
            qrels[case][arxiv]=dict(id=arxiv,grade=p["grade"])
            qrels[case][norm(p["title"])]=dict(id=arxiv,grade=p["grade"])
    # Only a shared explicit persistent identifier can collapse two distinct IDs.
    doi_arxiv=defaultdict(set)
    for k,w in works.items():
        if w.get("doi") and w.get("arxiv_id"):
            doi_arxiv[w["doi"].lower()].add(re.sub(r"v\d+$","",w["arxiv_id"]))
    aliases={"doi:"+doi:next(iter(ids)) for doi,ids in doi_arxiv.items() if len(ids)==1}
    def canon(k):return aliases.get(k,k)
    canonical=defaultdict(list)
    for k,w in works.items():canonical[canon(k)].append((k,w))
    def grade(case,i):
        grades={ratings.get(case,{}).get(k,{}).get("grade","unjudged") for k,_ in canonical[i]}
        sure=grades&KNOWN
        if len(sure)>1:return "unclear"
        return next(iter(sure)) if sure else ("unclear" if "unclear" in grades else "unjudged")
    def evidence(case,i):
        for k,w in canonical[i]:
            r=ratings.get(case,{}).get(k,{})
            if r.get("grade")==grade(case,i):
                return dict(reason=r.get("reason",""),quote=r.get("quote",""),first_date=w.get("first_date"),
                            evidence_version=w.get("evidence_version"))
        return {}
    def title(i):
        return next((w["title"] for k,w in canonical[i] if w.get("title")),i)
    def matched(case,i):
        known=qrels.get(case,{})
        return known.get(i) or known.get(norm(title(i)))
    def score(case,ids):
        return dict(Counter(grade(case,i) for i in ids))
    def seeds(case,items):
        return [dict(**p,rank=k) for k,i in enumerate(items,1) if (p:=matched(case,i))]
    cases={}
    all_new=defaultdict(set)
    for r in runs:
        case,cohort,st=(r[k] for k in ("case","cohort","strategy"))
        group=cases.setdefault(cohort,{}).setdefault(case,{})
        base=unique(map(canon,r["initial_ids"])); ranked=unique(map(canon,r["ranking"]))
        assert ranked[:len(base)]==base, (case,cohort,st)
        added=[i for i in ranked if i not in base]
        costs=r["costs"]; by_depth={}; seen=set(base)
        for depth in (1,2):
            es=[e for e in r["edges"] if e["depth"]==depth]
            arrivals=unique(canon(e["child"]) for e in es if e.get("eligible") and e.get("child"))
            new=[i for i in arrivals if i not in seen]; seen.update(arrivals)
            parents=[s for s in r["sources"].values() if s["depth"]==depth-1]
            by_depth[depth]=dict(parents=len(parents),examined=len(es),eligible_edge_visits=sum(bool(e["eligible"]) for e in es),
                with_body_context=sum(bool(e.get("contexts")) for e in es),unresolved=sum(not e.get("child") for e in es),
                date_unknown=sum(not e.get("first_date") and bool(e.get("child")) for e in es),
                too_late=sum(bool(e.get("first_date")) and e["first_date"]>cutoffs[case] for e in es),
                material_status=dict(Counter(s["materials_status"] for s in parents)),
                identity_status=dict(Counter(e["identity_status"] for e in es)),
                unvisited=sum(len(s["unvisited"]) for s in parents), missing_context_refs=sum(len(s["unavailable_context"]) for s in parents),
                new=new, grades=score(case,new))
        edge_keys={(canon(e["parent"]),canon(e["child"]) if e.get("child") else e["edge_id"].split("=>")[-1]) for e in r["edges"]}
        group[st]=dict(initial=len(base),final=len(ranked),added=added,added_grades=score(case,added),
            total_grades=score(case,ranked),top8_grades=score(case,ranked[:8]),added_known=seeds(case,added),
            final_known=seeds(case,ranked),top20_grades=score(case,ranked[:20]),core_denominator=1 if case in qrels else None,
            partial_denominator=2 if case in qrels else None,by_depth=by_depth,
            expansion_reasons=dict(Counter(d["reason"] for d in r["decisions"])),
            logical_queries=costs.get("keyword_queries",0),material_attempts=costs.get("material_attempts",0),
            reference_attempts=len(r["edges"]),unique_edges=len(edge_keys),raw_returned=len(r["ranking"]),unique_received=len(ranked))
        all_new[cohort,case,st]=set(added)
    assert all(set(cases[h][c])==set(STRATEGIES) for h in COHORTS for c in CASES)
    summary={}
    for cohort in COHORTS:
        summary[cohort]={}
        for st in STRATEGIES:
            measures=Counter(); grades=Counter(); depth=Counter(); err=Counter(); expansions=Counter()
            for case in CASES:
                cell=cases[cohort][case][st]
                keys=set(cell["added"])
                unique_good=[i for i in cell["added"] if grade(case,i) in GOOD and
                    i not in set().union(*(all_new[cohort,case,s] for s in STRATEGIES if s!=st))]
                citation_only=[i for i in cell["added"] if grade(case,i) in GOOD and i not in all_new[cohort,case,"CT1"]]
                cell["new_positive_exclusive"]=unique_good
                cell["new_positive_beyond_keywords"]=citation_only if st.startswith("CT") and st not in {"CT0","CT1"} else []
                cell["new_work_evidence"]=[dict(work_id=i,title=title(i),grade=grade(case,i),**evidence(case,i)) for i in cell["added"]]
                for k in ("final","logical_queries","material_attempts","reference_attempts","unique_edges"):measures[k]+=cell[k]
                measures["new"]+=len(keys)
                grades.update(cell["added_grades"])
                measures["cases_with_new_relevant"]+=bool(sum(cell["added_grades"].get(g,0) for g in GOOD))
                measures["cases_with_any_relevant"]+=bool(sum(cell["total_grades"].get(g,0) for g in GOOD))
                for window in ("top8_grades","top20_grades"):
                    counts=cell[window]
                    measures[window+"_positive"]+=sum(counts.get(g,0) for g in GOOD)
                    measures[window+"_evaluable"]+=sum(counts.get(g,0) for g in KNOWN)
                    measures[window+"_all"]+=sum(counts.values())
                for row in cell["added_known"]:measures["added_known_"+row["grade"]]+=1
                for row in cell["final_known"]:measures["final_known_"+row["grade"]]+=1
                measures["new_positive_beyond_keywords"]+=len(cell["new_positive_beyond_keywords"])
                measures["new_positive_exclusive"]+=len(unique_good)
                d2=cell["by_depth"][2];depth["examined"]+=d2["examined"];depth["parents"]+=d2["parents"];depth["new"]+=len(d2["new"])
                depth["new_positive"]+=sum(d2["grades"].get(g,0) for g in GOOD)
                for d in cell["by_depth"].values():
                    for k in ("unresolved","date_unknown","too_late","missing_context_refs","unvisited","with_body_context","eligible_edge_visits"):
                        err[k]+=d[k]
                expansions.update(cell["expansion_reasons"])
            summary[cohort][st]=dict(counts=measures,new_grades=grades,depth_two=depth,observability=err,expansions=expansions)
    receipts=[json.loads(p.read_text()) for p in sorted((HERE/"receipts").glob("*.json"))]
    same_titles=defaultdict(set)
    for i in canonical:
        if title(i)!=i:same_titles[norm(title(i))].add(i)
    title_collisions=[sorted(ids) for k,ids in same_titles.items() if k and len(ids)>1]
    transport=dict(requests=len(receipts),http_status=Counter(str(r.get("status")) for r in receipts),
        host=Counter(urlparse(r["url"]).hostname for r in receipts),
        receipt_elapsed_seconds=sum((datetime.fromisoformat(r['finished'])-datetime.fromisoformat(r['started'])).total_seconds()
                            for r in receipts if r.get("finished") and r.get("started")),
        http_timed_receipts=sum(bool(r.get("sent") and r.get("finished")) for r in receipts),
        http_elapsed_seconds=sum((datetime.fromisoformat(r["finished"])-datetime.fromisoformat(r["sent"])).total_seconds()
                                 for r in receipts if r.get("sent") and r.get("finished")),
        response_bytes=sum(r.get("bytes") or 0 for r in receipts))
    return dict(by_cohort=summary,by_case=cases,aliases=aliases,title_collisions=title_collisions,transport=transport)


def table(headers,rows):
    return "\n".join("| "+" | ".join(str(v) for v in row)+" |" for row in (headers,["---"]*len(headers),*rows))


def describe(result):
    chunks=["# 引文追溯实验明细"]
    for cohort,name in [("controlled","受控相关种子"),("natural","自然工作流种子")]:
        chunks.append("## "+name)
        rows=[]
        for st,r in result["by_cohort"][cohort].items():
            m=r["counts"];g=r["new_grades"];n=r["depth_two"];pos=sum(g.get(k,0) for k in GOOD);known=sum(g.get(k,0) for k in KNOWN)
            rows.append([st,m["new"],g.get("direct",0),g.get("component",0),g.get("incidental",0),g.get("unclear",0)+g.get("unjudged",0),
                f"{pos}/{known}" if known else "—",m["cases_with_new_relevant"],m["added_known_core"],m["added_known_partial"],
                m["logical_queries"],m["material_attempts"],m["reference_attempts"],n["new_positive"]])
        chunks.append(table(["策略","新增","直接","部件","主题","不清/未评","相关/可评","有新增相关的案例/4","新增核心","新增部分已标",
                    "关键词查询","访问种子/父文献","尝试引用条目","二层新增相关"],rows))
        rows=[]
        for c in CASES:
            for st in STRATEGIES:
                r=result["by_case"][cohort][c][st];g=r["added_grades"];p=sum(g.get(k,0) for k in GOOD)
                rows.append([c,st,r["initial"],r["final"],len(r["added"]),p,
                             len(r["new_positive_beyond_keywords"]) if st in STRATEGIES[2:] else "—",
                             len(r["new_positive_exclusive"]),r["by_depth"][2]["examined"],
                             r["by_depth"][2]["grades"].get("direct",0)+r["by_depth"][2]["grades"].get("component",0)])
        chunks.append(table(["案例","策略","初始","最终","新增","新增相关","引文新增中关键词未增的相关","策略独有相关","二层尝试","二层新增相关"],rows))
    chunks.append("不清含截止日期证据或技术证据不足。可评为直接、部件或主题三类之和。上述案例数与候选计数按各策略和各组独立计算。书目核心仅在 ViT、LoRA 定义，另外两题没有核心命中分母。逐项路径见 runs.json。")
    return "\n\n".join(chunks)+"\n"


if __name__=="__main__":
    result=scored()
    (HERE/"ct-results.json").write_text(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2)+"\n")
    (HERE/"ct-tables.md").write_text(describe(result))
