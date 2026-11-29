"""Direct, bounded token measurements; no application imports or provider fallback.

API usage is the measurement. Reused identical requests are explicitly linked to
their original measurement and are never counted as fresh independent calls.
"""
from __future__ import annotations

import argparse
import base64
import concurrent.futures
import json
import threading
import time
from pathlib import Path

import httpx

from common import DEFAULT_OUT, MODELS, SYSTEM, credentials, scrub, sha, utcnow, write_json


def data_url(path, media):
    return "data:" + media + ";base64," + base64.b64encode(path.read_bytes()).decode()


def payload(provider, content):
    body={"model":MODELS[provider]["model"],"messages":[{"role":"system","content":SYSTEM},{"role":"user","content":content}],"stream":False}
    if provider=="openai":body.update(max_completion_tokens=8,reasoning_effort="none")
    else:body['max_tokens']=8
    if provider=="deepseek":body['thinking']={"type":"disabled"}
    return body


def safe_body(body):
    """Preserve text, hash binary transport instead of duplicating base64 blobs."""
    if isinstance(body,dict):return {k:safe_body(v) for k,v in body.items()}
    if isinstance(body,list):return [safe_body(v) for v in body]
    if isinstance(body,str) and body.startswith('data:'):
        return {'data_url_sha256':sha(body),'characters':len(body),'mime':body.split(';')[0][5:]}
    return body


def transport(client, method, url, **kwargs):
    started=time.monotonic()
    try:
        r=client.request(method,url,**kwargs)
        try:data=r.json()
        except ValueError:data={'error':'non_json_response','bytes':len(r.content)}
        return {'http_status':r.status_code,'data':data,'elapsed_seconds':round(time.monotonic()-started,3),'request_id':r.headers.get('x-request-id') or r.headers.get('x-ds-request-id')}
    except httpx.HTTPError as e:
        return {'http_status':None,'data':{'error_type':type(e).__name__},'elapsed_seconds':round(time.monotonic()-started,3)}


def make_client(provider, keys):
    key=keys.get(MODELS[provider]['key'])
    if not key:raise RuntimeError(f'Missing {MODELS[provider]["key"]}')
    return httpx.Client(headers={'Authorization':'Bearer '+key},timeout=httpx.Timeout(90,connect=15),trust_env=provider!='qwen',follow_redirects=False)


def preflight(out, providers):
    keys=credentials();results={}
    for provider in providers:
        spec=MODELS[provider]
        with make_client(provider,keys) as client:
            catalog=transport(client,'GET',spec['base']+'/models')
            models=catalog['data'].get('data',[])
            selected=[m for m in models if m.get('id')==spec['model']]
            if not selected:raise RuntimeError(f'{provider}: exact requested model absent; no replacement allowed')
            probe=transport(client,'POST',spec['base']+'/chat/completions',json=payload(provider,'Connectivity check.'))
            reply=(probe['data'].get('choices') or [{}])[0].get('message',{}).get('content')
            result={'checked_at':utcnow(),'requested_model':spec['model'],'catalog_selected':selected,'chat':probe,'ready':probe['http_status']==200 and bool(reply)}
            if provider=='qwen':result['server_version']=transport(client,'GET','http://127.0.0.1:8000/version')
            results[provider]=scrub(result,keys)
            print(json.dumps({'provider':provider,'ready':result['ready'],'returned_model':probe['data'].get('model'),'reply':reply}),flush=True)
    write_json(out/'preflight.json',results)
    if not all(r['ready'] for r in results.values()):raise RuntimeError('A requested model is not ready; no fallback performed')


