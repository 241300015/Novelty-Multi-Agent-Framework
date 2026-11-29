"""Frozen real research outputs -> current production Reviewer/report stages.

No retrieval, extraction, prompt overrides, or model output rewriting. This is
explicit downstream integration, not a full workflow run. Local Qwen only.
"""
from __future__ import annotations
import argparse
import asyncio
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import shutil
import sys
import time
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'backend/src')]
from novelty_agent_framework.config import load_application_config, build_standard_full_workflow
from novelty_agent_framework.schemas import PaperInput, NoveltyBrief, EvidenceCard, TaskResearchResult, ResearchTask
from novelty_agent_framework.agents import evidence_reviewer
from novelty_agent_framework.agents.reviewer_checkpoint import _source_snapshot
from novelty_agent_framework.core.integrity_gates import validate_card_integrity
from novelty_agent_framework.report_inputs import begin_report_inputs, record_report_input_files

OLD = ROOT/'outputs/reviewer-full-20261109/runs/0001'
CONFIG = ROOT/'outputs/reviewer-summary-harness-live-20261109'


def save(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    def encode(v):
        if hasattr(v, 'model_dump'):
            return v.model_dump(mode='json')
        raise TypeError(type(v).__name__)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=encode)+'\n')


def prepare(out):
    out.mkdir(parents=True, exist_ok=False)
    paper = PaperInput.model_validate_json((OLD/'paper-input.json').read_text())
    prior = OLD/paper.paper_id
    dest = out/paper.paper_id
    dest.mkdir()
    for name in ['references','subject_references','paper-input']:
        shutil.copytree(prior/name,dest/name)
    upstream = ['novelty-points.json','retrieval-plans.json','candidate-audit.json','evidence-cards.json']
    for name in upstream:
        shutil.copyfile(prior/name,dest/name)
    old_result = json.loads((OLD/'result.json').read_text())
    brief = NoveltyBrief.model_validate(old_result['brief'])
    cards = [EvidenceCard.model_validate(c) for c in old_result['evidence_cards']]
    tasks = {(t.novelty_point_id,t.task_id):t for t in brief.research_tasks}
    checkpoints = []
    for path in sorted((prior/'reviewer-checkpoints').glob('*/*/checkpoint.json')):
        checkpoint = json.loads(path.read_text())
        from novelty_agent_framework.schemas import NoveltyPointReviewRequest
        request = NoveltyPointReviewRequest.model_validate(checkpoint['request'])
        assert _source_snapshot(request,checkpoint['card_results'],out)==checkpoint['source_snapshot']
        for t in request.tasks:
            tasks[(t.novelty_point_id,t.task_id)] = t
        checkpoints.append({'path':str(path.relative_to(ROOT)),'sha256':hashlib.sha256(path.read_bytes()).hexdigest()})
    results = [TaskResearchResult.model_validate_json(p.read_text()) for p in sorted((prior/'research-runs').rglob('*.json'))]
    evidence = {e.evidence_id:e for r in results for e in r.evidence}
    run_id='downstream-runtime-20261115'
    begin_report_inputs(dest,paper.paper_id,run_id)
    record_report_input_files(dest,tuple(['paper-input/others/paper.json','paper-input/content-list.json',*upstream]),run_id=run_id)
    config = load_application_config(profile_path=CONFIG/'profile.json',models_path=CONFIG/'local-models.json',environ={},
        overrides={'project':{'runtime_debug':{'archive_root':str(out/'runtime-archive')}}})
    workflow = build_standard_full_workflow(config,output_root=out)
    for role in [workflow.services.reviewer,workflow.services.coordinator]:
        client=role._client()
        assert client.profile.base_url=='http://127.0.0.1:8000/v1' and client.profile.model=='qwen2.5-7b-instruct'
        assert not client._fallback_profiles
    gate=validate_card_integrity(cards,evidence=list(evidence.values()),tasks=list(tasks.values()),
        novelty_points=brief.novelty_points,paper_id=paper.paper_id,reference_store=workflow.reference_store)
    assert not gate.rejected, gate.rejected
    state={'paper':paper,'brief':brief,'novelty_points':brief.novelty_points,'all_research_tasks':list(tasks.values()),
        'research_tasks':[],'task_research_results':results,'raw_evidence':list(evidence.values()),
        'raw_evidence_cards':cards,'validator_accepted_cards':cards,'evidence_cards':cards,
        'rejected_evidence':[],'run_id':run_id,'rounds':old_result['rounds'],'issues':[],
        'failure_events':[],'recovery_history':[],'recovery_decisions':[]}
    save(out/'frozen-input.json',state)
    save(out/'provenance.json',{'source_run':str(OLD.relative_to(ROOT)),'checkpoints_verified':checkpoints,
        'cards':len(cards),'points':len(brief.novelty_points),'input_kind':'historical real research outputs',
        'researcher_rerun':False,'single_cards_reused':False,'paid_api':False,
        'upstream_files':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [OLD/'result.json',OLD/'paper-input.json',*[prior/name for name in upstream]]}})
    save(out/'effective-config.json',config.model_dump(mode='json'))
    return workflow,state


