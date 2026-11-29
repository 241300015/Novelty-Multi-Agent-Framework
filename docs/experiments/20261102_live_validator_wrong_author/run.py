"""Replay real historical cards with controlled authors and live DataCite."""
import hashlib, json, pathlib, shutil, tempfile, datetime
from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import EvidenceCard, Evidence, ResearchTask, NoveltyPoint
from novelty_agent_framework.tools.metadata_retrieval import build_metadata_retrieval_service

out = pathlib.Path('docs/experiments/20261102_live_validator_wrong_author')
plan_path = out/'plan.json'
plan = json.loads(plan_path.read_text())
roots = {
 '0917': (pathlib.Path('docs/experiments/20260917_214820_retrieval_repair/runs/full/0001'), '*/stages/0011_validate_evidence/input.json'),
 '0930': (pathlib.Path('docs/experiments/20260930_issue_audit_live/runs/0001'), '*/stages/0024_validate_evidence/input.json'),
}
paper = 'MF2033k6lC'
output = {'plan_sha256': hashlib.sha256(plan_path.read_bytes()).hexdigest(), 'started_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'rows': []}
def save(): (out/'results.json').write_text(json.dumps(output, ensure_ascii=False, indent=2, default=str)+'\n')
with tempfile.TemporaryDirectory(prefix='live-author-validator-') as tmp, build_metadata_retrieval_service({'datacite': {'enabled': True, 'timeout_seconds':8, 'ip_family':'ipv4', 'max_retries':0}}) as service:
 assert [p.source_id for p in service.providers] == ['datacite']
 provider=service.providers[0]; original_request=provider._request; captured=[]
 def capture(path, *, params=None):
  captured.append({'path':path,'params':params})
  return original_request(path,params=params)
 provider._request=capture
 for case in plan['cases']:
  batch='0930' if case['case_id'] in {'ScaGNN','BandPC'} else '0917'
  root, pattern = roots[batch]; stage=next((root/paper/'runtime').glob(pattern)); raw=stage.read_bytes(); state=json.loads(raw)
  matches=[c for c in state['raw_evidence_cards'] if c['document_title']==case['title']]
  if len(matches)!=1: raise ValueError(f"ambiguous historical card for {case['case_id']}")
  original_card=EvidenceCard.model_validate(matches[0]); evidence=[Evidence.model_validate(x) for x in state['raw_evidence']]
  work_ids={e.work_id for e in evidence if e.evidence_id in original_card.evidence_ids}
  if len(work_ids)!=1: raise ValueError('expected exactly one work')
  work_id=next(iter(work_ids)); tasks=[ResearchTask.model_validate(x) for x in state['all_research_tasks']]; points=[NoveltyPoint.model_validate(x) for x in state['novelty_points']]
  source_manifest=root/paper/'references/list.json'; manifest_hash=hashlib.sha256(source_manifest.read_bytes()).hexdigest()
  for variant in ('positive','wrong_first_author'):
   workspace=pathlib.Path(tmp)/case['case_id']/variant
   for name in ('references','subject_references'):
    src=root/paper/name
    if src.exists(): shutil.copytree(src,workspace/paper/name)
   store=ReferenceStore(workspace); manifest=store.load_manifest(paper); md=manifest.model_dump(mode='json')
   works=[w for w in md['works'] if w['work_id']==work_id]
   if len(works)!=1 or works[0]['authors']!=case['authors']: raise ValueError('historical Work differs from frozen input')
   works[0]['identifiers'].append({'namespace':'doi','value':case['doi']})
   if variant=='wrong_first_author':
    works[0]['authors'][0]=case['replacement_first_author']
    for record in md['source_records']:
     if record['work_id']==work_id and record['authors']:
      if record['authors'][0]!=case['authors'][0]: raise ValueError('historical SourceRecord author conflict')
      record['authors'][0]=case['replacement_first_author']
   store.persist_manifest(paper, type(manifest).model_validate(md))
   card=original_card.model_copy(update={'sources':[s.model_copy(update={'doi':case['doi']}) for s in original_card.sources]})
   captured.clear()
   result=DefaultEvidenceValidator(metadata_retrieval=service).validate([card], tasks=tasks, evidence=evidence, novelty_points=points, paper_id=paper, reference_store=store)
   checks=result.integrity['metadata_authenticity'][card.card_id]['sources']
   row={'case_id':case['case_id'],'batch':batch,'variant':variant,'card_id':card.card_id,'work_id':work_id,'original_first_author':case['authors'][0],'submitted_first_author':works[0]['authors'][0], 'doi_added_to_both_variants':case['doi'], 'stage_sha256':hashlib.sha256(raw).hexdigest(),'original_manifest_sha256':manifest_hash,'copied_manifest_sha256':hashlib.sha256((workspace/paper/'references/list.json').read_bytes()).hexdigest(), 'accepted':bool(result.accepted),'rejected':list(result.rejected),'integrity':result.integrity,'requests':list(captured),'provider_statuses':[[p['status'] for p in c.get('retrieval',{}).get('providers',[])] for c in checks]}
   output['rows'].append(row);save()
   print(case['case_id'],variant,'accepted' if result.accepted else 'rejected', row['provider_statuses'],flush=True)
output['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();save()
