"""The native FB4 Planner and retrieval path, with deterministic provider responses."""
import json

import httpx
import pytest

from novelty_agent_framework.agents.independent_search_planner import (
    FB4SearchPlannerAgent, IndependentSearchPlannerAgent,
)
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.config.factory import build_search_planner
from novelty_agent_framework.config.loader import legacy_shape, load_application_config
from novelty_agent_framework.core.runtime_artifacts import ProviderPhysicalBudgetExceeded
from novelty_agent_framework.persistence import ReferenceStore, persist_retrieval_plans, persist_workflow_input
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import PaperInput, SearchPlan, StructuredSourceRetrievalRequest
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet, RouteDraftSet
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.springer import SpringerNatureQueryAdapter
from test_independent_search_routes import POINT, TASK, PlannerClient, route_payload


def fb4_payload():
    payload = route_payload()
    payload["routes"][0]["concepts"].append(["frequency filter"])
    return payload


def test_default_planner_binds_fb4_in_one_call_and_archived_plans_keep_a_behavior(tmp_path):
    config = load_application_config(environ={})
    planner = build_search_planner(legacy_shape(config), None, None)
    assert isinstance(planner, FB4SearchPlannerAgent)
    response = PlannerClient(json.dumps(fb4_payload()))
    planner.model_client = response
    plan = planner.plan(POINT, TASK)
    messages, _ = response.calls[0]
    assert len(response.calls) == 1 and "one to three concept groups" in messages[0].content
    assert "only if the broader query succeeds and returns candidates" in messages[0].content
    assert plan.retrieval_policy == "fb4"
    assert plan.strategies[0].expression == "C1 AND C2 AND C3"

    paper = PaperInput(paper_id="paper", title="Fixture", full_text="Fixture.")
    persist_workflow_input(paper, output_root=tmp_path, run_id="fb4-test")
    path = persist_retrieval_plans(paper, [TASK], search_plans=[plan], rounds=1,
                                   output_root=tmp_path, run_id="fb4-test")
    saved = json.loads(path.read_text())["novelty_point_plans"][0]["search_plans"][0]
    assert SearchPlan.model_validate(saved).retrieval_policy == "fb4"
    saved.pop("retrieval_policy")
    assert SearchPlan.model_validate(saved).retrieval_policy is None
    assert RouteDraftSet.model_validate(route_payload()).bind(TASK).retrieval_policy is None
    with pytest.raises(SearchPlannerExhaustedError):
        IndependentSearchPlannerAgent(response, prompt_name="search_planner/routes").plan(POINT, TASK)


@pytest.mark.parametrize("invalid", ["two_routes", "four_groups"])
def test_fb4_keeps_the_three_route_and_group_limits(invalid):
    payload = fb4_payload()
    if invalid == "two_routes":
        payload["routes"].pop()
    else:
        payload["routes"][0]["concepts"].append(["another group"])
    client = PlannerClient(json.dumps(payload))
    planner = FB4SearchPlannerAgent(client, prompt_name="search_planner/routes")
    with pytest.raises(SearchPlannerExhaustedError):
        planner.plan(POINT, TASK)
    assert len(client.calls) == 1


@pytest.mark.parametrize("source", ["arxiv", "springer"])
@pytest.mark.parametrize("outcome, budget, phases, skipped", [
    ("hits", 12, ["pair", "deepening", "single", "single"], None),
    ("empty", 3, ["pair", "single", "single"], "fb4_pair_no_hits"),
    ("timeout", 12, ["pair"], "fb4_pair_not_completed"),
    ("hits", 1, ["pair"], "retrieval_incomplete_budget"),
    ("physical_denial", 12, [], "fb4_pair_not_completed"),
    ("compile_failure", 12, ["single", "single"], "fb4_pair_not_completed"),
])
def test_fb4_refinement_respects_positive_receipts_and_budgets(
    tmp_path, source, outcome, budget, phases, skipped,
):
    calls = []

    class Provider:
        source_id = source

        def search(self, query, *, limit):
            assert limit == 8
            if outcome == "physical_denial":
                raise ProviderPhysicalBudgetExceeded("fixture")
            calls.append(query)
            if len(calls) == 1 and outcome == "timeout":
                raise httpx.ReadTimeout("fixture")
            if len(calls) == 1 and outcome == "empty":
                return []
            return [SearchHit(source_id=source, document_id=f"2010.{12000 + len(calls)}",
                              external_id=f"2010.{12000 + len(calls)}", title=f"Work {len(calls)}")]

    request = StructuredSourceRetrievalRequest(
        source_id=source, subject_paper_id="paper", run_id="fb4-test", novelty_point=POINT,
        research_task=TASK, search_plan=FB4RouteDraftSet.model_validate(fb4_payload()).bind(TASK),
    )
    adapter = ArxivQueryAdapter() if source == "arxiv" else SpringerNatureQueryAdapter()
    if outcome == "compile_failure":
        compile_plan = adapter.compile

        def reject_pair(plan):
            if plan.strategies[0].strategy_id.endswith("-fb4-pair"):
                return []
            return compile_plan(plan)

        adapter.compile = reject_pair
    tool = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id=source, query_adapter=adapter, search_tool=Provider()),
        reference_store=ReferenceStore(tmp_path), candidate_limit=20, per_query_limit=20,
        max_provider_requests=budget, full_text_limit=0,
    )
    result = tool.invoke(request)
    executions = result.search_executions
    dispatched = [row for row in executions if row.status.value != "not_run"]
    assert [row.parameters["fb4_stage"] for row in dispatched] == phases
    assert [row.query for row in dispatched] == calls
    if calls and phases[0] == "pair":
        assert "frequency filter" not in calls[0]
        assert dispatched[0].parameters["base_strategy"] == "S1"
    if skipped:
        deepening, = [row for row in executions if row.parameters["fb4_stage"] == "deepening"]
        assert deepening.parameters["not_run_reason"] == skipped
        assert deepening.status.value == "not_run"
        if skipped == "fb4_pair_no_hits":
            assert deepening.failure is None
            assert "retrieval_incomplete_budget" not in result.warnings
    else:
        assert "frequency filter" in calls[1]
        assert all(row.parameters["requests_budget"] == 6 for row in dispatched)
        assert [row.external_id for row in result.source_records] == [
            "2010.12001", "2010.12003", "2010.12004", "2010.12002",
        ]
    if outcome == "compile_failure":
        pair, = [row for row in executions if row.parameters["fb4_stage"] == "pair"]
        assert pair.failure.code == FailureCode.PLANNER_COMPILE_INVALID


