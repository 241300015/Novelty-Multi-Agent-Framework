"""来源无关的学术题录校验契约。"""

from __future__ import annotations

from pydantic import Field

from .domain import StrictModel
from .references import NonEmptyStr, PublicationStage


class BibliographicCandidate(StrictModel):
    title: NonEmptyStr
    authors: list[NonEmptyStr] = Field(default_factory=list)
    publication_year: int | None = None


class ResolvedScholarlyMetadata(StrictModel):
    doi: NonEmptyStr
    title: NonEmptyStr
    authors: list[NonEmptyStr] = Field(default_factory=list)
    publication_year: int | None = None
    container_title: str | None = None
    issn: list[NonEmptyStr] = Field(default_factory=list)
    publisher: str | None = None
    work_type: str | None = None
    license_urls: list[NonEmptyStr] = Field(default_factory=list)
    abstract: str | None = None
    publication_stage: PublicationStage = PublicationStage.PUBLISHED
    match_confidence: float = Field(default=1.0, ge=0, le=1)
    provenance: dict = Field(default_factory=dict)
