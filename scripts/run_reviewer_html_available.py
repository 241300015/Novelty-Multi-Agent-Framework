"""Repeat the PDF material-availability trial using the same paper's saved HTML.

Uses the production HTML-to-text extractor without length truncation, matching
the uncapped PDF extraction. No source retrieval or production policy changes.
"""
from __future__ import annotations

import argparse
import asyncio
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import shutil
from unittest.mock import patch

import run_reviewer_fulltext_available as experiment
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import Artifact, AccessStatus, NoveltyPointReviewRequest
from novelty_agent_framework.tools.database_search.providers.arxiv import _HTMLTextExtractor
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter

save, sha = experiment.save, experiment.sha
PDF_RUN = experiment.ROOT / 'outputs/reviewer-fulltext-available-20261115'


def extract(raw):
    extractor = _HTMLTextExtractor()
    extractor.feed(raw)
    return extractor.text()


def headings(raw, text):
    rows = []
    for match in re.finditer(r'<h[1-6]\b[^>]*>.*?</h[1-6]>', raw, re.S):
        title = extract(match.group())
        if not title:
            continue
        # Extracting the complete HTML prefix excludes duplicated TOC entries.
        prefix_length = len(extract(raw[:match.start()]))
        start = text.find(title, prefix_length)
        if start < 0:
            raise ValueError(f'Cannot locate heading: {title}')
        sections = re.findall(r'<section\b[^>]*\bid="([^"]+)"', raw[:match.start()])
        rows.append({'title': title, 'html_section_id': sections[-1] if sections else None,
                     'char_start': start, 'char_end': start+len(title)})
    return rows


def register_html(destination, request, text, html, acquired_at):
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
        extraction_warnings=['Production HTML text extraction retains navigation and flattens math/structure; no visual figure content.'],
        provenance={'source': 'manual_experiment_acquisition',
            'source_url': 'https://arxiv.org/html/2302.06114v3', 'html_sha256': sha(html),
            'extractor': 'production _HTMLTextExtractor', 'truncated': False,
            'researcher_read_performed': False})
    store.merge_manifest(request.subject_paper_id, artifacts=[artifact],
        source_records=[record.model_copy(update={'access_status': AccessStatus.FULL_TEXT_ACQUIRED})])
    store.verify_artifact_file(request.subject_paper_id, aid)
    return aid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    acquisition = args.output/'acquisition'
    acquisition.mkdir()
    html = acquisition/'2302.06114v3.html'
    shutil.copyfile(PDF_RUN/'acquisition/2302.06114v3.html', html)
    raw = html.read_text()
    assert '<article' in raw and 'GAE-based Approaches' in raw
    text = extract(raw)
    (acquisition/'2302.06114v3.txt').write_text(text)
    section_map = headings(raw, text)
    previous = json.loads((PDF_RUN/'source.json').read_text())
    hashes = previous['source_sha256']
    assert all(sha(experiment.ROOT/p)==h for p,h in hashes.items()), 'Production code differs from PDF run'
    assert sha(experiment.OLD/'profile.json') == previous['profile_sha256']
    assert sha(experiment.OLD/'local-models.json') == previous['models_sha256']
    assert sha(experiment.CHECKPOINT) == previous['checkpoint_sha256']
    checkpoint = json.loads(experiment.CHECKPOINT.read_text())
    request = NoveltyPointReviewRequest.model_validate(checkpoint['request'])
    save(args.output/'source.json', {'pdf_run': str(PDF_RUN), 'pdf_source_manifest_sha256': sha(PDF_RUN/'source.json'),
        'html_sha256': sha(html), 'text_sha256': hashlib.sha256(text.encode()).hexdigest(),
        'text_characters': len(text), 'truncated': False, 'headings': section_map,
        'source_url': 'https://arxiv.org/html/2302.06114v3',
        'checkpoint_sha256': previous['checkpoint_sha256'], 'source_sha256': hashes,
        'profile_sha256': previous['profile_sha256'], 'models_sha256': previous['models_sha256'],
        'design': 'Same Reviewer trial as PDF, only fulltext Artifact replaced with production HTML extraction. No forced reads.',
        'paid_api': False})
    # Reuse exactly the prior trial's recorder, limits, ID normalization and call.
    with patch.object(experiment, 'register_text', register_html):
        result = asyncio.run(experiment.trial(args.output, checkpoint, 'fulltext',
                            text, html, datetime.now(timezone.utc)))
    save(args.output/'results.json', [result])
    a = json.loads((PDF_RUN/'fulltext/calls.json').read_text())[0]['request_payload']
    b = json.loads((args.output/'fulltext/calls.json').read_text())[0]['request_payload']
    assert a['messages'][:2] == b['messages'][:2]
    assert {k:v for k,v in a.items() if k!='messages'} == {k:v for k,v in b.items() if k!='messages'}
    assert (PDF_RUN/'fulltext/limits.json').read_text() == (args.output/'fulltext/limits.json').read_text()
    assert all(sha(experiment.ROOT/p)==h for p,h in hashes.items())
    assert experiment._source_snapshot(request, checkpoint['card_results'], experiment.OLD/'runs/0001') == checkpoint['source_snapshot']
    save(args.output/'audit.json', {'identical_initial_card_input_and_system_prompt': True,
        'identical_initial_model_options_and_schema': True, 'identical_limits': True,
        'production_code_identical_to_pdf_run': True, 'historical_source_unchanged': True,
        'raw_html_matches_previously_downloaded_file': sha(html)==sha(PDF_RUN/'acquisition/2302.06114v3.html')})


if __name__ == '__main__':
    main()
