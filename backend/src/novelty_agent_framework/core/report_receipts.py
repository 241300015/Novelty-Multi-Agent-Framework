"""Reopen only report inputs, under their original task and card grants."""
from __future__ import annotations

from ..tools.evidence_card_builder import BoundQuote, EvidenceCardBuilder, normalize_quote_whitespace
from ..tools.reader import ReviewerReaderTool
from ..tools.reference_reader import ReferenceArtifactReaderTool
from .evidence_bindings import span_coordinates
from .evidence_sources import EvidenceSources, location_for_span
from .integrity_gates import verify_report_reads
from .publication_timing import TIME_FIELDS
from .reviewer_publication import ReviewDates
from .target_paper_identity import identity_from_paper


def _standard_selection(result, card, item, state, read, facts):
    p = item.provenance
    close, = [a for a in result.card_generation_audit if a.get("kind") == "research_close"]
    task, = [t for t in state["all_research_tasks"]
             if (t.novelty_point_id, t.task_id, t.attempt)
             == (card.novelty_point_id, card.task_id, close["attempt"])]
    expected = dict(paper_id=state["paper"].paper_id, run_id=state["run_id"], attempt=task.attempt,
                    point_id=card.novelty_point_id, task_id=card.task_id, invocation_id=p["invocation_id"])
    if (any(close[k] != v for k, v in expected.items())
            or p["receipt_id"] not in close["retained_receipts"]):
        raise ValueError("report receipt not retained in this invocation")
    # Interrupted tasks can retain independently verified receipts.
    audit, = [a for a in result.card_generation_audit if a.get("receipt_id") == p["receipt_id"]]
    ref = p["span_ref"]
    span = BoundQuote(read, item.locator.char_start - read.char_start, item.locator.char_end - read.char_start)
    binding = {
        **span_coordinates(span, facts["source_record_id"]), "start": span.start, "end": span.end,
        **{k: facts[k] for k in ("artifact_version_sha256", "source_identity_sha256",
                                  "version_label", "source_field", *TIME_FIELDS)},
        "location": p["location"],
    }
    if (audit["invocation_id"] != p["invocation_id"] or audit["card_ids"] != [card.card_id]
            or ref not in audit["selected_options"] or ref != p["quotation_option_id"]
            or item.quote != span.text or audit["options"][ref] != binding
            or any(p[k] != v for k, v in binding.items())):
        raise ValueError("report selection differs from the registered span")
    # The original candidate handle is not a new grant. Compare only the
    # local map and intersecting origins reproduced from the selected read.
    local = location_for_span(facts, item.locator.char_start, item.locator.char_end)
    if any(p["location"].get(k) != v for k, v in local.items()):
        raise ValueError("report source map changed")


def _original(result, item):
    p = item.provenance
    namespace = p.get("artifact_namespace", "research_reference")
    # Legacy traces can record a repeated or reused read more than once.
    matches = [r for r in result.read_results if r.namespace.value == namespace and r.read_id == p["read_id"]]
    if not matches or any(r != matches[0] for r in matches[1:]):
        raise ValueError("missing or conflicting original report read")
    read = matches[0]
    lo, hi = item.locator.char_start, item.locator.char_end
    if (item not in result.evidence or (read.work_id, read.artifact_id) != (item.work_id, item.artifact_id)
            or (read.char_start, read.char_end) != (p["read_char_start"], p["read_char_end"])
            or (lo, hi) != (p.get("quote_char_start", lo), p.get("quote_char_end", hi))
            or not read.char_start <= lo < hi <= read.char_end
            or normalize_quote_whitespace(read.text[lo-read.char_start:hi-read.char_start])
            != normalize_quote_whitespace(item.quote)):
        raise ValueError("report evidence differs from its task read")
    return read


def report_receipts(state, request, review, store, *, standard):
    verify_report_reads(request, review, store)
    sources = EvidenceSources(EvidenceCardBuilder(store), request, None, request.publication_cutoff_year,
                              target=identity_from_paper(state["paper"]))
    reader = ReviewerReaderTool(ReferenceArtifactReaderTool(store))
    dates = ReviewDates(request.subject_paper_id, request.publication_cutoff_year, root=store.output_root)
    review_versions = []
    verified = {}

    def reopen(read, legacy):
        key = read.namespace.value, read.read_id, legacy
        if key not in verified:
            facts = sources.verify(read, None, None, legacy_record=legacy)
            if facts is None:
                raise ValueError("ineligible report material")
            verified[key] = read, facts
        original, facts = verified[key]
        if read != original:
            raise ValueError("ambiguous report read")
        return facts

    evidence = {item.evidence_id: item for item in request.evidence}
    for card in request.cards:
        result, = [r for r in state["task_research_results"]
                   if (r.novelty_point_id, r.task_id) == (card.novelty_point_id, card.task_id)
                   and card in r.evidence_cards]
        has_close = any(a.get("kind") == "research_close" for a in result.card_generation_audit)
        for eid in card.evidence_ids:
            item = evidence[eid]
            p = item.provenance
            strict = standard or has_close or "receipt_id" in p or "invocation_id" in p
            read = _original(result, item)
            facts = reopen(read, not strict)
            if p.get("source_record_id") != facts["source_record_id"]:
                raise ValueError("report source record changed")
            if strict:
                _standard_selection(result, card, item, state, read, facts)
        additions = [e for e in review.review_evidence if e.origin_card_id == card.card_id]
        if additions:
            scope = request.model_copy(update={"cards": [card]})
            needed = {(e.namespace, e.artifact_id) for e in additions}
            allowed = {(m["namespace"], m["artifact_id"]) for m in reader.material_catalog(scope, only=needed)
                       if m["readable"] and m["content_hash"]}
            if not needed <= allowed:
                raise PermissionError("incremental read is no longer available to its card")
            # Reviewer may retain auxiliary metadata and unused reads. The
            # registration above already verifies the exact read and range.
            review_versions.extend(dates.material_fingerprint(*key) for key in sorted(needed))
    return [facts for _, facts in verified.values()], review_versions
