"""Local Reviewer comparison with a manually acquired, version-pinned full text.

Download the public PDF to OUTPUT/acquisition/2302.06114v3.pdf first. This script
does not retrieve sources or impersonate a Researcher reading receipt. It adds
an acquired Artifact to one copied manifest and lets the real Reviewer choose.
"""
from __future__ import annotations

import argparse
import asyncio
from contextlib import ExitStack
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import time
from types import SimpleNamespace
from unittest.mock import patch
import uuid

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'backend/src')]

import pymupdf
from novelty_agent_framework.agents import evidence_reviewer
from novelty_agent_framework.agents.reviewer_checkpoint import _source_snapshot
from novelty_agent_framework.config import load_application_config, build_standard_full_workflow
from novelty_agent_framework.core import reviewer_choices
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import NoveltyPointReviewRequest, Artifact, AccessStatus
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter
from novelty_agent_framework.workflows import reviewer_reading_policy
from scripts.run_reviewer_input_ablation import stripped_card_input

OLD = ROOT / 'outputs/reviewer-summary-harness-live-20261109'
CHECKPOINT = OLD / ('runs/0001/MF2033k6lC/reviewer-checkpoints/'
    'b7b1326347ec2726d4498001b146e22c4ba41112da4fcad96de41fe80b98da86/'
    'c6c4f08003434ee192e164b987299191/checkpoint.json')


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str) + '\n')


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def register_text(destination, request, text, pdf, acquired_at):
    store = ReferenceStore(destination)
    manifest = store.load_manifest(request.subject_paper_id)
    work_id = request.evidence[0].work_id
    record_id = request.evidence[0].provenance['source_record_id']
    record = next(r for r in manifest.source_records if r.source_record_id == record_id)
    assert record.external_id == '2302.06114v3'
    digest = hashlib.sha256(text.encode()).hexdigest()
    aid = StructuredRetrievalAdapter.stable_id('art', work_id, 'extracted_text', digest)
    store.write_document(request.subject_paper_id, work_id=work_id, artifact_id=aid,
                         extension='txt', content=text)
    artifact = Artifact(artifact_id=aid, work_id=work_id, source_record_id=record_id,
        role='extracted_text', media_type='text/plain',
        relative_path=f'documents/{work_id}/{aid}.txt', sha256=digest,
        byte_size=len(text.encode()), version_label='arxiv:2302.06114v3', content_extent='full',
        acquired_at=acquired_at,
        extraction_warnings=['All PDF pages extracted; figures and mathematical layout are not fully represented as plain text.'],
        provenance={'source': 'manual_experiment_acquisition',
            'source_url': 'https://arxiv.org/pdf/2302.06114v3', 'pdf_sha256': sha(pdf),
            'extractor': f'PyMuPDF {pymupdf.VersionBind}', 'truncated': False,
            'researcher_read_performed': False})
    store.merge_manifest(request.subject_paper_id, artifacts=[artifact],
        source_records=[record.model_copy(update={'access_status': AccessStatus.FULL_TEXT_ACQUIRED})])
    store.verify_artifact_file(request.subject_paper_id, aid)
    return aid


