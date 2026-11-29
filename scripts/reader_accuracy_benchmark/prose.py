"""Standalone prose comprehension supplement; no application/workflow imports."""
from __future__ import annotations

import argparse
import copy
import csv
import json
import random
import re
import shutil
import sys
import unicodedata
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / 'scripts/token_format_benchmark'))
from scripts.token_format_benchmark.common import canonical, sha, utcnow, write_json
from scripts.token_format_benchmark.prepare import (
    to_tex, from_tex, to_html, from_html, to_xml, from_xml, render_pdf,
)
from scripts.reader_accuracy_benchmark.run import run, preflight, MODELS
from scripts.reader_accuracy_benchmark.score import grade, parse_answer, normalize

OUT = ROOT / 'outputs/prose-accuracy-20261116'
REPORT = ROOT / 'docs/experiments/prose_accuracy_20261116'
SOURCE = ROOT / 'outputs/token-formats-20261116/samples/prose.blocks.json'


def question(qid, text, answer, evidence, category, options=None, seed=0):
    if options:
        assert answer in options and len(options) == len(set(options))
        options = list(options)
        random.Random(seed).shuffle(options)
        letters = 'ABCD'
        text += ' Return only the option letter, or null if the passage does not determine it. '
        text += ' '.join(f'{letters[i]}. {o}' for i, o in enumerate(options))
        answer = letters[options.index(answer)]
    return {'id': qid, 'question': text, 'answer': answer,
            'type': 'missing' if answer is None else 'number' if isinstance(answer, (int, float)) else 'string',
            'category': category, 'evidence': evidence}


def fixtures():
    original = json.loads(SOURCE.read_text())
    for variant in range(3):
        blocks = copy.deepcopy(original)
        settings = [(120, 'fastText', 'OpenWebMath', 64.2),
                    (73, 'TokenRank', 'ProofSeed', 58.7),
                    (215, 'HashBloom', 'LogicSeed', 81.4)]
        tokens, classifier, seed, score = settings[variant]
        replacements = [(f'120B', f'{tokens}B'), ('fastText', classifier),
                        ('OpenWebMath', seed), ('64.2%', f'{score}%')]
        relation = ['approaches', 'remains below', 'exceeds'][variant]
        if variant:
            replacements += [('approaches the performance level of GPT-4', relation + ' the performance level of GPT-4')]
        negative = 'other web pages'
        update = 'update the classifier using the enhanced dataset'
        order = 'mine additional instances, then refine them through human annotation'
        chinese = 'an improvement was observed'
        if variant == 1:
            negative = 'manually rejected mathematical pages'
            replacements += [
                ('other web pages', negative),
                ('which are further refined through human annotation', 'which are retained without human annotation'),
                ('The classifier is then updated with this enhanced dataset to improve its performance.',
                 'The classifier is not updated; the mined dataset is retained only for later evaluation.'),
                ('so we notice an improvement in Chinese mathematical benchmarks',
                 'but we notice no improvement in Chinese mathematical benchmarks'),
            ]
            update = 'keep the classifier unchanged and retain the mined data for later evaluation'
            order = 'mine additional instances and retain them without human annotation'
            chinese = 'no improvement was observed'
        elif variant == 2:
            negative = 'randomly selected encyclopedia pages'
            replacements += [
                ('other web pages', negative),
                ('which are further refined through human annotation',
                 'which are further refined through automatic filtering without human annotation'),
                ('so we notice an improvement in Chinese mathematical benchmarks',
                 'but Chinese mathematical benchmarks were not evaluated'),
            ]
            order = 'mine additional instances, then refine them through automatic filtering without human annotation'
            chinese = 'Chinese benchmarks were not evaluated'
        for old, new in replacements:
            assert any(old in b['text'] for b in blocks), old
            for b in blocks:
                b['text'] = b['text'].replace(old, new)
        text = canonical(blocks)
        qs = []
        def add(qid, prompt, answer, evidence, category='relation', options=None):
            assert evidence is None or evidence in text, (variant, qid, evidence)
            qs.append(question(qid, prompt, answer, evidence, category, options, variant * 100 + len(qs)))
        add('P1', 'How many billions of tokens does the pre-training corpus contain?', tokens, f'{tokens}B', 'fact')
        add('P2', 'What classifier is used to extract the corpus? Return only its name.', classifier, classifier + '-based classifier', 'fact')
        add('P3', 'What named dataset provides the initial positive training examples? Return only its name.', seed, f'instances from {seed}', 'fact')
        add('P4', 'What percentage score does the base 7B model achieve on GSM8K?', score, f'{score}% on GSM8K', 'fact')
        add('P5', 'What supplies the initial negative examples?', negative, negative,
            options=['other web pages', 'manually rejected mathematical pages', 'randomly selected encyclopedia pages', 'the initial positive-example dataset'])
        order_evidence = ['which are further refined through human annotation',
                          'which are retained without human annotation',
                          'which are further refined through automatic filtering without human annotation'][variant]
        add('P6', 'Which sequence describes what happens to additional instances mined from Common Crawl?', order, order_evidence,
            options=['mine additional instances, then refine them through human annotation',
                     'mine additional instances and retain them without human annotation',
                     'mine additional instances, then refine them through automatic filtering without human annotation',
                     'perform human annotation before the initial classifier is trained, without further mining'])
        add('P7', 'After additional instances are mined and handled, what happens to the classifier?', update,
            'The classifier is not updated' if variant == 1 else 'The classifier is then updated with this enhanced dataset to improve its performance',
            options=['update the classifier using the enhanced dataset',
                     'keep the classifier unchanged and retain the mined data for later evaluation',
                     'replace the classifier with GPT-4', 'train the classifier using only the negative examples'])
        add('P8', 'What performance relationship to GPT-4 is claimed for the introduced model on academic benchmarks?', relation,
            relation + ' the performance level of GPT-4', options=['approaches', 'remains below', 'exceeds', 'is exactly equal to'])
        add('P9', 'What does the passage report about Chinese mathematical benchmarks?', chinese,
            ['we notice an improvement in Chinese mathematical benchmarks', 'we notice no improvement in Chinese mathematical benchmarks',
             'Chinese mathematical benchmarks were not evaluated'][variant],
            options=['an improvement was observed', 'no improvement was observed', 'Chinese benchmarks were not evaluated', 'perfect scores were achieved on every Chinese benchmark'])
        add('P10', 'How many GPUs were used to train the introduced model? Return null if absent.', None, None, 'missing')
        yield variant, blocks, qs


