"""Explicit representations prompted by observed field/edge indirection errors.

All three transforms operate on source content or automatic graph extraction,
never on question answers. Same original questions and two repeats are retained.
This is an adaptive follow-up on the same fixtures, not held-out validation.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import json
import re
import sys
import threading
from pathlib import Path

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'scripts/token_format_benchmark'))
from scripts.token_format_benchmark.common import MODELS,credentials,scrub,sha,write_json,utcnow
from scripts.token_format_benchmark.run import make_client,transport,safe_body
from scripts.reader_accuracy_benchmark.prepare import DEFAULT_OUT
from scripts.reader_accuracy_benchmark.run import body,usage_fields
from scripts.reader_accuracy_benchmark.score import grade


def explicit_formula(latex):
    """Parse only the controlled grammar used in this benchmark; fail closed."""
    sign=re.search(r'\)([+-])\\(beta|alpha|gamma)\\log',latex)
    assert sign
    policies=re.findall(r'\\pi_\{(.*?)\}\(o_\{t\}\|q,o_\{(.*?)t\}\)',latex)
    assert len(policies)==2
    reward=re.search(r'r_\{\\varphi\}\(q,o_\{(.*?)t\}\)',latex)
    assert reward
    def prefix(relation):
        return {'sequence':'o','index_variable':'j','condition':'j <= t' if relation.strip()==r'\leq' else 'j < t'}
    def probability(policy):
        name,relation=policy
        return {'operator':'probability','policy_subscript':name.replace('\\',''),'event':'o_t','conditioned_on':['q',prefix(relation)]}
    return {'operator':'equals','left':'r_t','right':{'operator':'subtract' if sign[1]=='-' else 'add','left':{'function':'r_phi','arguments':['q',prefix(reward[1])]},'right':{'operator':'multiply','factors':[sign[2],{'function':'log','argument':{'operator':'divide','numerator':probability(policies[0]),'denominator':probability(policies[1])}}]}}}


def prepare(out):
    manifest=json.loads((out/'manifest.json').read_text());folder=out/'followup';folder.mkdir(exist_ok=True)
    jobs=[]
    for case in manifest['cases'].values():
        source=out/case['folder'];blocks=json.loads((source/'blocks.json').read_text())
        if case['kind']=='table':
            table=blocks[0]
            value={'caption':table['caption'],'rows':[dict(zip(table['headers'],row)) for row in table['rows']]}
            text=json.dumps(value,ensure_ascii=False,separators=(',',':'));rep='json_records'
        elif case['kind']=='formula':
            value=explicit_formula(next(b['latex'] for b in blocks if b['type']=='formula'))
            text=json.dumps(value,ensure_ascii=False,separators=(',',':'));rep='formula_ast'
        else:
            value=json.loads((out/'extraction'/(case['id']+'.graph.txt')).read_text())
            nodes={n['id']:n['text'].replace('\n',' ') for n in value['nodes']}
            lines=['NODES:']+[label for label in nodes.values()]+['DIRECTED EDGES (source -> target):']
            for edge in value['edges']:
                lines.append(f'{edge["style"]}: [{nodes[edge["from"]]}] -> [{nodes[edge["to"]]}]')
            text='\n'.join(lines);rep='auto_graph_explicit_edges'
        path=folder/(case['id']+'.txt');path.write_text(text)
        jobs.append({'case_id':case['id'],'representation':rep,'path':str(path.relative_to(out)),'sha256':sha(text)})
    write_json(folder/'design.json',{'created_at':utcnow(),'adaptive':True,'questions_unchanged':True,'no_gold_used_in_transforms':True,'jobs':jobs})
    return jobs


def run(out):
    jobs=prepare(out);manifest=json.loads((out/'manifest.json').read_text());keys=credentials();lock=threading.Lock()
    results=out/'followup/results.jsonl'
    if results.exists():raise RuntimeError('Refusing overwrite of follow-up')
    def worker(provider):
        with make_client(provider,keys) as client:
            for repeat in [1,2]:
                for job in jobs:
                    case=manifest['cases'][job['case_id']]
                    text=(out/job['path']).read_text()
                    questions='QUESTIONS:\n'+'\n'.join(q['id']+': '+q['question'] for q in case['questions'])
                    request=body(provider,'DOCUMENT:\n'+text+'\nEND DOCUMENT\n\n'+questions)
                    response=transport(client,'POST',MODELS[provider]['base']+'/chat/completions',json=request)
                    fields=usage_fields(response)
                    status='ok' if response['http_status']==200 and isinstance(fields['input_tokens'],int) else 'failed'
                    row={'provider':provider,'requested_model':MODELS[provider]['model'],'case_id':case['id'],'kind':case['kind'],'variant':case['variant'],'representation':job['representation'],'repeat':repeat,'observed_at':utcnow(),'status':status,'request_sha256':sha(json.dumps(request,sort_keys=True,ensure_ascii=False)),'document_sha256':job['sha256'],**fields}
                    row['grade']=grade(case,job['representation'],fields['answer_text'])
                    write_json(out/'followup'/f'{provider}-{case["id"]}-{repeat}.json',scrub({'request':safe_body(request),'response':response,'row':row},keys))
                    with lock:
                        with results.open('a') as f:f.write(json.dumps(scrub(row,keys),ensure_ascii=False)+'\n')
                    print(json.dumps({'provider':provider,'case':case['id'],'repeat':repeat,'correct':row['grade']['source_correct'],'of':row['grade']['source_count'],'input':row['input_tokens']}),flush=True)
                    if status!='ok':raise RuntimeError(f'{provider} follow-up failed')
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for f in concurrent.futures.as_completed([pool.submit(worker,p) for p in MODELS]):f.result()


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=DEFAULT_OUT);a=p.parse_args();run(a.out)
