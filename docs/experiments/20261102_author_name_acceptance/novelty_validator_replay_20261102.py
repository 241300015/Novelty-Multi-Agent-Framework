import json, glob, hashlib, pathlib, sys
from dataclasses import asdict
from novelty_agent_framework.schemas import EvidenceCard,Evidence,ResearchTask,NoveltyPoint
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.tools.metadata_retrieval import build_metadata_retrieval_service
root=pathlib.Path(sys.argv[2] if len(sys.argv)>2 else 'docs/experiments/20260930_issue_audit_live/runs/0001')
paper='MF2033k6lC'
stage=next((root/paper/'runtime').glob(sys.argv[3] if len(sys.argv)>3 else '*/stages/0024_validate_evidence/input.json'))
s=json.loads(stage.read_text())
kw={'cards':[EvidenceCard.model_validate(x) for x in s['raw_evidence_cards']], 'evidence':[Evidence.model_validate(x) for x in s['raw_evidence']], 'tasks':[ResearchTask.model_validate(x) for x in s['all_research_tasks']], 'novelty_points':[NoveltyPoint.model_validate(x) for x in s['novelty_points']], 'paper_id':paper, 'reference_store':ReferenceStore(output_root=root)}
mode=sys.argv[1]
if mode=='local':
 result=DefaultEvidenceValidator().validate(**kw)
else:
 with build_metadata_retrieval_service({n:{'enabled':True,'timeout_seconds':8,'ip_family':'ipv4','max_retries':0} for n in (('datacite',) if mode == 'datacite' else ('doi_org','crossref','datacite'))}) as service:
  result=DefaultEvidenceValidator(metadata_retrieval=service).validate(**kw)
out={'mode':mode,'upstream_stage':str(stage),'upstream_stage_sha256':hashlib.sha256(stage.read_bytes()).hexdigest(),'reference_manifest_sha256':hashlib.sha256((root/paper/'references/list.json').read_bytes()).hexdigest(),'input_cards':[{'card_id':c.card_id,'title':c.document_title} for c in kw['cards']], 'accepted':[c.card_id for c in result.accepted],'rejected':list(result.rejected),'integrity':result.integrity,'failure_events':[e.model_dump(mode='json') for e in result.failure_events]}
p=pathlib.Path('/tmp/validator-existing-upstream') / ((sys.argv[4] if len(sys.argv)>4 else mode)+'.json');p.write_text(json.dumps(out,ensure_ascii=False,indent=2))
print(json.dumps({'mode':mode,'accepted':out['accepted'],'rejected':out['rejected'],'metadata_query_count':out['integrity'].get('metadata_query_count'),'failure_codes':[x['code'] for x in out['failure_events']]},ensure_ascii=False,indent=2))
