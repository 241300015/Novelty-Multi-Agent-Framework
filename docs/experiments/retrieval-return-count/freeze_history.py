"""Rebuild the eight fixed historical pools from immutable local Git objects.

Run with the execution worktree's project Python. No historical Python is imported.
Only query receipts, bibliographic material and the already bound plans are loaded.
"""
from __future__ import annotations

from collections import defaultdict
from functools import lru_cache
import gzip
from hashlib import sha256
from itertools import zip_longest
import json
from pathlib import Path
import subprocess
import sys
from urllib.parse import urlsplit

from lxml import html

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path[:0] = [str(REPO / "backend" / "src"), str(REPO)]

from novelty_agent_framework.schemas import domain
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter

BASE = "f02f2ac2f7cf3a0434756f43c8501133aa2264d8"
FEEDBACK = "3461b17687d9fc4cb49ef7241456da2bd12ad730"
QUERY = "7892cacb79f12e5cd9ba8f0471a7cafa9ac664a6"
NATIVE = "b1adb3197e8b86e81ab773a20d2124b503e982ae"
OUT = HERE / "freeze"
EXPERIMENTS = "docs/experiments/"
GROUP = EXPERIMENTS + "planner-group-ablation/"
FB = EXPERIMENTS + "iterative-retrieval/feedback/"
LEVELS = ("direct_precedent", "similar_mechanism", "similar_effect")
THESIS_SOURCE = "docs/experiments/20260915_184612/01_arxiv/MF2033k6lC/paper-input/others/paper.json"
SIZES = {"sketch-dbh":(4,15), "dsgnn":(5,2), "dev-01":(16,16), "dev-02":(2,2)}
CLAUSES = {
    "dev-01": ["将原始图像直接切成固定大小的块。", "将各块线性映射成 token。",
               "用 Transformer 的全局自注意力建模图像块之间的关系。", "完成整图分类。"],
    "dev-02": ["适配预训练语言模型时冻结原有权重矩阵 W₀。", "在 Transformer 的线性投影中实施更新。",
               "用两个可训练矩阵的乘积 BA 表示低秩更新。", "将更新加到原权重上，使有效权重变为 W₀ + BA。"],
}


def digest(data: bytes) -> str:
    return sha256(data).hexdigest()


def canonical(data) -> bytes:
    return json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()


@lru_cache(maxsize=None)
def blob(commit: str, name: str) -> bytes:
    return subprocess.check_output(["git", "show", f"{commit}:{name}"], cwd=REPO)


def provenance(commit, path):
    return {"commit":commit, "path":path, "sha256":digest(blob(commit,path))}


def inputs(name):
    return json.loads(blob(QUERY,GROUP+name))


def selected(rows):
    result = {}
    for row in rows.splitlines():
        obj=json.loads(row)
        if (obj["cohort"],obj["model"],obj["rep"])!=("system","luna",1):
            continue
        if obj["strategy"] not in ("FB0","FB4") or obj.get("cap","natural")!="natural":
            continue
        key = obj["case"],obj["strategy"]
        assert key not in result, key
        result[key]=obj
    return result


def official_models(case, fixed, history):
    plan=domain.SearchPlan.model_validate(history["plan"])
    assert plan.is_independent_routes and tuple(s.level for s in plan.strategies)==LEVELS
    assert all(s.verify_on_read and s.description for s in plan.strategies)
    assert plan.novelty_point_id==case
    original = fixed["payload"]["novelty_point"]
    features = original["technical_features"] or CLAUSES[case]
    pt=domain.NoveltyPoint(point_id=case,claim=original["claim"],technical_features=features)
    task=domain.ResearchTask(task_id=plan.task_id,novelty_point_id=case,**fixed["payload"]["task"])
    return pt.model_dump(mode="json"),task.model_dump(mode="json"),plan.model_dump(mode="json")


def raw_authors(doc):
    entries={}
    for item in doc.xpath('//li[contains(concat(" ", normalize-space(@class), " "), " arxiv-result ")]'):
        url=item.xpath('.//p[contains(@class,"list-title")]/a[1]/@href')[0]
        ident=urlsplit(url).path.removeprefix("/abs/")
        entries[ident]=[" ".join(e.text_content().split()) for e in item.xpath('.//p[@class="authors"]/a')]
    return entries


