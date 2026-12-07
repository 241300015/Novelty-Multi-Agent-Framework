"""Formal agent-facing database_search tool."""

from __future__ import annotations

import time
from collections import Counter
from collections.abc import Mapping, Sequence
from typing import Any

from ...persistence import ReferenceStore
from ...schemas import (
    DatabaseSearchArguments,
    DatabaseSearchItem,
    DatabaseSearchResult,
    ResearcherToolObservation,
    SearchExecution,
    SearchExecutionStatus,
    StructuredSourceRetrievalRequest,
    TaskResearchRequest,
)
from .structured_retrieval import StructuredSourceRetrievalTool


def _summarize_search_executions(
    executions: Sequence[SearchExecution],
) -> dict[str, int | bool]:
    """Aggregate provider-neutral SearchExecution status facts."""

    counts = Counter(execution.status for execution in executions)
    total = len(executions)
    failed = counts[SearchExecutionStatus.FAILED]
    not_run = counts[SearchExecutionStatus.NOT_RUN]
    usable = (
        counts[SearchExecutionStatus.SUCCEEDED]
        + counts[SearchExecutionStatus.PARTIAL]
    )
    attempted = total - not_run
    all_failed = attempted > 0 and failed == attempted
    return {
        "total": total,
        "succeeded": counts[SearchExecutionStatus.SUCCEEDED],
        "partial": counts[SearchExecutionStatus.PARTIAL],
        "failed": failed,
        "not_run": not_run,
        "requires_human": counts[SearchExecutionStatus.REQUIRES_HUMAN],
        "degraded": failed > 0 and usable > 0,
        "all_failed": all_failed,
        "provider_failed": failed > 0,
        "no_execution": attempted == 0,
        "retrieval_incomplete_budget": any(
            item.status == SearchExecutionStatus.NOT_RUN
            and item.parameters.get("not_run_reason") == "retrieval_incomplete_budget"
            for item in executions
        ),
    }


