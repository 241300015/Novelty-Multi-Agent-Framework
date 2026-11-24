import asyncio
from copy import deepcopy
import json

import pytest
from backend.env import ModelResponse
from novelty_agent_framework.agents import SearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask
from novelty_agent_framework.schemas.plan_reader import bind_plan
from novelty_agent_framework.schemas.planner_v1 import SearchPlanRoutes, render_expression
from test_search_planner import StubModelClient, valid_draft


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


def follow_up_task(task_type, trigger):
    _, task = inputs()
    context = {
        "decision": {"trigger_codes": [trigger], "reason": "Trace how the acoustic cue is generated",
                     "missing_feature_ids": ["F1"], "coordinator_guidance_ids": ["internal-handle"]},
        "count_gaps": [{"required_card_count": 3, "valid_card_count": 1}],
        "previous_attempts": [{"language": "en", "status": "completed", "produced_card_count": 0,
                               "searches": [{"source_id": "arxiv", "query": "cart navigation",
                                             "status": "succeeded", "candidate_count": 0}]}],
    }
    return task.model_copy(update={"task_id": "follow-up", "task_type": task_type, "attempt": 2,
                                   "description": "Find the acoustic cue generation mechanism.",
                                   "supplement_context": context})


@pytest.mark.parametrize(("task_type", "trigger"), [
    ("research_gap", "evidence.missing"),
    ("feature_supplement", "review.missing_features"),
    ("replan_query", "coverage.no_match"),
])
def test_follow_up_routes_bind_the_assigned_gap_and_search_history(task_type, trigger):
    point, _ = inputs()
    task = follow_up_task(task_type, trigger)
    client = Client(draft())
    planner = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=1)

    plan = asyncio.run(planner.aplan(point, task))

    assert bind_plan(plan.model_dump(mode="json"), task) == plan
    assert plan.task_id == task.task_id
    assert [stage for _, stage in client.calls] == ["planner_routes"]
    prompt = client.calls[0][0][1].content
    payload = json.loads(prompt.split("Research input:\n")[1].split("\n\nOutput schema:")[0])
    assert payload["task"]["description"] == task.description
    assert payload["follow_up"]["decision"]["trigger_codes"] == [trigger]
    assert payload["follow_up"]["decision"]["missing_feature_ids"] == ["F1"]
    assert payload["follow_up"]["previous_attempts"][0]["searches"] == task.supplement_context["previous_attempts"][0]["searches"]
    assert payload["follow_up"]["count_gaps"] == [{"required_card_count": 3, "valid_card_count": 1}]
    assert "internal-handle" not in prompt
    assert all(route.purpose and route.verify_on_read for route in plan.strategies)


def test_english_follow_up_translates_gap_prose_together_with_task_without_changing_observations():
    point, _ = inputs()
    task = follow_up_task("feature_supplement", "review.missing_features")
    task.description = "核对提示音的产生过程。"
    task.supplement_context["decision"]["missing_aspects"] = ["提示音的来源"]
    original = deepcopy(task.supplement_context)
    client = Client({"translations": {"description": "Check how the cue is generated.",
                                      "follow_up_0": "Source of the sound cue."}}, draft())
    planner = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=2)

    plan = planner.plan(point, task)

    assert isinstance(plan, SearchPlanRoutes)
    assert [stage for _, stage in client.calls] == ["planner_translate", "planner_routes"]
    prompt = client.calls[1][0][1].content
    assert "Source of the sound cue." in prompt and "cart navigation" in prompt
    assert "提示音" not in prompt
    assert task.supplement_context == original


def test_historical_language_supplement_keeps_legacy_plan_shape_in_route_mode():
    point, task = inputs()
    task = task.model_copy(update={"task_type": "language_supplement"})
    output = valid_draft(task)
    output["strategies"] = [{"level": "medium"}]
    client = StubModelClient(json.dumps(output))
    plan = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=1).plan(point, task)
    assert [strategy.level for strategy in plan.strategies] == ["medium"]
    assert bind_plan(plan.model_dump(mode="json"), task) == plan


@pytest.mark.parametrize(("attempts", "expected"), [
    (None, []),
    ([None, "unstructured", {"status": "partial", "searches": None},
      {"searches": [False, {"query": "acoustic navigation", "candidate_count": "unavailable"}]}],
     [{"status": "partial", "searches": []}, {"searches": [{"query": "acoustic navigation"}]}]),
])
def test_follow_up_accepts_sparse_legacy_inline_history(attempts, expected):
    point, base = inputs()
    context = {"decision": None, "previous_attempts": attempts, "count_gaps": None,
               "legacy_raw_context": "Original archived note"}
    task = ResearchTask.model_validate({
        **base.model_dump(), "task_type": "replan_query",
        "description": "Find acoustic guidance.\n补检系统上下文：" + json.dumps(context),
    })
    client = Client(draft())
    plan = SearchPlannerAgent(client, strategy_mode="independent_routes", max_attempts=1).plan(point, task)

    assert bind_plan(plan, task) == plan
    prompt = client.calls[0][0][1].content
    payload = json.loads(prompt.split("Research input:\n")[1].split("\n\nOutput schema:")[0])
    assert payload["follow_up"] == {"decision": {}, "count_gaps": [], "previous_attempts": expected,
                                    "legacy_raw_context": context["legacy_raw_context"]}
    assert task.supplement_context == context
