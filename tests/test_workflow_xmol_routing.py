"""X-MOL 多库路由与 token 失效兜底的工作流节点测试。"""

from __future__ import annotations

import asyncio
import hashlib
from collections.abc import Sequence
from datetime import UTC, datetime, timedelta

import pytest

from novelty_agent_framework.agents import (
    DemoCoordinator,
    DemoPointExtractor,
    DemoResearchAgent,
    DemoSearchPlanner,
)
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import (
    NoveltyPoint,
    PaperInput,
    ResearchTask,
    SearchConcept,
    SearchPlan,
    SearchStrategy,
)
from novelty_agent_framework.tools import (
    ArxivQueryAdapter,
    XmolAuthError,
    XmolQueryAdapter,
)
from novelty_agent_framework.workflows import (
    NoveltyWorkflow,
    NoveltyWorkflowConfig,
    NoveltyWorkflowServices,
)


@pytest.fixture(autouse=True)
def _isolated_outputs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


def make_point(point_id: str) -> NoveltyPoint:
    return NoveltyPoint(
        point_id=point_id,
        claim=f"查新点 {point_id}",
        claim_en=f"Novelty point {point_id} with graph summarization",
        technical_features=["技术特征"],
        technical_features_en=["graph summarization", "temporal graph"],
    )


def make_task(point_id: str, task_id: str, language: str) -> ResearchTask:
    return ResearchTask(
        task_id=task_id,
        novelty_point_id=point_id,
        task_type="literature_search",
        language=language,
        description="测试任务",
        attempt=1,
    )


def make_plan(point_id: str, task_id: str, term: str) -> SearchPlan:
    return SearchPlan(
        task_id=task_id,
        novelty_point_id=point_id,
        concepts=[SearchConcept(concept_id="C1", name="core", terms=[term])],
        strategies=[SearchStrategy(strategy_id="S1", level="strict", expression="C1")],
    )


def make_state(points, tasks, plans) -> dict:
    return {
        "paper": PaperInput(paper_id="paper-x", title="测试", full_text="正文"),
        "novelty_points": points,
        "research_tasks": tasks,
        "search_plans": plans,
        "all_research_tasks": tasks,
        "all_search_plans": plans,
        "all_executed_queries": [],
        "rounds": 1,
    }


class StubArxivTool:
    def __init__(self, hits_per_query: int = 1) -> None:
        self.hits_per_query = hits_per_query
        self.queries: list[str] = []

    def search(self, query: str, *, limit: int = 10) -> Sequence[SearchHit]:
        self.queries.append(query)
        digest = hashlib.sha256(query.encode()).hexdigest()[:10]
        return [
            SearchHit(
                document_id=f"arxiv-{digest}-{index}",
                title=f"Arxiv {digest} {index}",
                abstract="English abstract.",
                url=f"https://arxiv.org/abs/{digest}",
                language="en",
            )
            for index in range(self.hits_per_query)
        ]


class StubXmolTool:
    def __init__(
        self,
        *,
        hits: Sequence[SearchHit] = (),
        auth_error: Exception | None = None,
        expiry: datetime | None = None,
    ) -> None:
        self.hits = hits
        self.auth_error = auth_error
        self.expiry = expiry
        self.queries: list[str] = []

    def token_expiry(self) -> datetime | None:
        return self.expiry

    def search(self, query: str, *, limit: int = 10) -> Sequence[SearchHit]:
        self.queries.append(query)
        if self.auth_error is not None:
            raise self.auth_error
        return list(self.hits)


class StubMetadataTool:
    def __init__(self) -> None:
        self.registered: list[SearchHit] = []

    def register_hits(self, hits: Sequence[SearchHit]) -> None:
        self.registered.extend(hits)


def build_workflow(
    *,
    arxiv_tool: StubArxivTool | None = None,
    xmol_tool: StubXmolTool | None = None,
    fallback_to_arxiv: bool = True,
    expiry_warning_days: int = 7,
    candidate_limit: int = 3,
) -> tuple[NoveltyWorkflow, StubArxivTool | None, StubXmolTool | None, StubMetadataTool]:
    arxiv_tool = arxiv_tool or StubArxivTool()
    metadata = StubMetadataTool()
    workflow = NoveltyWorkflow(
        NoveltyWorkflowServices(
            coordinator=DemoCoordinator(),
            research_agent=DemoResearchAgent(),
            search_planner=DemoSearchPlanner(),
            query_adapter=ArxivQueryAdapter(),
            point_extractor=DemoPointExtractor(),
            search_tool=arxiv_tool,
            xmol_search_tool=xmol_tool,
            xmol_metadata_tool=metadata,
            xmol_query_adapter=XmolQueryAdapter() if xmol_tool is not None else None,
        ),
        NoveltyWorkflowConfig(
            candidate_limit_per_task=candidate_limit,
            retrieval_concurrency=2,
            xmol_fallback_to_arxiv=fallback_to_arxiv,
            xmol_expiry_warning_days=expiry_warning_days,
        ),
    )
    return workflow, arxiv_tool, xmol_tool, metadata


def zh_en_state() -> tuple[dict, list, list]:
    points = [make_point("NP-1")]
    tasks = [
        make_task("NP-1", "T-1", "zh"),
        make_task("NP-1", "T-2", "en"),
    ]
    plans = [
        make_plan("NP-1", "T-1", "图神经网络"),
        make_plan("NP-1", "T-2", "graph neural network"),
    ]
    return make_state(points, tasks, plans), tasks, plans


