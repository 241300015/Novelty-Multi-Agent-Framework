"""Read-only checks for card quotations and retained point-level evidence."""
from __future__ import annotations

from pathlib import Path

from ..core.reviewer_publication import ReviewDates
from ..core.standard_loop import LoopState
from ..persistence import ReferenceStore, read_only_references
from ..schemas.domain import ReviewEvidence
from ..schemas.reviewer_handoff import SummaryRecheckTarget
from ..tools.reader import ReviewerReaderTool
from ..tools.reference_reader import ReferenceArtifactReaderTool


class ReviewHistory:
    def __init__(self, request, reader, dates):
        self.scope = request.model_copy(deep=True)
        self.reader = reader
        self.dates = dates
        self.sources = {card.card_id: {} for card in request.cards}

    def _binding(self, card_id, namespace, artifact_id, work_id, digest):
        key = namespace, artifact_id
        version = self.dates.source_version(namespace, artifact_id)
        previous = self.sources[card_id].get(key)
        if previous is not None:
            work, original, binding = previous
            if work != work_id or binding != version or (original and digest and original != digest):
                raise ValueError("Reviewer material changed between reads")
            digest = digest or original
        return key, (work_id, digest, version)

    def evidence(self, card_id, item):
        provenance = getattr(item, "provenance", {})
        namespace = getattr(item, "namespace", provenance.get("artifact_namespace", "research_reference"))
        digest = getattr(item, "artifact_hash", provenance.get("artifact_hash"))
        key, binding = self._binding(card_id, namespace, item.artifact_id, item.work_id, digest)
        _, _, version = binding
        if version is not None and isinstance(item, ReviewEvidence):
            fields = ("source_record_id", "version_label", "role", "content_extent")
            if any(version[field] != getattr(item, field) for field in fields):
                raise ValueError("Reviewer handoff no longer matches the read material")
        self.sources[card_id][key] = binding

    def register(self, ledger, raw, observation):
        card_id = self.scope.cards[0].card_id
        key, binding = self._binding(card_id, raw["namespace"], raw["artifact_id"], raw["work_id"], raw["sha256"])
        item = ledger.register(raw, observation)
        # Only accepted slices become dependencies, including an empty EOF receipt.
        self.sources[card_id][key] = binding
        return item

    def check(self, state: LoopState) -> None:
        if state.scope != self.scope:
            raise PermissionError("Reviewer input grant changed")
        if self.reader is None:
            return
        try:
            with read_only_references():
                self._check_sources(state.scope)
        except PermissionError:
            raise
        except (OSError, RuntimeError) as exc:
            raise ValueError("Reviewer material is unavailable") from exc

    def _check_sources(self, request):
        current = ReviewDates.for_request(request, self.reader)
        for card in request.cards:
            sources = self.sources[card.card_id]
            if not sources:
                continue
            # The live catalog verifies the files and the card's namespace, record
            # and version grants. Never pool permissions across sibling cards.
            scope = request.model_copy(update={"cards": [card]})
            catalog = {(m["namespace"], m["artifact_id"]): m
                       for m in self.reader.material_catalog(scope)}
            for (ns, aid), (work, digest, version) in sources.items():
                grant = catalog.get((ns, aid))
                if not grant or not grant["readable"] or grant["work_id"] != work:
                    raise PermissionError("Reviewer material is no longer authorized")
                # In-memory adapters can have no manifest or published content hash.
                if ((current.root is not None and (not version or not grant["content_hash"]))
                        or (digest and grant["content_hash"] and digest != grant["content_hash"])
                        or current.source_version(ns, aid) != version):
                    raise ValueError("Reviewer material version changed")


def summary_history(request, reader, dates, cards, verification, source_root):
    # The checkpoint's own files remain authoritative even with a different
    # or absent model-facing Reader. This adapter is only used for its catalog.
    if source_root is not None and (dates.root is None or Path(dates.root).resolve() != Path(source_root).resolve()):
        reader = ReviewerReaderTool(ReferenceArtifactReaderTool(ReferenceStore(source_root)))
    history = ReviewHistory(request, reader, dates)
    selected = {}
    for cid, card in cards.items():
        for handle in card["selected_evidence"]:
            eid = handle["evidence_id"]
            selected[cid, eid] = verification.sources[eid].model_copy(deep=True)
            history.evidence(cid, selected[cid, eid])

    def check(state: LoopState) -> None:
        if any(verification.sources.get(eid) != original for (_, eid), original in selected.items()):
            raise ValueError("Reviewer retained evidence changed")
        history.check(state)
        for row in state.records:
            if row.call.name != "reviewer_recheck" or row.view["status"] not in {"ok", "reused"}:
                continue
            # Recheck the exact card/Work/feature grant without appending another record.
            target = SummaryRecheckTarget.model_validate(row.arguments)
            if any((target.card_id, eid) not in selected for eid in target.evidence_ids):
                raise PermissionError("Reviewer recheck is outside the retained handoff")
            verification.measure(target)

    return check
