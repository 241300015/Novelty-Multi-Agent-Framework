"""Real local single-card run of Harness-bound judgments on saved HTML material."""
from __future__ import annotations

import argparse
import asyncio
from datetime import datetime, timezone
import json
from pathlib import Path
import shutil
from unittest.mock import patch

import run_reviewer_fulltext_available as experiment
from run_reviewer_html_available import register_html


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    acquisition = args.output/'acquisition'
    acquisition.mkdir()
    prior = experiment.ROOT/'outputs/reviewer-html-available-20261115'
    for suffix in ['html', 'txt']:
        shutil.copyfile(prior/f'acquisition/2302.06114v3.{suffix}', acquisition/f'2302.06114v3.{suffix}')
    html = acquisition/'2302.06114v3.html'
    text_path = acquisition/'2302.06114v3.txt'
    checkpoint = json.loads(experiment.CHECKPOINT.read_text())
    hashes = {str(p.relative_to(experiment.ROOT)): experiment.sha(p)
        for p in (experiment.ROOT/'backend').rglob('*') if p.is_file()
        and p.suffix in {'.py','.md','.json'} and '__pycache__' not in p.parts}
    experiment.save(args.output/'source.json', {'prior_html_run':str(prior),
        'html_sha256':experiment.sha(html),'text_sha256':experiment.sha(text_path),
        'source_sha256':hashes,'checkpoint_sha256':experiment.sha(experiment.CHECKPOINT),
        'profile_sha256':experiment.sha(experiment.OLD/'profile.json'),
        'models_sha256':experiment.sha(experiment.OLD/'local-models.json'),
        'design':'Fresh full controlled single-card review with bound judgment menus; same saved HTML, card, model and budgets. Reading decisions are not forced.',
        'paid_api':False})
    with patch.object(experiment,'register_text',register_html):
        result = asyncio.run(experiment.trial(args.output,checkpoint,'fulltext',
            text_path.read_text(),html,datetime.now(timezone.utc)))
    experiment.save(args.output/'results.json',[result])
    assert all(experiment.sha(experiment.ROOT/p)==h for p,h in hashes.items())
    assert (args.output/'fulltext/limits.json').read_text()==(prior/'fulltext/limits.json').read_text()
    before = json.loads((prior/'fulltext/calls.json').read_text())[0]['request_payload']
    after = json.loads((args.output/'fulltext/calls.json').read_text())[0]['request_payload']
    assert before['messages'][1] == after['messages'][1]
    for key in ['model','temperature','max_tokens','tool_choice']:
        assert before[key] == after[key]
    experiment.save(args.output/'audit.json',{'production_code_unchanged_during_run':True,
        'same_initial_card_and_evidence':True,'same_model_and_limits':True,
        'same_saved_html':experiment.sha(html)==experiment.sha(prior/'acquisition/2302.06114v3.html'),
        'prompt_and_judgment_contract_changed_intentionally':True})


if __name__=='__main__':
    main()
