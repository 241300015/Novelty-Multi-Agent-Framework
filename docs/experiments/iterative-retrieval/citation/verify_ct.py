"""Independent offline checks of CT traces and marginal depth outcomes.

python verify_ct.py PAST_QUERY_ARCHIVE [--cache ~/.cache/novelty-citation-study-v1]
Cached raw files are required to verify identity dates and body locators.
"""
import argparse
import ast
import hashlib
import json
import os
import unicodedata
import re
from collections import Counter, defaultdict
from datetime import datetime, date
from functools import lru_cache
from itertools import zip_longest
from pathlib import Path
from lxml import html
import pymupdf

HERE=Path(__file__).resolve().parent
POS={"direct","component"}

def read(path):
    return json.loads(path.read_text())

def sha(blob):
    return hashlib.sha256(blob).hexdigest()

def norm(s):
    return re.sub(r"[^\w]","",unicodedata.normalize("NFKC",s).casefold())

def fold(s):
    return " ".join(s.split())

def grade(case, work, ratings):
    return ratings.get(case,{}).get(work,{}).get("grade","unjudged")

def main(archive,cache):
    seeds=read(HERE/"seeds-input.json")
    controls=read(HERE/"controls.json")
    policy=read(HERE/"policy.json")
    labels=read(HERE/"ratings.json")
    parent_labels=read(HERE/"wave1-ratings.json")
    catalog=read(archive.parent/"planner-group-ablation/inputs/judgments.json")
    runs=read(HERE/"runs.json")
    ver=read(archive/"metadata-versions.json")
    papers={p["id"]:p for p in map(read,(HERE/"papers").glob("*.json"))}
    works=read(HERE/"works.json")
    receipt={p["key"]:p for p in map(read,(HERE/"receipts").glob("*.json"))}
    verified_dates={}
    verified_markers={}
    versions_in_source={}
    missing_bodies=set()
    aliases=defaultdict(set)
    for i,r in works.items():
        if r.get("doi"):aliases["doi:"+r["doi"].casefold()].add(i)
        if r.get("title"):aliases["title:"+norm(r["title"])].add(i)
    alias_pairs=[dict(key=k,ids=sorted(v)) for k,v in aliases.items() if len(v)>1]
    errors=[]
    def check(ok, text):
        if not ok: errors.append(text)

    @lru_cache(maxsize=24)
    def body(key):
        rec=receipt[key]
        file=cache/rec["sha256"]
        if not file.is_file():
            missing_bodies.add(key)
            return None
        b=file.read_bytes()
        check(sha(b)==rec["sha256"],"raw body hash mismatch "+key)
        return b

    @lru_cache(maxsize=None)
    def date_for(aid):
        url="https://arxiv.org/abs/"+aid+"v1"
        key=sha(url.encode())
        if key not in receipt or receipt[key]["status"]!=200:return None
        b=body(key)
        if not b:return None
        tree=html.fromstring(b)
        raw=fold(" ".join(t.text_content() for t in tree.xpath('//*[contains(@class,"submission-history")]')))
        m=re.search(r"\[v1\]\s*(?:[A-Z][a-z]{2},?\s*)?(\d{1,2} [A-Z][a-z]{2} \d{4})",raw)
        found=tree.xpath('//meta[@name="citation_arxiv_id"]/@content')
        check(bool(found) and re.sub(r"v\d+$","",found[0])==aid,"arxiv page identity "+aid)
        check(bool(m),"v1 date absent "+aid)
        if not m:return None
        d=datetime.strptime(m[1],"%d %b %Y").date().isoformat()
        verified_dates[aid]=d
        return d

    @lru_cache(maxsize=None)
    def source_body(i):
        doc=papers[i]
        k=sha(doc["version_url"].encode())
        rec=receipt[k]
        check(rec.get("sha256")==doc.get("sha256") and rec["status"]==200,"source identity "+i)
        b=body(k)
        if not b:return None
        check(doc["version_url"].endswith("/"+i+"v1"),"material URL unpinned "+i)
        if doc["format"]=="html":
            tree=html.fromstring(b)
            check(bool(tree.xpath("//article")) and "/abs/"+i+"v1" in tree.xpath("//a/@href"),"article v1 self-link "+i)
            versions_in_source[i]="html_pinned_self_link"
            return tree
        with pymupdf.open(stream=b,filetype="pdf") as paper:
            pages=[p.get_text() for p in paper]
        if re.search(r"arXiv\s*:\s*"+re.escape(i)+r"v1\b",pages[0],re.I):
            versions_in_source[i]="pdf_embedded_v1_id"
        else:
            ak=sha(("https://arxiv.org/abs/"+i+"v1").encode())
            raw=html.fromstring(body(ak))
            history=fold(" ".join(x.text_content() for x in raw.xpath('//*[contains(@class,"submission-history")]')))
            vv=re.findall(r"\[v(\d+)\]",history)
            check(vv==["1"] and norm(pages[0][:1000]).startswith(norm(doc['title'])),"single-version PDF proof "+i)
            versions_in_source[i]="sole_version_matching_pdf_title"
        return pages

    def locate(i,ref):
        key=i+"#"+str(ref["ref_id"])
        if key in verified_markers:return
        material=source_body(i)
        if material is None:return
        contexts=ref["contexts"]
        methods=set()
        for c in contexts:
            method=c.get("match_method","")
            marker=c.get("marker","")
            check(bool(marker and marker in c["text"]),"absent context marker "+key)
            if method=="html_fragment":
                links=material.xpath('//a[@href and not(ancestor::*[contains(@class,"ltx_bibliography")])]')
                matches=[a for a in links if a.get("href").split("#")[-1]==str(ref["ref_id"]) and
                         norm(" ".join(a.itertext()))==norm(marker)]
                check(bool(matches),"unlocated html target "+key)
                paragraphs={fold(" ".join(p.itertext())) for a in matches
                            for p in a.xpath("ancestor::p[1] | ancestor::figcaption[1]")}
                check(any(norm(c["text"]) in norm(p) for p in paragraphs),"unlocated HTML excerpt "+key)
                if matches:methods.add(method)
            elif method.startswith("pdf_"):
                page=c["page"]
                ok=isinstance(material,list) and 1<=page<=len(material) and norm(marker) in norm(material[page-1])
                check(ok,"unlocated PDF marker "+key+" "+str(page))
                if ok:methods.add(method)
            else:check(False,"unknown locator "+method)
        verified_markers[key]=sorted(methods)
        check(bool(methods),"no verified referenced context "+key)

    def crossref_day(meta):
        doi=meta.get("doi")
        if not doi:return None
        for k in meta.get("provenance",[]):
            rec=receipt[k]
            if "api.crossref.org/works" not in rec["url"] or rec.get("status")!=200:continue
            data=body(k)
            if not data:continue
            msg=json.loads(data)["message"]
            candidates=msg.get("items",[msg])
            for v in candidates:
                if v.get("DOI","").casefold()!=doi.casefold():continue
                days=[]
                for field in ("published-online","published-print","published","issued","posted"):
                    for parts in v.get(field,{}).get("date-parts",[]):
                        if len(parts)==3:
                            try:days.append(date(*parts).isoformat())
                            except ValueError:pass
                if days:return min(days)
        return None

    # Check exact source replay order using independent cue calculations and provider data.
    cell={(r["case"],r["cohort"],r["strategy"]):r for r in runs}
    expected={(c,k,"CT"+str(i)) for c in seeds for k in ("controlled","natural") for i in range(6)}
    check(len(runs)==48 and set(cell)==expected,"cell coverage")
    seed_dates=[]
    alias_collisions=[]
    all_multi=[]
    multipath_cells=0
    gains=[]
    exposure=Counter()
    seed_core_checks=0
    for case, cat in catalog.items():
        cue_text=" ".join(policy["cues"][case]).casefold()
        for paper in cat.get("papers",[]):
            check(paper["arxiv_id"].split("v")[0] not in cue_text and norm(paper["title"]) not in norm(cue_text),
                  "benchmark title/id embedded in body cues "+case)
    for case,spec in seeds.items():
        cutoff=spec["cutoff"]
        blocked={x["arxiv_id"].split("v")[0] for x in catalog.get(case,{}).get("papers",[]) if x["grade"]=="core"}
        for cohort in ("controlled","natural"):
            ss=spec[cohort]
            ids=[x["id"] for x in ss]
            source=controls.get("cases",controls)[case][cohort]
            initial=[r["id"] for r in source["ct0"]]
            check(len(ids)==2 and len(set(ids))==2 and not blocked.intersection(ids),"ineligible seed set "+case+cohort)
            blocked_titles={norm(p["title"]) for p in catalog.get(case,{}).get("papers",[]) if p["grade"]=="core"}
            check(not any(norm(papers.get(i,{}).get("title","")) in blocked_titles for i in ids),"core seed title alias "+case)
            seed_core_checks+=len(ids)
            for x in ss:
                r=read(archive/"execution/system/luna"/f"{case}-{x['source_strategy']}-{x['rep']}-natural.json")
                check(r["ranked_ids"][x["rank"]-1]==x["id"],"seed source rank "+x["id"])
                if cohort=="natural":check(x["source_strategy"]=="E" and x["rep"]==1,"natural source changed")
                else:check(x["grade"] in POS and not x["revision_after_cutoff"],"controlled seed eligibility")
                d=date_for(x["id"])
                check(bool(d and d<=cutoff),"seed historical v1 not established "+x["id"])
                check(ver[case][x["id"]]["first"]==x["first"],"archive date mismatch "+x["id"])
                seed_dates.append(dict(case=case,cohort=cohort,id=x["id"],listed=x["first"],v1=d,
                                       status=papers.get(x["id"],{}).get("materials_status")))

            for st in ("CT0","CT1","CT2","CT3","CT4","CT5"):
                r=cell[case,cohort,st]; key=f"{case}/{cohort}/{st}"
                check(r["seeds"]==ids and r["initial_ids"]==initial,"starting inputs changed "+key)
                check(all(d.get("grade")==grade(case,d["work_id"],labels) for d in r["discoveries"]),"stale discovery grade "+key)
                check(len(set(r["ranking"]))==len(r["ranking"]) and r["ranking"][:len(initial)]==initial,"ranking identity "+key)
                for alias in alias_pairs:
                    matches=set(alias["ids"]).intersection(r["ranking"])
                    if len(matches)>1:alias_collisions.append(dict(cell=key,ids=sorted(matches),evidence=alias["key"]))
                if st in ("CT0","CT1"):
                    want=initial if st=="CT0" else list(dict.fromkeys(initial+[p["id"] for p in source["ct1_added"]]))
                    check(r["ranking"]==want and len(want)-len(initial)<=8,"keyword control "+key)
                    check(not r["edges"] and r["costs"].get("keyword_queries",0)<=(8 if st=="CT1" else 0),"control budget "+key)
                    continue
                depth_limit=[8] if st in ("CT2","CT3") else [4,4]
                contextual=st in ("CT3","CT5")
                ps=ids
                prior=set(initial)
                paths={i:[(i,)] for i in ids}
                ranked=list(initial)
                for depth,cap in enumerate(depth_limit,1):
                    cand=[]
                    for p in ps:
                        recorded=r["sources"].get(p,{})
                        check(recorded.get("depth")==depth-1,"wrong parent/depth "+key+"/"+p)
                        refs=papers.get(p,{}).get("references",[])
                        if refs:source_body(p)
                        if refs:check(recorded.get("version_url","").endswith(p+"v1"),"unversioned material "+p)
                        numbered=list(enumerate(refs,1))
                        if contextual:
                            cues=policy["cues"][case]
                            def score(ref):
                                return max([sum(bool(re.search(z,ctx["text"],re.I)) for z in cues) for ctx in ref["contexts"]] or [0])
                            numbered=sorted([(n,ref) for n,ref in numbered if any(c.get("text","").strip() for c in ref.get("contexts",[]))],key=lambda pair:(-score(pair[1]),pair[0]))
                        check([n for n,_ in numbered]==recorded.get("ordered_indices",[]),"reference sequence "+key+"/"+p)
                        cand.append([(p,n,ref) for n,ref in numbered])
                    order=[x for batch in zip_longest(*cand) for x in batch if x][:cap]
                    edges=[e for e in r["edges"] if e["depth"]==depth]
                    check([(p,n) for p,n,_ in order]==[(e["parent"],e["ordinal"]) for e in edges],"selection replay "+key+str(depth))
                    available=[]
                    for (p,n,ref),e in zip(order,edges):
                        exposure[st+f"/d{depth}"]+=1
                        check(ref['raw']==e['raw'] and ref['contexts']==e['contexts'] and e['source']==papers[p]['version_url'],"edge lacks source "+key)
                        if contextual:locate(p,ref)
                        refkey=sha(json.dumps([ref["raw"],ref.get("title"),ref.get("arxiv_id"),ref.get("doi")],ensure_ascii=False).encode())
                        meta=read(HERE/"resolved-v2"/(refkey+".json")); d=meta.get("first_date")
                        check(d==e["first_date"] and e["eligible"]==bool(meta.get("identity_status")=="resolved" and d and d<=cutoff and e["child"]),"candidate date gate "+key+"/"+str(e["child"]))
                        aid=meta.get("arxiv_id")
                        actual=None
                        if aid:
                            actual=date_for(aid)
                            check(actual is not None and actual==meta.get("arxiv_first_date"),"unproved citation v1 date "+aid)
                        known_dates=[dd for dd in (actual,crossref_day(meta)) if dd]
                        check((min(known_dates) if known_dates else None)==d,
                              "raw date sources inconsistent "+key+"/"+str(e["child"]))
                        if not e["eligible"]:continue
                        child=e["child"]
                        if child not in available:available.append(child)
                        if child not in ranked:ranked.append(child)
                        for oldpath in list(paths.get(p,[(p,)])):
                            newpath=(*oldpath,child)
                            if newpath not in paths.get(child,[]):paths.setdefault(child,[]).append(newpath)
                    ps=[i for i in available if i not in prior and grade(case,i,parent_labels) in POS][:2]
                    prior.update(available)
                check(ranked==r["ranking"],"candidate retention "+key)
                observed={(d["work_id"],tuple(d["path"])) for d in r["discoveries"]}
                wanted={(child,path) for child,pp in paths.items() for path in pp if len(path)>1}
                check(observed==wanted,"multipath retention "+key)
                many={child:ps for child,ps in paths.items() if len(ps)>1}
                if many:
                    multipath_cells+=1
                    all_multi.append(dict(cell=key,works={c:[list(p) for p in paths] for c,paths in many.items()}))
                check(len(r["edges"])<=8 and max((e["depth"] for e in r["edges"]),default=0)<=len(depth_limit),"over budget "+key)
            for d1,d2 in [("CT2","CT4"),("CT3","CT5")]:
                long=cell[case,cohort,d1]["edges"]; recur=cell[case,cohort,d2]["edges"]
                first=[e for e in recur if e["depth"]==1]; second=[e for e in recur if e["depth"]==2]
                check(first==long[:len(first)] and len(first)<=4,"depth-1 counterfactual prefix "+case+cohort+d1)
                base=set(initial).union(e["child"] for e in first if e["eligible"])
                def gain(group):
                    children=list(dict.fromkeys(e["child"] for e in group if e["eligible"] and e["child"] not in base))
                    return dict(positions=len(group),new_ids=children,positive=[i for i in children if grade(case,i,labels) in POS],direct=[i for i in children if grade(case,i,labels)=="direct"])
                gains.append(dict(case=case,cohort=cohort,policy=d2,depth_two=gain(second),foregone_depth_one=gain(long[len(first):])))
    # The traversal reads generic case-work grades for expansion; the seed freezer is permitted a veto.
    parsed=ast.parse((HERE/"trace_citations.py").read_text())
    forbidden={"benchmark_by_id","judgments.json","core_hits","known_core","in_target_bibliography"}
    literal={n.value for n in ast.walk(parsed) if isinstance(n,ast.Constant) and isinstance(n.value,str)}
    check(not forbidden.intersection(literal),"benchmark traversal dependency")
    quality_rows=read(HERE/"screen-input.json")
    forbidden_view_keys={"benchmark_by_id","gold","core_hits","relevance","seed","stage","depth","path","parent"}
    for e in quality_rows:
        check(not forbidden_view_keys.intersection(e),"blinded review candidate contains path/benchmark data")
    graph=read(HERE/"graph.json")
    from_traces={(r["case"],d["work_id"],tuple(d["path"])) for r in runs for d in r["discoveries"] if d.get("seed")}
    from_graph={(p["case"],p["work_id"],tuple(path)) for p in graph["paths"] for path in p["paths"]}
    check(from_graph==from_traces,"global alternate path index")
    actual_edges={edge["edge_id"] for r in runs for edge in r["edges"]}
    check(set(graph["edges"])==actual_edges,"global edge index")
    output=dict(cells=len(cell),graph_distinct_paths=len(from_graph),graph_directed_edges=len(actual_edges),errors=errors,missing_raw_bodies=sorted(missing_bodies),
                seed_checks=seed_core_checks,seed_dates=seed_dates,arxiv_v1_dates=verified_dates,
                parent_ratings_sha256=sha((HERE/"wave1-ratings.json").read_bytes()),
                verified_material_versions=versions_in_source,located_context_references=verified_markers,exposures=dict(exposure),
                aliases=alias_pairs,aliases_in_same_ranking=alias_collisions,
                multipath_cell_count=multipath_cells,multipath_examples=all_multi,
                depth_tradeoffs=gains)
    (HERE/"verification-ct.json").write_text(json.dumps(output,ensure_ascii=False,indent=2)+"\n")
    print("cells",len(cell),"errors",len(errors),"missing raw bodies",len(missing_bodies),
          "located contexts",len(verified_markers),"multipath cells",multipath_cells,
          "alias collisions",len(alias_collisions))
    for e in dict.fromkeys(errors):print(e)
    if errors or missing_bodies:raise SystemExit(1)

if __name__=="__main__":
    cli=argparse.ArgumentParser();cli.add_argument("archive",type=Path)
    cli.add_argument("--cache",type=Path,default=Path(os.getenv("NOVELTY_CT_BODY_CACHE",Path.home()/".cache"/"novelty-citation-study-v1")))
    args=cli.parse_args();main(args.archive.resolve(),args.cache)
