"""Reader-facing fields shared by the concise report and its Markdown edition."""
from typing import Literal

from pydantic import BaseModel, Field


class FeatureComparison(BaseModel):
    feature: str
    reported_relation: str | None
    evidence_refs_verified: bool
    assessment: str


class WorkComparison(BaseModel):
    reference_number: int | None = None
    unlinked_work_id: str | None = None
    adoption_note: str | None = None
    identity_note: str | None = None
    contributions: list[str] = Field(default_factory=list)
    material_reviews: list[str] = Field(default_factory=list)
    material_note: str | None = None
    relevance: list[str] = Field(default_factory=list)
    features: list[FeatureComparison] = Field(default_factory=list)
    scope_note: str | None = None


class ConcisePoint(BaseModel):
    number: int
    claim: str
    review_status: str | None
    incomplete_reason: str | None
    verdict: str | None
    verdict_label: str
    summary: str
    verdict_reason: str | None
    evidence_note: str | None
    comparisons: list[WorkComparison] = Field(default_factory=list)


class Reference(BaseModel):
    number: int
    title: str
    links: list[str]
    contributions: list[str]


class SearchScope(BaseModel):
    sources: list[str]
    terms: list[str]
    planned_queries: list[str]
    metadata_sources: list[str]
    metadata_note: str


class ConciseReport(BaseModel):
    schema_version: Literal[1] = 1
    title: str
    title_en: str | None
    compiled_on: str
    purpose: str
    technical_summary: str
    scope: str
    search: SearchScope
    references: list[Reference]
    points: list[ConcisePoint]
    comparison_scope: str
    limitations: list[str]
    generation_note: str
