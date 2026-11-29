"""Offline validity checks for gold scoring and controlled representations."""
import json
import sys
from pathlib import Path

import pytest

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'scripts/token_format_benchmark'))
from scripts.reader_accuracy_benchmark.prepare import DEFAULT_OUT
from scripts.reader_accuracy_benchmark.score import grade,matches,parse_answer,semantic_match
from scripts.token_format_benchmark.common import sha
from scripts.token_format_benchmark.prepare import from_md,from_html


def test_numbers_units_and_absence():
    assert matches('48.5%',48.5,'number')
    assert not matches(.485,48.5,'number')
    assert not matches(True,1,'number')
    assert not matches('NaN',1,'number')
    assert matches(None,None,'missing')
    assert not matches('null',None,'missing')
    assert matches('≤','<=','string')


def test_missing_key_is_not_correct_abstention():
    case={'kind':'formula','source_answerable':['F1'],'questions':[{'id':'F1','answer':'minus','type':'string'},{'id':'F2','answer':None,'type':'missing'}]}
    result=grade(case,'latex','{}')
    assert result['source_correct']==0 and result['missing_fact_correct']==0 and not result['schema_ok']


def test_unsupported_lucky_guess_cannot_count_as_retention():
    case={'kind':'formula','source_answerable':['F1'],'questions':[{'id':'F1','answer':'minus','type':'string'}]}
    result=grade(case,'no_document','{"F1":"minus"}')
    assert result['source_correct']==0 and result['unsupported_assertions']==1
    assert result['items'][0]['exact_answer_correct']


def test_parser_does_not_accept_duplicate_keys_or_prose():
    assert parse_answer('{"a":1,"a":2}')[0] is None
    assert parse_answer('Here is the answer {"a":1}')[0] is None
    assert parse_answer('```json\n{"a":1}\n```')[1] is False


def test_semantic_aliases_never_fix_wrong_facts():
    assert semantic_match({'id':'F1','answer':'minus','type':'string'},'-')
    assert not semantic_match({'id':'F1','answer':'minus','type':'string'},'+')
    assert semantic_match({'id':'F8','answer':0,'type':'number'},'zero')
    assert not semantic_match({'id':'T1','answer':48.5,'type':'number'},'zero')
    assert semantic_match({'id':'I2','answer':'FastText','type':'string'},'FastText Model')
    assert not semantic_match({'id':'I2','answer':'HashBloom','type':'string'},'HashBlom Model')
    assert semantic_match({'id':'I6','answer':[2,4],'type':'ordered_list'},[4,2])
    assert not semantic_match({'id':'I6','answer':[2,4],'type':'ordered_list'},[2,3,4])
    assert not semantic_match({'id':'T8','answer':['A','B'],'type':'ordered_list'},['B','A'])


def test_followup_formula_parse_preserves_changed_operators():
    from scripts.reader_accuracy_benchmark.followup import explicit_formula
    m=json.loads((DEFAULT_OUT/'manifest.json').read_text())
    for i in range(3):
        case=m['cases'][f'formula_{i}'];blocks=json.loads((DEFAULT_OUT/case['folder']/'blocks.json').read_text())
        ast=explicit_formula(blocks[-1]['latex']);answers={q['id']:q['answer'] for q in case['questions']}
        assert ast['right']['operator']==('subtract' if answers['F1']=='minus' else 'add')
        ratio=ast['right']['right']['factors'][1]['argument']
        assert ratio['numerator']['policy_subscript']==answers['F2']
        assert ratio['denominator']['policy_subscript']==answers['F3']
        assert ast['right']['left']['arguments'][1]['condition']=='j '+answers['F4']+' t'
        assert ratio['numerator']['conditioned_on'][1]['condition']=='j '+answers['F5']+' t'


def test_followup_and_extraction_accounting_when_complete():
    results=DEFAULT_OUT/'followup/results.jsonl'
    if not results.exists():pytest.skip('Follow-up not finished')
    rows=[json.loads(l) for l in results.read_text().splitlines()]
    assert len(rows)==54 and all(r['status']=='ok' for r in rows)
    for r in rows:
        trace=json.loads((DEFAULT_OUT/'followup'/f'{r["provider"]}-{r["case_id"]}-{r["repeat"]}.json').read_text())
        assert trace['response']['data']['usage']['prompt_tokens']==r['input_tokens']
    from scripts.reader_accuracy_benchmark.analyze import extract_audit
    m=json.loads((DEFAULT_OUT/'manifest.json').read_text());audit=extract_audit(DEFAULT_OUT,m)
    assert len(audit)==3 and sum(r['facts_correct'] for r in audit)==24
    assert all(not r['extra_edges'] and not r['missing_edges'] for r in audit)


