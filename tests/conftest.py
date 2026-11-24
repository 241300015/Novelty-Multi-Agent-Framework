"""pytest 全局配置：默认跳过真实应用边界或外部服务的 live 测试。"""

from __future__ import annotations

import os

import pytest

from novelty_agent_framework.schemas import SearchConcept, SearchPlan, SearchStrategy
from novelty_agent_framework.schemas.planner_v1 import SearchPlanRoutes, SearchPlanV1


def minimal_search_plan(task_id: str, novelty_point_id: str) -> SearchPlan:
    """Build the smallest valid plan for tests whose subject is not planning."""

    return SearchPlan(
        task_id=task_id,
        novelty_point_id=novelty_point_id,
        concepts=[SearchConcept(concept_id="C1", name="concept", terms=["term"])],
        strategies=[
            SearchStrategy(strategy_id="S1", level="strict", expression="C1")
        ],
    )


def minimal_v1_search_plan(task_id: str, novelty_point_id: str) -> SearchPlanV1:
    sensor = {"term": "sensor"}
    return SearchPlanV1.model_validate({
        "schema_version": "planner.search-plan.v1",
        "catalog": {
            "task_id": task_id, "novelty_point_id": novelty_point_id,
            "language": "en", "ruleset_version": "test",
            "concepts": [
                {"id": "C1", "canonical_term": "sensor", "aliases": ["detector"],
                 "role": "object", "necessity": "required"},
                {"id": "C2", "canonical_term": "optical", "aliases": [],
                 "role": "method", "necessity": "optional"},
            ],
        },
        "strategies": [
            {"strategy_id": "S1", "level": "strict",
             "expression": {"op": "AND", "children": [sensor, {"term": "optical"}]}},
            {"strategy_id": "S2", "level": "medium", "expression": sensor},
            {"strategy_id": "S3", "level": "broad",
             "expression": {"op": "OR", "children": [sensor, {"term": "detector"}]}},
        ],
    })


def independent_route_plan(task_id="T-1", novelty_point_id="NP-1", language="en") -> SearchPlanRoutes:
    return SearchPlanRoutes.model_validate({
        "schema_version": "planner.search-routes.v1", "task_id": task_id,
        "novelty_point_id": novelty_point_id, "language": language,
        "strategies": [
            {"strategy_id": f"S{i}", "level": f"route_{i}", "expression": {"term": term},
             "purpose": f"Find work using a {term}", "verify_on_read": f"Check the role of the {term}"}
            for i, term in enumerate(("interferometer", "optical cavity", "phase detector"), 1)
        ],
    })


def pytest_collection_modifyitems(config, items) -> None:
    """默认跳过 live 测试，除非显式 ``-m live`` 或设置 ``RUN_LIVE_TESTS=1``。"""

    markexpr = config.getoption("markexpr") or ""
    if "live" in markexpr or os.getenv("RUN_LIVE_TESTS"):
        return
    skip_live = pytest.mark.skip(
        reason="live 测试：需要显式执行 pytest -m live 或设置 RUN_LIVE_TESTS=1"
    )
    for item in items:
        if "live" in item.keywords:
            item.add_marker(skip_live)
