"""Bounded reader-specific controls plus independent local tokenizer verification."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import threading
import unicodedata
from pathlib import Path

from bs4 import BeautifulSoup

from common import DEFAULT_OUT, MODELS, credentials, scrub, sha, utcnow, write_json
from run import data_url, make_client, payload, safe_body, transport


def prepare_jobs(out):
    s=BeautifulSoup((out/'source/paper.html').read_text(),'html.parser')
    canon=(out/'samples/prose.canonical.txt').read_text()
    pdf=(out/'extracted/prose.pdf.txt').read_text()
    normalized=unicodedata.normalize('NFKC',pdf)
    normalized=re.sub(r'(?<=\w)-\s*\n\s*(?=\w)', '-', normalized)
    cleaned=re.sub(r'\s+',' ',normalized).strip()
    reference=re.sub(r'\s+',' ',canon).strip()
    assert cleaned==reference,'PDF cleanup must preserve the exact prose words'
    formula=json.loads((out/'samples/formula.blocks.json').read_text())[-1]['latex']
    text_jobs=[('prose_native_html',str(s.find(id='S1.p1'))+'\n'+str(s.find(id='S1.p2'))),('formula_native_mathml',str(s.find(id='S4.E2.m1'))),('formula_latex_only','$$\n'+formula+'\n$$\n'),('prose_pdf_cleaned',cleaned)]
    chunk_groups={}
    for n in [2,4]:
        # Partition at nearby whitespace, retain every character exactly once.
        boundaries=[0]
        for i in range(1,n):
            index=canon.find(' ',len(canon)*i//n)
            boundaries.append(index+1)
        boundaries.append(len(canon))
        chunks=[canon[a:b] for a,b in zip(boundaries,boundaries[1:])]
        assert ''.join(chunks)==canon
        chunk_groups[str(n)]=[]
        for i,chunk in enumerate(chunks,1):
            name=f'prose_chunks_{n}_{i}';text_jobs.append((name,chunk));chunk_groups[str(n)].append(name)
    folder=out/'supplement';folder.mkdir(exist_ok=True)
    jobs=[]
    for name,text in text_jobs:
        path=folder/(name+'.txt');path.write_text(text)
        jobs.append({'id':name,'content':text,'text_path':str(path.relative_to(out))})
    write_json(folder/'design.json',{'prepared_at':utcnow(),'pdf_cleanup_equal_to_source_words':True,'chunks':chunk_groups,'native_html_source':'https://arxiv.org/html/2402.03300v1','native_mathml_selector':'S4.E2.m1','no_new_semantic_content':True})
    return jobs


def main(out):
    keys=credentials();text_jobs=prepare_jobs(out);lock=threading.Lock()
    path=out/'supplement/results.jsonl'
    if path.exists():raise RuntimeError('Supplement already measured; refusing overwrite')
    def worker(provider):
        jobs=list(text_jobs)
        if provider!='qwen':
            for name,text in [('empty',''),('image',(out/'samples/image.canonical.txt').read_text()),('mixed',(out/'samples/mixed.canonical.txt').read_text())]:
                jobs.append({'id':'multipart_text_only_'+name,'content':[{'type':'text','text':text}]})
            for detail in ['low','high']:
                jobs.append({'id':'formula_crop_'+detail,'content':[{'type':'text','text':''},{'type':'image_url','image_url':{'url':data_url(out/'assets/equation.png','image/png'),'detail':detail}}]})
        with make_client(provider,keys) as client:
            for job in jobs:
                body=payload(provider,job['content']);response=transport(client,'POST',MODELS[provider]['base']+'/chat/completions',json=body)
                d=response['data'];u=d.get('usage',{});choice=(d.get('choices') or [{}])[0]
                row={'provider':provider,'id':job['id'],'observed_at':utcnow(),'requested_model':MODELS[provider]['model'],'response_model':d.get('model'),'status':'ok' if response['http_status']==200 and isinstance(u.get('prompt_tokens'),int) else 'failed','input_tokens':u.get('prompt_tokens'),'cached_input_tokens':(u.get('prompt_tokens_details') or {}).get('cached_tokens',u.get('prompt_cache_hit_tokens')),'output_tokens':u.get('completion_tokens'),'reply':choice.get('message',{}).get('content'),'usage':u,'request_sha256':sha(json.dumps(body,sort_keys=True,ensure_ascii=False)),'text_path':job.get('text_path'),'elapsed_seconds':response['elapsed_seconds']}
                write_json(out/'supplement'/f'{provider}-{job["id"]}.json',scrub({'row':row,'request':safe_body(body),'response':response},keys))
                with lock:
                    with path.open('a') as f:f.write(json.dumps(scrub(row,keys),ensure_ascii=False)+'\n')
                print(json.dumps({'provider':provider,'id':job['id'],'status':row['status'],'input_tokens':row['input_tokens']}),flush=True)
                if row['status']!='ok':raise RuntimeError(f'{provider} failed {job["id"]}')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
        for future in concurrent.futures.as_completed([ex.submit(worker,p) for p in MODELS]):future.result()
    # Recompute exact local counts independently from saved outbound text requests.
    checks=[]
    with make_client('qwen',keys) as client:
        for trace in sorted((out/'traces').glob('*-qwen.json')):
            d=json.loads(trace.read_text());body=d['request']
            r=transport(client,'POST','http://127.0.0.1:8000/tokenize',json={'model':body['model'],'messages':body['messages'],'add_generation_prompt':True,'continue_final_message':False,'add_special_tokens':False})
            usage=d['response']['data']['usage']['prompt_tokens'];count=r['data'].get('count')
            checks.append({'call_id':trace.stem,'api_input_tokens':usage,'tokenize_count':count,'token_ids_length':len(r['data'].get('tokens',[])),'match':count==usage,'http_status':r['http_status']})
    write_json(out/'local_tokenizer_audit.json',{'checked_at':utcnow(),'checks':checks,'all_match':all(c['match'] for c in checks),'note':'Independent recount from saved requests; original run redactor renamed local_tokenize_* keys because dummy key was local. Original traces retained; current redactor preserves schema keys.'})
    assert all(c['match'] for c in checks)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DEFAULT_OUT);main(p.parse_args().out)
