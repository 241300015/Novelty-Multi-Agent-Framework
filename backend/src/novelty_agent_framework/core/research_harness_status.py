"""Adapt validated search and Reader receipts to scoped Harness facts."""

from __future__ import annotations

from collections.abc import Iterator

from pydantic import BaseModel, ValidationError

from ..schemas import ResearchTask, ResearcherToolObservation, SearchExecution
from ..schemas.reader import FullTextHandle, ReaderRead, RecordReadResult
from ..schemas.research_tools import DatabaseSearchItem, ReferenceReadResult, ReferenceSearchItem
from .harness_state import CandidateState, EvidenceState, QueryState, ReadState, SemanticState, StateRecord


def _parsed(model: type[BaseModel], value):
    try:
        return model.model_validate(value)
    except (ValidationError, ValueError, TypeError):
        return None


def _rows(value) -> list:
    return value if isinstance(value, list) else []


def _queries(observation, run_id, round_index) -> Iterator[QueryState]:
    payload = observation.payload
    nested = payload.get("research_bundle")
    rows = _rows(payload.get("search_executions"))
    if isinstance(nested, dict):
        rows = [*rows, *_rows(nested.get("search_executions"))]
    seen = set()
    for row in rows:
        execution = _parsed(SearchExecution, row)
        if execution is None or (execution.run_id is not None and run_id is not None
                                 and execution.run_id != run_id):
            continue
        identity = f"{execution.execution_id}@{execution.started_at.isoformat()}"
        if identity in seen:
            continue
        seen.add(identity)
        raw = execution.parameters.get("observed_hits")
        hits = (tuple(item["document_id"] for item in raw) if isinstance(raw, list)
                and all(isinstance(item, dict) and isinstance(item.get("document_id"), str)
                        and item["document_id"] for item in raw) else None)
        outcome = ("succeeded_empty" if execution.status.value == "succeeded" and hits == ()
                   else execution.status.value)
        route = execution.parameters.get("strategy_id") or execution.parameters.get("level")
        yield QueryState(
            execution_id=identity, source_id=execution.source_id, query=execution.query,
            route=route if isinstance(route, str) else None, outcome=outcome,
            raw_document_ids=hits, round_index=round_index,
            error_code=execution.failure.code.value if execution.failure is not None else None,
        )


def _candidates(observation) -> Iterator[CandidateState]:
    if observation.tool_name == "database_search":
        result = observation.payload.get("database_search_result")
        if isinstance(result, dict):
            for row in _rows(result.get("results")):
                item = _parsed(DatabaseSearchItem, row)
                if item is not None:
                    yield CandidateState(
                        namespace="research_reference", work_id=item.work_id,
                        source_record_id=item.source_record_id, artifact_ids=tuple(item.artifact_ids),
                        full_text_artifact_ids=tuple(item.full_text_artifact_ids),
                        access_status=item.access_status.value, source="database_search",
                    )
    elif observation.tool_name == "reference_search":
        result = observation.payload.get("reference_search_result")
        if isinstance(result, dict):
            for row in _rows(result.get("results")):
                item = _parsed(ReferenceSearchItem, row)
                if item is not None:
                    yield CandidateState(
                        namespace="subject_reference", work_id=item.work_id,
                        source_record_id=item.reference_id,
                        artifact_ids=tuple(handle.artifact_id for handle in item.artifact_handles),
                        source="reference_search",
                    )


def _read_receipts(observation, paper_id) -> Iterator[ReadState]:
    payload = observation.payload
    rows = payload.get("read_results", [payload.get("read_result")])
    for raw in _rows(rows):
        read = _parsed(ReferenceReadResult, raw)
        if read is not None:
            yield ReadState(
                namespace=read.namespace.value, artifact_id=read.artifact_id,
                artifact_sha256=read.sha256, work_id=read.work_id, read_id=read.read_id,
                role=read.role.value, extent=read.content_extent.value if read.content_extent else None,
                start=read.char_start, end=read.char_end, has_more=read.has_more,
            )
    record = _parsed(RecordReadResult, payload.get("record_result"))
    args = _parsed(ReaderRead, observation.arguments.get("request"))
    if record is None or args is None or args.handle.subject_paper_id != paper_id:
        return
    handle = args.handle
    full = isinstance(handle, FullTextHandle)
    for block in record.blocks:
        yield ReadState(
            namespace=handle.namespace.value, artifact_id=handle.parsed_id if full else None,
            source_record_id=handle.source_record_id,
            artifact_sha256=handle.parsed_sha256 if full else handle.sha256,
            work_id=handle.work_id, read_id=block.block_id, role=block.kind,
            start=block.locator.start, end=block.locator.end,
        )


def observation_facts(
    observation: ResearcherToolObservation, *, run_id: str | None, paper_id: str | None,
    round_index: int,
) -> Iterator[StateRecord]:
    """Consume only objects returned by the registry, never model-visible strings."""
    yield from _queries(observation, run_id, round_index)
    if observation.succeeded:
        yield from _candidates(observation)
        if observation.tool_name == "reader":
            yield from _read_receipts(observation, paper_id)
        payload = observation.payload
        if (observation.tool_name == "submit_evidence" and payload.get("durable") is True
                and payload.get("validation_stage") == "builder_provenance_only"):
            for card_id in _rows(payload.get("accepted_card_ids")):
                if isinstance(card_id, str) and card_id:
                    yield EvidenceState(
                        card_id=card_id, stage="builder_provenance_only",
                        source="submit_evidence.checkpoint",
                    )


def supplement_leads(task: ResearchTask) -> tuple[SemanticState, ...]:
    decision = (task.supplement_context or {}).get("decision")
    if not isinstance(decision, dict):
        return ()
    return tuple(
        SemanticState(
            item_id=f"supplement-aspect:{index}", summary=text,
            source="ResearchTask.supplement_context.decision.missing_aspects",
            verification="proposed",
        )
        for index, text in enumerate(_rows(decision.get("missing_aspects")))
        if isinstance(text, str) and text.strip()
    )
