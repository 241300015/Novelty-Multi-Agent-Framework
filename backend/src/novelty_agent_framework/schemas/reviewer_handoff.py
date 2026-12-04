"""Point synthesis inputs, deliberately separate from persisted reading records."""
from __future__ import annotations

from typing import Literal

from pydantic import Field, model_validator

from .domain import (
    StrictModel, FeatureComparison, RelevantWork, SupplementRequest,
    ReviewStatus, CardSupportStatus,
    NoveltyVerdict,
)


class SelectedEvidenceHandle(StrictModel):
    evidence_id: str
    work_id: str
    card_id: str


class DatedEvidenceHandle(SelectedEvidenceHandle):
    publication_cutoff_year: int | None
    publication_years: list[int]
    time_relation: Literal["earlier_year", "unverified"]
    time_reason: Literal["source_unverified", "target_year_unknown", "source_year_unknown",
                         "conflicting_years", "same_year", "earlier_year"]


class CardJudgmentHandoff(StrictModel):
    review_status: ReviewStatus
    support_status: CardSupportStatus | None = None
    support_reason: str
    highly_relevant_works: list[RelevantWork] = Field(default_factory=list)
    feature_comparisons: list[FeatureComparison] = Field(default_factory=list)
    supplement_request: SupplementRequest | None = None
    incomplete_reason: str | None = None
    limitations: list[str] = Field(default_factory=list)


class CardSummaryHandoff(StrictModel):
    contract_version: Literal["card_judgment_v1"] = "card_judgment_v1"
    index: int
    card_id: str
    novelty_point_id: str
    document_title: str
    status: Literal["completed", "failed"]
    review: CardJudgmentHandoff | None = None
    selected_evidence: list[SelectedEvidenceHandle | DatedEvidenceHandle] = Field(default_factory=list)
    error: str | None = None


class SummaryRecheckTarget(StrictModel):
    card_id: str = Field(min_length=1)
    work_id: str = Field(min_length=1)
    feature_id: str = Field(min_length=1)
    evidence_ids: list[str] = Field(min_length=1)
    question: str = Field(min_length=1)


class ReviewerSummaryNarrative(StrictModel):
    """Model-owned prose only; Harness supplies all card judgments and identities."""
    status: ReviewStatus
    verdict: NoveltyVerdict | None = None
    verdict_reason: str | None = None
    confidence: float | None = Field(default=None, ge=0, le=1)
    supplement_request: SupplementRequest | None = None


class StandardFeatureJudgment(FeatureComparison):
    source_context: Literal["author_method", "related_work", "baseline", "ablation", "unknown"]
    evidence_refs: list[str]


class StandardCardDraft(StrictModel):
    """One card's support and limits. The ledger owns all identities and quotations."""

    support_status: CardSupportStatus
    material_assessment: str = Field(min_length=1)
    material_evidence_ids: list[str]
    feature_judgments: list[StandardFeatureJudgment]
    supplement_request: SupplementRequest | None

    @model_validator(mode="after")
    def distinct_references(self):
        bindings = [self.material_evidence_ids, *(item.evidence_refs for item in self.feature_judgments)]
        if any(len(ids) != len(set(ids)) for ids in bindings):
            raise ValueError("cite each evidence_id at most once per binding")
        return self


class DiscardedCard(StrictModel):
    card_id: str = Field(min_length=1)
    reason: str = Field(min_length=1)


class StandardPointDraft(StrictModel):
    """Each completed handoff has exactly one disposition."""

    adopt: list[str]
    discard: list[DiscardedCard]
    narrative: ReviewerSummaryNarrative
