"""Frozen final-step replay: full HTML reading history versus curated context.

No Reviewer/Reader policy changes or new reads. Both arms use the exact same
six evidence texts and frozen Harness choices. Only message organization and
redundant process history differ. Local Qwen only; no format-repair retries.
"""
from __future__ import annotations

import argparse
import asyncio
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT/'backend/src')]

import httpx
from novelty_agent_framework.core.reviewer_choices import ReviewerChoices
from novelty_agent_framework.core.review_validation import validate_review_references
from novelty_agent_framework.schemas import NoveltyPointReviewRequest
from novelty_agent_framework.schemas.domain import ReviewerSupportDraft, ReviewerSupportReview

HTML_RUN = ROOT/'outputs/reviewer-html-available-20261115'


def save(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def canonical(data):
    return json.dumps(data, sort_keys=True, ensure_ascii=False, separators=(',', ':'))


def evidence_inventory(payload):
    """Collect selectable evidence without rewriting or shortening any quote."""
    initial = json.loads(payload['messages'][1]['content'])
    rows = list(initial['evidence'])
    for message in payload['messages'][2:]:
        content = message['content']
        if content.startswith('Harness observation:'):
            obj = json.loads(content.split('\n', 1)[1])
            rows.extend(obj.get('evidence', []))
        elif content.startswith('{') and message['role'] == 'user':
            rows.extend(json.loads(content).get('read_evidence', []))
    return {row['evidence_choice']: row for row in rows}


def compact_payload(full):
    compact = deepcopy(full)
    reads = []
    for message in full['messages']:
        content = message['content']
        if content.startswith('Harness observation:'):
            observation = json.loads(content.split('\n', 1)[1])
            if observation.get('evidence'):
                assert observation['succeeded'] and observation.get('error') is None
                reads.extend(observation['evidence'])
    context = json.loads(full['messages'][-2]['content'])
    assert context['state']['stage'] == 'draft'
    assert len(reads) == 4
    # Keep read completion, material scope, remaining budget and exact choices.
    # Remove only phase-transition history and the superseded initial assessment.
    context['state'].pop('transitions')
    context['state']['support_history'] = context['state']['support_history'][-1:]
    compact['messages'] = [deepcopy(full['messages'][0]), deepcopy(full['messages'][1]),
        {'role': 'user', 'content': json.dumps({'read_evidence': reads, **context}, ensure_ascii=False)},
        deepcopy(full['messages'][-1])]
    assert evidence_inventory(full) == evidence_inventory(compact)
    assert {k:v for k,v in full.items() if k!='messages'} == {k:v for k,v in compact.items() if k!='messages'}
    assert compact['messages'][:2] == full['messages'][:2]
    assert compact['messages'][-1] == full['messages'][-1]
    return compact


def validate_response(content, bindings, request, frozen):
    # The production domain/reference checks are used with the frozen read ledger.
    # It is validation context, not a claim that this replay performed new reads.
    raw = json.loads(content)
    choices = ReviewerChoices()
    choices.bindings = deepcopy(bindings)
    draft = ReviewerSupportDraft.model_validate(choices.compile(raw))
    review = ReviewerSupportReview(**draft.model_dump(), status='reviewed',
        support_status=frozen['support_status'], review_evidence=frozen['review_evidence'],
        reader_observations=frozen['reader_observations'],
        harness_state=deepcopy(frozen['harness_state']))
    validate_review_references(review, request)
    return draft.model_dump(mode='json')


async def trial(client, output, payload, arm, pair, schema, bindings, request, frozen):
    folder = output/f'pair-{pair}-{arm}'
    folder.mkdir(exist_ok=False)
    save(folder/'request.json', payload)
    started = time.monotonic()
    result = {'pair': pair, 'arm': arm, 'status': 'FAILED', 'request_sha256': sha(folder/'request.json')}
    try:
        response = await client.post('http://127.0.0.1:8000/v1/chat/completions', json=payload)
        result['http_status'] = response.status_code
        response.raise_for_status()
        body = response.json()
        save(folder/'response.json', body)
        result['usage'] = body.get('usage', {})
        result['finish_reason'] = body['choices'][0].get('finish_reason')
        content = body['choices'][0]['message']['content']
        (folder/'content.txt').write_text(content)
        draft = validate_response(content, bindings, request, frozen)
        save(folder/'draft.json', draft)
        new_ids = {e['evidence_id'] for e in frozen['review_evidence']}
        refs = {eid for f in draft['feature_comparisons'] for eid in f['evidence_refs']}
        work_refs = {eid for w in draft['highly_relevant_works'] for eid in w['evidence_ids']}
        result.update(status='VALID', support_reason=draft['support_reason'],
            feature_comparisons=draft['feature_comparisons'],
            highly_relevant_works=draft['highly_relevant_works'],
            supplement_request=draft['supplement_request'],
            body_evidence_in_feature_comparisons=sorted(refs & new_ids),
            body_evidence_in_relevant_works=sorted(work_refs & new_ids))
    except Exception as exc:
        result.update(error_type=type(exc).__name__, error=str(exc)[:1500])
    result['duration_seconds'] = time.monotonic()-started
    save(folder/'result.json', result)
    print(json.dumps(result, ensure_ascii=False), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--pairs', type=int, default=3, choices=range(1, 4))
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    full = json.loads((HTML_RUN/'fulltext/calls.json').read_text())[-1]['request_payload']
    assert full['model'] == 'qwen2.5-7b-instruct' and full['temperature'] == 0 and full['max_tokens'] == 8192
    compact = compact_payload(full)
    frozen = json.loads((HTML_RUN/'fulltext/review.json').read_text())
    events = json.loads((HTML_RUN/'fulltext/events.json').read_text())
    bindings = events[-1]['choice_bindings']
    pdf_source = json.loads((ROOT/'outputs/reviewer-fulltext-available-20261115/source.json').read_text())
    checkpoint_path = Path(pdf_source['checkpoint'])
    request = NoveltyPointReviewRequest.model_validate(json.loads(checkpoint_path.read_text())['request'])
    hashes = pdf_source['source_sha256']
    assert all(sha(ROOT/p)==h for p,h in hashes.items()), 'Production code changed since source experiment'
    schema = full['response_format']['json_schema']['schema']
    assert schema == json.loads(full['messages'][-2]['content'])['review_schema']
    choices = ReviewerChoices()
    choices.bindings = deepcopy(bindings)
    inventory = evidence_inventory(full)
    assert len(inventory) == 6
    source_quotes = {e.evidence_id:e.quote for e in request.evidence}
    source_quotes.update({e['evidence_id']:e['exact_quote'] for e in frozen['review_evidence']})
    for choice, entry in inventory.items():
        assert entry['quote'] == source_quotes[choices.resolve('e', choice)]
    save(args.output/'full-payload.json', full)
    save(args.output/'compact-payload.json', compact)
    save(args.output/'context-audit.json', {
        'same_six_evidence_objects': True, 'exact_quotes_verified_against_frozen_ledger': True,
        'same_initial_input_system_schema_and_options': True,
        'same_final_choices_and_read_scope': True, 'new_reads': 0, 'model_summaries_of_evidence': 0,
        'removed': ['assistant menu selections', 'three no-tool stage-advance observations',
                    'transitions list', 'superseded initial support assessment', 'successful-read message wrappers'],
        'retained': ['initial card/point/task input', 'all four 8000-character body quotes',
                     'both original abstract quotes', 'work and evidence choices', 'final schema',
                     'current support assessment', 'read history and completion flags',
                     'material catalog and remaining budget', 'empty final menu'],
        'full_message_count': len(full['messages']), 'compact_message_count': len(compact['messages']),
        'full_message_characters': sum(len(m['content']) for m in full['messages']),
        'compact_message_characters': sum(len(m['content']) for m in compact['messages']),
        'evidence': [{'choice':k, 'evidence_id':choices.resolve('e',k), 'characters':len(v['quote']),
                      'quote_sha256':hashlib.sha256(v['quote'].encode()).hexdigest()} for k,v in inventory.items()]})
    originals = {str(p.relative_to(ROOT)): sha(p) for p in
        [HTML_RUN/'fulltext/calls.json', HTML_RUN/'fulltext/events.json', HTML_RUN/'fulltext/review.json', checkpoint_path]}
    save(args.output/'source.json', {'frozen_source_sha256': originals, 'production_source_sha256': hashes,
        'script_sha256': sha(Path(__file__)), 'pairs':args.pairs,
        'design':'Final-step only, full/compact then compact/full then full/compact; no reads, no repair, no new judgments injected.',
        'model':'qwen2.5-7b-instruct', 'endpoint':'http://127.0.0.1:8000/v1/chat/completions', 'paid_api':False})
    results = []
    async def run():
        async with httpx.AsyncClient(timeout=90, trust_env=False,
                headers={'Authorization':'Bearer EMPTY'}) as client:
            for pair in range(1, args.pairs+1):
                order = ['full', 'compact'] if pair % 2 else ['compact', 'full']
                for arm in order:
                    results.append(await trial(client, args.output, full if arm=='full' else compact,
                        arm, pair, schema, bindings, request, frozen))
                    save(args.output/'results.json', results)
    asyncio.run(run())
    assert all(sha(ROOT/p)==h for p,h in {**hashes, **originals}.items())
    save(args.output/'completion-audit.json', {'source_and_production_unchanged':True,
        'trials':len(results), 'valid':sum(r['status']=='VALID' for r in results),
        'status_counts':dict(Counter(r['status'] for r in results))})


if __name__ == '__main__':
    main()
