"""The standard, single-call Planner owns the ordered FB4 binding."""

import asyncio
import json
from types import SimpleNamespace
import xml.etree.ElementTree as ET

import pytest

from novelty_agent_framework.agents.independent_search_planner import IndependentSearchPlannerAgent
from novelty_agent_framework.agents.search_planner import SearchPlannerExhaustedError
from novelty_agent_framework.persistence import persist_retrieval_plans, persist_workflow_input
from novelty_agent_framework.schemas import PaperInput, SearchPlan, StructuredSourceRetrievalRequest
from novelty_agent_framework.schemas.research import TaskResearchRequest
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet, RouteDraftSet
from test_independent_search_routes import POINT, TASK, route_payload
from test_standard_coordinator import NativeClient


def three_groups(*, mixed=False):
    draft = route_payload()
    draft["routes"][0]["concepts"].append(["phase", "phase shift", "phase change"])
    if not mixed:
        for i, row in enumerate(draft["routes"][1:], 1):
            row["concepts"].extend([["measurement"], [f"focus {i}"]])
    return draft


@pytest.mark.parametrize("mixed", [False, True])
def test_one_submission_keeps_every_group_and_records_the_conditional_policy(monkeypatch, mixed):
    events = []
    monkeypatch.setattr(
        "novelty_agent_framework.agents.independent_search_planner.current_runtime_artifacts",
        lambda: SimpleNamespace(record_planner_event=events.append),
    )
    draft = three_groups(mixed=mixed)
    draft["routes"].reverse()
    client = NativeClient(draft)
    planner = IndependentSearchPlannerAgent(client, execution_mode="standard")
    plan = asyncio.run(planner.aplan(POINT, TASK))
    assert len(client.calls) == 1
    messages, options = client.calls[0]
    assert not options.tools
    constraints = ET.fromstring(messages[1].content).find(".//*[@source_id='route_limits']")
    assert constraints.attrib["trust"] == "runtime"
    assert "1 to 3 ordered groups" in constraints.text and "hits" in constraints.text
    assert "FB4" in messages[0].content
    schema = json.loads(messages[0].content.split("# 结束对象\n", 1)[1])
    assert schema["title"] == "RouteDraftSet"
    assert schema["$defs"]["FB4RouteDraft"]["properties"]["concepts"]["maxItems"] == 3
    assert "route_policy" not in json.dumps(schema)
    assert plan.route_policy == "fb4"
    assert SearchPlan.model_validate_json(plan.model_dump_json()) == plan
    groups = {s.strategy_id: list(plan.fb4_group_ids(s)) for s in plan.strategies}
    assert groups == {
        "S1": ["C1", "C2", "C3"],
        "S2": ["C4"] if mixed else ["C4", "C5", "C6"],
        "S3": ["C5"] if mixed else ["C7", "C8", "C9"],
    }
    assert plan.strategies[0].expression == "C1 AND C2 AND C3"
    assert [c.terms for c in plan.concepts[:3]] == draft["routes"][-1]["concepts"]
    assert [e["payload"] for e in events if e["step"] == "route_policy"] == [{
        "policy": "fb4", "ordered_groups": groups, "third_group_requires_pair_hit": True,
    }]


def test_short_routes_keep_the_old_plan_and_legacy_still_rejects_three_groups():
    ordinary = route_payload()
    old = RouteDraftSet.model_validate(ordinary).bind(TASK)
    current = FB4RouteDraftSet.model_validate(ordinary).bind(TASK)
    assert current.model_dump_json() == old.model_dump_json()
    assert "route_policy" not in current.model_dump()
    assert RouteDraftSet.model_json_schema()["$defs"]["RouteDraft"]["properties"]["concepts"]["maxItems"] == 2
    with pytest.raises(ValueError):
        current.fb4_group_ids(current.strategies[0])
    with pytest.raises(ValueError):
        SearchPlan.model_validate({**old.model_dump(), "route_policy": "fb4"})
    client = NativeClient(three_groups())
    legacy = IndependentSearchPlannerAgent(client, prompt_name="search_planner/routes")
    with pytest.raises(SearchPlannerExhaustedError):
        legacy.plan(POINT, TASK)
    assert len(client.calls) == 1


