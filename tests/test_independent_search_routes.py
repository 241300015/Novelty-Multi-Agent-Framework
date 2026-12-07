import asyncio
import json
from types import SimpleNamespace

import httpx
import pytest

from backend.env import ModelResponse
from novelty_agent_framework.agents.independent_search_planner import (
    FB4SearchPlannerAgent, IndependentSearchPlannerAgent,
)
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.agents.search_plan_compiler import build_fallback_chain
from novelty_agent_framework.config.experiment import configured_prompt_names
from novelty_agent_framework.config.factory import build_search_planner
from novelty_agent_framework.config.loader import load_application_config, legacy_shape
from novelty_agent_framework.persistence import ReferenceStore, persist_retrieval_plans, persist_workflow_input
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import (
    NoveltyPoint,
    PaperInput,
    ResearchTask,
    SearchPlan,
    StructuredSourceRetrievalRequest,
)
from novelty_agent_framework.schemas.domain import INDEPENDENT_ROUTE_LEVELS
from novelty_agent_framework.schemas.failures import FailureCode
from novelty_agent_framework.schemas.search_routes import RouteDraftSet
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.adapter import compile_search_plan
from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy


POINT = NoveltyPoint(point_id="NP-1", claim="减少光学传感的噪声")
TASK = ResearchTask(task_id="T-1", novelty_point_id=POINT.point_id,
                    task_type="literature_search", language="en")


def route_payload():
    groups = [
        [["fiber optic distributed vibration sensor", "fiber vibration sensing"], ["denoising"]],
        [["wavelet shrinkage"]],
        [["signal averaging"]],
    ]
    return {"routes": [
        {"level": level, "purpose": f"Search {level}", "verify_on_read": "Check physical mechanism",
         "concepts": concepts}
        for level, concepts in zip(INDEPENDENT_ROUTE_LEVELS, groups)
    ]}


class PlannerClient:
    def __init__(self, content):
        self.content = content
        self.calls = []

    def complete(self, messages, *, options):
        self.calls.append((messages, options))
        if isinstance(self.content, Exception):
            raise self.content
        return ModelResponse(content=self.content, raw={})

    async def acomplete(self, messages, *, options):
        return self.complete(messages, options=options)


@pytest.mark.parametrize("async_call", [False, True])
def test_planner_uses_one_call_including_translation_and_follow_up(async_call):
    payload = route_payload()
    payload["routes"].reverse()
    client = PlannerClient(json.dumps(payload))
    planner = IndependentSearchPlannerAgent(client, prompt_name="search_planner/routes")
    task = TASK.model_copy(update={
        "task_type": "supplement_count", "attempt": 2, "description": "寻找机制前作",
        "supplement_context": {
            "decision": {"reason": "缺少实证", "internal_id": "control-token"},
            "previous_attempts": [{"searches": [{"query": "old query", "candidate_count": 0}]}],
        },
    })

    plan = asyncio.run(planner.aplan(POINT, task)) if async_call else planner.plan(POINT, task)

    assert len(client.calls) == 1
    messages, options = client.calls[0]
    assert "Translate input phrases" in messages[0].content
    assert all(text in messages[1].content for text in (POINT.claim, "缺少实证", "old query"))
    assert "control-token" not in messages[1].content
    assert options.tool_choice == "none"
    assert (plan.task_id, plan.novelty_point_id) == (task.task_id, POINT.point_id)
    assert tuple(s.level for s in plan.strategies) == INDEPENDENT_ROUTE_LEVELS
    assert [s.expression for s in plan.strategies] == ["C1 AND C2", "C3", "C4"]
    assert all(s.verify_on_read == "Check physical mechanism" for s in plan.strategies)


@pytest.mark.parametrize("change, code", [
    ("bad_json", FailureCode.MODEL_JSON_INVALID),
    ("duplicate_route", FailureCode.MODEL_OUTPUT_SCHEMA),
    ("wrong_language", FailureCode.MODEL_OUTPUT_SCHEMA),
    ("model_timeout", FailureCode.MODEL_TIMEOUT),
])
def test_invalid_or_failed_plan_stops_after_one_call(change, code):
    payload = route_payload()
    if change == "duplicate_route":
        payload["routes"][0]["concepts"] = payload["routes"][1]["concepts"]
    if change == "wrong_language":
        payload["routes"][0]["concepts"] = [["光学检测"]]
    content = json.dumps(payload)
    if change == "bad_json":
        content = "invalid"
    if change == "model_timeout":
        content = TimeoutError("model request timed out")
    client = PlannerClient(content)
    planner = IndependentSearchPlannerAgent(client, prompt_name="search_planner/routes")
    with pytest.raises(SearchPlannerExhaustedError) as failure:
        planner.plan(POINT, TASK)
    assert failure.value.code == code
    assert failure.value.attempts == len(client.calls) == 1


