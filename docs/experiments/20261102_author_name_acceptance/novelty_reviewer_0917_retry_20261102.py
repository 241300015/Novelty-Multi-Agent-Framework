import asyncio,json,pathlib,shutil,os,urllib.request,socket
from novelty_agent_framework.config import load_application_config,build_workflow
from novelty_agent_framework.schemas import EvidenceCard,Evidence,ResearchTask,NoveltyPoint,PaperInput,RejectedEvidence
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager,RuntimeDebugConfig
from backend.env.model_client import ModelRegistry,OpenAICompatibleChatClient
from urllib.parse import urlparse
from unittest.mock import patch
root=pathlib.Path('docs/experiments/20260917_214820_retrieval_repair/runs/full/0001');paperid='MF2033k6lC'
stage=next((root/paperid/'runtime').glob('*/stages/0011_validate_evidence/input.json'))
s=json.loads(stage.read_text()); validation=json.loads(pathlib.Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-doi/docs/experiments/20261102_author_name_acceptance/validator_0917_external.json.json').read_text())
out=pathlib.Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-doi/docs/experiments/20261102_author_name_acceptance/reviewer_0917_retry'); out.mkdir(exist_ok=False)
for name in ('references','subject_references'):
 p=root/paperid/name
 if p.exists():shutil.copytree(p,out/paperid/name)
accepted=[EvidenceCard.model_validate(c) for c in s['raw_evidence_cards'] if c['card_id'] in validation['accepted']]
evidence=[Evidence.model_validate(e) for e in s['raw_evidence']]
tasks=[ResearchTask.model_validate(t) for t in s['all_research_tasks']]
points=[NoveltyPoint.model_validate(p) for p in s['novelty_points']]
paper=PaperInput.model_validate(s['paper'])
state={'paper':paper,'raw_evidence':evidence,'all_research_tasks':tasks,'novelty_points':points,'validator_accepted_cards':accepted,'evidence_cards':accepted,'rejected_evidence':[RejectedEvidence(card_id=cid, reason=reason) for cid,reason in validation['rejected']], 'run_id':'review-existing-0917'}
orig_init=ModelRegistry.__init__
def registry_init(self,profiles,*,fallback_order=()): return orig_init(self,profiles,fallback_order=())
orig_client=ModelRegistry.client_for
def client_for(self,alias):
 if alias!='local-qwen2.5-7b':raise RuntimeError('nonlocal model alias blocked')
 return orig_client(self,alias)
orig_complete=OpenAICompatibleChatClient._complete_once
def complete(self,*a,**kw):
 if self.profile.alias!='local-qwen2.5-7b' or self.profile.model!='qwen2.5-7b-instruct' or self.profile.base_url.rstrip('/')!='http://127.0.0.1:8000/v1': raise RuntimeError('nonlocal model transport blocked')
 return orig_complete(self,*a,**kw)
orig_urlopen=urllib.request.urlopen
def guarded_urlopen(url,*a,**kw):
 u=urlparse(url.full_url if isinstance(url,urllib.request.Request) else str(url))
 if u.scheme!='http' or u.hostname!='127.0.0.1' or u.port!=8000:raise RuntimeError('nonlocal HTTP blocked')
 return orig_urlopen(url,*a,**kw)
orig_connect=socket.socket.connect
def guarded_connect(self,address):
 if self.family in (socket.AF_INET,socket.AF_INET6) and (not isinstance(address,tuple) or address[0]!='127.0.0.1' or address[1]!=8000):raise RuntimeError('nonlocal socket blocked')
 return orig_connect(self,address)
config=load_application_config(profile_path='config/profiles/local-workflow.json',environ={'LOCAL_VLLM_API_KEY':'local'},overrides={'project':{'workflow':{'max_concurrency':1}},'reviewer':{'max_steps':4,'max_tool_calls':2,'max_total_read_chars':24000,'card_timeout_seconds':120,'summary_timeout_seconds':90,'model':{'temperature':0,'max_tokens':2048,'timeout_seconds':90}}})
async def run():
 with patch.object(ModelRegistry,'__init__',registry_init),patch.object(ModelRegistry,'client_for',client_for),patch.object(OpenAICompatibleChatClient,'_complete_once',complete),patch('urllib.request.urlopen',guarded_urlopen),patch.object(socket.socket,'connect',guarded_connect):
  w=build_workflow(config,output_root=out)
  mgr=RuntimeArtifactManager(paperid,run_id='review-existing-0917',config=RuntimeDebugConfig(output_root=out,archive_root=out/'archive',max_model_calls=20,max_physical_provider_requests=1),runtime_config={'purpose':'existing validator accepted cards local-only'},diagnostics=[])
  mgr.activate()
  from novelty_agent_framework.report_inputs import begin_report_inputs
  begin_report_inputs(out / paperid, paperid, run_id='review-existing-0917')
  try:
   result=await w._review_evidence(state)
   res={'stage':'actual workflow _review_evidence','accepted_input_cards':[c.card_id for c in accepted], 'model_calls':mgr._llm_call_counter,'reviews':[r.model_dump(mode='json') for r in result.get('novelty_reviews',[])], 'issues':[i.model_dump(mode='json') for i in result.get('issues',[])]}
   (out/'review_result.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));mgr.finish_run('SUCCESS')
   print(json.dumps({'accepted_input_cards':res['accepted_input_cards'],'model_calls':res['model_calls'],'reviews':[(r['novelty_point_id'],r['status'],r.get('incomplete_reason')) for r in res['reviews']],'issues':res['issues']},ensure_ascii=False))
  except Exception as e:
   mgr.finish_run('FAILED',error=e);raise
  finally: mgr.deactivate()
asyncio.run(run())
