"""Independent network-disabled integration checks against the experiment's actual tools."""
from __future__ import annotations

import asyncio
import copy
import gzip
import hashlib
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import tempfile
from datetime import datetime, timezone
from unittest.mock import patch

from backend.env import ModelCallBudgetExceeded
from novelty_agent_framework.schemas import NoveltyPointReviewRequest
from . import budget
from .adjudicate import FrozenVersionMetadata
from .downstream import EXPERIMENT, ROOT, assemble


def read(path):
    return json.loads(path.read_text())


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def check_receipts(pools):
    unique = {}
    for arms in pools.values():
        for pool in arms.values():
            for query in pool["queries"]:
                key = query["page_key"]
                if key in unique:
                    continue
                contents = {}
                for kind in ("receipt", "compressed_webpage"):
                    locator = query[kind]
                    source = subprocess.check_output(["git", "show", locator["commit"]+":"+locator["path"]], cwd=ROOT)
                    require(digest(source) == locator["sha256"], f"{key} {kind} hash mismatch")
                    contents[kind] = source
                require(digest(gzip.decompress(contents["compressed_webpage"])) == query["html_sha256"], key)
                page = json.loads(contents["receipt"])
                require([hit["id"] for hit in page["hits"]] == query["hits"], f"{key} changed hits")
                require(query["http_status"] == 200 and query["status"] ==
                        ("hits" if query["hits"] else "zero"), f"{key} status inconsistent")
                unique[key] = query["status"]
    return {"distinct_receipts": len(unique), "genuine_zero": list(unique.values()).count("zero")}


def reviewer_scope(req, record, artifact):
    eid = "contract-test-evidence"
    return NoveltyPointReviewRequest(subject_paper_id=req.subject_paper_id, novelty_point=req.novelty_point,
        tasks=[req.research_task], cards=[dict(card_id="contract-test-card",task_id=req.research_task.task_id,
        novelty_point_id=req.novelty_point.point_id, document_title=record.title,
        main_contribution="Test scope for the archived original", relevance=0.5, confidence=0.5,
        evidence_ids=[eid])], evidence=[dict(evidence_id=eid, work_id=record.work_id,
        artifact_id=artifact, novelty_point_id=req.novelty_point.point_id,
        quote="Contract fixture only", interpretation="Reader authorization test", confidence=0.5,
        provenance={"source_record_id":record.source_record_id})])


async def discover(wf, req):
    obs = await wf.services.task_researcher.tools.execute("database_search", {"source_id":"arxiv"}, scope=req)
    require(obs.succeeded, str(obs.error))
    return obs.payload["database_search_result"]["results"]


