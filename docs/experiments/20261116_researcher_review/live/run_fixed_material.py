"""Read-only frozen-source replay through production ResearchCardHarness. No retrieval."""
import asyncio
from collections import Counter
from dataclasses import asdict, is_dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import threading

from backend.env.model_client import (ModelProfile, ModelCallOptions, OpenAICompatibleChatClient,
    set_model_call_observer, reset_model_call_observer, set_model_call_budget,
    reset_model_call_budget, ModelCallBudgetExceeded)
from backend.env.context_admission import ContextAdmissionConfig
from backend.env.prompt_library import PromptLibrary
from novelty_agent_framework.core.research_card_harness import ResearchCardHarness
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.tools.evidence_card_builder import EvidenceCardBuilder
from novelty_agent_framework.schemas import ReferenceReadResult, TaskResearchRequest

TARGET=Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher')
OUT=Path(__file__).resolve().parent
ROOT=TARGET/'outputs/researcher-investigation-20261102/runs/0003'
PAPER='MF2033k6lC'
P=ROOT/PAPER
R=P/'runtime/run-149c76a3657649a6aa07a0f1d24844da'
CASES=[('EDI','NP-1','0013','0008','wrk_7331528a977142cf91370d8d'),
       ('HERALD','NP-1','0015','0008','wrk_a5cdb86b4b08b34e23d7636c'),
       ('ABC','NP-2','0020','0009','wrk_e5865fd0794a0b6b82d47144')]

def encode(v):
    if hasattr(v,'model_dump'): return v.model_dump(mode='json')
    if is_dataclass(v): return asdict(v)
    if isinstance(v,(datetime,Path,BaseException)): return str(v)
    if isinstance(v,(set,frozenset)): return sorted(v)
    raise TypeError(type(v).__name__)

def write(path,obj):
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2,default=encode)+'\n')

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path): return json.loads(path.read_text())

def preflight():
    head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=TARGET,text=True).strip()
    assert head.startswith('832f9a9a'),head
    store=ReferenceStore(ROOT)
    manifest=store.load_manifest(PAPER)
    works={w.work_id:w for w in manifest.works}
    plans=load(P/'retrieval-plans.json')['novelty_point_plans']
    inputs={}
    prepared=[]
    for label,point,cardstage,taskstage,work in CASES:
        stagepath=next((R/'stages').glob(cardstage+'*/input.json'))
        taskpath=next((R/'stages').glob(taskstage+'*/input.json'))
        attemptpath=P/f'research-runs/{point}/T-1/attempt-1.json'
        stage,task,attempt=load(stagepath),load(taskpath),load(attemptpath)
        assert stage['work_id']==work
        assert stage['novelty_point']==task['current_point']
        assert stage['research_task']==task['current_task']
        plan=task['current_search_plan']
        assert any(plan in x['search_plans'] for x in plans if x['novelty_point_id']==point)
        scope=TaskResearchRequest(subject_paper_id=PAPER,
            run_id='fixed-material-retest-20261116-'+label.lower(),
            novelty_point=stage['novelty_point'],research_task=stage['research_task'],
            search_plan=plan,target_identity=task.get('target_identity'),recovery=task.get('current_recovery'))
        frozen=[ReferenceReadResult.model_validate(x) for x in attempt['read_results'] if x['work_id']==work]
        assert len(frozen)==1 and len(frozen[0].text)<2000
        old=frozen[0]
        fresh=store.read_document_slice(PAPER,artifact_id=old.artifact_id,char_start=old.char_start,max_chars=old.char_end-old.char_start)
        assert fresh==old,'frozen read changed'
        artifact,artifactpath,raw=store.verify_artifact_file(PAPER,old.artifact_id)
        assert artifact.work_id==work and hashlib.sha256(raw).hexdigest()==old.sha256
        assert raw.decode()[old.char_start:old.char_end]==old.text
        for f in (stagepath,taskpath,attemptpath,artifactpath,P/'references/list.json',P/'retrieval-plans.json'):
            inputs[str(f)]=sha(f)
        record={'case':label,'title':works[work].title,'scope':scope,'read':fresh,
            'source_stage':str(stagepath),'source_request':str(taskpath),'source_attempt':str(attemptpath),
            'artifact_file':str(artifactpath),'validation':{'full_read_match':True,'read_id_match':True,
            'artifact_hash_match':True,'original_range_match':True,'request_semantics_match':True,'search_plan_match':True}}
        write(OUT/(label.lower()+'-input.json'),record)
        prepared.append((label,scope,fresh,raw.decode()))
    config=load(ROOT/'effective-config.json')['models']['local-qwen2.5-7b']
    assert config['context_admission']['mode']=='enforce'
    promptpath=TARGET/'backend/src/novelty_agent_framework/prompts/research/card_selection.md'
    inputs[str(promptpath)]=sha(promptpath)
    info={'head':head,'input_sha256':inputs,'source_model_config':config,
          'generation_call_cap':6,'per_case_cap':2,'search_requests':0,'paid_api_requests':0,
          'scope':'fixed original short reads only; production prompt, harness, builder; no workflow retrieval replay'}
    write(OUT/'preflight.json',info)
    return prepared,store,config,inputs

