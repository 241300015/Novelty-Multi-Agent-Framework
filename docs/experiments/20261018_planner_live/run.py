"""Real provider calls through production Planner; explicitly labeled fault injection.

Run from repository root with PYTHONPATH=backend/src:. and --label UNIQUE.
Every injected draft starts from a real provider response; every repair calls
the real provider again. Synthetic mutations are saved separately from raw calls.
No database retrieval or Researcher/Reviewer model calls are performed here.
"""
from __future__ import annotations

import argparse
import asyncio
from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import subprocess
import time
from urllib.parse import urlsplit

from backend.env import PromptLibrary
from backend.env.context_admission import diagnostic_endpoint
from novelty_agent_framework.config import build_model_registry, load_application_config
from novelty_agent_framework.config.factory import build_search_planner
from novelty_agent_framework.config.loader import legacy_shape
from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CASES = {
    'natural_en': ('graph', 'en', 'literature_search', None),
    'natural_zh': ('music', 'zh', 'literature_search', None),
    'supplement': ('graph', 'en', 'feature_supplement', None),
    'schema': ('graph', 'en', 'literature_search', 'importance'),
    'exclude': ('music', 'en', 'literature_search', 'exclude'),
    'reference': ('graph', 'en', 'literature_search', 'reference'),
    'json': ('music', 'en', 'literature_search', 'json'),
    'terminal_scope': ('graph', 'en', 'literature_search', 'terminal_scope'),
}


def save(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2, default=str) + '\n', encoding='utf-8')


class FaultProbe:
    def __init__(self, client, fault, folder):
        self.client, self.fault, self.folder = client, fault, folder
        self.calls, self.mutations = 0, []

    async def acomplete(self, messages, *, options=None):
        self.calls += 1
        response = await self.client.acomplete(messages, options=options)
        save(self.folder / f'provider-response-{self.calls}.json', {
            'content': response.content, 'raw': response.raw, 'usage': response.usage,
        })
        if not self.fault:
            return response
        content = response.content
        try:
            value = json.loads(content)
            if self.calls == 1:
                draft = value.get('search_plan', value)
                if self.fault in {'importance', 'terminal_scope'}:
                    draft['concepts'][0]['importance'] = 9
                elif self.fault == 'exclude':
                    draft['concepts'][0]['exclude'] = [draft['concepts'][0]['terms'][0]]
                elif self.fault == 'reference':
                    draft['strategies'][0]['focus_concepts'] = ['C999']
                content = json.dumps(value, ensure_ascii=False)
                if self.fault == 'json':
                    content += '\nBROKEN_JSON_TRAILER'
            elif self.calls == 2 and self.fault == 'terminal_scope':
                value['draft']['concepts'][0]['terms'] = ['unauthorized replacement phrase']
                content = json.dumps(value, ensure_ascii=False)
        except (TypeError, ValueError, KeyError, IndexError):
            # Preserve a naturally bad response; do not fabricate a valid seed.
            return response
        if content != response.content:
            mutation = {'call': self.calls, 'fault': self.fault, 'provider_response_id': response.raw.get('id'),
                        'before': response.content, 'after': content, 'synthetic': True}
            self.mutations.append(mutation)
            save(self.folder / 'injected-faults.json', self.mutations)
        return replace(response, content=content)