def prepare(out):
    import pymupdf
    if (out / 'manifest.json').exists():
        raise RuntimeError('Dataset already exists; refusing overwrite')
    manifest = {'schema_version': 1, 'prepared_at': utcnow(), 'source': 'arxiv:2402.03300v1 S1.p1/S1.p2',
                'source_sha256': sha(SOURCE.read_bytes()), 'repeats': 2, 'cases': {},
                'scoring': 'Frozen exact numeric/string/option scoring; 4 fact + 5 relation + 1 missing questions; no LLM judge',
                'scope': 'One original English passage and two synthetic counterfactuals; all gold frozen before API calls'}
    for variant, blocks, qs in fixtures():
        folder = out / 'cases' / f'prose_{variant}'
        folder.mkdir(parents=True, exist_ok=True)
        texts = {'markdown': canonical(blocks), 'latex': to_tex(blocks), 'html': to_html(blocks),
                 'xml': to_xml(blocks), 'json_compact': json.dumps({'blocks': blocks}, ensure_ascii=False, separators=(',', ':'))}
        assert from_tex(texts['latex']) == from_html(texts['html']) == from_xml(texts['xml']) == blocks
        assert json.loads(texts['json_compact'])['blocks'] == blocks
        pages = render_pdf(blocks, folder / 'document.pdf', folder)
        with pymupdf.open(folder / 'document.pdf') as pdf:
            texts['pdf_text'] = '\n'.join(page.get_text(sort=True) for page in pdf)
        def words(s):
            # Compare layout whitespace only; retain the original hyphen and
            # submit the unmodified PDF extraction to the model.
            s = re.sub(r'(?<=-)\s+(?=\w)', '', unicodedata.normalize('NFKC', s))
            return ' '.join(s.split())
        assert words(texts['pdf_text']) == words(texts['markdown']), 'PDF text lost or reordered words'
        for name, text in texts.items():
            (folder / (name + '.txt')).write_text(text)
        write_json(folder / 'blocks.json', blocks)
        manifest['cases'][folder.name] = {'id': folder.name, 'kind': 'prose',
            'variant': 'source' if variant == 0 else 'counterfactual', 'folder': str(folder.relative_to(out)),
            'representations': [*texts, 'native_pdf', 'no_document'], 'questions': qs,
            'source_answerable': [q['id'] for q in qs if q['answer'] is not None], 'pdf_pages': pages,
            'files': {p.name: sha(p.read_bytes()) for p in folder.iterdir()}}
    write_json(out / 'manifest.json', manifest)
    print(json.dumps({'cases': 3, 'reading_calls': 144, 'preflight_calls': 3, 'out': str(out)}))


