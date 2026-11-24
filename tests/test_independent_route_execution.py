import asyncio
import json

import pytest

from conftest import independent_route_plan
from novelty_agent_framework.persistence import ReferenceStore, persist_retrieval_plans, persist_workflow_input
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import NoveltyPoint, PaperInput, ResearchTask, StructuredSourceRetrievalRequest
from novelty_agent_framework.schemas.plan_reader import bind_plan
from novelty_agent_framework.tools.database_search import RetrievalSource, StructuredSourceRetrievalTool
from novelty_agent_framework.tools.database_search.adapter import compile_search_plan
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter


def route_request(**changes):
    values = {
        "subject_paper_id": "paper-1", "source_id": "arxiv", "run_id": "route-run",
        "novelty_point": NoveltyPoint(point_id="NP-1", claim="Optical measurement"),
        "research_task": ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="search", language="en"),
        "search_plan": independent_route_plan().model_dump(mode="json"),
    }
    return StructuredSourceRetrievalRequest(**{**values, **changes})


def test_archive_routes_and_restore_provider_queries(tmp_path):
    request = route_request()
    paper = PaperInput(paper_id=request.subject_paper_id, title="Paper", full_text="body")
    persist_workflow_input(paper, output_root=tmp_path, run_id=request.run_id)
    path = persist_retrieval_plans(
        paper, [request.research_task], search_plans=[request.search_plan], rounds=1,
        output_root=tmp_path, run_id=request.run_id,
    )
    saved = json.loads(path.read_text())["novelty_point_plans"][0]["search_plans"][0]
    snapshot, = (path.parent / "planner-snapshots").glob("*.json")
    assert json.loads(snapshot.read_text())["plan"] == saved
    restored = bind_plan(saved, request.research_task)
    assert restored == request.search_plan
    for database in ("arxiv", "springer", "ieee_xplore", "sciencedirect"):
        queries = compile_search_plan(restored, database=database)
        assert [query.level for query in queries] == ["route_1", "route_2", "route_3"]
        assert all(route.expression.term in query.query for route, query in zip(restored.strategies, queries))
    with pytest.raises(ValueError, match="language"):
        bind_plan(saved, request.research_task.model_copy(update={"language": "zh"}))
    with pytest.raises(ValueError, match="Unknown strategy"):
        route_request(selected_strategy_ids=["S9"])


@pytest.mark.parametrize("selection", [None, ("S2", "S3")])
def test_each_selected_route_reaches_provider_even_when_first_fills_candidate_limit(tmp_path, selection):
    class Provider:
        source_id = "arxiv"

        def __init__(self):
            self.queries = []

        def search(self, query, *, limit):
            self.queries.append(query)
            return [SearchHit(source_id="arxiv", document_id="2010.12345", title="Optics")]

    request = route_request(selected_strategy_ids=selection)
    provider = Provider()
    adapter = ArxivQueryAdapter(web_transport=True)
    tool = StructuredSourceRetrievalTool(
        source=RetrievalSource(source_id="arxiv", query_adapter=adapter, search_tool=provider),
        reference_store=ReferenceStore(tmp_path), candidate_limit=1, full_text_limit=0,
        legacy_candidate_stop=True,
    )
    bundle = asyncio.run(tool.ainvoke(request))
    expected = [q for q in adapter.compile(request.search_plan) if selection is None or q.strategy_id in selection]
    assert provider.queries == [q.query for q in expected]
    assert [e.parameters["level"] for e in bundle.search_executions] == [q.level for q in expected]
    assert all(e.status.value == "succeeded" and e.results[0].rank == 1 for e in bundle.search_executions)
    assert len(bundle.source_records) == 1
