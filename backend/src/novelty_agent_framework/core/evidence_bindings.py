"""Pure route, interval and draft binding shared by both Researcher modes."""

from __future__ import annotations

from collections import Counter
from collections.abc import Mapping
import hashlib
import re

from ..schemas import EvidenceCardDraft, EvidenceQuoteDraft, ResearchFinishDraft
from ..schemas.domain import SearchStrategy
from ..schemas.references import SearchExecutionStatus, SourceKind
from ..schemas.research_tools import ResearchCardAssessment
from ..tools.evidence_card_builder import BoundQuote


def project_search_route(strategy: SearchStrategy) -> dict:
    return {
        "level": strategy.level,
        "expression": strategy.expression,
        "description": strategy.description,
        "verify_on_read": strategy.verify_on_read,
    }


def executed_routes(request, executions):
    """Yield uniquely addressed plan routes and actual executions, including empty and failed attempts."""
    route_counts = Counter(
        (strategy.strategy_id, strategy.level) for strategy in request.search_plan.strategies
    )
    fb4 = getattr(request.search_plan, "route_policy", None) == "fb4"
    groups_by_id = ({s.strategy_id: request.search_plan.fb4_group_ids(s)
                     for s in request.search_plan.strategies} if fb4 else {})
    matched, positive_pairs = [], set()
    for execution in executions:
        parameters = execution.parameters
        if "window_receipt_version" in parameters and not execution.has_bound_window_results():
            continue
        if (
            execution.run_id != request.run_id
            or parameters.get("task_id", request.research_task.task_id) != request.research_task.task_id
            or parameters.get("novelty_point_id", request.novelty_point.point_id) != request.novelty_point.point_id
        ):
            continue
        strategy_id = parameters.get("strategy_id")
        level = parameters.get("level")
        if not isinstance(strategy_id, str) or not isinstance(level, str):
            continue
        base_strategy = parameters.get("base_strategy")
        if parameters.get("variant_id") == strategy_id and isinstance(base_strategy, str):
            strategy_id = base_strategy
        key = (strategy_id, level)
        if route_counts[key] == 1:
            if fb4:
                # Only a direction actually compiled for this task can bind
                # a candidate. In particular a pair is not a three-group hit.
                groups = groups_by_id[strategy_id]
                phase = parameters.get("stage")
                batch = parameters.get("search_id")
                variant = f"{strategy_id}-fb4-pair" if phase == "pair" else strategy_id
                if (parameters.get("route_policy") != "fb4"
                        or not isinstance(batch, str) or not batch.strip()
                        or base_strategy != strategy_id or parameters.get("variant_id") != variant
                        or parameters.get("strategy_id") != variant
                        or parameters.get("task_id") != request.research_task.task_id
                        or parameters.get("novelty_point_id") != request.novelty_point.point_id
                        or type(parameters.get("attempt")) is not int
                        or parameters["attempt"] != request.research_task.attempt
                        or execution.observed_hit_count < len(execution.results)
                        or (execution.status in {SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL}
                            and not execution.has_bound_fb4_results())
                        or phase not in ({"pair", "deepening"} if len(groups) == 3 else {"full"})
                        or parameters.get("expression") != " AND ".join(groups[:2] if phase == "pair" else groups)):
                    continue
                # A successful provider return can become PARTIAL later when
                # mapping records. Its triggered query still has a real origin.
                positive = (execution.status == SearchExecutionStatus.SUCCEEDED and execution.observed_hit_count
                            or execution.status == SearchExecutionStatus.PARTIAL and parameters.get("observed_hits"))
                if phase == "pair" and positive:
                    positive_pairs.add((execution.source_id, key, batch, execution.execution_id))
            matched.append((key, execution))
    # Persisted bundles may list failures ahead of successes. Link by the
    # original execution ID and batch, independently of collection order.
    for key, execution in matched:
        p = execution.parameters
        if fb4 and p["stage"] == "deepening" and (
            execution.source_id, key, p["search_id"], p.get("trigger_execution_id")
        ) not in positive_pairs:
            continue
        yield key, execution