def raw_page(case, q, last_day, index):
    name=EXPERIMENTS+index[q["page_key"]]
    page=json.loads(blob(QUERY,name))
    html_path=name.removesuffix(".json")+".html.gz"
    raw=gzip.decompress(blob(QUERY,html_path))
    doc=html.fromstring(raw)
    auth=raw_authors(doc)
    assert page["query"]==q["query"] and page["params"]["date-to_date"]==last_day
    assert page["http_status"]==200 and q["status"] in ("hits","zero"), (case,name,page["http_status"],q["status"])
    assert [hit["id"] for hit in page["hits"]]==q["hits"]
    if q["status"]=="zero":
        headings=" ".join(" ".join(head.itertext()) for head in doc.xpath("//h1")).lower()
        assert not q["hits"] and "no results" in headings, (case,name,headings)
    else:
        assert q["hits"] and all(i in auth for i in q["hits"])
    query={k:q[k] for k in ("level","kind","selected","page_key","query","hits","status","trigger","order")}
    query.update({k:page[k] for k in ("params","started","finished","url","http_status")})
    query.update({"receipt":provenance(QUERY,name), "compressed_webpage":provenance(QUERY,html_path),
                  "html_sha256":digest(raw)})
    return query,page["hits"],auth


def make_pool(case, arm, fixed, trace, row, index, versions, target):
    path=EXPERIMENTS+trace["planner_source"]
    assert path==GROUP+f"data/plans/{case}-{'A' if arm=='A' else 'B'}-1.json"
    hist=json.loads(blob(QUERY,path))
    assert hist["valid"] and hist["replicate"]==1
    assert blob(QUERY,path)==blob(NATIVE,path), path
    point,task,plan=official_models(case,fixed,hist)
    last_day=fixed["last_day"]
    queries,works=[],{}
    route_hits=defaultdict(list)
    for q in trace["queries"]:
        query,hits,authors=raw_page(case,q,last_day,index)
        queries.append(query)
        route_hits[q["level"]].extend(q["hits"])
        for hit in hits:
            ident=hit["id"]
            entry={"arxiv_id":ident,"work_id":StructuredRetrievalAdapter.stable_id("wrk",f"arxiv:{ident}"),
                   "title":hit["title"],"abstract":hit["abstract"],"version":hit["version"],
                   "year":hit["year"],"authors":authors[ident],"archive_version_audit":versions.get(ident),
                   "landing_url":f"https://arxiv.org/abs/{ident}","routes":[],"page_keys":[]}
            stored=works.setdefault(ident,entry)
            assert all(stored[k]==entry[k] for k in ("title","abstract","authors","version","work_id"))
            if q["level"] not in stored["routes"]:
                stored["routes"].append(q["level"])
            stored["page_keys"].append(q["page_key"])
    ranked=list(dict.fromkeys(i for row_ids in zip_longest(*(route_hits[level] for level in LEVELS))
                              for i in row_ids if i is not None))[:20]
    assert ranked==row["ranked"] and row["plan_valid"] and row["errors"]==0
    assert len(ranked)==SIZES[case][0 if arm=="A" else 1], (case,arm,len(ranked))
    assert set(ranked)==set(works)  # historical final 20 not binding here
    return {"case_id":case,"strategy":arm,"archive_strategy":trace["strategy"],"planner_rep":1,
            "last_day":last_day,"summary_input_date":"2026-11-29","original_point":fixed["payload"]["novelty_point"],
            "target_identity":target,
            "novelty_point":point,"research_task":task,"plan":plan,"plan_source":provenance(QUERY,path),
            "initial_plan_source":provenance(NATIVE,path),"features_source":("original" if case not in CLAUSES
            else "one-time decomposition of the original claim; no model or prior labels"),
            "original_source":fixed["source"],"ranked":ranked,"works":{i:works[i] for i in ranked},"queries":queries,
            "historical_planner_cost":{k:trace[k] for k in ("model_calls","historical_auth_retries","input_tokens","output_tokens","plan_seconds")}}


def write(name,data):
    path=OUT/name
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")


