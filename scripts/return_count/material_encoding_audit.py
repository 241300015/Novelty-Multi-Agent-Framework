"""Counterfactual UTF-8 decode against the original, unmodified frozen matrix."""
from collections import Counter
import codecs
from email.message import Message
import asyncio
import dataclasses
import tempfile
from backend.env import ModelToolCall
from .downstream import assemble, fingerprint
import json
from pathlib import Path
from .material_prepare import OUT, PERMANENT, meta, digest
from .adjudicate import FrozenVersionMetadata
from novelty_agent_framework.core.metadata_verification import compare_metadata
from novelty_agent_framework.ports import MetadataQuery
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService

async def observations(pool,ids,materials):
    with tempfile.TemporaryDirectory() as tmp:
        _,workflow,req,frozen=assemble(pool,ids,materials,Path(tmp))
        researcher=workflow.services.task_researcher
        tools=researcher.tools
        policy=researcher.harness.action_policy_factory(tools,req)
        call=ModelToolCall(id="offline-replay",name="database_search",arguments={"source_id":"arxiv"})
        result={"initial_prompt":researcher._render_prompt(req,tool_names=tools.names),
                "initial_menu":policy.choices(),
                "reviewer_tools":workflow.services.reviewer.tools.descriptions()}
        raw=await tools.execute("database_search",call.arguments,scope=policy.execution_scope(call))
        if not raw.succeeded:raise ValueError(raw.error)
        policy.observe(call,raw)
        result.update(raw_discovery=raw.payload,model_projected_discovery=tools.project_model_context("database_search",raw),
                      after_discovery_menu=policy.choices(),candidate_definitions=[dataclasses.asdict(v) for v in policy.definitions()],
                      work_records=[frozen.works[i].model_dump(mode="json") for i in ids],
                      source_records=[frozen.records[i].model_dump(mode="json") for i in ids])
        return result

def differences(a,b,path=""):
    if isinstance(a,dict) and isinstance(b,dict) and a.keys()==b.keys():
        return [p for k in a for p in differences(a[k],b[k],path+"/"+str(k))]
    if isinstance(a,list) and isinstance(b,list) and len(a)==len(b):
        return [p for j,(u,v) in enumerate(zip(a,b)) for p in differences(u,v,path+"/"+str(j))]
    return [path] if a!=b else []

def main():
    base = OUT.parent
    materials = json.loads((OUT/"index.json").read_text())["works"]
    changed={}
    corrected_rows={}
    encodings=Counter()
    amendment=base/"amendment"
    amendment.mkdir(parents=True,exist_ok=True)
    for k,row in materials.items():
        data=(PERMANENT/row["metadata_sha256"]).read_bytes()
        assert digest(data)==row["metadata_sha256"]
        rec=json.loads((OUT/"receipts"/(row["receipts"][0]+".json")).read_text())
        assert rec["sha256"]==digest(data) and rec["url"]==row["abstract_url"]
        message=Message()
        message["Content-Type"]=rec["content_type"]
        charset=message.get_content_charset()
        if not charset:raise ValueError("missing HTTP charset")
        encodings[charset]+=1
        corrected=meta(data.decode(codecs.lookup(charset).name,errors="strict"),k)
        fields={f:{"original":row.get(f),"utf8":v} for f,v in corrected.items() if row.get(f)!=v}
        if fields:
            changed[k]={"metadata_sha256":row["metadata_sha256"],"fields":fields}
            corrected_rows[k]={**row,**corrected}
    (amendment/"corrected-materials.json").write_text(json.dumps({"works":corrected_rows},ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    pools=json.loads((base/"freeze/pools.json").read_text())
    cells=[json.loads(x) for x in (base/"cells.jsonl").read_text().splitlines()]
    views=[]
    for case,strategies in pools.items():
        for strategy,pool in strategies.items():
            for cap in (4,8,16):
                ids=pool["ranked"][:cap]
                selected=set(ids)&changed.keys()
                if not selected:continue
                service=MetadataRetrievalService([FrozenVersionMetadata({i:materials[i] for i in ids},pool)])
                changes={}
                for k in sorted(selected):
                    row=materials[k]
                    def verify(authors):
                        q=MetadataQuery(title=row["title"],authors=tuple(authors),year=int(row["first_public_date"][:4]))
                        status,_,issues=compare_metadata(q, service.retrieve(q))
                        return dict(status=status,findings=[dict(code=x.code,fields=x.fields) for x in issues])
                    changes[k]={mode:verify(changed[k]["fields"]["authors"][mode]) for mode in ("original","utf8")}
                service.close()
                old_obs=asyncio.run(observations(pool,ids,materials))
                new_obs=asyncio.run(observations(pool,ids,{**materials,**corrected_rows}))
                observation_delta={k:dict(original_sha256=fingerprint(v),amended_sha256=fingerprint(new_obs[k]),
                    changed_paths=differences(v,new_obs[k])) for k,v in old_obs.items()}
                views.append(dict(observation_delta=observation_delta,case=case,strategy=strategy,requested_K=cap,ids=sorted(selected),
                                  metadata_outcomes=changes,
                                  nominal_cell_ids=[r["nominal_cell_id"] for r in cells if (r["case_id"],r["strategy"],r["requested_K"])==(case,strategy,cap)]))
    out=dict(checked=len(materials),changed=changed,affected_fields=dict(Counter(f for v in changed.values() for f in v["fields"])),
             affected_views=views)
    out["metadata_http_charset_counts"]=dict(encodings)
    out["original_materials_sha256"]=digest((OUT/"index.json").read_bytes())
    out["corrected_row_artifact_sha256"]=digest((amendment/"corrected-materials.json").read_bytes())
    (amendment/"encoding-diagnosis.json").write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+"\n")
    print([(v["case"],v["strategy"],v["requested_K"],v["metadata_outcomes"]) for v in views])

if __name__=="__main__":main()