async def check_boundaries(pool, materials, temp):
    wide_ids, narrow_ids = pool["ranked"][:8], pool["ranked"][:4]
    _, wide, wide_req, large = assemble(pool, wide_ids, materials, temp/"wide")
    _, narrow, req, small = assemble(pool, narrow_ids, materials, temp/"narrow")
    broad_obs = await discover(wide,wide_req)
    small_obs = await discover(narrow,req)
    require([item["work_id"] for item in small_obs] == [pool["works"][w]["work_id"] for w in narrow_ids],
            "K4 formal discovery must preserve the exact four-work prefix")
    require(small_obs == (await discover(narrow,req)), "new discovery changed the frozen inventory")
    require(len(broad_obs) == 8 and len(small.executions) == len(pool["queries"]), "lost records or executions")
    outsider = wide_ids[4]
    outside_record = large.records[outsider]
    outside_id = outside_record.source_record_id
    outside_args = {"source_id":"arxiv","full_text_source_record_ids":[outside_id]}
    broad_tools, narrow_tools = wide.services.task_researcher.tools, narrow.services.task_researcher.tools
    acquired = await broad_tools.execute("database_search",outside_args,scope=wide_req)
    require(acquired.succeeded and acquired.payload["artifacts"], "positive control: rank-five original is unavailable")
    async def read_body(tools, request, record):
        return await tools.execute("reader",{"candidate":{"source_record_id":record.source_record_id,"part":"full_text"},
            "max_chars":256},scope=request)
    wide_read = await read_body(broad_tools,wide_req,outside_record)
    require(wide_read.succeeded, "rank-five real body is unreadable in its authorized K8 store: "+str(wide_read.error))
    def parsed_artifact(provider, request, record):
        manifest = provider.reference_store.load_manifest(request.subject_paper_id)
        return next(a.artifact_id for a in manifest.artifacts if a.source_record_id == record.source_record_id
                    and a.provenance.get("material_representation") == "parsed")
    outsider_artifact = parsed_artifact(large,wide_req,outside_record)
    owner_reviewer = await wide.services.reviewer.tools.execute("reader",{"artifact_id":outsider_artifact,"max_chars":64},
        scope=reviewer_scope(wide_req,outside_record,outsider_artifact))
    require(owner_reviewer.succeeded, "positive control: wide Reviewer could not read genuine parsed artifact: "+str(owner_reviewer.error))
    denied = await narrow_tools.execute("database_search",outside_args,scope=req)
    require(not denied.succeeded,"K4 fetched cached rank-five body")
    denied = await read_body(narrow_tools,req,outside_record)
    require(not denied.succeeded,"K4 reader opened cached rank-five body")
    denied = await narrow.services.reviewer.tools.execute("reader",{"artifact_id":outsider_artifact,"max_chars":64},
        scope=reviewer_scope(req,outside_record,outsider_artifact))
    require(not denied.succeeded,"K4 Reviewer accepted forged binding to genuine K8 artifact")
    consult = await narrow_tools.execute("reference_search",{"query":outside_record.title},scope=req)
    require(consult.succeeded and outside_record.work_id not in json.dumps(consult.payload),
            "Out-of-prefix work in subject-reference search")
    from types import SimpleNamespace
    provider = FrozenVersionMetadata(small.materials,pool)
    require(provider.retrieve(SimpleNamespace(doi=None,title=outside_record.title)).status != "found",
            "Validator verified outside-prefix metadata")
    require(provider.retrieve(SimpleNamespace(doi=None,title=pool["works"][narrow_ids[0]]["title"])).status == "found",
            "positive control: validator could not verify an allowed title")
    try:
        assemble(pool,narrow_ids,materials,temp/"narrow")
    except ValueError:
        pass
    else:
        raise AssertionError("dirty run namespace accepted on reopen")
    for label,transform in [("missing",lambda p:p.update(queries=[])),
                            ("network_error",lambda p:p["queries"][0].update(http_status=503,status="zero",hits=[]))]:
        bad = copy.deepcopy(pool)
        transform(bad)
        try:
            assemble(bad,narrow_ids,materials,temp/label)
        except ValueError:
            pass
        else:
            raise AssertionError(label+" accepted as legitimate zero")
    return {"case":pool["case_id"],"strategy":pool["strategy"],"allowed_n":4,"sibling_n":8,
        "out_of_view_rank":5,"out_of_view_id":outsider,"matched_real_parsed_artifact":outsider_artifact,
        "wider_original_read":True,"wider_reviewer_read":True,"denied_in_narrow":["body_acquisition",
        "record_reader","reviewer_forged_evidence","reference_search","validator_identity"],
        "dirty_reopen_rejected":True,"missing_and_http_503_rejected":True}