def test_no_credentials_in_written_evidence():
    from scripts.token_format_benchmark.common import credentials
    secrets=[v for k,v in credentials().items() if v and 'KEY' in k and v!='local']
    for root in [DEFAULT_OUT/'traces',DEFAULT_OUT/'extraction',DEFAULT_OUT/'followup']:
        for p in root.glob('*.json'):
            assert not any(s in p.read_text() for s in secrets),p.name


def test_generated_inputs_and_counterfactual_gold():
    m=json.loads((DEFAULT_OUT/'manifest.json').read_text())
    assert len(m['cases'])==9
    for case in m['cases'].values():
        folder=DEFAULT_OUT/case['folder']
        for name,digest in case['files'].items():assert sha((folder/name).read_bytes())==digest
        blocks=json.loads((folder/'blocks.json').read_text())
        assert from_html((folder/'html.txt').read_text())==blocks
        if case['kind']=='table':
            assert from_md((folder/'markdown.txt').read_text())==blocks
            compact=json.loads((folder/'json_compact.txt').read_text())['blocks']
            assert compact==blocks
            rows=(folder/'tsv.txt').read_text().splitlines()[1:]
            assert [r.split('\t') for r in rows]==[blocks[0]['headers'],*blocks[0]['rows']]
        if case['kind']=='formula':
            assert 'log' not in (folder/'pdf_text.txt').read_text()
        answers={q['id']:q['answer'] for q in case['questions']}
        rep={'table':'markdown','formula':'latex','image':'oracle_graph'}[case['kind']]
        g=grade(case,rep,json.dumps(answers))
        assert g['source_correct']==len(case['source_answerable']) and g['missing_fact_correct']==1
    for kind in ['table','formula','image']:
        answers=[{q['id']:q['answer'] for q in m['cases'][f'{kind}_{i}']['questions']} for i in range(3)]
        assert len({json.dumps(a,sort_keys=True) for a in answers})==3


def test_no_formal_workflow_imports():
    import ast
    for p in Path(__file__).parent.glob('*.py'):
        for n in ast.walk(ast.parse(p.read_text())):
            names=[x.name for x in n.names] if isinstance(n,ast.Import) else [n.module or ''] if isinstance(n,ast.ImportFrom) else []
            assert not any(name.startswith(('backend','novelty_agent_framework')) for name in names)


def test_live_results_integrity_when_complete():
    end=DEFAULT_OUT/'run_end.json'
    if not end.exists():pytest.skip('Live evaluation has not completed')
    meta=json.loads(end.read_text());assert not meta['worker_errors']
    rows=[json.loads(l) for l in (DEFAULT_OUT/'results.jsonl').read_text().splitlines()]
    measured=[r for r in rows if r['status']=='ok']
    assert len(rows)==504 and len(measured)==438 and meta['actual_calls']==438
    assert len({(r['provider'],r['case_id'],r['representation'],r['repeat']) for r in rows})==len(rows)
    assert all(r['status'] in ['ok','unsupported'] for r in rows)
    m=json.loads((DEFAULT_OUT/'manifest.json').read_text());requests={}
    for r in measured:
        trace=json.loads((DEFAULT_OUT/'traces'/(r['call_id']+'.json')).read_text())
        assert trace['response']['data']['usage']['prompt_tokens']==r['input_tokens']
        assert r['response_model']==r['requested_model']
        assert r['grade']['source_correct']==grade(m['cases'][r['case_id']],r['representation'],r['answer_text'])['source_correct']
        requests.setdefault((r['provider'],r['case_id'],r['representation']),[]).append(r['request_sha256'])
    assert all(len(h)==2 and h[0]==h[1] for h in requests.values())
    cleanup=[json.loads(l) for l in (DEFAULT_OUT/'cleanup.jsonl').read_text().splitlines()]
    assert len(cleanup)==18 and all(r['response']['data'].get('deleted') for r in cleanup)
