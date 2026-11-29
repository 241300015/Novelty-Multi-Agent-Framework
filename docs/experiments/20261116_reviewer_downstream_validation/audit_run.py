"""Read captured run artifacts, recheck gates, and probe a hypothetical strict Gate B.

Writes only derived audit JSON under this experiment's report directory. Mutated
reports exist in memory only; this does not enable a production blocking policy.
"""
from __future__ import annotations
import argparse
from collections import Counter
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / 'backend/src')]
from novelty_agent_framework.core.integrity_gates import validate_report_integrity, validate_review_integrity
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.report_inputs import load_verified_report_inputs
from novelty_agent_framework.schemas import Evidence, EvidenceCard, NoveltyPoint, NoveltyPointReview, NoveltyReport, ResearchTask


def read(path):
    return json.loads(path.read_text())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def audit(run, baseline=None):
    workspaces = [p.parent for p in run.glob('*/report.json')]
    if len(workspaces) != 1:
        raise ValueError('expected exactly one final report workspace')
    ws = workspaces[0]
    version, _ = load_verified_report_inputs(ws)
    sources = sorted(ws.glob('runtime/*/stages/*_validate_report_integrity/input.json'))
    state = read(sources[-1]) if sources else read(run / 'frozen-input.json')
    points = [NoveltyPoint.model_validate(p) for p in read(ws/'novelty-points.json')['novelty_points']]
    cards = [EvidenceCard.model_validate(c) for c in read(ws/'evidence-cards.json')['accepted_evidence_cards']]
    evidence = [Evidence.model_validate(e) for e in state['raw_evidence']]
    reviews = [NoveltyPointReview.model_validate(r) for r in read(ws/'novelty-reviews.json')['reviews']]
    raw = [NoveltyPointReview.model_validate(r) for r in read(ws/'reviewer/point-reviews.json')['reviews']]
    rows = read(ws/'reviewer/card-reviews.json')['card_reviews'] or []
    report = NoveltyReport.model_validate(read(ws/'report.json'))
    store = ReferenceStore(run)
    gate_a = validate_review_integrity(raw, evidence_cards=cards, evidence=evidence,
        tasks=[ResearchTask.model_validate(t) for t in state['all_research_tasks']],
        novelty_points=points, paper_id=report.paper_id, reference_store=store, card_reviews=rows)
    gate_kwargs = dict(novelty_points=points, evidence_cards=cards, novelty_reviews=reviews,
                       evidence=evidence, reference_store=store, card_reviews=rows)
    gate_b = validate_report_integrity(report, **gate_kwargs)
    active = {(r.novelty_point_id, cid) for r in reviews
              for cid in r.report_disposition.candidate_card_ids}
    discarded = {(r.novelty_point_id, cid) for r in reviews
                 for cid in r.report_disposition.discarded_card_ids}
    eligible = {(r.novelty_point_id, cid) for r in reviews
                if r.report_disposition.gate_status == 'passed'
                for cid in r.report_disposition.candidate_card_ids}
    pools = {name: read(ws/f'reviewer/{name}.json') for name in ('candidates','discarded')}
    def keys(items):
        return {(c['novelty_point_id'], c['card_id']) for c in items}
    checks = {
        'sealed_version': version['status'] == 'ready' and version['schema_version'] == 2,
        'pools_disjoint': not active & discarded,
        'candidate_pool_exact': keys(pools['candidates']['cards']) == active,
        'discarded_pool_exact': keys(pools['discarded']['cards']) == discarded,
        'raw_card_rows_retained': all(r in rows for p in pools.values() for r in p['card_reviews']),
        'sources_exact_gate_passed_cards': keys([c.model_dump() for c in report.sources.cards]) == eligible,
        'sources_exclude_discards': not keys([r.model_dump() for r in report.sources.card_reviews]) & discarded,
        'card_calls_completed': all(r['status'] == 'completed' for r in rows),
        'normal_completed_card_path_present': any((r.get('review') or {}).get('status') == 'reviewed' for r in rows),
        'no_unexpected_final_reviewer_failure': not any(
            r.incomplete_reason in {'technical_error','budget_exhausted'} for r in reviews)
            and not any((r.get('review') or {}).get('incomplete_reason') in {'technical_error','budget_exhausted'} for r in rows),
        'gate_a_passed': gate_a.audit()['validation_passed'],
        'gate_a_formal_replay_identical': [r.model_dump(mode='json') for r in gate_a.reviews] == [r.model_dump(mode='json') for r in reviews],
        'gate_b_passed': gate_b.validation_passed,
        'gate_b_binds_current_report': read(ws/'integrity/gate-b.json')['report_sha256'] == hashlib.sha256(report.model_dump_json().encode()).hexdigest(),
        'both_markdown_reports_exist': all((ws/'report'/f'{report.paper_id}-{suffix}.md').is_file() for suffix in ('report','concise')),
    }
    points_audit = []
    raw_rows = {r['card_id']: r for r in rows}
    for r in reviews:
        d = r.report_disposition
        selected = r.summary_harness_state.get('adopted_card_ids', [])
        inherited = [c for cid in selected for c in (raw_rows[cid].get('review') or {}).get('feature_comparisons', [])]
        same = inherited == [c.model_dump(mode='json') for c in r.feature_comparisons]
        points_audit.append({'point_id':r.novelty_point_id,'status':r.status.value,'verdict':r.verdict.value if r.verdict else None,
            'incomplete_reason':r.incomplete_reason,'disposition':d.model_dump(mode='json'),
            'summary_stage':r.summary_harness_state.get('stage'),
            'adopted_card_comparisons_unchanged':same,'comparison_count':len(r.feature_comparisons)})
    checks['adopted_comparisons_unchanged'] = all(p['adopted_card_comparisons_unchanged'] for p in points_audit)
    probes = []
    mutations = {'authority_drift':lambda x:setattr(x.conclusions[0], 'verdict_reason', 'EXPLICIT_FAULT_INJECTION'),
                 'foreign_card_group':lambda x:setattr(x.conclusions[0], 'supporting_card_ids', ['FAULT_FOREIGN_CARD'])}
    if report.sources.cards:
        mutations['source_card_drift'] = lambda x:setattr(x.sources.cards[0], 'main_contribution', 'EXPLICIT_FAULT_INJECTION')
        mutations['source_work_drift'] = lambda x:x.sources.card_work_ids.update({x.sources.cards[0].card_id:['FAULT_FOREIGN_WORK']})
    for name, mutate in mutations.items():
        damaged = deepcopy(report); mutate(damaged)
        result = validate_report_integrity(damaged, **gate_kwargs)
        probes.append({'fault':name,'injection_kind':'in-memory integrity fault on real captured report',
                       'rejected':not result.validation_passed,'issues':list(result.issues),
                       'strict_policy_would_block_formal_outputs':not result.validation_passed})
    checks['faults_detected'] = all(p['rejected'] for p in probes)
    calls = [read(p) for p in sorted(ws.glob('runtime/*/llm_calls/*.json'))]
    if not calls:
        calls = [read(p) for p in sorted((run/'calls').glob('*.json'))]
    counts = Counter(c.get('stage_name') or c.get('role') for c in calls)
    obs = [o for r in rows for o in (r.get('review') or {}).get('reader_observations', [])]
    persisted_sources = [e for r in rows for e in (r.get('review') or {}).get('review_evidence', [])]
    events = [read(p) for p in ws.glob('runtime/*/reviewer_events/*.json')]
    source_hashes = read(baseline or ROOT/'outputs/reviewer-downstream-validation-20261116/baseline/source-hashes.json')
    changed = [p for p,h in source_hashes.items() if sha(ROOT/p) != h]
    checks['frozen_source_unchanged'] = not changed
    return {'run_directory':str(run.relative_to(ROOT)), 'workspace':str(ws.relative_to(ROOT)),
        'checks':checks,'all_checks_passed':all(checks.values()),'points':points_audit,
        'cards':len(cards),'candidate_cards':len(active),'discarded_cards':len(discarded),
        'card_result_statuses':dict(Counter(r['status'] for r in rows)),
        'model_calls':len(calls),'call_stages':dict(counts),
        'model_call_statuses':dict(Counter(c.get('status','recorded') for c in calls)),
        'reader_observations':len(obs),'reader_characters':sum(o['char_end']-o['char_start'] for o in obs),
        'review_evidence_roles':dict(Counter(e['role'] for e in persisted_sources)),
        'gate_a_replay':gate_a.audit(),'gate_b_replay':gate_b.audit(),
        'strict_gate_b_baseline_would_block':not gate_b.validation_passed,
        'strict_gate_b_fault_probes':probes,'source_changed_files':changed,
        'summary_decisions':[r.summary_harness_state for r in reviews],
        'final_report_sha256':sha(ws/'report.json'),
        'scope':'mechanical correctness; semantic quality and unobserved model choices remain separate'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--run',required=True,type=Path)
    parser.add_argument('--output',required=True,type=Path)
    parser.add_argument('--baseline',type=Path)
    args = parser.parse_args()
    result = audit(args.run.resolve(), baseline=args.baseline)
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('all_checks_passed','checks','model_calls','cards','discarded_cards')},ensure_ascii=False))
    raise SystemExit(0 if result['all_checks_passed'] else 1)
