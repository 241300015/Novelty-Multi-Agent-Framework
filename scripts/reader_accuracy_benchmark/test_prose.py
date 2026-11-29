"""Offline checks for the prose supplement's evidence and accounting."""
import json
from collections import Counter

import pytest

from scripts.reader_accuracy_benchmark.prose import OUT, fixtures, reading_grade
from scripts.reader_accuracy_benchmark.score import grade
from scripts.token_format_benchmark.common import credentials, sha
from scripts.token_format_benchmark.prepare import from_html, from_tex, from_xml


def test_frozen_evidence_and_changed_relations():
    cases = list(fixtures())
    assert len(cases) == 3
    for _, blocks, qs in cases:
        text = '\n'.join(b['text'] for b in blocks)
        assert Counter(q['category'] for q in qs) == {'fact': 4, 'relation': 5, 'missing': 1}
        assert all(q['evidence'] in text for q in qs if q['answer'] is not None)
        assert qs[-1]['answer'] is None and 'GPU' not in text
    assert 'The classifier is not updated' in cases[1][1][1]['text']
    assert 'without human annotation' in cases[1][1][1]['text']
    assert 'Chinese mathematical benchmarks were not evaluated' in cases[2][1][1]['text']


def test_serializations_preserve_prose_and_manifest_hashes():
    m = json.loads((OUT/'manifest.json').read_text())
    for case in m['cases'].values():
        folder = OUT/case['folder']
        blocks = json.loads((folder/'blocks.json').read_text())
        for name, digest in case['files'].items():
            assert sha((folder/name).read_bytes()) == digest
        for rep, parse in [('html', from_html), ('latex', from_tex), ('xml', from_xml)]:
            assert parse((folder/(rep+'.txt')).read_text()) == blocks
        assert json.loads((folder/'json_compact.txt').read_text())['blocks'] == blocks


def test_no_document_cannot_earn_correctness_from_memorized_answers():
    m = json.loads((OUT/'manifest.json').read_text())
    case = m['cases']['prose_0']
    text = json.dumps({q['id']: q['answer'] for q in case['questions']})
    assert grade(case, 'markdown', text)['source_correct'] == 9
    g = grade(case, 'no_document', text)
    assert g['source_correct'] == 0 and g['unsupported_assertions'] == 9
    assert grade(case, 'markdown', '{}')['missing_fact_correct'] == 0


def test_classifier_suffix_equivalence_never_changes_identity_or_missing_evidence():
    case = json.loads((OUT/'manifest.json').read_text())['cases']['prose_0']
    correct = json.dumps({'P2': 'fastText-based classifier'})
    wrong = json.dumps({'P2': 'TokenRank-based classifier'})
    assert grade(case, 'markdown', correct)['source_correct'] == 0
    assert reading_grade(case, 'markdown', correct)['source_correct'] == 1
    assert reading_grade(case, 'markdown', '{"P2":"fastText-based"}')['source_correct'] == 1
    assert reading_grade(case, 'markdown', '{"P2":"TokenRank-based"}')['source_correct'] == 0
    assert reading_grade(case, 'markdown', wrong)['source_correct'] == 0
    assert reading_grade(case, 'no_document', correct)['source_correct'] == 0


def test_completed_run_costs_cleanup_and_credentials():
    if not (OUT/'run_end.json').exists():
        pytest.skip('Live run not completed')
    end = json.loads((OUT/'run_end.json').read_text())
    assert not end['worker_errors'] and end['actual_calls'] == 144
    rows = [json.loads(line) for line in (OUT/'results.jsonl').read_text().splitlines()]
    assert Counter(r['status'] for r in rows) == {'ok': 144, 'unsupported': 6}
    assert len({(r['provider'],r['case_id'],r['representation'],r['repeat']) for r in rows}) == 150
    assert all(r['finish_reason'] == 'stop' for r in rows if r['status'] == 'ok')
    for r in rows:
        if r['status'] != 'ok': continue
        trace = json.loads((OUT/'traces'/(r['call_id']+'.json')).read_text())
        assert trace['response']['data']['usage']['prompt_tokens'] == r['input_tokens']
        assert trace['response']['data']['usage']['completion_tokens'] == r['output_tokens']
        assert r['requested_model'] == r['response_model']
        user_text = json.dumps(trace['request']['messages'])
        assert '"evidence"' not in user_text and '"answer"' not in user_text
    clean = [json.loads(line) for line in (OUT/'cleanup.jsonl').read_text().splitlines()]
    assert len(clean) == 6 and all(r['response']['http_status'] == 200 and r['response']['data'].get('deleted') for r in clean)
    secrets = [v for k,v in credentials().items() if v and 'KEY' in k and v != 'local']
    for path in OUT.rglob('*.json'):
        assert not any(secret in path.read_text() for secret in secrets), path.name
