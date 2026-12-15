"""Offline Nova graph failure/replay probe. Run from the repository root."""
import asyncio
import json
import sys
from collections import Counter
from contextlib import chdir
from importlib.metadata import version
from pathlib import Path
from tempfile import TemporaryDirectory

from langgraph.checkpoint.memory import InMemorySaver
from novelty_agent_framework.core import RuntimeDebugConfig
from novelty_agent_framework.core.runtime_artifacts import current_runtime_artifacts

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from test_workflow import RecordingPlanner, RecordingTaskResearcher, build_workflow, make_paper


class AfterWrite(Exception):
    """Simulate a failure after the research result is saved but before graph return."""


async def trial(mode):
    planner = RecordingPlanner()
    researcher = RecordingTaskResearcher(first_round_empty=True,
                                         fail_task="T-2" if mode == "caught" else None)
    workflow, _ = build_workflow(
        researcher=researcher, planner=planner, max_rounds=1, max_concurrency=1,
        runtime_debug=RuntimeDebugConfig(trace_mode=True),
    )
    root = Path("outputs/paper-test")
    original = workflow._run_research_task
    attempts, run_ids, charges = [], [], []
    first_run_files = []
    crash = mode in ("restart", "resume")

    async def intercept(state):
        nonlocal crash
        key = state["current_task"].task_id
        manager = current_runtime_artifacts()
        # A synthetic physical operation, independent of the fixture's dummy answer.
        manager.reserve_provider_request(provider="stub", operation="read")
        charges.append(key)
        saved = await original(state)
        result = saved["task_research_results"][0]
        attempts.append([key, result.status.value])
        if crash and key == "T-2":
            crash = False
            first_run_files.extend(sorted(str(p.relative_to(root)) for p in
                                          root.glob("research-runs/*/*/attempt-1.json")))
            assert len(first_run_files) == 2
            raise AfterWrite()
        return saved

    workflow._run_research_task = intercept
    graph = workflow.graph
    if mode == "resume":
        graph = graph.builder.compile(checkpointer=InMemorySaver())

    class Adapter:
        async def ainvoke(self, initial, config):
            run_ids.append(initial["run_id"])
            if mode != "resume":
                return await graph.ainvoke(initial, config=config)
            options = dict(config, configurable={"thread_id": initial["run_id"]})
            try:
                return await graph.ainvoke(initial, config=options)
            except AfterWrite:
                # This is still inside the same arun, so run-level dependencies survive.
                return await graph.ainvoke(None, config=options)

    workflow.graph = Adapter()
    try:
        result = await workflow.arun(make_paper())
    except AfterWrite:
        assert mode == "restart"
        result = await workflow.arun(make_paper())
    assert len(workflow.last_rendered_report_paths) == 2
    assert all(Path(p).is_file() for p in workflow.last_rendered_report_paths.values())
    plans = Counter(t.task_id for _, t in planner.calls)
    assert plans == Counter(charges) == Counter(r.research_task.task_id for r in researcher.calls)
    assert plans == {"T-1": 1 + int(mode == "restart"),
                     "T-2": 1 + int(mode in ("restart", "resume"))}
    assert len(set(run_ids)) == 1 + int(mode == "restart")
    assert [key for key, status in attempts if status == "failed"] == (
        ["T-2"] if mode == "caught" else [])
    print(json.dumps(dict(mode=mode, runs=len(run_ids), plans=dict(plans), attempts=attempts,
                          writes_before_fault=len(first_run_files),
                          attempt_files=len(list(root.glob("research-runs/*/*/attempt-1.json"))),
                          rendered=len(workflow.last_rendered_report_paths),
                          issues=[i.code for i in result.issues]), sort_keys=True))


if __name__ == "__main__":
    print("langgraph", version("langgraph"), "checkpoint", version("langgraph-checkpoint"))
    for scenario in ("plain", "caught", "restart", "resume"):
        with TemporaryDirectory() as td, chdir(td):
            asyncio.run(trial(scenario))