class DatabaseSearchTool:
    name = "database_search"
    args_schema = DatabaseSearchArguments

    def __init__(
        self,
        tools_by_source: Mapping[str, StructuredSourceRetrievalTool],
        reference_store: ReferenceStore,
    ) -> None:
        normalized = {key.strip().lower(): value for key, value in tools_by_source.items()}
        if not normalized:
            raise ValueError("at least one database source is required")
        for source_id, tool in normalized.items():
            if source_id != tool.source_id:
                raise ValueError(
                    f"database source key {source_id!r} does not match tool {tool.source_id!r}"
                )
            if tool.reference_store is not reference_store:
                raise ValueError("all database retrieval tools must share reference_store")
        self.tools_by_source = normalized
        self.reference_store = reference_store
        available = ", ".join(sorted(normalized))
        self.description = (
            "Search configured scholarly databases and save candidate Works. "
            f"Use ONLY these source_id values: {available}. "
            "Candidate sources alone do not constitute Evidence. When artifact_ids are returned, the next tool call "
            "MUST use reader on one returned Artifact. MUST NOT continue searching first. "
            "The SearchPlan is fixed for the Research Task. Repeated source_id calls reuse ONLY fully successful results, including zero hits. "
            "Failures and partial successes are uncached. Retry transient errors using provider backoff. For other errors, PREFER changing databases. "
            "After success, PREFER batch reading the existing candidates. A new task round can search again. "
            "The default returns candidate abstracts first. If abstracts cannot verify a specific Technical Feature, you MAY provide "
            "full_text_source_record_ids with up to four returned handles from the same database to acquire full text on demand. "
            "This mode does not issue a new search. You MUST read acquired originals with reader before relying on them as Evidence."
        )

    async def ainvoke(
        self,
        arguments: DatabaseSearchArguments,
        *,
        scope: TaskResearchRequest,
    ) -> ResearcherToolObservation:
        source_id = arguments.source_id
        try:
            retrieval = self.tools_by_source[source_id]
        except KeyError as exc:
            available = ", ".join(sorted(self.tools_by_source))
            raise ValueError(
                f"database source {source_id!r} is unavailable; configured: {available}"
            ) from exc

        started = time.monotonic()
        request = StructuredSourceRetrievalRequest(
                subject_paper_id=scope.subject_paper_id,
                run_id=scope.run_id,
                source_id=source_id,
                discovery_only=arguments.discovery_only,
                novelty_point=scope.novelty_point,
                research_task=scope.research_task,
                search_plan=scope.search_plan,
            )
        acquisition = bool(arguments.full_text_source_record_ids)
        bundle = (await retrieval.acquire_full_texts(request, arguments.full_text_source_record_ids)
                  if acquisition else await retrieval.ainvoke(request))
        artifacts_by_record: dict[str, list[str]] = {}
        for artifact in bundle.artifacts:
            if artifact.source_record_id is not None and artifact.provenance.get("material_representation") != "raw":
                artifacts_by_record.setdefault(artifact.source_record_id, []).append(
                    artifact.artifact_id
                )
        works = {work.work_id: work for work in bundle.works}
        items: list[DatabaseSearchItem] = []
        for record in bundle.source_records:
            if record.work_id is None or record.work_id not in works:
                continue
            work = works[record.work_id]
            preview = record.abstract[:500] if record.abstract else None
            items.append(
                DatabaseSearchItem(
                    source_record_id=record.source_record_id,
                    work_id=work.work_id,
                    title=work.title,
                    authors=work.authors,
                    publication_year=work.publication_year,
                    source_id=record.source_id,
                    access_status=record.access_status,
                    artifact_ids=sorted(artifacts_by_record.get(record.source_record_id, [])),
                    full_text_artifact_ids=[a.artifact_id for a in bundle.artifacts
                        if a.source_record_id == record.source_record_id and a.role.value in {"full_text", "extracted_text"}],
                    abstract_preview=preview,
                )
            )
        execution_summary = _summarize_search_executions(bundle.search_executions)
        if acquisition:
            # No search was attempted: retain real execution history without inventing queries.
            execution_summary["no_execution"] = False
        warnings = list(bundle.warnings)
        if execution_summary["degraded"]:
            warnings.append(
                "database search degraded: "
                f"{execution_summary['failed']}/{execution_summary['total']} "
                "search executions failed"
            )
        result = DatabaseSearchResult(
            source_id=source_id,
            results=items,
            warnings=warnings,
        )
        succeeded = not (
            execution_summary["no_execution"] or execution_summary["all_failed"]
        )
        if execution_summary["no_execution"]:
            summary = "Database retrieval failed: no search execution was produced"
            error = "no_search_execution: database search produced no search executions"
        elif execution_summary["all_failed"]:
            total = execution_summary["total"] - execution_summary["not_run"]
            summary = (
                f"Database retrieval failed: {total}/{total} search executions failed"
            )
            error = f"all {total} search executions failed"
        else:
            summary = f"Database search returned {len(items)} candidate Works"
            if acquisition:
                summary = f"On-demand acquisition returned {len(items)} Works with readable Artifacts. Abstracts were retained where full text was unavailable"
            error = None
            if execution_summary["degraded"]:
                summary += (
                    ". Some executions failed: "
                    f"{execution_summary['failed']}/{execution_summary['total']}"
                )
        return ResearcherToolObservation(
            tool_name=self.name,
            arguments=arguments.model_dump(mode="json"),
            succeeded=succeeded,
            summary=summary,
            payload={
                "research_bundle": bundle.model_dump(mode="json"),
                "execution_issues": [issue.model_dump(mode="json") for issue in bundle.execution_failures],
                "database_search_result": result.model_dump(mode="json"),
                "search_executions": [
                    item.model_dump(mode="json") for item in bundle.search_executions
                ],
                "source_records": [
                    item.model_dump(mode="json") for item in bundle.source_records
                ],
                "artifacts": [item.model_dump(mode="json") for item in bundle.artifacts],
                "execution_summary": execution_summary,
            },
            error=error,
            elapsed_ms=int((time.monotonic() - started) * 1_000),
        )

    def project_model_context(
        self, observation: ResearcherToolObservation
    ) -> dict[str, Any]:
        result = observation.payload["database_search_result"]
        return {
            "succeeded": observation.succeeded,
            "summary": observation.summary,
            "error": observation.error,
            "execution_summary": observation.payload["execution_summary"],
            "execution_issues": observation.payload.get("execution_issues", []),
            "result_marker": ("zero_hits" if observation.succeeded and not result["results"]
                              and not observation.payload["execution_summary"].get("degraded")
                              else "has_hits" if observation.succeeded and result["results"]
                              else "partial" if observation.succeeded else "failed"),
            "retrieval_status": (
                "PROVIDER_FAILED" if observation.payload["execution_summary"].get("provider_failed")
                else "ZERO_RESULT" if observation.succeeded and not result["results"]
                else "HAS_RESULTS" if observation.succeeded else "FAILED"
            ),
            "source_id": result["source_id"],
            "results": result["results"],
            "warnings": result["warnings"],
        }
