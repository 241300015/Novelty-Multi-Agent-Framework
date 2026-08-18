"""可复现的检索范围与查询调整审计。"""

from __future__ import annotations

from typing import Any, Literal

from pydantic import Field, model_validator

from .domain import StrictModel
from .references import NonEmptyStr


class SearchScopeAudit(StrictModel):
    task_id: NonEmptyStr
    language: NonEmptyStr
    disciplines: list[NonEmptyStr] = Field(default_factory=list)
    geographic_scope: list[NonEmptyStr] = Field(default_factory=list)
    start_year: int | None = Field(default=None, ge=1000, le=3000)
    end_year: int | None = Field(default=None, ge=1000, le=3000)
    document_types: list[NonEmptyStr] = Field(default_factory=list)
    sources_planned: list[NonEmptyStr] = Field(default_factory=list)
    sources_actually_used: list[NonEmptyStr] = Field(default_factory=list)
    rationale: NonEmptyStr

    @model_validator(mode="after")
    def valid_years(self) -> SearchScopeAudit:
        if self.start_year and self.end_year and self.start_year > self.end_year:
            raise ValueError("start_year must not exceed end_year")
        return self


class QueryRevisionAudit(StrictModel):
    revision_id: NonEmptyStr
    source_id: NonEmptyStr
    previous_execution_id: NonEmptyStr | None = None
    reason: Literal[
        "too_many", "too_few", "zero_results", "low_relevance",
        "missing_document_type", "validator_gap",
    ]
    added_terms: list[NonEmptyStr] = Field(default_factory=list)
    removed_terms: list[NonEmptyStr] = Field(default_factory=list)
    changed_filters: dict[str, Any] = Field(default_factory=dict)
