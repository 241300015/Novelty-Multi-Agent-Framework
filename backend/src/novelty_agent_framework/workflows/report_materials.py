"""Keep the report's adopted material grants live across counting, splitting and correction."""
from __future__ import annotations

from backend.env.dispatch_limits import DispatchStopped

from ..core.evidence_log import digest
from ..core.publication_timing import cutoff_from_paper
from ..core.report_adoption import report_evidence_cards, report_review_context
from ..core.report_receipts import report_receipts
from ..core.reviewer_publication import ReviewDates
from ..persistence import read_only_references
from ..schemas import NoveltyPointReview, NoveltyPointReviewRequest


class ReportMaterialStop(DispatchStopped):
    """Only bounded diagnostics may leave the failed read-only check."""

    def __init__(self, stage, reason, point_index):
        self.detail = {"stage": stage, "reason": reason, "point_index": point_index}
        super().__init__(f"report.material_verification_failed/{stage}/{reason}")


def _inputs(state):
    reviews = state.get("novelty_reviews", [])
    cards = report_evidence_cards(state.get("evidence_cards", []), reviews)
    points = {p.point_id: p for p in state.get("novelty_points", [])}
    if (len({r.novelty_point_id for r in reviews}) != len(reviews)
            or len({c.card_id for c in cards}) != len(cards)
            or not {c.novelty_point_id for c in cards} <= {r.novelty_point_id for r in reviews}):
        raise ValueError("ambiguous report scope")
    for source in reviews:
        review = NoveltyPointReview.model_validate(report_review_context(source))
        pid = review.novelty_point_id
        selected = [c for c in cards if c.novelty_point_id == pid]
        ids = {eid for c in selected for eid in c.evidence_ids}
        yield review, NoveltyPointReviewRequest(
            subject_paper_id=state["paper"].paper_id, novelty_point=points[pid],
            publication_cutoff_year=cutoff_from_paper(state["paper"]),
            tasks=[t for t in state.get("all_research_tasks", []) if t.novelty_point_id == pid],
            cards=selected, evidence=[e for e in state.get("raw_evidence", []) if e.evidence_id in ids],
        )


def report_material_check(state, store, *, standard=False):
    # The owner runs the first check synchronously before any worker inherits it.
    # Every partition depends on the same adoption decision and must still match it.
    pinned = None

    def check():
        nonlocal pinned
        stage = "scope"
        index = None
        try:
            with read_only_references():
                current = []
                for index, (review, request) in enumerate(list(_inputs(state))):
                    stage = "receipts"
                    facts = report_receipts(state, request, review, store, standard=standard)
                    stage = "publication"
                    status = review.summary_harness_state
                    if status.get("execution_mode") == "standard" and status.get("stage") == "complete":
                        dates = ReviewDates(request.subject_paper_id, request.publication_cutoff_year,
                                            root=store.output_root)
                        dates.verify_review(review, request.novelty_point, request.evidence)
                    current.append(digest([request.model_dump(mode="json"), review.model_dump(mode="json"), facts]))
                stage = "changed"
                if pinned is not None:
                    index = None
                    for index, (before, after) in enumerate(zip(pinned, current, strict=True)):
                        if before != after:
                            raise ValueError("report adoption or material changed")
                pinned = current
        except Exception as exc:
            # Never copy material or an untrusted filesystem error into model diagnostics.
            reason = "missing" if isinstance(exc, FileNotFoundError) else (
                "permission" if isinstance(exc, PermissionError) else "invalid")
            raise ReportMaterialStop(stage, reason, index) from None

    return check