async def one(name, config, registry, root, semaphore):
    async with semaphore:
        folder = root / name
        folder.mkdir()
        topic, language, task_type, fault = CASES[name]
        source = json.loads((HERE / 'inputs.json').read_text())[topic]
        point = NoveltyPoint.model_validate(source['point'])
        task = ResearchTask(task_id=f'T-live-{name}', novelty_point_id=point.point_id,
                            language=language, task_type=task_type,
                            attempt=2 if task_type != 'literature_search' else 1,
                            description='Find prior reference work covering the technical mechanism in this novelty point.')
        planner = build_search_planner(legacy_shape(config), registry,
                                      PromptLibrary(ROOT / 'backend/src/novelty_agent_framework/prompts'))
        probe = FaultProbe(planner._client(), fault, folder)
        planner.model_client = probe
        save(folder / 'input.json', {'source': source['source'], 'point': point.model_dump(), 'task': task.model_dump(),
                                    'model_options': asdict(planner.model_options), 'limits': asdict(planner.semantic_limits),
                                    'fault': fault, 'scope': 'Planner only; no retrieval/research/review'})
        manager = RuntimeArtifactManager(name, config=RuntimeDebugConfig(
            output_root=folder, archive_root=Path('/tmp/planner-live-archives') / root.name,
            max_model_calls=3))
        started = time.perf_counter()
        row = {'case': name, 'topic': topic, 'fault_injection': fault, 'passed': False}
        manager.activate()
        stage = manager.start_stage('plan_research_task', {'current_point': point, 'current_task': task})
        error = None
        try:
            plan = await asyncio.wait_for(planner.aplan(point, task), timeout=400)
            assert (plan.task_id, plan.novelty_point_id) == (task.task_id, point.point_id)
            assert [c.concept_id for c in plan.concepts] == [f'C{i+1}' for i in range(len(plan.concepts))]
            manager.finish_stage(stage, {'search_plans': [plan]})
            save(folder / 'plan.json', plan.model_dump(mode='json'))
            row.update(status='SUCCESS', passed=(name != 'terminal_scope'))
        except Exception as exc:
            error = exc
            manager.fail_stage(stage, exc)
            row.update(status='FAILED', code=getattr(exc, 'code', None), error=str(exc),
                       audit=getattr(exc, 'audit', None))
            row['passed'] = (name == 'terminal_scope' and str(getattr(exc, 'code', '')) == 'planner.repair.scope_violation')
        finally:
            manager.finish_run('FAILED' if error else 'SUCCESS', error=error)
            manager.deactivate()
        calls = [json.loads(p.read_text()) for p in sorted((manager.run_dir / 'llm_calls').glob('*.json'))]
        events = [json.loads(p.read_text()) for p in sorted((manager.run_dir / 'planner_events').glob('*.json'))]
        row.update(seconds=round(time.perf_counter()-started, 3), model_requests=probe.calls,
                   actual_provider_responses=len(list(folder.glob('provider-response-*.json'))),
                   mutation_count=len(probe.mutations), runtime_dir=str(manager.run_dir.relative_to(root)),
                   response_ids=[c.get('request_id') for c in calls],
                   prompt_tokens=sum((c.get('provider_usage') or {}).get('prompt_tokens', 0) for c in calls),
                   completion_tokens=sum((c.get('provider_usage') or {}).get('completion_tokens', 0) for c in calls),
                   planner_steps=[e['step'] for e in events])
        if fault and not probe.mutations:
            row['passed'] = False
            row['not_exercised'] = 'No valid real response was available for the intended injection'
        if fault and name != 'terminal_scope' and 'repair_revalidated' not in row['planner_steps']:
            row['passed'] = False
        save(folder / 'result.json', row)
        print(json.dumps({k: row.get(k) for k in ('case','status','passed','code','model_requests','seconds')}, ensure_ascii=False), flush=True)
        return row


async def main(args):
    root = HERE / args.label
    root.mkdir(exist_ok=False)
    config = load_application_config()
    if args.alias:
        config.search_planner.model.alias = args.alias
    registry = build_model_registry(config)
    profile = registry.client_for(config.search_planner.model.alias).profile
    if urlsplit(profile.base_url).hostname not in {'127.0.0.1', 'localhost', '::1'}:
        raise ValueError('This experiment only permits a local model endpoint')
    selected = args.cases or list(CASES)
    metadata = {'git_head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], text=True).strip(),
                'model_alias': profile.alias, 'model': profile.model, 'endpoint': diagnostic_endpoint(profile.base_url),
                'cases': selected, 'concurrency': 2, 'max_requests': len(selected)*3,
                'inputs_sha256': hashlib.sha256((HERE/'inputs.json').read_bytes()).hexdigest(),
                'qualification': 'Fixed-task live Planner test; injected cases are not natural model error-rate measurements.'}
    save(root / 'metadata.json', metadata)
    print(json.dumps(metadata, ensure_ascii=False), flush=True)
    semaphore = asyncio.Semaphore(2)
    rows = await asyncio.gather(*(one(name, config, registry, root, semaphore) for name in selected))
    summary = {**metadata, 'results': rows, 'passed': sum(r['passed'] for r in rows), 'total': len(rows)}
    save(root / 'summary.json', summary)
    print(json.dumps({'passed':summary['passed'], 'total':summary['total']}, ensure_ascii=False), flush=True)
    return 0 if summary['passed'] == summary['total'] else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--label', required=True)
    parser.add_argument('--alias', default='local-qwen2.5-7b')
    parser.add_argument('--cases', nargs='+', choices=CASES)
    raise SystemExit(asyncio.run(main(parser.parse_args())))
