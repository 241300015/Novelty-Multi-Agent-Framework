import json, datetime, hashlib, pathlib
from dataclasses import asdict
from novelty_agent_framework.ports import MetadataQuery
from novelty_agent_framework.tools.metadata_retrieval import build_metadata_retrieval_service
from novelty_agent_framework.tools.database_search.providers import datacite
from novelty_agent_framework.core.metadata_verification import compare_metadata
outdir=pathlib.Path('docs/experiments/20261102_author_name_acceptance')
cases=json.loads((outdir/'cases.json').read_text())
results={'cases_sha256':hashlib.sha256((outdir/'cases.json').read_bytes()).hexdigest(),'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'execution':'actual project DataCite provider, no automatic retry, 8s timeout; baseline overrides only name versions to original input; three independent requests per case', 'rows':[]}
def persist(): (outdir/'datacite_queries.json').write_text(json.dumps(results,ensure_ascii=False,indent=2,default=str)+'\n')
with build_metadata_retrieval_service({'datacite':{'enabled':True,'timeout_seconds':8,'ip_family':'ipv4','max_retries':0}}) as svc:
 tool=svc.providers[0]
 original_request=tool._request
 captured=[]
 def request(path,*,params=None):
  captured.append({'path':path,'params':params})
  return original_request(path,params=params)
 tool._request=request
 original_versions=datacite.author_name_versions
 for case in cases['cases']:
  row={'case_id':case['case_id'],'requests':{}}
  for name in ('raw','transcoded','exact'):
   captured.clear()
   datacite.author_name_versions=(lambda author:(author,)) if name=='raw' else original_versions
   q=MetadataQuery(doi=case['doi'] if name=='exact' else None,title=case['title'],authors=tuple(case['authors']),year=case['year'],limit=5)
   try:
    result=svc.retrieve(q)
    status,match,findings=compare_metadata(q,result)
    provider=result.providers[0]
    row['requests'][name]={'request':list(captured),'query':asdict(q),'provider':asdict(provider),'comparison_status':status,'matched_candidate_id':match.candidate_id if match else None,'findings':[asdict(f) for f in findings], 'target_returned':any((r.doi or '').casefold()==case['doi'].casefold() for r in provider.records)}
   except Exception as e:
    row['requests'][name]={'request':list(captured),'error_type':type(e).__name__,'error':str(e)}
   datacite.author_name_versions=original_versions
  results['rows'].append(row);persist()
  print(case['case_id'],*[f"{n}={row['requests'][n].get('provider',{}).get('status','error')}:{row['requests'][n].get('target_returned')}" for n in ('raw','transcoded','exact')],flush=True)
results['finished_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();persist()
