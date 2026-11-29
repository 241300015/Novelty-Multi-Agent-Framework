"""Offline checks for experimental validity, not application workflow tests."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0,str(Path(__file__).parent))
from common import DEFAULT_OUT, MODELS, credentials, scrub, sha
from prepare import canonical, from_html, from_md, from_tex, from_xml
from run import jobs


@pytest.fixture(scope='module')
def dataset():
    return json.loads((DEFAULT_OUT/'manifest.json').read_text())


def test_all_text_formats_preserve_same_content(dataset):
    parsers={'md':from_md,'latex':from_tex,'html':from_html,'xml':from_xml,'json':lambda t:json.loads(t)['blocks']}
    for sample in dataset['samples'].values():
        blocks=json.loads((DEFAULT_OUT/sample['blocks_path']).read_text())
        expected=(DEFAULT_OUT/sample['canonical_path']).read_text()
        for fmt,parse in parsers.items():
            entry=sample['formats'][fmt];p=DEFAULT_OUT/entry['path']
            assert sha(p.read_bytes())==entry['sha256']
            assert parse(p.read_text())==blocks
            assert canonical(parse(p.read_text()))==expected


def test_every_planned_combination_is_accounted_for(dataset):
    rows=[json.loads(l) for l in (DEFAULT_OUT/'results.jsonl').read_text().splitlines()]
    for provider in MODELS:
        expected=[]
        for job in jobs(dataset):
            if provider=='deepseek' and job['group']=='native_pdf':expected.extend(job['id']+'/'+p for p in ['text_recognition','rich_layout_recognition'])
            else:expected.append(job['id'])
        actual=[r['id'] for r in rows if r['provider']==provider]
        assert len(actual)==len(set(actual))
        assert set(actual)==set(expected)
    assert all(r['status'] in ['ok','unsupported'] for r in rows)


def test_cross_model_text_inputs_are_identical():
    rows=[json.loads(l) for l in (DEFAULT_OUT/'results.jsonl').read_text().splitlines()]
    hashes={}
    for r in rows:
        if r['group'] not in ['raw_text','canonical','extracted','layout_text','layout_pdf_text']:continue
        hashes.setdefault(r['id'],set()).add(r['text_sha256'])
    assert all(len(h)==1 for h in hashes.values())


def test_usage_is_traced_and_reuse_does_not_invent_calls():
    rows=[json.loads(l) for l in (DEFAULT_OUT/'results.jsonl').read_text().splitlines()]
    real={r['measured_call_id']:r for r in rows if r.get('measurement')=='api_usage'}
    assert len(real)==json.loads((DEFAULT_OUT/'run_end.json').read_text())['chat_calls']
    for r in rows:
        if r['status']!='ok':continue
        original=real[r['measured_call_id']]
        assert original['input_tokens']==r['input_tokens']
        assert original['request_sha256']==r['request_sha256']
        trace=json.loads((DEFAULT_OUT/'traces'/(r['measured_call_id']+'.json')).read_text())
        assert trace['response']['data']['usage']['prompt_tokens']==r['input_tokens']
        assert r['response_model']==MODELS[r['provider']]['model']


def test_qwen_counts_match_actual_server_tokenizer():
    audit=json.loads((DEFAULT_OUT/'local_tokenizer_audit.json').read_text())
    assert audit['all_match'] and len(audit['checks'])>40
    assert all(c['tokenize_count']==c['token_ids_length']==c['api_input_tokens'] for c in audit['checks'])


def test_generated_files_uploaded_by_experiment_were_cleaned_up():
    rows=[json.loads(l) for l in (DEFAULT_OUT/'file_cleanup.jsonl').read_text().splitlines()]
    assert len(rows)==12
    assert all(r['response']['http_status']==200 and r['response']['data'].get('deleted') for r in rows)


def test_supplement_preserves_chunks_and_has_usage():
    design=json.loads((DEFAULT_OUT/'supplement/design.json').read_text())
    canon=(DEFAULT_OUT/'samples/prose.canonical.txt').read_text()
    for group in design['chunks'].values():
        assert ''.join((DEFAULT_OUT/'supplement'/(name+'.txt')).read_text() for name in group)==canon
    rows=[json.loads(l) for l in (DEFAULT_OUT/'supplement/results.jsonl').read_text().splitlines()]
    assert len(rows)==40
    assert all(r['status']=='ok' and isinstance(r['input_tokens'],int) for r in rows)


def test_redaction_preserves_schema_and_hides_secrets():
    assert scrub({'local_tokenize_count':3,'text':'secret-abcdef'}, {'LOCAL_VLLM_API_KEY':'local','OPENAI_API_KEY':'secret-abcdef'})=={'local_tokenize_count':3,'text':'[REDACTED]'}
    keys=credentials()
    secrets=[v for k,v in keys.items() if v and 'KEY' in k and v!='local']
    for root in [DEFAULT_OUT/'traces',DEFAULT_OUT/'supplement']:
        for p in root.glob('*.json'):
            data=p.read_text()
            assert not any(s in data for s in secrets),f'Credential leak in {p.name}'


def test_scripts_do_not_import_formal_application():
    import ast
    for p in Path(__file__).parent.glob('*.py'):
        tree=ast.parse(p.read_text())
        for n in ast.walk(tree):
            modules=[a.name for a in n.names] if isinstance(n,ast.Import) else [n.module or ''] if isinstance(n,ast.ImportFrom) else []
            assert not any(m.startswith(('backend','novelty_agent_framework')) for m in modules)
