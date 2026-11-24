import asyncio
import json

import pytest
from backend.env import ModelResponse
from novelty_agent_framework.agents import SearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask
from novelty_agent_framework.schemas.planner_v1 import SearchPlanRoutes, render_expression


class Client:
    def __init__(self, *responses):
        self.responses = iter(responses)
        self.calls = []

    def complete(self, messages, *, options):
        self.calls.append((messages, options.response_format["json_schema"]["name"]))
        return ModelResponse(content=json.dumps(next(self.responses)))


def inputs():
    return (
        NoveltyPoint(point_id="point", claim="An assistive cart giving spoken directions"),
        ResearchTask(task_id="search", novelty_point_id="point", task_type="literature_search",
                     language="en", description=""),
    )


def draft():
    return {"routes": [
        {"purpose": "Locate navigation aids", "concepts": [["assistive cart", "walking aid"], ["navigation"]],
         "verify_on_read": "Does the aid communicate route instructions to its user?"},
        {"purpose": "Find speech guidance mechanisms", "concepts": [["spoken guidance"]],
         "verify_on_read": "Check how spatial information determines the spoken cue."},
        {"purpose": "Find early travel aids", "concepts": [["electronic travel aid"]],
         "verify_on_read": "Check the feedback provided to a traveler."},
    ]}


def test_routes_compile_independently_and_keep_reading_criteria():
    client = Client(draft())
    planner = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=1)
    plan = planner.plan(*inputs())
    assert isinstance(plan, SearchPlanRoutes)
    assert [stage for _, stage in client.calls] == ["planner_routes"]
    assert [render_expression(s.expression) for s in plan.strategies] == [
        '(("assistive cart" OR "walking aid") AND "navigation")', '"spoken guidance"', '"electronic travel aid"'
    ]
    assert [s.verify_on_read for s in plan.strategies] == [r["verify_on_read"] for r in draft()["routes"]]


def test_route_retry_rejects_equivalent_queries_even_if_reordered():
    duplicate = draft()
    duplicate["routes"][2]["concepts"] = [["Navigation"], ["Walking  AID", "assistive cart"]]
    client = Client(duplicate, draft())
    planner = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=2)
    plan = asyncio.run(planner.aplan(*inputs()))
    assert len(plan.strategies) == 3
    assert "distinct expression" in client.calls[1][0][-1].content


def test_routes_reserve_one_stage_after_translation():
    client = Client({"translations": {"claim": "A talking cart"}}, draft())
    planner = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=2)
    point, task = inputs()
    planner.plan(point.model_copy(update={"claim": "会说话的小车"}), task)
    assert [stage for _, stage in client.calls] == ["planner_translate", "planner_routes"]
    assert "A talking cart" in client.calls[-1][0][-1].content


def test_repeated_terms_have_a_bounded_failure():
    invalid = draft()
    invalid["routes"][0]["concepts"] = [["cart"], ["CART"]]
    planner = SearchPlannerAgent(Client(invalid), strategy_mode="independent_routes", max_attempts=1)
    with pytest.raises(SearchPlannerExhaustedError) as exc:
        planner.plan(*inputs())
    assert exc.value.terminal_reason == "attempt_limit"
    assert "distinct search term" in exc.value.last_error
