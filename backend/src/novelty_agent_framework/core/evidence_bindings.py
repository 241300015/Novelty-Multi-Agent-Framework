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
    for execution in executions:
        parameters = execution.parameters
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
            yield key, execution


def retrieved_routes(request, executions):
    """Index executed route identity by actual, source-scoped result record."""
    routes = {}
    for key, execution in executed_routes(request, executions):
        if execution.status not in {SearchExecutionStatus.SUCCEEDED, SearchExecutionStatus.PARTIAL}:
            continue
        for result in execution.results:
            routes.setdefault((execution.source_id, result.source_record_id), set()).add(key)
    return routes


def work_route_context(plan, records, work_id, retrieved_routes):
    bound_routes = set()
    for record in records:
        if record.work_id == work_id and record.source_kind == SourceKind.STRUCTURED_DATABASE:
            bound_routes.update(retrieved_routes.get((record.source_id, record.source_record_id), ()))
    return {
        "scope": "work_bound" if bound_routes else "task_reference",
        "routes": [
            project_search_route(strategy) for strategy in plan.strategies
            if not bound_routes or (strategy.strategy_id, strategy.level) in bound_routes
        ],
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