async def main():
    prepared,store,config,inputs=preflight()
    if '--live' not in sys.argv:
        print('Preflight passed: 3 exact frozen reads and real original request scopes. No network/model calls.');return
    # Exclusive marker prevents accidental second live run and duplicate generations.
    (OUT/'live-started.json').open('x').write(json.dumps({'started_utc':datetime.now(timezone.utc).isoformat()}))
    key=os.environ.get('LOCAL_VLLM_API_KEY')
    profile=ModelProfile(alias='fixed-material-local',model='qwen2.5-7b-instruct',base_url='http://127.0.0.1:8000/v1',
        api_key=key,context_window=32768,defaults={'temperature':0,'max_tokens':4096,'timeout_seconds':90},
        context_admission=ContextAdmissionConfig(**config['context_admission']))
    profile_info=asdict(profile);profile_info['api_key']='[configured]' if key else '[missing]'
    write(OUT/'profile.json',profile_info)
    client=OpenAICompatibleChatClient(profile)
    prompt=PromptLibrary(TARGET/'backend/src/novelty_agent_framework/prompts').render('research/card_selection').system
    harness=ResearchCardHarness(client,EvidenceCardBuilder(store),system_prompt=prompt,
        options=ModelCallOptions(temperature=0,max_tokens=4096,timeout_seconds=90))
    events=[];counts=Counter();lock=threading.Lock();active=None;case_starts=0
    def budget(event):
        nonlocal case_starts
        if event.phase=='START':
            if counts['START']>=6 or case_starts>=2: raise ModelCallBudgetExceeded('fixed replay call limit')
            case_starts+=1
    def observe(event):
        record=asdict(event);record['case']=active
        if event.error:record['error']={'type':type(event.error).__name__,'message':str(event.error)}
        with lock:
            events.append(record);counts[event.phase]+=1
            with (OUT/'model-events.jsonl').open('a') as f:f.write(json.dumps(record,ensure_ascii=False,default=encode)+'\n')
    token=set_model_call_observer(observe);budgettoken=set_model_call_budget(budget)
    summary={'cases':[],'generation_call_cap':6,'search_requests':0,'paid_api_requests':0,
        'cost_note':'Local model only; zero paid API calls. Local compute is not claimed free.'}
    try:
        for label,scope,read,fulltext in prepared:
            active=label;case_starts=0;start=len(events)
            result=await harness.run(scope,[read])
            write(OUT/(label.lower()+'-result.json'),result)
            ev=events[start:]
            binding=[]
            for evidence in result.built.evidence:
                a,b=evidence.locator.char_start,evidence.locator.char_end
                binding.append(evidence.work_id==read.work_id and evidence.artifact_id==read.artifact_id
                    and fulltext[a:b]==evidence.quote and evidence.provenance['read_id']==read.read_id
                    and read.char_start<=a<b<=read.char_end)
            payloads=[e['request_payload'] for e in ev if e['phase']=='START']
            isolated=all(json.loads(x['messages'][1]['content'])['candidate']=={'title':store.load_manifest(PAPER).works[[w.work_id for w in store.load_manifest(PAPER).works].index(read.work_id)].title} for x in payloads)
            no_tools=all(not x.get('tools') and x.get('tool_choice')=='none' for x in payloads)
            complete=[e for e in ev if e['phase']=='COMPLETE' and e['response']]
            usages=[e['response']['usage'] for e in complete]
            item={'case':label,'status':result.audit[0]['status'] if result.audit else 'no_audit',
                'model_starts':len(payloads),'generation_requests':sum(e['phase']=='TRANSPORT_INVOKED' for e in ev),
                'usage':usages,'cards':len(result.built.evidence_cards),'evidence':len(binding),
                'protocol_checks':{'exact_quote_bindings':all(binding) if binding else None,
                    'only_current_candidate':isolated,'no_tools':no_tools,
                    'accepted_draft':all(a.get('status')=='accepted' for g in result.audit for a in g['attempts'])},
                'technical_quality':'pending manual review','failures':result.failures}
            summary['cases'].append(item);write(OUT/'summary.json',summary)
            print(json.dumps(item,ensure_ascii=False,default=encode),flush=True)
            dangerous=any(e['phase']=='CONTEXT_MEASUREMENT_FAILED' or
                (e['phase']=='CONTEXT_ADMISSION' and e['details'].get('decision')=='reject') or
                (e['phase']=='CONTEXT_MEASUREMENT_VERIFIED' and e['details'].get('status')!='matched') or
                (e['phase']=='COMPLETE' and e['error']) for e in ev)
            if dangerous:
                summary['stopped_reason']='measurement, transport, or budget error; no further case dispatched';break
    except BaseException as exc:
        summary['fatal_error']={'type':type(exc).__name__,'message':str(exc)}
    finally:
        reset_model_call_budget(budgettoken);reset_model_call_observer(token)
        summary['phase_counts']=dict(counts)
        summary['generation_requests']=counts['TRANSPORT_INVOKED']
        summary['measurement_requests']=counts['CONTEXT_MEASUREMENT_REQUEST']
        summary['total_http_requests']=counts['TRANSPORT_INVOKED']+counts['CONTEXT_MEASUREMENT_REQUEST']
        consumed=[e['provider_usage'] for e in events if e['phase']=='RESPONSE_PARSED' and e['provider_usage']]
        summary['token_usage']={k:sum(x.get(k,0) for x in consumed) for k in ['prompt_tokens','completion_tokens','total_tokens']}
        summary['input_files_unchanged']=all(sha(Path(p))==digest for p,digest in inputs.items())
        write(OUT/'summary.json',summary)
        print('FINAL '+json.dumps(summary,ensure_ascii=False,default=encode),flush=True)

if __name__=='__main__':asyncio.run(main())
