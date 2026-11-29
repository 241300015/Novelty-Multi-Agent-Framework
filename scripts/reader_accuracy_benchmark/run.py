"""Independent real-model reading evaluation and vision-to-text bridge."""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import shutil
import sys
import threading
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'scripts/token_format_benchmark'))
from scripts.token_format_benchmark.common import MODELS,credentials,scrub,sha,utcnow,write_json
from scripts.token_format_benchmark.run import data_url,make_client,transport,safe_body,preflight
from scripts.reader_accuracy_benchmark.prepare import DEFAULT_OUT
from scripts.reader_accuracy_benchmark.score import grade,parse_answer

SYSTEM=('Read only the supplied document or image. Do not answer from prior knowledge, a familiar paper, '
        'or assumptions about missing content. Return one JSON object with every requested question ID as a key. '
        'Use JSON null when the supplied evidence does not determine an answer. Do not guess. '
        'Numbers must be JSON numbers; percentage scores use percentage units (e.g. 48.5, not 0.485). '
        'No explanation or extra keys. Simple arithmetic using visible values is allowed.')


def body(provider,content,system=SYSTEM,limit=512):
    b={'model':MODELS[provider]['model'],'messages':[{'role':'system','content':system},{'role':'user','content':content}],
       'response_format':{'type':'json_object'},'stream':False}
    if provider=='openai':b.update(max_completion_tokens=limit,reasoning_effort='none')
    else:b['max_tokens']=limit
    if provider=='deepseek':b['thinking']={'type':'disabled'}
    return b


def usage_fields(response):
    d=response['data'];u=d.get('usage') or {};c=(d.get('choices') or [{}])[0]
    return {'http_status':response['http_status'],'response_model':d.get('model'),'input_tokens':u.get('prompt_tokens'),
            'output_tokens':u.get('completion_tokens'),'cached_input_tokens':(u.get('prompt_tokens_details') or {}).get('cached_tokens',u.get('prompt_cache_hit_tokens')),
            'usage':u,'answer_text':c.get('message',{}).get('content'),'finish_reason':c.get('finish_reason'),'elapsed_seconds':response['elapsed_seconds']}


def extract_images(out):
    """Automatic extractor never sees the questions, gold answers, or oracle graph."""
    manifest=json.loads((out/'manifest.json').read_text());keys=credentials();folder=out/'extraction';folder.mkdir(exist_ok=True)
    prompt=('Transcribe this diagram and represent its directed graph. Return JSON with exactly these keys: '
            'nodes (array of objects with id, stage, text), edges (array of objects with from, to, style), texts (array of strings). '
            'Use stage=null for unnumbered nodes; preserve the displayed stage numbers, all labels and quantities verbatim. '
            'Give each node a unique ID. Use only solid or dashed for edge style, follow arrowheads for direction. '
            'Include every visible text label in texts. Do not infer a sequential order from stage numbers. '
            'Do not add information that is not visible. Output only JSON.')
    results=[]
    with make_client('deepseek',keys) as client:
        for case in manifest['cases'].values():
            if case['kind']!='image':continue
            path=folder/(case['id']+'.json')
            if path.exists():raise RuntimeError('Extraction exists; refusing paid rerun')
            image=out/case['folder']/'crop.png'
            request=body('deepseek',[{'type':'text','text':prompt},{'type':'image_url','image_url':{'url':data_url(image,'image/png'),'detail':'high'}}],system='You transcribe visible diagrams faithfully into JSON. Never invent missing labels or edges.',limit=2048)
            response=transport(client,'POST',MODELS['deepseek']['base']+'/chat/completions',json=request)
            fields=usage_fields(response);graph,strict,error=parse_answer(fields['answer_text'])
            if response['http_status']!=200 or error or not isinstance(graph.get('nodes'),list) or not isinstance(graph.get('edges'),list) or not isinstance(graph.get('texts'),list):
                write_json(path,scrub({'request':safe_body(request),'response':response,'error':error},keys));raise RuntimeError('Vision extraction failed: '+case['id'])
            record={'case_id':case['id'],'provider':'deepseek','observed_at':utcnow(),'image_sha256':sha(image.read_bytes()),'request':safe_body(request),'response':response,**fields,'graph':graph,'strict_json':strict,'no_gold_or_questions_in_prompt':True}
            write_json(path,scrub(record,keys));results.append({k:record[k] for k in ['case_id','provider','input_tokens','output_tokens','image_sha256']})
            (folder/(case['id']+'.graph.txt')).write_text(json.dumps(graph,ensure_ascii=False,separators=(',',':')))
            (folder/(case['id']+'.transcript.txt')).write_text('\n'.join(str(t) for t in graph['texts']))
            print(json.dumps(results[-1]),flush=True)
    write_json(folder/'summary.json',results)