@pytest.mark.parametrize("mode, prompt", [
    ("fb4", "search_planner/routes"),
    ("independent_routes", "search_planner/routes"),
    ("legacy_tiers", "search_planner/plan"),
])
def test_config_selects_and_records_active_planner(mode, prompt):
    config = load_application_config(overrides={"search_planner": {"strategy_mode": mode}})
    planner = build_search_planner(legacy_shape(config), None, None)
    assert isinstance(planner, IndependentSearchPlannerAgent) == (mode != "legacy_tiers")
    assert isinstance(planner, FB4SearchPlannerAgent) == (mode == "fb4")
    assert planner.prompt_name == configured_prompt_names(config)["search_planner"]["plan"] == prompt


@pytest.mark.parametrize("source_id", ["arxiv", "springer"])
@pytest.mark.parametrize("outcome", ["hits", "empty", "timeout"])
def test_routes_reach_provider_and_preserve_candidate_provenance(tmp_path, source_id, outcome):
    from novelty_agent_framework.tools.database_search.adapter import AdapterFactory

    class Provider:
        def __init__(self):
            self.source_id = source_id
            self.queries = []

        def search(self, query, *, limit):
            self.queries.append(query)
            if outcome == "timeout":
                raise httpx.ReadTimeout("test timeout")
            if outcome == "empty":
                return []
            return [SearchHit(source_id=source_id, document_id="2010.12345", title="Optical sensing")]

    plan = RouteDraftSet.model_validate(route_payload()).bind(TASK)
    paper = PaperInput(paper_id="paper-1", title="Paper", full_text="body")
    persist_workflow_input(paper, output_root=tmp_path, run_id="route-run")
    path = persist_retrieval_plans(paper, [TASK], search_plans=[plan], rounds=1,
                                   output_root=tmp_path, run_id="route-run")
    saved = json.loads(path.read_text())["novelty_point_plans"][0]["search_plans"][0]
    restored = SearchPlan.model_validate(saved)
    assert restored == plan
    assert [v.variant_id for v in build_fallback_chain(restored)] == ["S1", "S2", "S3"]
    queries = compile_search_plan(restored, database=source_id)
    assert '"fiber optic distributed vibration sensor"' in queries[0].query
    assert " AND " in queries[0].query and " OR " in queries[0].query

    provider = Provider()
    request = StructuredSourceRetrievalRequest(
        subject_paper_id=paper.paper_id, source_id=source_id, run_id="route-run",
        novelty_point=POINT, research_task=TASK, search_plan=restored,
    )
    tool = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id=source_id, query_adapter=AdapterFactory.create(source_id),
                               search_tool=provider),
        reference_store=ReferenceStore(tmp_path), candidate_limit=1, full_text_limit=0,
        legacy_candidate_stop=True,
    )
    bundle = tool.invoke(request)
    executions = bundle.search_executions
    assert {e.parameters["strategy_id"] for e in executions} == {"S1", "S2", "S3"}
    assert all(e.parameters["novelty_point_id"] == POINT.point_id for e in executions)
    assert all(e.parameters["task_id"] == TASK.task_id for e in executions)
    if outcome == "timeout":
        assert any(e.failure and e.failure.code == FailureCode.PROVIDER_TIMEOUT for e in executions)
        assert not bundle.source_records
    else:
        assert provider.queries == [query.query for query in queries]
        assert {e.status.value for e in executions} == {"succeeded"}
        assert all(bool(e.results) == (outcome == "hits") for e in executions)
        assert len(bundle.source_records) == (1 if outcome == "hits" else 0)
        if outcome == "hits":
            assert {e.results[0].source_record_id for e in executions} == {bundle.source_records[0].source_record_id}


def test_researcher_gets_one_discovery_round_for_all_three_routes():
    plan = RouteDraftSet.model_validate(route_payload()).bind(TASK)
    tool = SimpleNamespace(tools_by_source={"arxiv": object(), "springer": object()})
    registry = SimpleNamespace(names=("database_search",), get=lambda name: tool)
    scope = SimpleNamespace(search_plan=plan)
    policy = ResearchReadingPolicy(registry, scope)
    assert policy.budget_scope_count == 1
    searches = policy._searches()
    assert [action.arguments["source_id"] for action in searches] == ["arxiv", "springer"]
    assert all(all(level in action.label for level in INDEPENDENT_ROUTE_LEVELS) for action in searches)