def jobs(manifest):
    yield {'id':'baseline','group':'baseline','style':'none','format':'empty','text':''}
    for style,sample in manifest['samples'].items():
        yield {'id':f'{style}/canonical','group':'canonical','style':style,'format':'markdown','text_path':sample['canonical_path'],'pixels_included':False}
        for fmt,entry in sample['formats'].items():
            if fmt!='pdf':yield {'id':f'{style}/raw/{fmt}','group':'raw_text','style':style,'format':fmt,'text_path':entry['path'],'pixels_included':False}
            yield {'id':f'{style}/extracted/{fmt}','group':'extracted','style':style,'format':fmt,'text_path':entry['extracted_path'],'pixels_included':False,'content_equal_to_canonical':entry['round_trip_equal'],'losses':entry.get('losses',[])}
        for label,path in sample['variants'].items():
            yield {'id':f'{style}/variant/{label}','group':'layout_text','style':style,'format':label,'text_path':path,'pixels_included':False}
        for detail in ['low','high']:
            yield {'id':f'{style}/page_image/{detail}','group':'page_image','style':style,'format':'png','images':sample['formats']['pdf']['page_images'],'detail':detail,'text':'','pixels_included':True}
            if sample['image_count']:
                yield {'id':f'{style}/text_plus_figure/{detail}','group':'text_plus_figure','style':style,'format':'markdown+png','text_path':sample['canonical_path'],'images':['assets/pipeline.png'],'detail':detail,'pixels_included':True}
        yield {'id':f'{style}/native_pdf','group':'native_pdf','style':style,'format':'pdf','pdf':sample['formats']['pdf']['path'],'pixels_included':'provider_dependent'}
    yield {'id':'prose/two_column/extracted','group':'layout_pdf_text','style':'prose','format':'pdf_two_column','text_path':manifest['layout_control']['text'],'pixels_included':False}
    yield {'id':'prose/two_column/native','group':'native_pdf','style':'prose','format':'pdf_two_column','pdf':manifest['layout_control']['pdf'],'pixels_included':'provider_dependent'}


