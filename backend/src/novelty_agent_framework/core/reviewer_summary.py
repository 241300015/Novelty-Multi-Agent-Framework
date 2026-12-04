"""Explicit card handoffs and on-demand verification of selected evidence.

Reading ledgers stay in the data plane. This module neither retrieves new papers
nor compresses source text, and never equates a valid citation with true support.
"""
from __future__ import annotations

import hashlib
import json
from copy import deepcopy

from .review_validation import feature_catalog
from .tool_call_harness import ToolCallBudgetExhausted
from ..schemas.domain import parse_card_review, ReviewerSupportReview, ReviewerSummaryDraft
from ..schemas.reviewer_handoff import CardSummaryHandoff, CardJudgmentHandoff, DatedEvidenceHandle, SelectedEvidenceHandle


def card_handoff(row, review, evidence):
    if review.incomplete_reason in {"technical_error", "budget_exhausted", "material_unavailable"}:
        return CardSummaryHandoff(**{key: row[key] for key in
            ("index", "card_id", "novelty_point_id", "document_title")}, status="failed",
            error=f"单卡判断未完成：{review.incomplete_reason}")
    selected = list(dict.fromkeys(
        [eid for work in review.highly_relevant_works for eid in work.evidence_ids]
        + [eid for feature in review.feature_comparisons for eid in feature.evidence_refs]))
    handles = []
    timing = getattr(review, "harness_state", {}).get("publication_timing", {})
    for eid in selected:
        item = evidence.get(eid)
        if item is None:
            raise ValueError("handoff cites an unknown evidence_id")
        quote = getattr(item, "exact_quote", getattr(item, "quote", ""))
        if not quote:
            raise ValueError("handoff selected evidence has no retained source text")
        if eid in timing:
            dated = DatedEvidenceHandle(evidence_id=eid, card_id=row["card_id"], **timing[eid])
            if dated.work_id != item.work_id:
                raise ValueError("publication facts belong to a different Work")
            handles.append(dated)
        else:
            handles.append(SelectedEvidenceHandle(evidence_id=eid, work_id=item.work_id, card_id=row["card_id"]))
    judgment = CardJudgmentHandoff(
        review_status=review.status,
        support_status=review.support_status if isinstance(review, ReviewerSupportReview) else None,
        support_reason=review.support_reason if isinstance(review, ReviewerSupportReview) else (review.verdict_reason or ""),
        highly_relevant_works=review.highly_relevant_works,
        feature_comparisons=review.feature_comparisons,
        supplement_request=review.supplement_request, incomplete_reason=review.incomplete_reason,
        limitations=[issue.message for issue in review.execution_issues])
    return CardSummaryHandoff(**{key: row[key] for key in
        ("index", "card_id", "novelty_point_id", "document_title", "status")},
        review=judgment, selected_evidence=handles)


def conflicts(cards, adopted):
    groups = {}
    for cid in adopted:
        for item in cards[cid]["review"]["feature_comparisons"]:
            key = (item["work_id"], item["feature_id"])
            groups.setdefault(key, set()).add((item["relation"], item["basis_type"], item["source_context"]))
    return [{"work_id": w, "feature_id": f} for (w, f), values in groups.items() if len(values) > 1]


def assemble_summary(point_id, cards, adopted, narrative):
    """Only identical structured facts collapse. The model cannot rewrite judgments."""
    facts = {}
    for field in ("feature_comparisons", "highly_relevant_works"):
        entries = [entry for cid in adopted for entry in cards[cid]["review"][field]]
        facts[field] = list({json.dumps(entry, sort_keys=True, ensure_ascii=False): deepcopy(entry)
                             for entry in entries}.values())
    return ReviewerSummaryDraft(novelty_point_id=point_id, **narrative.model_dump(), **facts)