def retrieved_routes(request, executions):
    """Index executed route identity by actual, source-scoped result record."""
    routes = {}
    for key, execution in executed_routes(request, executions):
        if execution.status not in {SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL}:
            continue
        for result in execution.results:
            address = (execution.source_id, result.source_record_id)
            matched = routes.setdefault(address, {}).setdefault(key, [])
            if execution.parameters.get("route_policy") == "fb4":
                matched.append({
                    "source_id": execution.source_id, "source_record_id": result.source_record_id,
                    "execution_id": execution.execution_id, "started_at": execution.started_at.isoformat(),
                    "strategy_id": execution.parameters["strategy_id"],
                    "expression": execution.parameters["expression"],
                })
    return routes


def _project_matches(plan, matched, *, include_id):
    routes = []
    for strategy in plan.strategies:
        key = strategy.strategy_id, strategy.level
        if key not in matched:
            continue
        route = project_search_route(strategy)
        if include_id:
            route = {"strategy_id": strategy.strategy_id, **route}
        if matched[key]:
            # Keep the proposal distinct from the expressions that returned
            # this record. Do not infer the third concept from a pair hit.
            route["planned_expression"] = route.pop("expression")
            route["matched_queries"] = matched[key]
        routes.append(route)
    return routes


def record_search_routes(request, executions, source_id, source_record_id):
    matched = retrieved_routes(request, executions).get((source_id, source_record_id), {})
    return _project_matches(request.search_plan, matched, include_id=True)


def work_route_context(plan, records, work_id, retrieved_routes):
    bound_routes = {}
    for record in records:
        if record.work_id == work_id and record.source_kind == SourceKind.STRUCTURED_DATABASE:
            for key, queries in retrieved_routes.get((record.source_id, record.source_record_id), {}).items():
                bound_routes.setdefault(key, []).extend(queries)
    return {
        "scope": "work_bound" if bound_routes else "task_reference",
        "routes": (_project_matches(plan, bound_routes, include_id=False) if bound_routes else
                   [project_search_route(strategy) for strategy in plan.strategies]),
    }


def original_spans(text, *, max_chars=800):
    """Partition paragraphs into bounded, exact slices; never normalize their text."""
    if max_chars < 1:
        raise ValueError("span length must be positive")
    for match in re.finditer(r"\S[\s\S]*?(?=\n[ \t]*\n|\Z)", text):
        start, end = match.span()
        while end > start and text[end-1].isspace():
            end -= 1
        while start < end:
            stop = min(start + max_chars, end)
            if stop < end:
                boundaries = [m.end() for m in re.finditer(r"\s+", text[start:stop])]
                if boundaries and boundaries[-1] >= max_chars // 2:
                    stop = start + boundaries[-1]
            trimmed = stop
            while trimmed > start and text[trimmed-1].isspace():
                trimmed -= 1
            if trimmed > start:
                yield start, trimmed
            start = stop
            while start < end and text[start].isspace():
                start += 1


def span_coordinates(span: BoundQuote, source_record_id: str | None) -> dict:
    read = span.read
    return {
        "read_id": read.read_id, "artifact_id": read.artifact_id, "sha256": read.sha256,
        "source_record_id": source_record_id,
        "char_start": read.char_start + span.start, "char_end": read.char_start + span.end,
        "text_sha256": hashlib.sha256(span.text.encode()).hexdigest(),
    }


def bind_selection(
    assessment: ResearchCardAssessment, options: Mapping[str, BoundQuote],
) -> tuple[ResearchFinishDraft, list[BoundQuote]]:
    """Copy semantics only. The chosen Reader intervals supply all quote text."""
    selections = assessment.quote_selections
    spans = [options[item.option_id] for item in selections]
    card = EvidenceCardDraft(**assessment.model_dump(exclude={"quote_selections"}), quotes=[
        EvidenceQuoteDraft(quote=span.text, interpretation=item.interpretation, confidence=item.confidence)
        for item, span in zip(selections, spans, strict=True)
    ])
    return ResearchFinishDraft(cards=[card]), spans
