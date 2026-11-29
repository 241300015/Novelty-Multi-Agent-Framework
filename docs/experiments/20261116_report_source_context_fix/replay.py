"""Offline render of frozen real-run inputs; never overwrite the original run."""
from pathlib import Path
import hashlib
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / 'backend/src'), str(ROOT)]
from novelty_agent_framework.schemas import ResearchTask
from novelty_agent_framework.report_inputs import load_verified_report_inputs
from novelty_agent_framework.tools.renderer import render_report


def main():
    source = ROOT / 'outputs/reviewer-downstream-validation-20261116/full-runs/0002'
    workspace = source / 'MF2033k6lC'
    destination = ROOT / 'outputs/report-source-context-fix-20261116/replay'
    index, verified = load_verified_report_inputs(workspace)
    inputs = [workspace / path for path in verified]
    inputs += [workspace / 'report-inputs.json', *sorted((workspace/'report').glob('*.md'))]
    digest = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
    before = {str(p.relative_to(ROOT)): digest(p) for p in inputs}
    checks = {}
    outputs = {}
    for template in ('default', 'concise'):
        path = render_report(paper_name='MF2033k6lC', output_root=source,
                             expected_run_id=index['run_id'], template_name=template,
                             save_path=destination / f'MF2033k6lC-{template}.md')
        text = path.read_text()
        search = text.split('文献检索来源', 1)[1].split('###', 1)[0]
        metadata = text.split('元数据核验来源', 1)[1].split('##', 1)[0]
        checks[f'{template}_search_scope'] = 'arXiv' in search and all(
            name not in search for name in ('Crossref', 'DataCite', 'Springer'))
        checks[f'{template}_metadata_scope'] = all(name in metadata for name in ('Crossref', 'DataCite'))
        checks[f'{template}_no_internal_context'] = all(token not in text for token in (
            '补检系统上下文：', '"count_gaps"', '"previous_attempts"', '"planning_origin"'))
        outputs[template] = {'path': str(path.relative_to(ROOT)), 'sha256': digest(path)}
    plans = json.loads(verified['retrieval-plans.json'])
    old_tasks = [task for plan in plans['novelty_point_plans'] for task in plan['research_tasks']
                 if '\n补检系统上下文：' in task.get('description', '')]
    tasks = [ResearchTask.model_validate(task) for task in old_tasks]
    checks['legacy_tasks_recover_complete_context'] = bool(tasks) and all(
        task.supplement_context == json.loads(old['description'].split('\n补检系统上下文：', 1)[1])
        for task, old in zip(tasks, old_tasks))
    checks['source_artifacts_and_original_reports_unchanged'] = all(
        digest(ROOT/path) == value for path, value in before.items())
    result = {'source_run': str(source.relative_to(ROOT)), 'model_calls': 0,
              'checks': checks, 'all_checks_passed': all(checks.values()),
              'legacy_tasks_read': len(tasks), 'source_sha256': before, 'outputs': outputs}
    (Path(__file__).parent/'replay-result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({k:result[k] for k in ('all_checks_passed','checks','legacy_tasks_read')}, ensure_ascii=False))
    return 0 if result['all_checks_passed'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