def test_fb4_keeps_k8_with_cross_route_deduplication(tmp_path):
    calls = []
    sources = [
        ["shared", "a2", "a3", "a4", "a5"],
        ["a2", "strict2", "strict3"],
        ["shared", "b2", "b3", "b4", "b5"],
        ["strict-b"],
        ["c1", "c2", "c3", "c4"],
        ["strict-c"],
    ]
    payload = fb4_payload()
    payload["routes"][1]["concepts"].extend([["frequency shift"], ["variance"]])
    payload["routes"][2]["concepts"].extend([["detection"], ["validation"]])

    class Provider:
        source_id = "springer"

        def search(self, query, *, limit):
            ids = sources[len(calls)]
            calls.append(query)
            return [SearchHit(document_id=item, external_id=item, source_id="springer", title=item)
                    for item in ids]

    request = StructuredSourceRetrievalRequest(
        source_id="springer", subject_paper_id="paper", run_id="fb4-test", novelty_point=POINT,
        research_task=TASK, search_plan=FB4RouteDraftSet.model_validate(payload).bind(TASK),
    )
    tool = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="springer", query_adapter=SpringerNatureQueryAdapter(),
                               search_tool=Provider()),
        reference_store=ReferenceStore(tmp_path), candidate_limit=20, max_provider_requests=20,
        full_text_limit=0,
    )
    bundle = tool.invoke(request)
    assert [row.external_id for row in bundle.source_records] == [
        "shared", "c1", "a2", "b2", "c2", "a3", "b3", "c3",
    ]
    assert [row.parameters["fb4_stage"] for row in bundle.search_executions] == ["pair", "deepening"] * 3
    assert len(calls) == 6
    assert all(row.parameters["candidate_output_limit"] == 8 for row in bundle.search_executions)
    partial = [row for row in bundle.search_executions if row.status.value == "partial"]
    assert partial and all(row.parameters["candidate_selection_only"] for row in partial)


def test_fb4_advertised_schema_uses_the_same_nested_contract_in_one_call():
    config = load_application_config(environ={})
    planner = build_search_planner(legacy_shape(config), None, None)
    rows = fb4_payload()["routes"]
    slots = {row.pop("level"): row for row in rows}
    client = PlannerClient(json.dumps(slots))
    client.supports_structured_response = True
    planner.model_client = client
    plan = planner.plan(POINT, TASK)
    (_, options), = client.calls
    schema = options.response_format["json_schema"]["schema"]
    assert schema["required"] == [route.level for route in plan.strategies]
    assert set(schema["properties"]) == set(slots)
    expected = FB4RouteDraftSet.model_json_schema()["$defs"]["FB4RouteDraft"]["properties"]
    assert all(slot["properties"]["concepts"] == expected["concepts"] for slot in schema["properties"].values())
    with pytest.raises(ValueError):
        planner._bind_slots({**slots, "unexpected": {}})
    with pytest.raises(ValueError):
        planner._bind_slots({**slots, "direct_precedent": {"level": "similar_effect"}})


def test_fb4_preserves_shared_alternative_in_distinct_and_operands():
    payload = fb4_payload()
    groups = [["land cover", "deep learning"], ["remote sensing"],
              ["classification", "deep learning"]]
    payload["routes"][0]["concepts"] = groups
    client = PlannerClient(json.dumps(payload))
    plan = FB4SearchPlannerAgent(client, prompt_name="search_planner/routes").plan(POINT, TASK)
    assert len(client.calls) == 1
    assert [list(c.terms) for c in plan.concepts[:3]] == groups
    assert plan.strategies[0].expression == "C1 AND C2 AND C3"


@pytest.mark.parametrize("groups", [
    [["land cover", "Land  Cover"]],
    [["land cover", "CNN"], ["cnn", "Land Cover"]],
    [["land cover"], ["land cover", "CNN"]],
])
def test_fb4_still_rejects_duplicate_alternatives_and_redundant_groups(groups):
    payload = fb4_payload()
    payload["routes"][0]["concepts"] = groups
    with pytest.raises(ValueError, match="Duplicate"):
        FB4RouteDraftSet.model_validate(payload)