class SummaryVerification:
    """Invocation-local retained-source verification and provenance checks."""
    def __init__(self, request, rows, *, max_chars, max_requests):
        self.request, self.rows = request, rows
        self.max_chars, self.max_requests = max_chars, max_requests
        self.chars = 0
        self.records = []
        self.by_card = {row["card_id"]: row for row in rows}
        self.features = {f["feature_id"] for f in feature_catalog(request.novelty_point)}
        self.sources = {e.evidence_id: e for e in request.evidence}
        for row in rows:
            if row.get("status") == "completed":
                for e in parse_card_review(row["review"]).review_evidence:
                    if e.evidence_id in self.sources and self.sources[e.evidence_id] != e:
                        raise ValueError("conflicting summary evidence identity")
                    self.sources[e.evidence_id] = e

    def _authorize(self, target, *, exact_feature):
        row = self.by_card.get(target.card_id)
        if row is None or row["status"] != "completed" or target.feature_id not in self.features:
            raise ValueError("summary recheck target is outside completed card/feature scope")
        handoff = CardSummaryHandoff.model_validate(row["handoff"])
        allowed = {e.evidence_id for e in handoff.selected_evidence if e.work_id == target.work_id}
        if not set(target.evidence_ids) <= allowed:
            raise ValueError("summary recheck evidence was not selected by this card and Work")
        if len(set(target.evidence_ids)) != len(target.evidence_ids):
            raise ValueError("duplicate summary recheck evidence")
        if exact_feature:
            matches = [f for f in handoff.review.feature_comparisons
                       if f.feature_id == target.feature_id and f.work_id == target.work_id] if handoff.review else []
            if len(matches) != 1 or not set(target.evidence_ids) <= set(matches[0].evidence_refs):
                raise ValueError("recheck requires evidence actually selected for this card, Work and feature")

    def _quote(self, eid):
        item = self.sources[eid]
        return getattr(item, "exact_quote", getattr(item, "quote", ""))

    def measure(self, target):
        """Authorize the exact feature and reserve lengths before copying quotations."""
        self._authorize(target, exact_feature=True)
        return sum(len(self._quote(eid)) for eid in target.evidence_ids)

    def inspect(self, target):
        self._authorize(target, exact_feature=True)
        return self._record(target)

    def _record(self, target):
        quotes = []
        for eid in target.evidence_ids:
            item = self.sources[eid]
            quote = self._quote(eid)
            quotes.append({"evidence_id": eid, "work_id": item.work_id,
                "quote": quote, "quote_sha256": hashlib.sha256(quote.encode()).hexdigest()})
        count = sum(len(q["quote"]) for q in quotes)
        record = {**target.model_dump(mode="json"), "quotes": quotes,
                  "source": "retained_card_evidence", "new_reader_call": False}
        return record, count

    def recheck(self, target):
        self._authorize(target, exact_feature=False)
        if len(self.records) >= self.max_requests:
            raise ToolCallBudgetExhausted("summary targeted verification request budget exhausted")
        record, count = self._record(target)
        if not count or self.chars + count > self.max_chars:
            # Never silently truncate a source and authorize its complete evidence ID.
            raise ToolCallBudgetExhausted("summary targeted verification text budget exhausted")
        self.chars += count
        self.records.append(record)
        return record

    def validate(self, review, *, adopted_card_ids=None):
        """With adopted_card_ids, accept only exact facts from those selected cards.

        Unscoped validation remains available for historical handoff audits.
        Free-form point reasoning remains semantic model work. This guard does not
        resolve the separately tracked point-level unknown/verdict policy.
        """
        origins = []
        handoffs = [CardSummaryHandoff.model_validate(row["handoff"]) for row in self.rows]
        if adopted_card_ids is not None:
            handoffs = [h for h in handoffs if h.card_id in adopted_card_ids]
        for work in review.highly_relevant_works:
            if adopted_card_ids is not None and not any(
                    h.review and work in h.review.highly_relevant_works for h in handoffs):
                raise ValueError("summary Work was not copied from an adopted card")
            permitted_for_work = set()
            for card_id in work.card_ids:
                handoff = next((h for h in handoffs if h.card_id == card_id), None)
                if handoff is None or not handoff.review:
                    raise ValueError("summary cites an incomplete card judgment")
                permitted = {e.evidence_id for e in handoff.selected_evidence if e.work_id == work.work_id}
                permitted_for_work.update(permitted)
                if not set(work.evidence_ids).intersection(permitted):
                    raise ValueError("summary Work cites evidence not selected by its card")
            if not set(work.evidence_ids) <= permitted_for_work:
                raise ValueError("summary Work includes evidence from an unlisted card")
        for item in review.feature_comparisons:
            candidates = [(h.card_id, f) for h in handoffs if h.review
                          for f in h.review.feature_comparisons
                          if (f.feature_id, f.work_id) == (item.feature_id, item.work_id)]
            matching = [cid for cid, f in candidates if f == item]
            relations = {(f.relation, f.basis_type, f.source_context) for _, f in candidates}
            checks = [r for r in self.records
                      if (r["feature_id"], r["work_id"]) == (item.feature_id, item.work_id)]
            verified = {q["evidence_id"] for r in checks for q in r["quotes"]}
            if adopted_card_ids is not None:
                if not matching:
                    raise ValueError("summary comparison was not copied from an adopted card")
                mode = "inherited"
            elif matching and len(relations) <= 1:
                mode = "inherited"
            elif item.evidence_refs and set(item.evidence_refs) <= verified:
                mode = "rechecked"
            elif item.relation == "unknown" and item.basis_type == "insufficient" and not item.evidence_refs:
                mode = "unresolved"
            else:
                raise ValueError("new, changed or conflicting feature judgment requires targeted verification")
            origins.append({"feature_id": item.feature_id, "work_id": item.work_id,
                "mode": mode, "card_ids": matching if mode == "inherited" else sorted({
                    r["card_id"] for r in checks if set(r["evidence_ids"]).intersection(item.evidence_refs)
                }) if mode == "rechecked" else [],
                "evidence_refs": item.evidence_refs})
        return origins