def reading_grade(case, representation, text):
    """Accept only an exact classifier name with its literal descriptive suffix.

    This disclosed post-run equivalence accepts the literal suffix '-based'
    or '-based classifier'. Strict scores remain in immutable traces.
    It never changes numbers, choices, missing answers, or classifier identity.
    """
    answer, _, error = parse_answer(text)
    original = grade(case, representation, text)
    if error or 'P2' not in answer:
        return original
    expected = next(q['answer'] for q in case['questions'] if q['id'] == 'P2')
    if normalize(answer['P2']) in {normalize(expected + suffix) for suffix in ['-based', '-based classifier']}:
        answer['P2'] = expected
        corrected = grade(case, representation, json.dumps(answer))
        corrected['strict_json'] = original['strict_json']
        return corrected
    return original


def export(out, report):
    manifest = json.loads((out / 'manifest.json').read_text())
    rows = [json.loads(line) for line in (out / 'results.jsonl').read_text().splitlines()]
    groups = defaultdict(list)
    answers = []
    for row in rows:
        if row['status'] != 'ok':
            continue
        case = manifest['cases'][row['case_id']]
        strict = grade(case, row['representation'], row['answer_text'])
        assert strict == {k: v for k, v in row['grade'].items() if k != 'complete_output'}
        row['strict_source_correct'] = strict['source_correct']
        g = reading_grade(case, row['representation'], row['answer_text'])
        row['grade'] = g
        groups[row['provider'], row['representation']].append(row)
        for q, item in zip(case['questions'], g['items']):
            answers.append({**{k: row[k] for k in ['provider', 'case_id', 'representation', 'repeat']},
                            **item, 'category': q['category'], 'evidence': q['evidence']})
    aggregates = []
    for (provider, rep), rs in sorted(groups.items()):
        selected = [a for a in answers if a['provider'] == provider and a['representation'] == rep]
        count = sum(r['grade']['source_count'] for r in rs)
        correct = sum(r['grade']['source_correct'] for r in rs)
        entry = {'provider': provider, 'representation': rep, 'requests': len(rs), 'correct': correct,
                 'count': count, 'accuracy': correct/count,
                 'strict_correct': sum(r['strict_source_correct'] for r in rs),
                 'mean_input_tokens': sum(r['input_tokens'] for r in rs)/len(rs),
                 'mean_output_tokens': sum(r['output_tokens'] for r in rs)/len(rs),
                 'schema_valid': sum(r['grade']['schema_ok'] for r in rs),
                 'missing_correct': sum(r['grade']['missing_fact_correct'] for r in rs),
                 'unsupported_assertions': sum(r['grade']['unsupported_assertions'] for r in rs),
                 'abstentions_on_absent': sum(r['grade']['abstentions_on_absent'] for r in rs)}
        for category in ['fact', 'relation']:
            items = [a for a in selected if a['category'] == category]
            entry[category + '_correct'] = sum(a['evidence_supported_correct'] for a in items)
            entry[category + '_count'] = len(items)
        aggregates.append(entry)
    report.mkdir(parents=True, exist_ok=True)
    def csv_write(name, data):
        with (report/name).open('w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=list(data[0])); writer.writeheader(); writer.writerows(data)
    csv_write('aggregate.csv', aggregates)
    csv_write('question_results.csv', answers)
    csv_write('requests.csv', [{k:r.get(k) for k in ['provider','case_id','representation','repeat','status','input_tokens','output_tokens','finish_reason','answer_text']} for r in rows])
    good = [r for r in rows if r['status'] == 'ok']
    summary = {'successful_reading_calls': len(good), 'unsupported': sum(r['status']=='unsupported' for r in rows),
               'failed': sum(r['status']=='failed' for r in rows), 'input_tokens': sum(r['input_tokens'] for r in good),
               'output_tokens': sum(r['output_tokens'] for r in good), 'truncated': sum(r['finish_reason']!='stop' for r in good),
               'schema_valid': sum(r['grade']['schema_ok'] for r in good),
               'preflight_excluded': True,
               'scoring_revision': 'Only P2: exact expected classifier name followed by -based or -based classifier is equivalent; raw strict scores retained',
               'equivalent_answers_recovered': sum(r['grade']['source_correct']-r['strict_source_correct'] for r in good)}
    write_json(report/'summary.json', summary)
    for name in ['manifest.json', 'run_config.json', 'run_end.json', 'preflight.json', 'cleanup.jsonl']:
        if (out/name).exists(): shutil.copyfile(out/name, report/name)
    print(json.dumps(summary))


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['prepare', 'preflight', 'measure', 'export'])
    p.add_argument('--out', type=Path, default=OUT)
    p.add_argument('--report-dir', type=Path, default=REPORT)
    args = p.parse_args()
    if args.command == 'prepare': prepare(args.out)
    elif args.command == 'preflight': preflight(args.out, list(MODELS))
    elif args.command == 'measure': run(args.out, max_calls=144)
    else: export(args.out, args.report_dir)
