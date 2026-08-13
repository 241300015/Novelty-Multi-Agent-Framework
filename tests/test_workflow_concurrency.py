"""工作流三节点并行化（方案 A）的并发行为测试。

验证同步 Agent/工具经 ``asyncio.to_thread`` 调度后真正并发执行，
且 retrieve_candidates 的并发不破坏执行顺序、去重与提前终止语义。
"""

from __future__ import annotations

import asyncio
import hashlib
import threading
import time
from collections.abc import Sequence

import pytest

from novelty_agent_framework.agents import DemoCoordinator, DemoPointExtractor
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import (
    EvidenceCard,
    EvidenceSource,
    NoveltyPoint,
    PaperInput,
    ResearchTask,
    SearchConcept,
    SearchPlan,
    SearchStrategy,
)
from novelty_agent_framework.tools import ArxivQueryAdapter
from novelty_agent_framework.workflows import (
    NoveltyWorkflow,
    NoveltyWorkflowConfig,
    NoveltyWorkflowServices,
)
from novelty_agent_framework.workflows.novelty import _invoke


@pytest.fixture(autouse=True)
def _isolated_outputs(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)


SLEEP = 0.15


def make_paper(claims: int = 2) -> PaperInput:
    return PaperInput(
        paper_id="paper-concurrency",
        title="并行测试论文",
        abstract="测试摘要",
        full_text="测试正文",
        claimed_contributions=[f"创新声明 {index}" for index in range(1, claims + 1)],
    )


def make_point(point_id: str) -> NoveltyPoint:
    return NoveltyPoint(
        point_id=point_id,
        claim=f"查新点 {point_id}",
        claim_en=f"Novelty point {point_id}",
        technical_features=["技术特征"],
        technical_features_en=["feature"],
    )


def make_task(point_id: str, task_id: str) -> ResearchTask:
    return ResearchTask(
        task_id=task_id,
        novelty_point_id=point_id,
        task_type="literature_search",
        language="zh",
        description="测试任务",
    )


def make_plan(point_id: str, task_id: str) -> SearchPlan:
    return SearchPlan(
        task_id=task_id,
        novelty_point_id=point_id,
        concepts=[SearchConcept(concept_id="C1", name="core", terms=["term"])],
        strategies=[
            SearchStrategy(strategy_id="S1", level="strict", expression="C1")
        ],
    )


def build_workflow(
    *,
    planner: SlowSyncPlanner | None = None,
    researcher: SlowSyncResearcher | None = None,
    search_tool: SlowSyncSearchTool | None = None,
    **config: int,
) -> NoveltyWorkflow:
    return NoveltyWorkflow(
        NoveltyWorkflowServices(
            coordinator=DemoCoordinator(),
            research_agent=researcher or SlowSyncResearcher(ConcurrencyTracker()),
            search_planner=planner or SlowSyncPlanner(ConcurrencyTracker()),
            query_adapter=ArxivQueryAdapter(),
            point_extractor=DemoPointExtractor(),
            search_tool=search_tool,
        ),
        NoveltyWorkflowConfig(**config),
    )


class ConcurrencyTracker:
    """线程安全地记录同时进入临界区的最大数量。"""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._active = 0
        self.peak = 0

    def __enter__(self) -> ConcurrencyTracker:
        with self._lock:
            self._active += 1
            self.peak = max(self.peak, self._active)
        return self

    def __exit__(self, *_: object) -> None:
        with self._lock:
            self._active -= 1


class SlowSyncPlanner:
    """同步阻塞的 SearchPlanner，用于验证 plan_search 真并发。"""

    def __init__(self, tracker: ConcurrencyTracker, sleep: float = SLEEP) -> None:
        self.tracker = tracker
        self.sleep = sleep

    def plan(self, point: NoveltyPoint, task: ResearchTask) -> SearchPlan:
        with self.tracker:
            time.sleep(self.sleep)
        return SearchPlan(
            task_id=task.task_id,
            novelty_point_id=point.point_id,
            concepts=[SearchConcept(concept_id="C1", name="core", terms=["term"])],
            strategies=[
                SearchStrategy(strategy_id="S1", level="strict", expression="C1")
            ],
        )


class SlowSyncResearcher:
    """同步阻塞的 Researcher，用于验证 parallel_research 真并发。"""

    def __init__(self, tracker: ConcurrencyTracker, sleep: float = SLEEP) -> None:
        self.tracker = tracker
        self.sleep = sleep

    def research(
        self,
        task: ResearchTask,
        point: NoveltyPoint,
        candidates: Sequence[SearchHit],
        **_: object,
    ) -> Sequence[EvidenceCard]:
        with self.tracker:
            time.sleep(self.sleep)
        if not candidates:
            return []
        candidate = candidates[0]
        return [
            EvidenceCard(
                card_id=f"CARD-{point.point_id}-{task.task_id}",
                task_id=task.task_id,
                novelty_point_id=point.point_id,
                document_title=candidate.title,
                main_contribution="候选文献贡献",
                overlaps=["部分技术重合"],
                differences=["适用范围不同"],
                sources=[
                    EvidenceSource(
                        title=candidate.title,
                        quote=candidate.abstract,
                        location="abstract",
                        url=candidate.url,
                    )
                ],
                relevance=0.9,
                confidence=0.9,
            )
        ]