async def check_budget(directory):
    import threading
    from decimal import Decimal
    from backend.env import ChatMessage, ModelCallOptions, ModelClientError, ModelProfile, OpenAICompatibleChatClient

    client = OpenAICompatibleChatClient(ModelProfile(alias="luna",model="gpt-6-luna",
        base_url="https://api.openai.com/v1",api_key="offline-test-placeholder",
        supported_params=frozenset({"reasoning_effort","service_tier"})))
    options = ModelCallOptions(max_tokens=200,extra_body={"service_tier":"default","reasoning_effort":"none"})
    messages = [ChatMessage("user","Synthetic ledger fixture")]
    usage = {"prompt_tokens":100,"completion_tokens":40,"prompt_tokens_details":{"cached_tokens":30,"cache_write_tokens":20},
             "completion_tokens_details":{"reasoning_tokens":12}}
    response = {"id":"offline-success","model":"gpt-6-luna","service_tier":"default","choices":[
                {"finish_reason":"stop","message":{"role":"assistant","content":"offline fixture"}}],"usage":usage}

    class WireResponse:
        headers = {"x-request-id":"offline"}
        def __init__(self, packet, gate=None):
            self.packet,self.gate = packet,gate
        def __enter__(self):
            return self
        def __exit__(self,*args):
            return None
        def read(self):
            if self.gate:
                started, release = self.gate
                started.set()
                require(release.wait(10),"timed out waiting for fixture cancellation")
            return json.dumps(self.packet).encode()

    directory.mkdir(parents=True)
    target = "backend.env.model_client.urllib.request.urlopen"
    with budget.run_budget(directory,"fixture-repeat-1",["fixture-k4-r1"],1):
        malformed = dict(response, choices=[], id="offline-invalid-choices")
        with patch(target,return_value=WireResponse(malformed)):
            try:
                client.complete(messages,options=options)
            except ModelClientError:
                pass
            else:
                raise AssertionError("provider response with empty choices accepted")
        with patch(target,return_value=WireResponse(response)):
            client.complete(messages,options=options)
        with patch(target,return_value=WireResponse({k:v for k,v in response.items() if k!="usage"})):
            client.complete(messages,options=options)
        with patch(target,return_value=WireResponse(dict(response,usage={"prompt_tokens":20,"completion_tokens":5}))):
            client.complete(messages,options=options)
        started, release = threading.Event(), threading.Event()
        with patch(target,return_value=WireResponse(response,(started,release))):
            pending = asyncio.create_task(client.acomplete(messages,options=options))
            try:
                require(await asyncio.to_thread(started.wait,5),"stub transport was not invoked")
                pending.cancel()
                try:
                    await pending
                except asyncio.CancelledError:
                    pass
                cancelled = [r for r in budget.load_rows(directory) if r["status"]=="cancelled"]
                require(len(cancelled)==1 and cancelled[0]["usage_estimated_charge"] is None, "cancel charged as complete")
            finally:
                release.set()
            for _ in range(200):
                if any(r["status"]=="late_response" for r in budget.load_rows(directory)):
                    break
                await asyncio.sleep(0.01)
            else:
                raise AssertionError("late completion did not update same call")
    rows = budget.load_rows(directory)
    malformed, clean, unknown, partial, late = sorted(rows,key=lambda x:x["started_at"])
    expected = float((Decimal(50)*Decimal(".72")+Decimal(30)*Decimal(".072")+
                      Decimal(20)*Decimal(".9")+Decimal(40)*Decimal("3.6"))/1_000_000)
    require(len({r["call_id"] for r in rows})==5 and all(r["actual_bill"] is None for r in rows), "duplicate or billed fixture")
    require(malformed["status"]=="failed" and malformed["usage_estimated_charge"]==expected and
            malformed["response_archive"] and clean["retry_of"]==malformed["call_id"], "failed parse usage/retry orphaned")
    require(all(row["usage_estimated_charge"]==expected for row in [clean,late]), "overlapping subcounts charged twice")
    require(late["status"]=="late_response" and late["cancelled_at"] and late["completion_seen"], "late classification")
    require(unknown["usage_available"] is False and unknown["usage_estimated_charge"] is None, "missing usage counted as free")
    require(partial["usage_available"] and partial["cached_input_tokens"] is None and partial["cache_write_input_tokens"] is None,
            "unreported cache usage was silently zero-filled")
    totals = budget.totals(directory)
    require(totals["attempts"]==5 and totals["dispatched"]==5 and totals["unknown_charge_calls"]==1,"incorrect totals")

    price = budget.LlmPricingCatalog.load()
    for count,name in [(272000,"default"),(272001,"long_context")]:
        classified = price.calculate("gpt-6-luna",dict(usage,prompt_tokens=count),occurred_at=datetime.now(timezone.utc))
        require(classified["billing"]["rate_name"]==name,"incorrect exact context boundary")
    restored = directory.parent/"offline-restored"
    restored.mkdir()
    for filename in ("calls.jsonl","budget_protocol.json"):
        shutil.copyfile(directory/filename,restored/filename)
    require(budget.totals(restored)==totals,"published snapshot failed fresh-worktree restore")
    with patch.dict(os.environ,{"NOVELTY_RETURN_COUNT_CAP_RMB":str(totals["reserved_charge"])}):
        with budget.run_budget(restored,"different-cell",["fixture-k8-r2"],2), patch(target) as external:
            try:
                client.complete(messages,options=options)
            except ModelCallBudgetExceeded:
                pass
            else:
                raise AssertionError("new cell reset total reservation cap")
            require(not external.called,"model reached transport after cumulative cap")
    after=budget.totals(restored)
    require(after["dispatched"]==5 and after["attempts"]==6 and after["reserved_charge"]==totals["reserved_charge"],
            "blocked request incorrectly spent reserve")
    return {"synthetic_transport_attempts":5,"distinct_phases_tested":["invalid_choices_with_usage","retry",
        "missing_usage","missing_cache_detail","cancel_then_late_success"],"unknown_charges":totals["unknown_charge_calls"],
        "actual_provider_requests":0,"restored_reserve_matches":True,"next_cell_blocked_before_transport":True,
        "cache_and_reasoning_check":True,"threshold_272000_272001_checked":True}