@pytest.mark.parametrize("fault", [
    "four_groups", "four_terms", "empty_group", "repeated_term", "reordered_duplicate",
    "missing_route", "repeated_level", "wrong_language", "supplied_policy",
])
def test_fb4_does_not_relax_other_route_checks_or_issue_a_retry(fault):
    draft = three_groups()
    first, second, _ = draft["routes"]
    groups = first["concepts"]
    if fault == "four_groups":
        groups.append(["excess"])
    elif fault == "four_terms":
        groups[-1].append("excess")
    elif fault == "empty_group":
        groups[-1] = []
    elif fault == "repeated_term":
        groups[-1][0] = "  DENOISING "
    elif fault == "reordered_duplicate":
        second["concepts"] = list(reversed(groups))
    elif fault == "missing_route":
        draft["routes"].pop()
    elif fault == "repeated_level":
        first["level"] = second["level"]
    elif fault == "wrong_language":
        groups[-1][0] = "相位"
    elif fault == "supplied_policy":
        draft["route_policy"] = "fb4"
    client = NativeClient(draft)
    planner = IndependentSearchPlannerAgent(client, execution_mode="standard")
    with pytest.raises(SearchPlannerExhaustedError) as exc:
        planner.plan(POINT, TASK)
    assert exc.value.attempts == len(client.calls) == 1


@pytest.mark.parametrize("fault", ["order", "unknown", "four", "alias", "missing", "duplicate", "unused"])
def test_loaded_and_mutated_fb4_plans_must_still_match_the_binding(fault):
    plan = FB4RouteDraftSet.model_validate(three_groups()).bind(TASK)
    first = plan.strategies[0]
    if fault == "order":
        first.expression = "C2 AND C1 AND C3"
    elif fault == "unknown":
        first.expression = "C1 AND C2 AND C99"
    elif fault == "four":
        first.expression += " AND C4"
    elif fault == "alias":
        plan.concepts[0].alias.append("other")
    elif fault == "missing":
        plan.strategies.pop()
    elif fault == "duplicate":
        plan.strategies[1].strategy_id = first.strategy_id
    elif fault == "unused":
        plan.concepts.append(plan.concepts[0])
    with pytest.raises(ValueError):
        SearchPlan.model_validate_json(plan.model_dump_json())
    with pytest.raises(ValueError):
        plan.fb4_group_ids(first)


def test_conditional_policy_survives_persistence_and_research_and_provider_inputs(tmp_path):
    plan = FB4RouteDraftSet.model_validate(three_groups(mixed=True)).bind(TASK)
    paper = PaperInput(paper_id="paper", title="Example", full_text="fixture")
    persist_workflow_input(paper, output_root=tmp_path, run_id="run")
    path = persist_retrieval_plans(paper, [TASK], search_plans=[plan], rounds=1,
                                   output_root=tmp_path, run_id="run")
    saved = json.loads(path.read_text())["novelty_point_plans"][0]["search_plans"][0]
    assert saved["route_policy"] == "fb4"
    restored = SearchPlan.model_validate(saved)
    assert restored == plan
    common = dict(subject_paper_id=paper.paper_id, run_id="run", novelty_point=POINT,
                  research_task=TASK, search_plan=restored)
    for request in (TaskResearchRequest(**common), StructuredSourceRetrievalRequest(source_id="arxiv", **common)):
        rebound = type(request).model_validate_json(request.model_dump_json()).search_plan
        assert rebound == plan
        assert rebound.fb4_group_ids(rebound.strategies[0]) == ("C1", "C2", "C3")


def test_legacy_never_binds_a_prevalidated_three_group_row():
    standard = FB4RouteDraftSet.model_validate(three_groups())
    with pytest.raises(ValueError):
        RouteDraftSet(routes=standard.routes).bind(TASK)


def test_chinese_task_receives_the_same_ordered_constraints():
    draft = three_groups()
    for i, row in enumerate(draft["routes"]):
        row.update(purpose="查找可比较的研究", verify_on_read="核对测量方法和适用条件",
                   concepts=[["传感"], ["降噪"], [["相位", "小波", "均值"][i]]])
    client = NativeClient(draft)
    task = TASK.model_copy(update={"language": "zh"})
    plan = IndependentSearchPlannerAgent(client, execution_mode="standard").plan(POINT, task)
    assert plan.route_policy == "fb4"
    task_block = ET.fromstring(client.calls[0][0][1].content)
    limits = task_block.find(".//*[@source_id='route_limits']")
    assert "1 至 3 个有序组" in limits.text and "成功且有命中" in limits.text
