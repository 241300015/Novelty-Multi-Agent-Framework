"""Offline regression for the experiment's FB4 prompt, trigger, and provenance."""
import asyncio
import json

import httpx
import pytest

from backend.env import ModelResponse
from novelty_agent_framework.agents.independent_search_planner import IndependentSearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import NoveltyPoint, ResearchTask, StructuredSourceRetrievalRequest
from novelty_agent_framework.schemas.domain import INDEPENDENT_ROUTE_LEVELS
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter

if __package__:
    from . import fb4_worker
else:
    import fb4_worker


POINT = NoveltyPoint(point_id="NP1", claim="Reduce optical sensing noise")
TASK = ResearchTask(task_id="T1", novelty_point_id="NP1", task_type="literature_search", language="en")
GROUPS = [[["optical sensing", "fiber sensor"], ["denoising"], ["frequency filter"]],
          [["wavelet shrinkage"], ["noise variance"]], [["signal averaging"]]]


class PlannerFixture:
    def __init__(self, groups=GROUPS):
        self.calls = []
        self.groups = groups

    def complete(self, messages, *, options):
        self.calls.append(messages)
        payload = {"routes": [
            {"level": level, "purpose": f"Find a {level} example",
             "verify_on_read": "Check physical mechanism", "concepts": groups}
            for level, groups in zip(INDEPENDENT_ROUTE_LEVELS, self.groups)
        ]}
        return ModelResponse(content=json.dumps(payload), raw={})

    async def acomplete(self, messages, *, options):
        return self.complete(messages, options=options)


@pytest.mark.parametrize("use_async", [False, True])
def test_fb4_plans_in_one_call_and_leaves_a_intact(tmp_path, use_async):
    def plan(client):
        planner = IndependentSearchPlannerAgent(client, prompt_name=fb4_worker.PROMPT_NAME)
        return asyncio.run(planner.aplan(POINT, TASK)) if use_async else planner.plan(POINT, TASK)

    native, changed = PlannerFixture(), PlannerFixture()
    with pytest.raises(SearchPlannerExhaustedError):
        plan(native)
    spec = {"run_private_root": str(tmp_path)}
    with fb4_worker.isolated_policy(spec, fb4_worker.binding()):
        bound = plan(changed)
        excess = PlannerFixture([GROUPS[0] + [["extra"]], GROUPS[1], GROUPS[2]])
        with pytest.raises(SearchPlannerExhaustedError):
            plan(excess)
        assert len(excess.calls) == 1
    assert len(native.calls) == len(changed.calls) == 1
    assert "one or two concept groups" in native.calls[0][0].content
    assert "one to three concept groups" in changed.calls[0][0].content
    assert '"maxItems": 3' in changed.calls[0][1].content
    assert [s.expression for s in bound.strategies] == ["C1 AND C2 AND C3", "C4 AND C5", "C6"]
    assert [s.verify_on_read for s in bound.strategies] == ["Check physical mechanism"] * 3
    with pytest.raises(SearchPlannerExhaustedError):
        plan(PlannerFixture())


@pytest.mark.parametrize("outcome,budget,expected", [
    ("positive", 6, ["S1-fb4-pair", "S1", "S2", "S3"]),
    ("positive", 1, ["S1-fb4-pair"]),
    ("empty", 6, ["S1-fb4-pair", "S2", "S3"]),
    ("error", 6, ["S1-fb4-pair"]),
])
def test_fb4_native_source_execution(tmp_path, outcome, budget, expected):
    class Provider:
        source_id = "arxiv"

        def __init__(self):
            self.queries = []

        def search(self, query, *, limit):
            assert limit == 8
            self.queries.append(query)
            if len(self.queries) == 1:
                if outcome == "empty":
                    return []
                if outcome == "error":
                    raise httpx.ReadTimeout("fixture network exception")
            return [SearchHit(document_id=f"2010.{12340 + len(self.queries)}", title="Optical methods")]

    control = fb4_worker.binding()
    with fb4_worker.isolated_policy({"run_private_root": str(tmp_path)}, control):
        plan = IndependentSearchPlannerAgent(
            PlannerFixture(), prompt_name=fb4_worker.PROMPT_NAME,
        ).plan(POINT, TASK)
        request = StructuredSourceRetrievalRequest(
            source_id="arxiv", subject_paper_id="paper", run_id="fb4-test",
            novelty_point=POINT, research_task=TASK, search_plan=plan,
        )
        provider = Provider()
        tool = StructuredSourceRetrievalTool(
            source=RetrievalSource(source_id="arxiv", query_adapter=ArxivQueryAdapter(),
                                   search_tool=provider),
            reference_store=ReferenceStore(tmp_path), candidate_limit=8, per_query_limit=8,
            max_provider_requests=budget, full_text_limit=0,
        )
        bundle = tool.invoke(request)
    executions = bundle.search_executions
    assert [entry.parameters["strategy_id"] for entry in executions] == expected
    assert [entry.query for entry in executions] == provider.queries
    assert "frequency filter" not in provider.queries[0]
    assert executions[0].parameters["base_strategy"] == "S1"
    if outcome == "error":
        assert executions[0].status.value == "failed"
        assert not bundle.source_records
    elif outcome == "positive" and budget > 1:
        assert "frequency filter" in provider.queries[1]
        assert len(bundle.source_records) == 4
        assert [record.external_id for record in bundle.source_records] == [
            "2010.12341", "2010.12343", "2010.12344", "2010.12342",
        ]