async def trial(output, checkpoint, arm, text, pdf, acquired_at):
    destination = output / arm
    destination.mkdir(exist_ok=False)
    request = NoveltyPointReviewRequest.model_validate(checkpoint['request'])
    before = request.model_dump(mode='json')
    paper_root = destination / request.subject_paper_id
    paper_root.mkdir()
    for name in ['references', 'subject_references']:
        source = OLD / 'runs/0001' / request.subject_paper_id / name
        if source.exists():
            shutil.copytree(source, paper_root / name)
    assert _source_snapshot(request, checkpoint['card_results'], destination) == checkpoint['source_snapshot']
    body_id = register_text(destination, request, text, pdf, acquired_at) if arm == 'fulltext' else None
    config = load_application_config(profile_path=OLD/'profile.json', models_path=OLD/'local-models.json', environ={})
    reviewer = build_standard_full_workflow(config, output_root=destination).services.reviewer
    inner = reviewer._client()
    assert inner.profile.base_url == 'http://127.0.0.1:8000/v1'
    assert inner.profile.model == 'qwen2.5-7b-instruct'
    catalog = reviewer.tools.get('reader').material_catalog(request)
    save(destination/'catalog-before.json', catalog)
    if body_id:
        assert any(e['artifact_id'] == body_id and e['readable'] and e['readable_chars'] == len(text) for e in catalog)
    else:
        assert all(e['role'] == 'abstract' for e in catalog)
    save(destination/'limits.json', {k: getattr(reviewer.config, k) for k in
        ['max_steps', 'max_tool_calls', 'max_total_read_chars', 'card_timeout_seconds']})
    calls, events = [], []

    class Recorder:
        async def acomplete(self, messages, *, options=None):
            item = {'request_payload': inner._build_payload(messages, options), 'status': 'RUNNING'}
            calls.append(item)
            save(destination/'calls.json', calls)
            try:
                response = await inner.acomplete(messages, options=options)
                item.update(status='SUCCESS', response={'content': response.content,
                    'usage': dict(response.usage), 'tool_calls': [asdict(c) for c in response.tool_calls]})
                return response
            except Exception as exc:
                item.update(status='FAILED', error_type=type(exc).__name__, error=str(exc)[:2000])
                raise
            finally:
                save(destination/'calls.json', calls)

    def record(phase, request, payload):
        events.append({'phase': phase, 'point_id': request.novelty_point.point_id, **payload})
        save(destination/'events.json', events)

    reviewer.model_client = Recorder()
    started = time.monotonic()
    with ExitStack() as stack:
        # Preserve this historical experiment's stripped-input condition.
        # HTML and bound-judgment experiments also reuse this trial function.
        stack.enter_context(stripped_card_input())
        stack.enter_context(patch.object(reviewer_choices, 'secrets', SimpleNamespace(token_hex=lambda n: '00000001')))
        stack.enter_context(patch.object(reviewer_reading_policy, 'uuid', SimpleNamespace(uuid4=lambda: uuid.UUID(int=1))))
        stack.enter_context(patch.object(evidence_reviewer, '_record_review_event', record))
        review = await reviewer.review_card(request)
    save(destination/'review.json', review.model_dump(mode='json'))
    assert request.model_dump(mode='json') == before
    body_reads = [r for r in review.harness_state.get('read_history', []) if r['artifact_id'] == body_id and r['succeeded']]
    result = {'arm': arm, 'status': review.status.value, 'incomplete_reason': review.incomplete_reason,
        'input_projection': 'experiment_whitelist',
        'input_projection_script_sha256': sha(Path(__file__).with_name('run_reviewer_input_ablation.py')),
        'duration_seconds': time.monotonic()-started, 'model_calls': len(calls),
        'body_artifact_id': body_id, 'body_available_characters': len(text) if body_id else 0,
        'body_read_characters': sum(r['char_end']-r['char_start'] for r in body_reads),
        'body_read_complete': any(r['artifact_read_complete'] for r in body_reads),
        'read_history': review.harness_state.get('read_history'),
        'support_status': review.support_status, 'support_reason': review.support_reason,
        'feature_comparisons': [f.model_dump(mode='json') for f in review.feature_comparisons],
        'input_unchanged': True}
    save(destination/'result.json', result)
    print(json.dumps(result, ensure_ascii=False), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    pdf = args.output/'acquisition/2302.06114v3.pdf'
    checkpoint = json.loads(CHECKPOINT.read_text())
    request = NoveltyPointReviewRequest.model_validate(checkpoint['request'])
    assert _source_snapshot(request, checkpoint['card_results'], OLD/'runs/0001') == checkpoint['source_snapshot']
    with pymupdf.open(pdf) as doc:
        pages = [p.get_text() for p in doc]
    assert len(pages) == 21 and all(p.strip() for p in pages)
    assert 'A Comprehensive Survey on Graph Summarization' in pages[0]
    text = '\n'.join(pages)
    (args.output/'acquisition/2302.06114v3.txt').write_text(text)
    acquired_at = datetime.now(timezone.utc)
    offset, page_map = 0, []
    for n, page in enumerate(pages, 1):
        page_map.append({'page': n, 'char_start': offset, 'char_end': offset+len(page)})
        offset += len(page)+1
    hashes = {str(p.relative_to(ROOT)): sha(p) for p in (ROOT/'backend').rglob('*')
              if p.is_file() and p.suffix in {'.py', '.md', '.json'} and '__pycache__' not in p.parts}
    save(args.output/'source.json', {'git_commit': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
        'checkpoint': str(CHECKPOINT), 'checkpoint_sha256': sha(CHECKPOINT),
        'source_url': 'https://arxiv.org/pdf/2302.06114v3', 'pdf_sha256': sha(pdf),
        'text_sha256': hashlib.sha256(text.encode()).hexdigest(), 'text_characters': len(text),
        'pages': page_map, 'truncated': False, 'source_sha256': hashes,
        'profile_sha256': sha(OLD/'profile.json'), 'models_sha256': sha(OLD/'local-models.json'),
        'design': 'Fresh abstract control then fulltext available. Same stripped Card input, prompt, model and budgets. Model chooses reads.',
        'researcher_generation_or_read_performed': False, 'paid_api': False})
    results = []
    async def run():
        for arm in ['abstract', 'fulltext']:
            results.append(await trial(args.output, checkpoint, arm, text, pdf, acquired_at))
            save(args.output/'results.json', results)
    asyncio.run(run())
    assert all(sha(ROOT/p)==h for p,h in hashes.items())
    assert _source_snapshot(request, checkpoint['card_results'], OLD/'runs/0001') == checkpoint['source_snapshot']
    a = json.loads((args.output/'abstract/calls.json').read_text())[0]['request_payload']
    b = json.loads((args.output/'fulltext/calls.json').read_text())[0]['request_payload']
    assert a['messages'][:2] == b['messages'][:2]
    assert {k:v for k,v in a.items() if k!='messages'} == {k:v for k,v in b.items() if k!='messages'}
    save(args.output/'audit.json', {'identical_initial_card_input_and_system_prompt': True,
        'identical_initial_options_and_schema': True, 'historical_source_unchanged': True,
        'production_code_unchanged': True})


if __name__ == '__main__':
    main()