def main():
    assert Path(domain.__file__).resolve().is_relative_to(REPO/"backend"/"src"), domain.__file__
    OUT.mkdir(parents=True,exist_ok=True)
    fixed=inputs("inputs/fixed.json")
    srcidx=json.loads(blob(FEEDBACK,FB+"source-index.json"))
    prior_versions=inputs("data/version-audit.json")["works"]
    versions=json.loads(blob(QUERY,EXPERIMENTS+"planner-query-execution-strategies/metadata-versions.json"))
    # Project only the target identity; the comparison labels and target locations are never copied into an agent input.
    targets={case:{k:case_record["target"][k] for k in ("title","arxiv_id")}
             for case,case_record in inputs("inputs/judgments.json").items()}
    subject=json.loads(blob(BASE,THESIS_SOURCE))
    for case in ("sketch-dbh","dsgnn"):
        targets[case]={k:subject[k] for k in ("title","paper_id")}
    traces=selected(blob(FEEDBACK,FB+"traces.jsonl"))
    natural=selected(blob(FEEDBACK,FB+"results/prefix-runs.jsonl"))
    assert len(traces)==len(natural)==8 and traces.keys()==natural.keys()
    packages={}
    prefixes=[]
    for (case,source),trace in traces.items():
        arm="A" if source=="FB0" else source
        pool=make_pool(case,arm,fixed[case],trace,natural[case,source],srcidx,
                       {**prior_versions[case],**versions[case]},targets[case])
        packages.setdefault(case,{})[arm]=pool
        for k in (4,8,16):
            ids=pool["ranked"][:k]
            base={name:pool[name] for name in ("case_id","strategy","last_day","summary_input_date","target_identity","novelty_point","research_task","plan")}
            base["archived_candidates"]=[pool["works"][i] for i in ids]
            base["queries"]=[{**q,"hits":[i for i in q["hits"] if i in ids]} for q in pool["queries"]]
            prefixes.append(dict(case_id=case,strategy=arm,requested_K=k,actual_n=len(ids),ranked=ids,
                                 base_view_sha256=digest(canonical(base))))
    dependencies=[provenance(FEEDBACK,FB+p) for p in ("protocol.json","README.md","source-index.json",
                  "traces.jsonl","results/prefix-runs.jsonl","REPORT.md")]
    dependencies.extend([provenance(QUERY,GROUP+"inputs/fixed.json"),provenance(QUERY,GROUP+"data/version-audit.json"),
                         provenance(QUERY,EXPERIMENTS+"planner-query-execution-strategies/metadata-versions.json")])
    dependencies.extend([provenance(BASE,THESIS_SOURCE),{**provenance(QUERY,GROUP+"inputs/judgments.json"),
                         "projection":"dev-01 and dev-02 target.title + target.arxiv_id only; reference labels excluded"}])
    all_starts = [json.loads(line) for line in blob(FEEDBACK,FB+"results/prefix-runs.jsonl").splitlines()]
    history = {}
    for source in ("FB0", "FB4"):
        starts=[r for r in all_starts if r["model"]=="luna" and r["cohort"]=="system" and r["cap"]=="natural"
                and r["strategy"]==source]
        history[source]={"starts":len(starts),"unique_case_work_pairs":len({(r["case"],i) for r in starts for i in r["ranked"]}),
                         "largest_pool":max(len(r["ranked"]) for r in starts),"starts_above_8":sum(len(r["ranked"])>8 for r in starts)}
    assert [list(history[s].values()) for s in ("FB0","FB4")]==[[12,76,17,6],[12,48,16,4]]
    write("historical-coverage.json",history)
    write("pools.json",packages)
    write("prefixes.json",prefixes)
    write("sources.json",{"execution_base":BASE,"data_sources":dependencies,
           "hash_encoding":"raw Git blob bytes; base_view_sha256 uses canonical UTF-8 JSON with keys sorted",
           "pool_hash":digest((OUT/"pools.json").read_bytes()),"prefix_hash":digest((OUT/"prefixes.json").read_bytes()),
           "scope":"base view only; full material, request, program, model, tool and budget equivalence required before reusing physical outputs",
           "feature_preparation_model_calls":0,
           "summary_date_source":"taskbook date (fixed study day) for Reviewer summary_input_date; last_day separately comes from inputs/fixed.json"})
    print("pools",len(traces),"prefixes",len(prefixes),"distinct base views",len({p["base_view_sha256"] for p in prefixes}),
          "unique arXiv IDs",len({i for pools in packages.values() for p in pools.values() for i in p["ranked"]}))


if __name__=="__main__":
    main()