async def run(out,workflow,state):
    calls=[]; events=[]
    class Logged:
        def __init__(self,inner,role): self.inner,self.role=inner,role
        def start(self,messages,options):
            if len(calls)>=96: raise RuntimeError('downstream experiment 96-call cap reached')
            record={'index':len(calls)+1,'role':self.role,'request':self.inner._build_payload(messages,options),'status':'RUNNING'}
            calls.append(record); save(out/'calls'/f'{record["index"]:03d}.json',record)
            return record
        def finish(self,record,response=None,error=None):
            if error is not None: record.update(status='FAILED',error=f'{type(error).__name__}: {error}')
            else: record.update(status='SUCCESS',response={'content':response.content,'usage':dict(response.usage),'tool_calls':[asdict(x) for x in response.tool_calls]})
            save(out/'calls'/f'{record["index"]:03d}.json',record)
        async def acomplete(self,messages,*,options=None):
            record=self.start(messages,options)
            try: response=await self.inner.acomplete(messages,options=options)
            except Exception as exc: self.finish(record,error=exc); raise
            self.finish(record,response); return response
        def complete(self,messages,*,options=None):
            record=self.start(messages,options)
            try: response=self.inner.complete(messages,options=options)
            except Exception as exc: self.finish(record,error=exc); raise
            self.finish(record,response); return response
    for name in ['reviewer','coordinator']:
        role=getattr(workflow.services,name); role.model_client=Logged(role._client(),name)
    def record(phase,request,payload):
        row={'phase':phase,'point_id':request.novelty_point.point_id,**payload}
        events.append(row); save(out/'events'/f'{len(events):03d}.json',row)
    stages=[]; started=time.monotonic()
    with patch.object(evidence_reviewer,'_record_review_event',record):
        for name in ['_review_evidence','_validate_synthesis_input','_check_final_evidence_sufficiency','_synthesize_report','_validate_report_integrity','_persist_report','_render_report']:
            stage={'name':name,'status':'RUNNING'}; stages.append(stage); save(out/'stages.json',stages)
            try:
                update=await getattr(workflow,name)(state)
                for key,value in update.items():
                    state[key]=state.get(key,[])+value if key=='issues' else value
                stage['status']='COMPLETED'; save(out/f'{name}.json',update)
                print(json.dumps({'stage':name,'status':'COMPLETED','calls':len(calls)}),flush=True)
            except Exception as exc:
                stage.update(status='FAILED',error=f'{type(exc).__name__}: {exc}'); raise
            finally: save(out/'stages.json',stages)
    save(out/'result.json',{'stages':stages,'calls':len(calls),'seconds':time.monotonic()-started,
        'reviews':state['novelty_reviews'],'card_results':state.get('review_card_results'),
        'report_integrity':state.get('report_integrity'),'synthesis_integrity':state.get('synthesis_integrity'),
        'report':state['report'],'rendered_report_paths':state.get('rendered_report_paths')})


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--prepare-only',action='store_true')
    args=parser.parse_args()
    workflow,state=prepare(args.output.resolve())
    if not args.prepare_only: asyncio.run(run(args.output.resolve(),workflow,state))

if __name__=='__main__': main()