def measure(out, providers, max_calls):
    manifest=json.loads((out/'manifest.json').read_text())
    pf=json.loads((out/'preflight.json').read_text())
    if not all(pf.get(p,{}).get('ready') for p in providers):raise RuntimeError('Run successful preflight first')
    keys=credentials();lock=threading.Lock();count=0
    results_path=out/'results.jsonl'
    if results_path.exists():raise RuntimeError('results.jsonl already exists; use a new measurement directory to avoid overwriting or double billing')
    (out/'traces').mkdir(exist_ok=True)
    source_hashes={p.name:sha(p.read_bytes()) for p in Path(__file__).parent.glob('*.py')}
    write_json(out/'run_config.json',{'started_at':utcnow(),'models':MODELS,'system':SYSTEM,'max_output_tokens':8,'max_chat_calls':max_calls,'script_hashes':source_hashes,'manifest_sha256':sha((out/'manifest.json').read_bytes()),'no_automatic_retry':True,'no_model_fallback':True,'cache_policy':'identical successful payload reused with measured_call_id; provider cache usage reported separately'})

    def reserve():
        nonlocal count
        with lock:
            if count>=max_calls:raise RuntimeError('Chat call limit reached')
            count+=1
            return count

    def emit(row):
        row=scrub(row,keys)
        with lock:
            with results_path.open('a') as f:f.write(json.dumps(row,ensure_ascii=False)+'\n')

    def worker(provider):
        spec=MODELS[provider];cache={};failures=0
        with make_client(provider,keys) as client:
            for original in jobs(manifest):
                expanded=[original]
                if original['group']=='native_pdf' and provider=='deepseek':
                    expanded=[dict(original,id=original['id']+'/'+purpose,purpose=purpose) for purpose in ['text_recognition','rich_layout_recognition']]
                for job in expanded:
                    row={'provider':provider,'requested_model':spec['model'],**job,'observed_at':utcnow()}
                    if ('images' in job or 'pdf' in job) and not spec['vision']:
                        emit({**row,'status':'unsupported','reason':'Qwen2.5-7B-Instruct deployment is text-only; no substitution with OCR or captions'});continue
                    text=(out/job['text_path']).read_text() if 'text_path' in job else job.get('text','')
                    row.update(text_characters=len(text),text_utf8_bytes=len(text.encode()),text_sha256=sha(text))
                    content=text;file_id=None
                    if 'images' in job:
                        content=[{'type':'text','text':text}]+[{'type':'image_url','image_url':{'url':data_url(out/path,'image/png'),'detail':job['detail']}} for path in job['images']]
                        row['binary_sha256']={p:sha((out/p).read_bytes()) for p in job['images']}
                    if 'pdf' in job:
                        row['binary_sha256']={job['pdf']:sha((out/job['pdf']).read_bytes())}
                        if provider=='openai':
                            content=[{'type':'text','text':text},{'type':'file','file':{'filename':Path(job['pdf']).name,'file_data':data_url(out/job['pdf'],'application/pdf')}}]
                        else:
                            path=out/job['pdf']
                            upload=transport(client,'POST',spec['base']+'/files',data={'purpose':job['purpose'],'expires_after[anchor]':'created_at','expires_after[seconds]':'3600'},files={'file':(path.name,path.read_bytes(),'application/pdf')},timeout=150)
                            row['upload']=upload
                            file_id=upload['data'].get('id')
                            if upload['http_status']!=200 or not file_id:
                                emit({**row,'status':'upload_failed'});continue
                            content=[{'type':'text','text':text},{'type':'file','file_id':file_id}]
                            row['pixels_included']=job['purpose']=='rich_layout_recognition'
                    body=payload(provider,content);fingerprint=sha(json.dumps(body,ensure_ascii=False,sort_keys=True))
                    row['request_sha256']=fingerprint
                    if fingerprint in cache:
                        emit({**row,**cache[fingerprint],'measurement':'reused_identical_payload'});continue
                    try:
                        call_id=f'{reserve():04d}-{provider}'
                        response=transport(client,'POST',spec['base']+'/chat/completions',json=body)
                        data=response['data'];usage=data.get('usage',{});choice=(data.get('choices') or [{}])[0]
                        reply=choice.get('message',{}).get('content')
                        status='ok' if response['http_status']==200 and isinstance(usage.get('prompt_tokens'),int) else 'failed'
                        result={'status':status,'measurement':'api_usage','measured_call_id':call_id,'http_status':response['http_status'],'response_model':data.get('model'),'input_tokens':usage.get('prompt_tokens'),'cached_input_tokens':(usage.get('prompt_tokens_details') or {}).get('cached_tokens',usage.get('prompt_cache_hit_tokens')),'output_tokens':usage.get('completion_tokens'),'reasoning_tokens':(usage.get('completion_tokens_details') or {}).get('reasoning_tokens'),'usage':usage,'reply':reply,'finish_reason':choice.get('finish_reason'),'elapsed_seconds':response['elapsed_seconds']}
                        if status!='ok':result['error']=data.get('error',data)
                        elif provider=='qwen' and isinstance(content,str):
                            tokenized=transport(client,'POST','http://127.0.0.1:8000/tokenize',json={'model':spec['model'],'messages':body['messages'],'add_generation_prompt':True})
                            result['local_tokenize_count']=tokenized['data'].get('count')
                            result['local_tokenize_matches_usage']=result['local_tokenize_count']==result['input_tokens']
                        write_json(out/'traces'/f'{call_id}.json',scrub({'request':safe_body(body),'request_sha256':fingerprint,'response':response,'row_metadata':row},keys))
                        emit({**row,**result})
                        if status=='ok':cache[fingerprint]=result;failures=0
                        else:failures+=1
                        print(json.dumps({'provider':provider,'job':job['id'],'status':status,'input_tokens':result['input_tokens'],'call_id':call_id}),flush=True)
                        if failures>=3:raise RuntimeError(f'{provider}: 3 consecutive failed requests; stopped')
                    finally:
                        if file_id:
                            cleanup=transport(client,'DELETE',spec['base']+'/files/'+file_id)
                            with lock:
                                with (out/'file_cleanup.jsonl').open('a') as f:f.write(json.dumps(scrub({'provider':provider,'file_id':file_id,'response':cleanup},keys))+'\n')
    errors={}
    with concurrent.futures.ThreadPoolExecutor(max_workers=len(providers)) as pool:
        futures={pool.submit(worker,p):p for p in providers}
        for future in concurrent.futures.as_completed(futures):
            provider=futures[future]
            try:future.result()
            except Exception as e:errors[provider]=scrub(str(e),keys)
    write_json(out/'run_end.json',{'finished_at':utcnow(),'chat_calls':count,'worker_errors':errors})
    if errors:raise RuntimeError(errors)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('command',choices=['preflight','measure']);parser.add_argument('--out',type=Path,default=DEFAULT_OUT);parser.add_argument('--providers',nargs='+',choices=list(MODELS),default=list(MODELS));parser.add_argument('--max-calls',type=int,default=240)
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    if args.command=='preflight':preflight(args.out,args.providers)
    else:measure(args.out,args.providers,args.max_calls)
