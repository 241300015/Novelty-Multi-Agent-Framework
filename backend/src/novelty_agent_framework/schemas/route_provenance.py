"""Connect selected search results to the routes of one bound plan."""

from typing import Literal

from pydantic import Field

from .domain import StrictModel
from .plan_reader import PlanningResult
from .planner_v1 import RouteLevel, SearchPlanRoutes
from .references import ResearchBundle, SearchExecutionStatus


RouteGuidance = Literal["none", "task", "candidate"]


class RouteHit(StrictModel):
    strategy_id: str
    level: RouteLevel
    source_id: str
    rank: int = Field(ge=1)


def work_route_hits(
    plan: PlanningResult, bundle: ResearchBundle, *, run_id: str | None = None, attempt: int | None = None
) -> dict[str, list[RouteHit]]:
    """Retain the best observed rank per work, provider and route within this task bundle."""
    if not isinstance(plan, SearchPlanRoutes):
        return {}
    routes = {route.strategy_id: route for route in plan.strategies}
    records = {(record.source_id, record.source_record_id): record.work_id for record in bundle.source_records}
    best: dict[str, dict[tuple[str, str], RouteHit]] = {}
    for execution in bundle.search_executions:
        if execution.status not in {SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL}:
            continue
        if run_id is not None and execution.run_id != run_id:
            continue
        params = execution.parameters
        if (params.get("task_id"), params.get("novelty_point_id")) != (plan.task_id, plan.novelty_point_id):
            continue
        # Older executions inherit their attempt from the enclosing task result.
        if attempt is not None and params.get("attempt", attempt) != attempt:
            continue
        strategy_id = params.get("strategy_id")
        route = routes.get(strategy_id) if isinstance(strategy_id, str) else None
        if route is None or params.get("level") != route.level:
            continue
        for result in execution.results:
            work_id = records.get((execution.source_id, result.source_record_id))
            if work_id is None:
                continue
            matches = best.setdefault(work_id, {})
            key = (route.strategy_id, execution.source_id)
            previous = matches.get(key)
            if previous is None or result.rank < previous.rank:
                matches[key] = RouteHit(strategy_id=route.strategy_id, level=route.level,
                                        source_id=execution.source_id, rank=result.rank)
    return {work_id: [matches[key] for key in sorted(matches)] for work_id, matches in best.items()}