def check_matrix(pools):
    """Verify physical aliases against the independently pinned prefix and both repeats."""
    from collections import defaultdict
    cells = [json.loads(line) for line in (EXPERIMENT/"cells.jsonl").read_text().splitlines()]
    manifest=read(EXPERIMENT/"manifest.json")
    groups=defaultdict(set)
    expected=set()
    for case,strategies in pools.items():
        for strategy in strategies:
            for k in (4,8,16):
                for repeat in (1,2):
                    expected.add((case,strategy,k,repeat))
    keys=[]
    for row in cells:
        case, strategy, k, repeat=(row[n] for n in ("case_id","strategy","requested_K","downstream_repeat"))
        selected=pools[case][strategy]["ranked"][:k]
        actual=manifest["verification"][f"{case}:{strategy}:{k}"]
        require(row["input_fingerprint"]==actual["fingerprint"] and row["selected_ids"]==selected
                and row["actual_n"]==len(selected),"changed candidate prefix or effective fingerprint")
        require(actual["observation"]["archived_executions"]==len(pools[case][strategy]["queries"]),
                "formal discovery without correct execution count")
        groups[row["physical_run_id"]].add((case,strategy,repeat,tuple(selected),actual["fingerprint"]))
        keys.append((case,strategy,k,repeat))
    require(set(keys)==expected and len(keys)==48 and len(groups)==30,"incorrect scope or count")
    require(all(len(items)==1 for items in groups.values()),"different repeats or material states combined")
    return {"nominal_cells":len(cells),"independent_physical_inputs":len(groups),"repeat_sets_disjoint":True,
            "ordered_prefixes_and_formal_discovery_checked":len(manifest["verification"])}


def main():
    looked_up=[]
    def deny_network(*args):
        looked_up.append(True)
        raise AssertionError("This verification prohibits all internet connections")
    pools=read(EXPERIMENT/"freeze/pools.json")
    materials=read(EXPERIMENT/"materials/index.json")["works"]
    with tempfile.TemporaryDirectory() as tmp, patch.object(socket.socket,"connect",new=deny_network):
        # Never inherit a live ledger path or mutate real pilot funds.
        private_env={k:v for k,v in os.environ.items() if k not in {*budget.CAP_ENV,"NOVELTY_RETURN_COUNT_LEDGER_DIR","NOVELTY_RUN_MODEL_MAX_ATTEMPTS"}}
        with patch.dict(os.environ,private_env,clear=True):
            observations={"archive":check_receipts(pools),
                    "tools":asyncio.run(check_boundaries(pools["dev-01"]["A"],materials,Path(tmp))),
                    "matrix":check_matrix(pools),
                    "accounting":asyncio.run(check_budget(Path(tmp)/"offline-fixture"))}
    require(not looked_up,"network connections were attempted")
    observations["network_connections_attempted"]=0
    path=EXPERIMENT/"independent-verification.json"
    path.write_text(json.dumps(observations,indent=2,ensure_ascii=False)+"\n")
    print("Archive, cross-K material boundary, late usage, restart and cumulative cap passed")


if __name__=="__main__":
    main()
