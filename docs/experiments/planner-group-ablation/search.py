"""Compile matched queries, cache actual arXiv pages and keep traceable route pairs."""
import argparse
import gzip
import hashlib
import json
import random
from datetime import datetime, timezone
from pathlib import Path
from plan import HERE, P, CASES, load, save
from novelty_agent_framework.schemas import SearchConcept, SearchPlan
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_web import (
    ArxivWebSearchTool, build_arxiv_web_session, translate_arxiv_query)

def stamp():
    return datetime.now(timezone.utc).isoformat()

def compile_groups(groups):
    adapter=ArxivQueryAdapter(render_v2=False)
    return " AND ".join(adapter._render_concept(SearchConcept(concept_id=f"C{i}",name=g[0],terms=g))
                        for i,g in enumerate(groups,1))

def make_jobs(data, historical=True):
    rows=[load(f) for f in sorted((data/"plans").glob("*.json"))]
    assert len(rows)==len(CASES)*len(P["caps"])*P["repetitions"]
    rows.extend(dict(case=case, arm="historical", replicate=0, draft=draft, valid=False)
                for case,draft in load(HERE/"inputs/historical-drafts.json").items() if historical)
    jobs={}
    refs=[]
    for row in rows:
        expected={}
        if row["valid"]:
            expected={q.level:q.query for q in ArxivQueryAdapter().compile(SearchPlan.model_validate(row["plan"]))}
        for route in (row.get("draft") or {}).get("routes",[]):
            if not isinstance(route,dict) or not isinstance(route.get("concepts"),list):
                continue
            groups=route["concepts"]
            if not groups or not all(isinstance(g,list) and g and all(isinstance(t,str) and t.strip() for t in g) for g in groups):
                continue
            if not row["valid"] and len(groups)<=2:
                continue
            case=row["case"]
            variants={"original":list(range(len(groups)))}
            if len(groups)>2:
                for i in range(len(groups)):
                    variants[f"drop_{i+1}"]=[j for j in range(len(groups)) if j!=i]
                variants["first_two"]=[0,1]
            for variant,keep in variants.items():
                query=compile_groups([groups[i] for i in keep])
                if variant=="original" and row["valid"]:
                    assert expected[route["level"]]==query
                web=translate_arxiv_query(query,page_size=P["web_page_size"])
                params=dict(web.params,**{"date-filter_by":"date_range","date-from_date":"1991-01-01",
                                         "date-to_date":CASES[case]["last_day"],"date-date_type":"submitted_date_first"})
                assert params["order"]==P["order"]
                key=hashlib.sha256(json.dumps(params,sort_keys=True).encode()).hexdigest()[:24]
                jobs.setdefault(key,dict(query=query,params=params,case=case,notes=list(web.notes)))
                refs.append(dict(case=case,arm=row["arm"],rep=row["replicate"],level=route["level"],primary=row["valid"]
                    and variant=="original",groups=groups,variant=variant,removed=[g for i,g in enumerate(groups) if i not in keep],
                    query=query,page=key,notes=list(web.notes)))
    save(data/"routes.json",refs)
    return jobs

class Capture:
    def __init__(self,session,job,dest):
        self.session,self.job,self.dest=session,job,dest

    def get(self,url,*,params):
        actual=dict(params,**{k:v for k,v in self.job["params"].items() if k.startswith("date-")})
        assert actual==self.job["params"]
        response=self.session.get(url,params=actual)
        self.url=str(response.url)
        self.status=response.status_code
        self.html=response.text
        self.dest.write_bytes(gzip.compress(response.content,mtime=0))
        return response

def retrieve(data, retry=False, reuse=None):
    datasets = [data] if data is not None else [HERE/"data", HERE/"local-data"]
    queue=[]
    for directory in datasets:
        jobs=make_jobs(directory, historical=directory.name!="local-data" and reuse is None)
        queue.extend((directory,key,job) for key,job in sorted(jobs.items()))
        (directory/"pages").mkdir(exist_ok=True)
    random.Random(P["shuffle_seed"]).shuffle(queue)
    session=build_arxiv_web_session({"web_min_interval_seconds":8,"web_max_retries":1})
    print(f"{len(queue)} query entries in one throttled queue",flush=True)
    for n,(directory,key,job) in enumerate(queue,1):
        pages=directory/"pages"
        path=pages/(key+".json")
        alternatives = [reuse] if reuse else [d/"pages" for d in datasets if d!=directory]
        if path.exists() and (not retry or "error" not in load(path)):
            continue
        cached=next((d/(key+".json") for d in alternatives if (d/(key+".json")).is_file()),None)
        if cached and "hits" in load(cached):
            previous=load(cached)
            assert previous["params"]==job["params"]
            save(path, {**previous, "case":job["case"], "cache_source":str(cached.relative_to(HERE))})
            continue
        row={**job,"started":stamp()}
        if path.exists():
            previous=load(path)
            row["previous_errors"]=previous.get("previous_errors",[])+[previous["error"]]
        capture=Capture(session,job,pages/(key+".html.gz"))
        try:
            hits=ArxivWebSearchTool(session=capture,page_size=P["web_page_size"]).search(job["query"],limit=P["per_query_limit"])
            if not hits and not any(s in capture.html.lower() for s in ("no results","no matches","did not return","did not match","yielded no","0 results")):
                raise ValueError("Unrecognized empty result page; inspect HTML")
            row["hits"]=[dict(id=h.document_id,version=h.external_id,title=h.title,abstract=h.abstract,year=h.year) for h in hits]
        except Exception as exc:
            row["error"]=str(exc)
        row.update(finished=stamp(),url=getattr(capture,"url",None),http_status=getattr(capture,"status",None))
        save(path,row)
        if n%10==0 or "error" in row:print(n,key,len(row.get("hits",[])),row.get("error",""),flush=True)

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=HERE/"data")
    parser.add_argument("--retry-errors",action="store_true")
    parser.add_argument("--reuse-pages",type=Path)
    parser.add_argument("--both",action="store_true")
    args=parser.parse_args()
    retrieve(None if args.both else args.output,args.retry_errors,args.reuse_pages)
