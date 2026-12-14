"""Workflow-level handling of malformed single-call FB4 drafts."""
import json

import pytest

from novelty_agent_framework.agents.independent_search_planner import FB4SearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.workflows.novelty import WorkflowExecutionError
from test_independent_search_routes import PlannerClient, route_payload
from test_workflow import build_workflow, make_paper


class Planner:
    strategy_mode = "fb4"

    def __init__(self, bad, *, fail_all=False):
        self.bad = bad
        self.fail_all = fail_all

    async def aplan(self, point, task):
        bad = self.fail_all or (point.point_id, task.task_id) == ("NP-1", "T-1")
        client = PlannerClient(self.bad if bad else json.dumps(route_payload()))
        return await FB4SearchPlannerAgent(client, prompt_name="search_planner/routes").aplan(point, task)


@pytest.mark.parametrize("bad, code", [
    ("broken", FailureCode.MODEL_JSON_INVALID),
    ('{"routes":[]}', FailureCode.MODEL_SCHEMA_INVALID),
])
def test_partial_plan_failure_is_visible_and_only_valid_tasks_run(tmp_path, monkeypatch, bad, code):
    monkeypatch.chdir(tmp_path)
    workflow, researcher = build_workflow(planner=Planner(bad), max_rounds=1, max_concurrency=2)
    result = workflow.run(make_paper())
    assert [call.research_task.task_id for call in researcher.calls] == ["T-2"]
    assert any(e.code == code and e.scope.task_id == "T-1" for e in result.failure_events)
    assert any("NP-1 / T-1" in msg and "未执行检索" in msg for msg in result.report.limitations)
    record = json.loads((tmp_path / "outputs/paper-test/research-runs/NP-1/T-1/attempt-1.json").read_text())
    assert record["status"] == "failed"
    assert not record["search_executions"]


def test_no_valid_initial_plan_still_stops(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    workflow, researcher = build_workflow(planner=Planner("broken", fail_all=True), max_rounds=1)
    with pytest.raises(WorkflowExecutionError, match="没有可执行"):
        workflow.run(make_paper())
    assert not researcher.calls


def test_transport_failure_is_not_a_draft_failure(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    workflow, _ = build_workflow(planner=Planner(TimeoutError()), max_rounds=1)
    with pytest.raises(SearchPlannerExhaustedError):
        workflow.run(make_paper())


def test_same_task_id_in_another_point_is_still_dispatched(tmp_path, monkeypatch):
    from dataclasses import replace
    from novelty_agent_framework.agents import DemoCoordinator

    class SameId(DemoCoordinator):
        def plan(self, *args, **kwargs):
            brief = super().plan(*args, **kwargs)
            return brief.model_copy(update={"research_tasks": [
                t.model_copy(update={"task_id": "T-1"}) for t in brief.research_tasks[::2]
            ]})

    monkeypatch.chdir(tmp_path)
    workflow, researcher = build_workflow(planner=Planner("broken"), max_rounds=1)
    workflow.services = replace(workflow.services, coordinator=SameId())
    workflow.run(make_paper(claims=2))
    assert [(c.novelty_point.point_id, c.research_task.task_id)
            for c in researcher.calls] == [("NP-2", "T-1")]


def test_one_bad_draft_out_of_six_runs_five_searches(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    workflow, researcher = build_workflow(planner=Planner("broken"), max_rounds=1)
    workflow.run(make_paper(claims=3))
    assert len(researcher.calls) == 5
    assert all((c.novelty_point.point_id, c.research_task.task_id) != ("NP-1", "T-1")
               for c in researcher.calls)
