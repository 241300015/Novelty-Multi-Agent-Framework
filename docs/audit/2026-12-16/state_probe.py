"""Ablate individual graph updates at instance boundaries without editing production."""
import argparse
import asyncio
import json
import sys
import time
from collections import Counter
from contextlib import chdir
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from novelty_agent_framework.core import RuntimeDebugConfig

sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tests"))
from test_workflow import RecordingPlanner, RecordingTaskResearcher, build_workflow, make_paper


async def trial(scenario, drop="", compact=True):
    planner = RecordingPlanner()
    researcher = RecordingTaskResearcher(first_round_empty=True)
    wf, _ = build_workflow(
        researcher, planner=planner, max_rounds=2, max_concurrency=1,
        runtime_debug=RuntimeDebugConfig(trace_mode=compact, archive_root=Path("archive"),
                                         max_model_calls=2 if scenario == "reserve" else 600),
    )
    seen = Counter()
    if drop:
        dispatch = wf._dispatch_planning_tasks
        plan = wf._plan_research_task
        supplement = wf._plan_supplement

        def trim(mapping):
            if drop in mapping:
                entry = mapping.pop(drop)
                if drop == "recovery_search_plans":
                    assert entry == {}
                else:
                    assert len(entry) == 1
                seen[drop] += 1
            return mapping

        async def sends(state):
            actions = await dispatch(state)
            if isinstance(actions, list):
                for action in actions:
                    trim(action.arg)
            return actions

        async def filtered_plan(state):
            return trim(await plan(state))

        async def filtered_supplement(state):
            return trim(await supplement(state))

        wf._dispatch_planning_tasks = sends
        wf._plan_research_task = filtered_plan
        wf._plan_supplement = filtered_supplement
        wf.graph = wf._build_graph()

    before = time.perf_counter()
    result = await wf.arun(make_paper())
    elapsed = time.perf_counter() - before
    root = Path("outputs/paper-test")
    tasks = [(str(p.relative_to(root)), json.loads(p.read_text())["status"])
             for p in sorted(root.glob("research-runs/*/*/attempt-*.json"))]
    def size(directory):
        files = [p for p in directory.rglob("*") if p.is_file()]
        return [len(files), sum(p.stat().st_size for p in files)]

    summary = dict(rounds=result.rounds, plans=[t.task_id for _, t in planner.calls],
                   research=[r.research_task.task_id for r in researcher.calls],
                   tasks=tasks, cards=[c.card_id for c in result.evidence_cards],
                   actions=[d.action.value for d in result.recovery_decisions],
                   issues=[i.code for i in result.issues],
                   failures=[e.code.value for e in result.failure_events],
                   limitations=result.report.limitations, reports=sorted(wf.last_rendered_report_paths))
    assert len(summary["reports"]) == 2
    if scenario == "reserve":
        assert not planner.calls and len(tasks) == 2 and all(s == "failed" for _, s in tasks)
    else:
        assert result.rounds == 2 and len(tasks) == 4 and result.evidence_cards
    return summary, seen[drop], (elapsed, *size(root / "runtime"), *size(Path("archive")))


def sample(*args, **kwargs):
    with TemporaryDirectory() as td, chdir(td):
        return asyncio.run(trial(*args, **kwargs))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--pairs", type=int, default=0)
    n = parser.parse_args().pairs
    for scenario, field in (("reserve", "budget_stopped_planning_tasks"),
                            ("supplement", "recovery_search_plans")):
        base, _, _ = sample(scenario)
        edited, skipped, _ = sample(scenario, field)
        print(scenario, field, "dropped", skipped, "compared", sorted(base),
              "differ", [k for k in base if base[k] != edited[k]])
        assert skipped > 0 and edited == base
    if n:
        rows = {True: [], False: []}
        for i in range(-2, n):
            for mode in ((True, False) if i % 2 else (False, True)):
                result, _, metrics = sample("supplement", compact=mode)
                assert base == result
                if i >= 0:
                    rows[mode].append(metrics)
        for mode, observations in rows.items():
            print("compact", mode, "n", n, "medians: seconds, runtime files/bytes, archive files/bytes",
                  [round(median(col), 5) for col in zip(*observations)])
        deltas = [legacy[0] - compact[0] for legacy, compact in zip(rows[False], rows[True])]
        print("legacy minus compact seconds", round(median(deltas), 5),
              "positive pairs", sum(d > 0 for d in deltas))
