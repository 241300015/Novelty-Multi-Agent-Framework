import json, pathlib, datetime, hashlib
from novelty_agent_framework.ports import MetadataQuery
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService, build_metadata_retrieval_service
from novelty_agent_framework.tools.database_search.providers.datacite import DataCiteMetadataTool
from novelty_agent_framework.core.metadata_verification import compare_metadata
source=pathlib.Path('docs/experiments/20261101_validator_existing_upstream/summary.json')
data=json.loads(source.read_text()); ids={'ScaGNN':'10.48550/arxiv.2609.37509','BandPC':'10.48550/arxiv.2609.37140','SDT-GNN':'10.48550/arxiv.2404.02300','ABC':'10.48550/arxiv.2212.05410','2PS':'10.48550/arxiv.2001.07086'}
rows=[]
with build_metadata_retrieval_service({'datacite':{'enabled':True,'timeout_seconds':8,'ip_family':'ipv4','max_retries':0}}) as svc:
 for ds in data['datasets']:
  for card in ds['cards']:
   if card['external_result']!='rejected':continue
   name=next((k for k in ids if card['title'].startswith(k+':')),None)
   if not name:continue
   q=card['source_checks'][0]['query']; base={'title':q['title'],'year':q['year'],'limit':5}; local=tuple(q['authors'])
   def go(query):
    result=svc.retrieve(query);p=result.providers[0];status,_,findings=compare_metadata(query,result)
    return {'provider_status':p.status,'http_status':p.http_status,'error_type':p.error_type,'truncated':p.truncated,'record_count':len(p.records),'records':[{'doi':r.doi,'title':r.title,'authors':list(r.authors),'year':r.year} for r in p.records],'comparison_status':status,'findings':[{'code':str(f.code),'fields':list(f.fields),'reason':f.reason} for f in findings]}
   exact=go(MetadataQuery(doi=ids[name],authors=local,**base))
   loose=go(MetadataQuery(**base))
   original=go(MetadataQuery(authors=local,**base))
   variant=None
   if exact['records']:
    variant=go(MetadataQuery(authors=tuple(exact['records'][0]['authors']),**base))
   rows.append({'name':name,'arxiv_doi':ids[name],'local_authors':list(local),'year':q['year'],'exact':exact,'title_year':loose,'title_local_authors_year':original,'title_datacite_authors_year':variant})
   print(name,exact['provider_status'],loose['provider_status'],original['provider_status'],variant['provider_status'] if variant else None,flush=True)
out={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'input_summary_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'notes':'historical inputs; DataCite live; exact DOI values previously verified from official arXiv pages; no model; no production code change','rows':rows}
pathlib.Path('/tmp/validator-five-focus/results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