def run(out,max_calls):
    manifest=json.loads((out/'manifest.json').read_text());keys=credentials()
    ready=json.loads((out/'preflight.json').read_text())
    assert all(ready[p]['ready'] for p in MODELS)
    if any(c['kind']=='image' for c in manifest['cases'].values()):
        assert (out/'extraction/summary.json').exists()
    results=out/'results.jsonl'
    if results.exists():raise RuntimeError('Measurement exists; refusing overwrite')
    lock=threading.Lock();counter=0;errors={}
    (out/'traces').mkdir(exist_ok=True);snap=out/'script_snapshot';snap.mkdir(exist_ok=True)
    for p in Path(__file__).parent.glob('*.py'):shutil.copyfile(p,snap/p.name)
    config={'started_at':utcnow(),'models':MODELS,'manifest_sha256':sha((out/'manifest.json').read_bytes()),'system':SYSTEM,'repeats':manifest['repeats'],'max_calls':max_calls,'max_output_tokens':512,'sampling':'provider defaults; no seed; independent requests','reasoning':'none for GPT; disabled for DS; native Qwen','response_format':'json_object','no_reuse_of_repeat_responses':True,'no_fallback':True,'no_automatic_retry':True,'script_hashes':{p.name:sha(p.read_bytes()) for p in snap.glob('*.py')}}
    write_json(out/'run_config.json',config)
    def emit(row):
        with lock:
            with results.open('a') as f:f.write(json.dumps(scrub(row,keys),ensure_ascii=False)+'\n')
    def reserve(provider):
        nonlocal counter
        with lock:
            if counter>=max_calls:raise RuntimeError('Call limit reached')
            counter+=1;return f'{counter:04d}-{provider}'
    def worker(provider):
        spec=MODELS[provider];uploaded={};consecutive_failures=0
        with make_client(provider,keys) as client:
            try:
                for repeat in range(1,manifest['repeats']+1):
                    for case in manifest['cases'].values():
                        case_dir=out/case['folder']
                        questions='QUESTIONS:\n'+'\n'.join(q['id']+': '+q['question'] for q in case['questions'])
                        for rep in case['representations']:
                            reps=['native_pdf_text','native_pdf_rich'] if rep=='native_pdf' and provider=='deepseek' else [rep]
                            for representation in reps:
                                row={'provider':provider,'requested_model':spec['model'],'case_id':case['id'],'kind':case['kind'],'variant':case['variant'],'representation':representation,'repeat':repeat,'observed_at':utcnow()}
                                is_visual=representation.endswith(('_low','_high')) or representation.startswith('native_pdf')
                                if provider=='qwen' and is_visual:
                                    emit({**row,'status':'unsupported','reason':'Text-only Qwen deployment'});continue
                                if representation=='no_document':document='No document was supplied.'
                                elif representation=='oracle_graph':document=(case_dir/'oracle_graph.json').read_text()
                                elif representation in ['auto_graph','auto_transcript']:
                                    suffix='graph' if representation=='auto_graph' else 'transcript'
                                    document=(out/'extraction'/(case['id']+'.'+suffix+'.txt')).read_text()
                                    row['extraction_case_id']=case['id']
                                elif is_visual:document='The document is attached.'
                                else:
                                    path=case_dir/('mathml.xml' if representation=='mathml' else representation+'.txt')
                                    document=path.read_text()
                                row.update(document_characters=len(document),document_sha256=sha(document))
                                content='DOCUMENT:\n'+document+'\nEND DOCUMENT\n\n'+questions
                                if representation.endswith(('_low','_high')):
                                    image_path=case_dir/('page.png' if representation.startswith('page_') else 'crop.png')
                                    content=[{'type':'text','text':content},{'type':'image_url','image_url':{'url':data_url(image_path,'image/png'),'detail':representation.rsplit('_',1)[1]}}]
                                    row['binary_sha256']=sha(image_path.read_bytes())
                                elif representation.startswith('native_pdf'):
                                    pdf=case_dir/'document.pdf';row['binary_sha256']=sha(pdf.read_bytes())
                                    if provider=='openai':filepart={'type':'file','file':{'filename':'document.pdf','file_data':data_url(pdf,'application/pdf')}}
                                    else:
                                        purpose='text_recognition' if representation=='native_pdf_text' else 'rich_layout_recognition'
                                        cache_key=(case['id'],purpose)
                                        if cache_key not in uploaded:
                                            response=transport(client,'POST',spec['base']+'/files',data={'purpose':purpose,'expires_after[anchor]':'created_at','expires_after[seconds]':'3600'},files={'file':('document.pdf',pdf.read_bytes(),'application/pdf')},timeout=150)
                                            write_json(out/'traces'/f'upload-{case["id"]}-{purpose}.json',scrub(response,keys))
                                            if response['http_status']!=200 or not response['data'].get('id'):raise RuntimeError('PDF upload failed: '+str(cache_key))
                                            uploaded[cache_key]=response['data']['id']
                                        filepart={'type':'file','file_id':uploaded[cache_key]}
                                    content=[{'type':'text','text':content},filepart]
                                request=body(provider,content);call_id=reserve(provider)
                                fingerprint=sha(json.dumps(request,sort_keys=True,ensure_ascii=False))
                                response=transport(client,'POST',spec['base']+'/chat/completions',json=request)
                                fields=usage_fields(response)
                                status='ok' if response['http_status']==200 and isinstance(fields['input_tokens'],int) else 'failed'
                                row.update(fields,call_id=call_id,status=status,request_sha256=fingerprint)
                                if status=='ok':
                                    row['grade']=grade(case,representation,fields['answer_text']);consecutive_failures=0
                                    row['grade']['complete_output']=fields['finish_reason']=='stop'
                                else:row['error']=response['data'].get('error',response['data']);consecutive_failures+=1
                                write_json(out/'traces'/(call_id+'.json'),scrub({'request':safe_body(request),'response':response,'row':row},keys))
                                emit(row)
                                print(json.dumps({'provider':provider,'case':case['id'],'representation':representation,'repeat':repeat,'status':status,'correct':row.get('grade',{}).get('source_correct'),'of':len(case['source_answerable']),'input':fields['input_tokens']}),flush=True)
                                if consecutive_failures>=3:raise RuntimeError('Three consecutive API failures')
            finally:
                for (case_id,purpose),file_id in uploaded.items():
                    response=transport(client,'DELETE',spec['base']+'/files/'+file_id)
                    with lock:
                        with (out/'cleanup.jsonl').open('a') as f:f.write(json.dumps(scrub({'provider':provider,'case':case_id,'purpose':purpose,'file_id':file_id,'response':response},keys))+'\n')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        futures={pool.submit(worker,p):p for p in MODELS}
        for f in concurrent.futures.as_completed(futures):
            try:f.result()
            except Exception as e:errors[futures[f]]=scrub(str(e),keys)
    write_json(out/'run_end.json',{'finished_at':utcnow(),'actual_calls':counter,'worker_errors':errors})
    if errors:raise RuntimeError(errors)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('command',choices=['preflight','extract','measure']);p.add_argument('--out',type=Path,default=DEFAULT_OUT);p.add_argument('--max-calls',type=int,default=450);a=p.parse_args()
    if a.command=='preflight':preflight(a.out,list(MODELS))
    elif a.command=='extract':extract_images(a.out)
    else:run(a.out,a.max_calls)
