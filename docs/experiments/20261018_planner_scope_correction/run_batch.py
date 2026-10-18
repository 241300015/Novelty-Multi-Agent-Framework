"""Live planning fan-out and production dispatch gate; no research is executed.

Archived points are the test inputs. The graph uses production Coordinator.plan,
planning nodes and dispatch gate. The failing case corrupts a real initial draft
and a real repair response, explicitly testing fail-closed control, not natural
model failure frequency. The success case admits two planned research requests.
"""
import argparse
import asyncio
import json
import subprocess
import time
from pathlib import Path
from urllib.parse import urlsplit

from langgraph.graph import END, START, StateGraph
from backend.env import PromptLibrary
from novelty_agent_framework.agents import NoveltyCoordinatorAgent
from novelty_agent_framework.config import build_model_registry, load_application_config
from novelty_agent_framework.config.factory import build_search_planner
from novelty_agent_framework.config.loader import legacy_shape
from novelty_agent_framework.core import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.schemas import NoveltyPoint, PaperInput
from novelty_agent_framework.workflows import NoveltyWorkflow, NoveltyWorkflowConfig, NoveltyWorkflowServices
from novelty_agent_framework.workflows.state import NoveltyState
from run import HERE, ROOT, FaultProbe, save


async def main(args):
    root = HERE / args.label
    root.mkdir(exist_ok=False)
    config = load_application_config()
    config.search_planner.model.alias = 'local-qwen2.5-7b'
    registry = build_model_registry(config)
    assert urlsplit(registry.client_for('local-qwen2.5-7b').profile.base_url).hostname == '127.0.0.1'
    source = json.loads((HERE / 'inputs.json').read_text())
    points = [NoveltyPoint.model_validate(source[k]['point']).model_copy(update={'point_id':f'NP-{i+1}'})
              for i,k in enumerate(('graph','music'))]
    probes, intervals = {}, []
    active = peak = dispatch_count = 0

    class Planner:
        async def aplan(self, point, task):
            nonlocal active, peak
            folder = root / point.point_id
            folder.mkdir()
            agent = build_search_planner(legacy_shape(config), registry,
                                        PromptLibrary(ROOT / 'backend/src/novelty_agent_framework/prompts'))
            probe = FaultProbe(agent._client(), ('terminal_protocol' if args.fail else 'importance') if point.point_id == 'NP-1' else None, folder)
            probes[point.point_id] = probe
            agent.model_client = probe
            active += 1
            peak = max(active, peak)
            interval = {'point_id': point.point_id, 'started': time.perf_counter()}
            intervals.append(interval)
            try:
                plan = await agent.aplan(point, task)
                interval['status'] = 'SUCCESS'
                return plan
            except BaseException as exc:
                interval['status'] = type(exc).__name__
                raise
            finally:
                active -= 1
                interval['finished'] = time.perf_counter()

    class NoResearch:
        async def ainvoke(self, request):
            raise AssertionError('This experiment ends at the dispatch boundary')

    runtime_config = RuntimeDebugConfig(output_root=root, archive_root=Path('/tmp/planner-live-archives') / root.name,
                                       max_model_calls=6)
    workflow = NoveltyWorkflow(NoveltyWorkflowServices(
        coordinator=NoveltyCoordinatorAgent(research_languages=('en',)), search_planner=Planner(),
        task_researcher=NoResearch()),
        config=NoveltyWorkflowConfig(max_concurrency=2, max_rounds=1, runtime_debug=runtime_config), output_root=root)
    manager = RuntimeArtifactManager('live-batch', config=runtime_config)

    async def gate(state):
        nonlocal dispatch_count
        requests = await workflow._dispatch_research_tasks(state)
        assert isinstance(requests, list) and len(requests) == len(points)
        assert all(i.get('status') == 'SUCCESS' for i in intervals)
        dispatch_count += len(requests)
        return {}

    graph = StateGraph(NoveltyState)
    graph.add_node('plan', workflow._record_stage('plan', workflow._plan))
    graph.add_node('dispatch_planning_tasks', workflow._dispatch_node)
    graph.add_node('plan_research_task', workflow._record_stage('plan_research_task', workflow._plan_research_task))
    graph.add_node('dispatch_research_tasks', workflow._record_stage('dispatch_research_tasks', gate))
    graph.add_edge(START, 'plan')
    graph.add_edge('plan', 'dispatch_planning_tasks')
    graph.add_conditional_edges('dispatch_planning_tasks', workflow._dispatch_planning_tasks,
                               ['plan_research_task', 'dispatch_research_tasks'])
    graph.add_edge('plan_research_task', 'dispatch_research_tasks')
    graph.add_edge('dispatch_research_tasks', END)
    paper = PaperInput(paper_id='live-planner-batch', title='Two archived novelty points for Planner boundary validation',
                       abstract='Planner-only experiment; original paper points retained in inputs.json.',
                       full_text='\n'.join(p.claim for p in points))
    initial = {'paper':paper,'novelty_points':points,'issues':[],'search_plans':[], 'run_id':manager.run_id}
    save(root / 'input.json', {'paper':paper.model_dump(), 'points':[p.model_dump() for p in points],
                             'fail_injection':args.fail, 'git_head':subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()})
    error = None
    started = time.perf_counter()
    manager.activate()
    try:
        await asyncio.wait_for(graph.compile().ainvoke(initial, config={'max_concurrency':2}), 400)
    except Exception as exc:
        error = exc
    finally:
        manager.finish_run('FAILED' if error else 'SUCCESS', error=error)
        manager.deactivate()
    code = getattr(error, 'code', None)
    passed = ((dispatch_count == 0 and code == 'harness.decision.schema_invalid') if args.fail
              else error is None and dispatch_count == 2)
    result = {'passed':bool(passed and peak == 2 and probes['NP-1'].calls == 3), 'fault_injection':args.fail, 'code':code,
              'error':str(error) if error else None, 'dispatch_count':dispatch_count,
              'peak_planning_concurrency':peak, 'intervals':intervals,
              'model_requests':sum(p.calls for p in probes.values()),
              'seconds':round(time.perf_counter()-started,3),
              'scope':'Production planning graph and dispatch gate only; no Researcher/Reviewer calls'}
    save(root / 'summary.json', result)
    print(json.dumps({k:result[k] for k in ('passed','code','dispatch_count','peak_planning_concurrency','model_requests','seconds')}),flush=True)
    return 0 if result['passed'] else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--label', required=True)
    parser.add_argument('--fail', action='store_true')
    raise SystemExit(asyncio.run(main(parser.parse_args())))
