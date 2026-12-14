"""Exercise the real workflow with competing sync planners and async researchers."""
import asyncio
from collections import Counter
from dataclasses import replace
import json
from threading import Event, get_ident

import pytest

from novelty_agent_framework.agents import DemoCoordinator, DemoSearchPlanner, SearchPlannerExhaustedError
from novelty_agent_framework.schemas.failures import FailureCode
from test_workflow import RecordingTaskResearcher, RecordingValidator, build_workflow, make_paper


@pytest.mark.parametrize("limit,slow,failed", [(1, None, None), (2, "NP-1", "NP-3"),
                                               (3, "NP-2", "NP-1"), (3, "NP-3", None)])
def test_task_pipeline_interleaving(tmp_path, monkeypatch, limit, slow, failed):
    monkeypatch.chdir(tmp_path)
    release = Event()
    owner = get_ident()
    points = {"NP-1", "NP-2", "NP-3"}
    expected = points - {failed}
    planned, finished, validated = [], [], []

    class Coordinator(DemoCoordinator):
        def plan(self, *args, **kwargs):
            brief = super().plan(*args, **kwargs)
            return brief.model_copy(update={"research_tasks": [
                task.model_copy(update={"task_id": "T-1"})
                for task in brief.research_tasks[::2]
            ]})

    class Planner:
        strategy_mode = "fb4"

        def plan(self, point, task):
            assert get_ident() != owner
            if point.point_id == slow:
                assert release.wait(timeout=5)
            planned.append(point.point_id)
            if point.point_id == failed:
                raise SearchPlannerExhaustedError(
                    novelty_point_id=failed, task_id=task.task_id, attempts=1, last_error="bad draft",
                    failure_category="draft_validation", code=FailureCode.MODEL_SCHEMA_INVALID)
            return DemoSearchPlanner().plan(point, task)

    class Researcher(RecordingTaskResearcher):
        async def ainvoke(self, request):
            point = request.novelty_point.point_id
            assert point == request.search_plan.novelty_point_id == request.research_task.novelty_point_id
            assert request.search_plan.task_id == request.research_task.task_id == "T-1"
            result = await super().ainvoke(request)
            finished.append(point)
            release.set()
            return result

    class Validator(RecordingValidator):
        def validate(self, cards, *, tasks, **context):
            validated.append((Counter(planned), Counter(finished)))
            return super().validate(cards, tasks=tasks, **context)

    researcher = Researcher()
    workflow, _ = build_workflow(planner=Planner(), researcher=researcher,
                                 validator=Validator(researcher), max_rounds=1, max_concurrency=limit)
    workflow.services = replace(workflow.services, coordinator=Coordinator())
    result = asyncio.run(asyncio.wait_for(workflow.arun(make_paper(claims=3)), timeout=20))
    assert validated == [(Counter(points), Counter(expected))]
    assert Counter(finished) == Counter(expected)
    assert researcher.max_active <= limit
    if slow:
        assert finished[0] != slow
    assert {card.novelty_point_id for card in result.evidence_cards} == expected
    root = tmp_path / "outputs/paper-test"
    for point in points:
        saved = json.loads((root / "research-runs" / point / "T-1/attempt-1.json").read_text())
        assert saved["novelty_point_id"] == point
        assert saved["status"] == ("failed" if point == failed else "completed")
    for path in workflow.last_rendered_report_paths.values():
        text = (tmp_path / path).read_text()
        assert ("本任务未执行检索" in text) == bool(failed)