def test_zh_routes_to_xmol_and_en_to_arxiv() -> None:
    state, _, _ = zh_en_state()
    xmol_hit = SearchHit(
        document_id="xmol-1",
        title="图神经网络研究",
        abstract="中文摘要",
        language="zh",
    )
    workflow, arxiv_tool, xmol_tool, metadata = build_workflow(
        xmol_tool=StubXmolTool(hits=[xmol_hit])
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert xmol_tool is not None
    assert xmol_tool.queries == ["图神经网络"]
    assert arxiv_tool is not None
    assert arxiv_tool.queries == ['all:"graph neural network"']
    assert result["candidates_by_task"][("NP-1", "T-1")] == [xmol_hit]
    assert result["candidates_by_task"][("NP-1", "T-2")]
    assert [item.database for item in result["executed_queries"]] == ["xmol", "arxiv"]
    assert metadata.registered == [xmol_hit]
    assert not [issue for issue in result["issues"] if issue.code == "xmol_auth_failed"]


def test_auth_failure_falls_back_to_arxiv_by_default() -> None:
    state, _, _ = zh_en_state()
    workflow, arxiv_tool, xmol_tool, _ = build_workflow(
        xmol_tool=StubXmolTool(auth_error=XmolAuthError("expired"))
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert xmol_tool is not None
    assert xmol_tool.queries == ["图神经网络"]
    assert [issue.code for issue in result["issues"]].count("xmol_auth_failed") == 1
    fallback = [
        item
        for item in result["executed_queries"]
        if item.strategy_id.startswith("xmol-fallback-")
    ]
    assert fallback
    assert all(item.database == "arxiv" for item in fallback)
    assert result["candidates_by_task"][("NP-1", "T-1")]
    assert result["candidates_by_task"][("NP-1", "T-2")]


def test_expired_token_skips_xmol_requests_and_falls_back() -> None:
    state, _, _ = zh_en_state()
    workflow, arxiv_tool, xmol_tool, _ = build_workflow(
        xmol_tool=StubXmolTool(
            expiry=datetime.now(UTC) - timedelta(days=1)
        )
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert xmol_tool is not None
    assert xmol_tool.queries == []
    assert [issue.code for issue in result["issues"]].count("xmol_auth_failed") == 1
    fallback = [
        item
        for item in result["executed_queries"]
        if item.strategy_id.startswith("xmol-fallback-")
    ]
    assert fallback
    assert fallback[0].database == "arxiv"
    assert result["candidates_by_task"][("NP-1", "T-1")]


def test_auth_failure_skips_when_fallback_disabled() -> None:
    state, _, _ = zh_en_state()
    workflow, _, xmol_tool, _ = build_workflow(
        xmol_tool=StubXmolTool(auth_error=XmolAuthError("expired")),
        fallback_to_arxiv=False,
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert xmol_tool is not None
    assert [issue.code for issue in result["issues"]].count("xmol_auth_failed") == 1
    assert not [
        item
        for item in result["executed_queries"]
        if item.strategy_id.startswith("xmol-fallback-")
    ]
    assert result["candidates_by_task"][("NP-1", "T-1")] == []
    assert "no_candidates" in [issue.code for issue in result["issues"]]


def test_token_expiring_warns_but_still_searches() -> None:
    state, _, _ = zh_en_state()
    workflow, _, xmol_tool, _ = build_workflow(
        xmol_tool=StubXmolTool(
            hits=[SearchHit(document_id="xmol-1", title="中文标题")],
            expiry=datetime.now(UTC) + timedelta(days=3),
        )
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert "xmol_token_expiring" in [issue.code for issue in result["issues"]]
    assert xmol_tool is not None
    assert xmol_tool.queries == ["图神经网络"]
    assert result["candidates_by_task"][("NP-1", "T-1")]


def test_missing_xmol_keeps_legacy_arxiv_path_for_zh() -> None:
    state, _, _ = zh_en_state()
    workflow, arxiv_tool, xmol_tool, _ = build_workflow(xmol_tool=None)

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert xmol_tool is None
    assert arxiv_tool is not None
    assert arxiv_tool.queries == ['all:"图神经网络"', 'all:"graph neural network"']
    assert result["candidates_by_task"][("NP-1", "T-1")]
    assert [item.database for item in result["executed_queries"]] == ["arxiv", "arxiv"]


def test_executed_order_follows_plan_order_under_concurrency() -> None:
    points = [make_point("NP-1"), make_point("NP-2")]
    tasks = [
        make_task("NP-1", "T-1", "zh"),
        make_task("NP-1", "T-2", "en"),
        make_task("NP-2", "T-1", "zh"),
        make_task("NP-2", "T-2", "en"),
    ]
    plans = [
        make_plan("NP-1", "T-1", "图神经网络"),
        make_plan("NP-1", "T-2", "graph neural network"),
        make_plan("NP-2", "T-1", "动态图"),
        make_plan("NP-2", "T-2", "dynamic graph"),
    ]
    state = make_state(points, tasks, plans)
    workflow, _, _, _ = build_workflow(
        xmol_tool=StubXmolTool(
            hits=[SearchHit(document_id="x", title="标题", language="zh")]
        )
    )

    result = asyncio.run(workflow._retrieve_candidates(state))

    assert [item.database for item in result["executed_queries"]] == [
        "xmol",
        "arxiv",
        "xmol",
        "arxiv",
    ]
