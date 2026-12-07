"""Project point-level Harness adoption without changing retained card facts."""
from collections.abc import Mapping


def card_available_for_report(card_id: str, state: Mapping) -> bool:
    if "gate_status" in state:
        return state["gate_status"] == "passed" and card_id in state.get("candidate_card_ids", [])
    if card_id in state.get("discarded_card_ids", []):
        return False
    # Pending/failed summaries still expose undiscarded partial card results.
    # An absent state belongs to the legacy contract, not an empty adoption.
    if state.get("stage") in {"draft", "complete"} and "adopted_card_ids" in state:
        return card_id in state["adopted_card_ids"]
    return True


def report_evidence_cards(cards, reviews):
    states = {r.novelty_point_id: review_report_state(r) for r in reviews}
    return [c for c in cards if card_available_for_report(
        c.card_id, states.get(c.novelty_point_id, {}))]


def _short(values, *, items=8, length=220):
    return [value[:length] for value in values[:items]]


def report_point_context(point):
    return {
        "point_id": point.point_id,
        "claim": point.claim[:700],
        "claim_en": (point.claim_en or "")[:700],
        "technical_features": _short(point.technical_features, items=12),
        "technical_features_en": _short(point.technical_features_en, items=12),
    }


def report_card_context(card):
    return {
        "card_id": card.card_id, "novelty_point_id": card.novelty_point_id,
        "document_title": card.document_title[:240], "main_contribution": card.main_contribution[:240],
        "overlaps": _short(card.overlaps, items=3, length=140),
        "differences": _short(card.differences, items=3, length=140),
        "evidence_ids": card.evidence_ids,
        "sources": [{"location": source.location, "quote_excerpt": (source.quote or "")[:140]}
                    for source in card.sources[:2]],
    }


def report_review_context(review):
    """Project cited comparisons and excerpts, leaving the audit ledger in the review."""
    comparisons = [{**row.model_dump(mode="json"), "reason": row.reason[:120]}
                   for row in review.feature_comparisons]
    works = [{**row.model_dump(mode="json"), "relevance_reason": row.relevance_reason[:120]}
             for row in review.highly_relevant_works]
    cited = {eid for row in comparisons for eid in row["evidence_refs"]}
    cited.update(eid for work in works for eid in work["evidence_ids"])
    disposition = review_report_state(review)
    return {
        "novelty_point_id": review.novelty_point_id, "status": review.status.value,
        "verdict": review.verdict, "verdict_reason": (review.verdict_reason or "")[:600],
        "confidence": review.confidence, "incomplete_reason": review.incomplete_reason,
        "feature_comparisons": comparisons, "highly_relevant_works": works,
        "review_evidence": [
            {**row.model_dump(mode="json", include={
                "evidence_id", "origin_card_id", "work_id", "artifact_id", "namespace",
                "char_start", "char_end", "role"}),
             "quote_excerpt": row.exact_quote[:140]}
            for row in review.review_evidence if row.evidence_id in cited
            and card_available_for_report(row.origin_card_id, disposition)
        ],
    }


def report_adoption_state(data, conclusion):
    """Older reports may retain the state only in the same-run review artifact."""
    if conclusion.get("report_disposition") is not None:
        return conclusion["report_disposition"]
    if conclusion.get("summary_harness_state"):
        return conclusion["summary_harness_state"]
    return next((r.get("report_disposition") or r.get("summary_harness_state", {})
                 for r in data.get("reviews", {}).get("reviews", [])
                 if r.get("novelty_point_id") == conclusion.get("novelty_point_id")), {})


def review_report_state(review):
    if review.report_disposition is not None:
        return review.report_disposition.model_dump(mode="json")
    return review.summary_harness_state
