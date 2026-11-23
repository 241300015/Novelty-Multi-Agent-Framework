"""Single entry point for current and archived search plans."""
from .domain import SearchPlan
from .planner_v1 import SearchPlanV1

PlanningResult = SearchPlanV1 | SearchPlan


def read_plan(value) -> PlanningResult:
    if isinstance(value, (SearchPlanV1, SearchPlan)):
        return value
    if not isinstance(value, dict):
        raise ValueError("Expected a search plan object")
    if "schema_version" in value:
        return SearchPlanV1.model_validate(value)
    return SearchPlan.model_validate(value)


def check_execution_scope(plan, task, selection):
    if isinstance(plan, SearchPlanV1) and plan.catalog.language != task.language:
        raise ValueError("Search plan language does not match task")
    if selection is not None and set(selection) - {s.strategy_id for s in plan.strategies}:
        raise ValueError("Unknown strategy selection")


def bind_plan(value, task):
    plan = read_plan(value)
    if (plan.task_id, plan.novelty_point_id) != (task.task_id, task.novelty_point_id):
        raise ValueError("Search plan does not belong to task and novelty point")
    check_execution_scope(plan, task, None)
    return plan
