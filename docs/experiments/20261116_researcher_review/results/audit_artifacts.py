"""Read-only artifact audit. No imports from application code and no model/network calls."""
import hashlib, json, re
from collections import Counter
from pathlib import Path
OUT=Path(__file__).resolve().parent
R=Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher/outputs/researcher-investigation-20261102/runs/0003/MF2033k6lC')
H=Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/branch-integration-20261027/researcher-live.json')
B=Path('/home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/reviewer-contract-full-rerun-20261026-152710/runs/0001/MF2033k6lC')
rows=[]; checks=[]; source_checks=[]; isolation=[]
for f in sorted((R/'research-runs').rglob('attempt-*.json')):
 d=json.loads(f.read_text())
 rows.append({'artifact':str(f),'point':d['novelty_point_id'],'task':d['task_id'],'status':d['status'],'search_executions':len(d['search_executions']),'candidates':len(d['candidate_audit']),'reads':len(d['read_results']),'read_roles':dict(Counter(r['role'] for r in d['read_results'])),'cards':len(d['evidence_cards']),'quotes':sum(len(c['sources']) for c in d['evidence_cards']),'generation_statuses':dict(Counter(a['status'] for a in d['card_generation_audit'])),'candidate_statuses':dict(Counter(a['status'] for a in d['candidate_audit'])),'failures':[x['code'] for x in d['execution_failures']]})
 artifacts={a['artifact_id']:a for b in d['research_bundles'] for a in b.get('artifacts',[])}
 reads={r['read_id']:r for r in d['read_results']}
 for a in artifacts.values():
  p=R/'references'/a['relative_path']
  source_checks.append({'artifact_id':a['artifact_id'],'path':str(p),'exists':p.exists(),'hash_matches':p.exists() and hashlib.sha256(p.read_bytes()).hexdigest()==a['sha256']})
 for a in d['card_generation_audit']:
  valid=[]
  for opt in a['options'].values():
   r=reads[opt['read_id']]; raw=(R/'references'/artifacts[opt['artifact_id']]['relative_path']).read_text()
   text=raw[opt['char_start']:opt['char_end']]
   valid.append(r['work_id']==a['work_id'] and r['artifact_id']==opt['artifact_id'] and hashlib.sha256(text.encode()).hexdigest()==opt['text_sha256'])
  isolation.append({'point':d['novelty_point_id'],'work_id':a['work_id'],'option_count':len(valid),'all_options_own_work_exact':all(valid)})
 for c in d['evidence_cards']:
  for s in c['sources']:
   aid,lo,hi=re.fullmatch(r'artifact (\S+) chars:(\d+)-(\d+)',s['location']).groups(); a=artifacts[aid]; p=R/'references'/a['relative_path']; raw=p.read_text()
   checks.append({'dataset':'0003','card_id':c['card_id'],'artifact_id':aid,'path':str(p),'range':[int(lo),int(hi)],'exact':raw[int(lo):int(hi)]==s['quote'],'quote_tail':s['quote'][-80:],'following_context':raw[int(hi):int(hi)+140]})
hist=[]
for d in json.loads(H.read_text()):
 hist.append({'point':d['point'],'reads':d['read_count'],'calls':sum(len(a['attempts']) for a in d['audit']),'cards':len(d['cards']),'quotes':len(d['evidence']),'statuses':dict(Counter(a['status'] for a in d['audit'])),'no_evidence_reasons':dict(Counter(a.get('reason') for a in d['audit'] if a['status']=='no_evidence')),'failures':d['failures']})
 for c in d['cards']:
  for s in c['sources']:
   aid,lo,hi=re.fullmatch(r'artifact (\S+) chars:(\d+)-(\d+)',s['location']).groups(); paths=list((B/'references/documents').glob('*/'+aid+'.txt')); assert len(paths)==1
   raw=paths[0].read_text();checks.append({'dataset':'20261027','card_id':c['card_id'],'artifact_id':aid,'path':str(paths[0]),'range':[int(lo),int(hi)],'exact':raw[int(lo):int(hi)]==s['quote']})
rt=next((R/'runtime').iterdir())
requests=[]
for f in sorted((rt/'llm_calls').glob('*.json')):
 d=json.loads(f.read_text()); p=d.get('request_payload') or {}
 for m in p.get('messages',[]):
  try: u=json.loads(m.get('content',''))
  except (ValueError,TypeError):continue
  if isinstance(u,dict) and 'quotation_options' in u:
   requests.append({'path':str(f),'candidate':u.get('candidate'),'option_count':len(u['quotation_options']),'has_other_candidate_field':'other_candidates' in u,'status':d['status'],'finish_reason':d['finish_reason'],'chat_transport_invoked':d['chat_transport_invoked'],'context_admission':{k:(d.get('context_admission') or {}).get(k) for k in ['input_tokens','requested_total_tokens','decision','code']}})
result={'run_0003':rows,'historical_replay':hist,'source_checks':source_checks,'option_isolation':isolation,'quote_checks':checks,'generation_requests':requests}
(OUT/'artifact-audit.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'tasks':rows,'historical':hist,'source_hashes':[len(source_checks),sum(x['hash_matches'] for x in source_checks)],'quotes':[len(checks),sum(x['exact'] for x in checks)],'options':[sum(x['option_count'] for x in isolation),all(x['all_options_own_work_exact'] for x in isolation)],'generation_requests':len(requests)},ensure_ascii=False,indent=2))
