import json,hashlib,pathlib,datetime
from dataclasses import asdict
from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.ports import DoiMetadataRecord,ProviderMetadataResult
from novelty_agent_framework.schemas import Artifact,ArtifactRole,ContentExtent,Evidence,EvidenceCard,EvidenceLocator,EvidenceSource,NoveltyPoint,ResearchTask,Work,WorkType
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
root=pathlib.Path('docs/experiments/20261102_author_name_acceptance')
cases=json.loads((root/'cases.json').read_text())['cases']; observations={x['case_id']:x for x in json.loads((root/'datacite_queries.json').read_text())['rows']}
out={'description':'Production Validator with synthetic traceable title-only cards and replayed unmodified live DataCite response; negative uses real DOI response so search miss cannot hide mismatch; no live API call in this stage','rows':[]}
class Replay:
 source_id='datacite'
 def __init__(self,data):self.data=data;self.calls=[]
 def retrieve(self,q):
  self.calls.append(asdict(q));records=[]
  for raw in self.data['records']:
   raw=dict(raw);raw['authors']=tuple(raw.get('authors',[]));records.append(DoiMetadataRecord(**raw))
  return ProviderMetadataResult('datacite',q,self.data['status'],self.data['coverage'],tuple(records),http_status=self.data['http_status'],truncated=self.data['truncated'])
for case in cases:
 for kind in (['positive','negative'] if case['group']=='independent' else ['negative']):
  response=observations[case['case_id']]['requests']['transcoded' if kind=='positive' else 'exact']['provider']
  if response['status']!='found':
   out['rows'].append({'case_id':case['case_id'],'kind':kind,'status':'incomplete','reason':'live DataCite response missing'});continue
  path=root/'controlled'/case['case_id']/kind;store=ReferenceStore(path);paper='acceptance';title=case['title'];text=title
  store.write_document(paper,work_id='work',artifact_id='title',extension='txt',content=text)
  manifest=store.load_manifest(paper);authors=case['authors'] if kind=='positive' else case['negative_authors']; ids=[{'namespace':'url','value':case['source']}]
  if kind=='negative':ids.append({'namespace':'doi','value':case['doi']})
  work=Work(work_id='work',work_type=WorkType.ARTICLE,title=title,authors=authors,publication_year=case['year'],identifiers=ids)
  artifact=Artifact(artifact_id='title',work_id='work',role=ArtifactRole.EXTRACTED_TEXT,media_type='text/plain',relative_path='documents/work/title.txt',sha256=hashlib.sha256(text.encode()).hexdigest(),byte_size=len(text.encode()),content_extent=ContentExtent.PARTIAL,acquired_at=datetime.datetime.now(datetime.timezone.utc))
  store.persist_manifest(paper,manifest.model_copy(update={'works':[work],'artifacts':[artifact]}))
  point=NoveltyPoint(point_id='NP-1',claim='Bibliographic identity control');task=ResearchTask(task_id='T-1',novelty_point_id='NP-1',task_type='search',language='en')
  evidence=Evidence(evidence_id='E-1',work_id='work',artifact_id='title',novelty_point_id='NP-1',task_id='T-1',quote=text,locator=EvidenceLocator(char_start=0,char_end=len(text)),interpretation='Title-only bibliographic identity control; not scientific evidence',confidence=1.0)
  source=EvidenceSource(title=title,quote=text,location=f'artifact title chars:0-{len(text)}',url=case['source'],doi=case['doi'] if kind=='negative' else None)
  card=EvidenceCard(card_id='C-1',task_id='T-1',novelty_point_id='NP-1',document_title=title,main_contribution='Title-only identity control',sources=[source],relevance=1.0,confidence=1.0,evidence_ids=['E-1'])
  provider=Replay(response); result=DefaultEvidenceValidator(metadata_retrieval=MetadataRetrievalService([provider])).validate([card],tasks=[task],evidence=[evidence],novelty_points=[point],paper_id=paper,reference_store=store)
  row={'case_id':case['case_id'],'kind':kind,'accepted':bool(result.accepted),'rejected':list(result.rejected),'integrity':result.integrity,'provider_queries':provider.calls,'source_response':'transcoded live search' if kind=='positive' else 'exact DOI live response'}
  out['rows'].append(row);(root/'controlled_validator_results.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,default=str)+'\n');print(case['case_id'],kind,'accept' if result.accepted else 'reject',flush=True)