class SlowSyncSearchTool:
    """同步阻塞的 SearchTool：每次返回 limit 条互不重复的候选。"""

    def __init__(self, tracker: ConcurrencyTracker, sleep: float = SLEEP) -> None:
        self.tracker = tracker
        self.sleep = sleep
        self.calls: list[str] = []

    def search(self, query: str, *, limit: int = 10) -> Sequence[SearchHit]:
        self.calls.append(query)
        with self.tracker:
            time.sleep(self.sleep)
        digest = hashlib.sha256(query.encode()).hexdigest()[:8]
        return [
            SearchHit(
                document_id=f"{digest}-{index}",
                title=f"Candidate {digest}-{index}",
                abstract=f"Direct evidence {digest}-{index}.",
                url=f"https://example.test/{digest}-{index}",
            )
            for index in range(limit)
        ]


def test_invoke_dispatches_sync_and_async_callables() -> None:
    async def async_add(left: int, right: int) -> int:
        return left + right

    def sync_add(left: int, right: int) -> int:
        return left + right

    assert asyncio.run(_invoke(async_add, 1, 2)) == 3
    assert asyncio.run(_invoke(sync_add, 1, 2)) == 3


def test_plan_search_runs_sync_planner_concurrently() -> None:
    tracker = ConcurrencyTracker()
    workflow = build_workflow(
        planner=SlowSyncPlanner(tracker),
        search_tool=None,
        max_concurrency=4,
    )
    tasks = [
        make_task("NP-1", "T-1"),
        make_task("NP-1", "T-2"),
        make_task("NP-2", "T-1"),
        make_task("NP-2", "T-2"),
    ]
    state = {
        "research_tasks": tasks,
        "novelty_points": [make_point("NP-1"), make_point("NP-2")],
    }

    start = time.perf_counter()
    result = asyncio.run(workflow._plan_search(state))
    elapsed = time.perf_counter() - start

    assert len(result["search_plans"]) == 4
    assert tracker.peak > 1  # 同步 Planner 确实并发执行
    assert elapsed < 4 * SLEEP - 0.1  # 明显快于 4 次串行 sleep


def test_parallel_research_runs_sync_researcher_concurrently() -> None:
    tracker = ConcurrencyTracker()
    workflow = build_workflow(
        researcher=SlowSyncResearcher(tracker),
        search_tool=None,
        max_concurrency=4,
    )
    tasks = [
        make_task("NP-1", "T-1"),
        make_task("NP-1", "T-2"),
        make_task("NP-2", "T-1"),
        make_task("NP-2", "T-2"),
    ]
    hits = [
        SearchHit(document_id=f"doc-{index}", title=f"Title {index}", abstract=f"Abstract {index}")
        for index in range(4)
    ]
    state = {
        "research_tasks": tasks,
        "novelty_points": [make_point("NP-1"), make_point("NP-2")],
        "candidates_by_task": {
            ("NP-1", "T-1"): [hits[0]],
            ("NP-1", "T-2"): [hits[1]],
            ("NP-2", "T-1"): [hits[2]],
            ("NP-2", "T-2"): [hits[3]],
        },
    }

    start = time.perf_counter()
    result = asyncio.run(workflow._parallel_research(state))
    elapsed = time.perf_counter() - start

    assert len(result["raw_evidence_cards"]) == 4
    assert tracker.peak > 1  # 同步 Researcher 确实并发执行
    assert elapsed < 4 * SLEEP - 0.1


def test_retrieve_candidates_runs_plans_concurrently_and_keeps_order() -> None:
    tracker = ConcurrencyTracker()
    search = SlowSyncSearchTool(tracker)
    workflow = build_workflow(
        search_tool=search,
        retrieval_concurrency=2,
        candidate_limit_per_task=2,
    )
    tasks = [
        make_task("NP-1", "T-1"),
        make_task("NP-1", "T-2"),
        make_task("NP-2", "T-1"),
        make_task("NP-2", "T-2"),
    ]
    plans = [
        make_plan("NP-1", "T-1"),
        make_plan("NP-1", "T-2"),
        make_plan("NP-2", "T-1"),
        make_plan("NP-2", "T-2"),
    ]
    state = {
        "paper": make_paper(),
        "novelty_points": [make_point("NP-1"), make_point("NP-2")],
        "research_tasks": tasks,
        "search_plans": plans,
        "all_research_tasks": tasks,
        "all_search_plans": plans,
        "all_executed_queries": [],
        "rounds": 1,
    }

    start = time.perf_counter()
    result = asyncio.run(workflow._retrieve_candidates(state))
    elapsed = time.perf_counter() - start

    assert 1 < tracker.peak <= 2  # 并发发生，且被 retrieval_concurrency=2 限制
    assert elapsed < 4 * SLEEP - 0.1  # 并发快于串行
    executed = result["executed_queries"]
    assert [(query.novelty_point_id, query.task_id) for query in executed] == [
        ("NP-1", "T-1"),
        ("NP-1", "T-2"),
        ("NP-2", "T-1"),
        ("NP-2", "T-2"),
    ]
    for task in tasks:
        key = (task.novelty_point_id, task.task_id)
        # strict 单策略命中 2 条即达 candidate_limit，计划内提前终止
        assert len(result["candidates_by_task"][key]) == 2


def test_retrieval_concurrency_config_rejects_non_positive() -> None:
    with pytest.raises(ValueError):
        NoveltyWorkflowConfig(retrieval_concurrency=0)
    with pytest.raises(ValueError):
        NoveltyWorkflowConfig(retrieval_concurrency=-1)
