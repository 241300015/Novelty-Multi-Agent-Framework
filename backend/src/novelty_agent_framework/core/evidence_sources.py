"""Reopen original Reader slices before issuing or accepting standard evidence."""

from __future__ import annotations

from ..material_store import MaterialStore
from ..persistence import paper_workspace, reference_store_for_artifact_namespace
from ..schemas import ArtifactNamespace, EvidenceQuoteDraft, ReferenceReadResult
from ..schemas.failures import CodedFailure, FailureCode
from ..schemas.materials import MaterialRef
from ..schemas.reader import ReaderIssue, ReaderRead
from ..tools.record_reader import RecordReader
from ..tools.evidence_card_builder import _resolve_source_record
from .evidence_log import digest
from .paper_reading import PaperReader, latest_reading_reference
from .publication_timing import publication_timing
from .target_paper_identity import identity_from_paper, match_target


def target_identity(builder, request):
    if request.target_identity:
        return request.target_identity
    workspace = paper_workspace(request.subject_paper_id, output_root=builder.reference_store.output_root,
                                create=False)
    try:
        paper, _ = PaperReader(latest_reading_reference(workspace)).load()
    except (OSError, ValueError):
        return None
    if paper.paper_id != request.subject_paper_id:
        raise ValueError("target paper differs from the task")
    return identity_from_paper(paper)


def _verify_blocks(store, paper_id, read, record_id, page):
    """Replay each structural locator. A page number does not imply raw byte offsets."""
    handle = page.get("handle") or {}
    if (handle.get("source_record_id") != record_id or handle.get("work_id") != read.work_id
            or handle.get("parsed_sha256", handle.get("sha256")) != read.sha256
            or handle.get("parsed_id", read.artifact_id) != read.artifact_id):
        raise ValueError("candidate version differs from the selected artifact")
    reader = RecordReader(store, 16000)
    start = read.char_start
    citations = []
    for citation in page.get("citations", []):
        args = ReaderRead(operation="read", handle=handle, citation=citation, max_tokens=16000)
        observed = reader.read(paper_id, args)
        if isinstance(observed, ReaderIssue) or len(observed.blocks) != 1:
            raise ValueError("candidate block no longer replays")
        block = observed.blocks[0]
        if (block.locator.start != start or block.locator.end > read.char_end
                or block.content != read.text[start-read.char_start:block.locator.end-read.char_start]):
            raise ValueError("candidate block does not cover the original text")
        citations.append(block.model_dump(mode="json", include={"block_id", "locator"}))
        start = block.locator.end
    if start != read.char_end:
        raise ValueError("candidate citations do not cover the Reader slice")
    return {"handle": handle, "citations": citations}


class EvidenceSources:
    def __init__(self, builder, request, revalidate, cutoff, *, target=None):
        self.builder = builder
        self.request = request
        self.paper_id = request.subject_paper_id
        self.target = target if target is not None else target_identity(builder, request)
        self.revalidate = revalidate
        self.cutoff = cutoff

    def store(self, namespace):
        return reference_store_for_artifact_namespace(
            ArtifactNamespace(namespace), output_root=self.builder.reference_store.output_root,
        )

    def reopen(self, address):
        return self.store(address["namespace"]).read_document_slice(
            self.paper_id, artifact_id=address["artifact_id"], char_start=address["char_start"],
            max_chars=max(1, address["char_end"] - address["char_start"]),
        )

    def verify(self, read: ReferenceReadResult, record_id, page, *, legacy_record=False):
        """Return immutable location facts, or None for ineligible material such as web leads."""
        if self.revalidate is not None:
            self.revalidate(read.model_copy(deep=True))
        if not read.text.strip() or read.role.value == "metadata":
            return None
        address = read.model_dump(mode="json", exclude={"text"})
        current = self.reopen(address)
        if legacy_record and read.content_extent is None:
            # Older Reader receipts did not serialize this field. Bind the
            # current extent for subsequent checks without changing the receipt.
            read = read.model_copy(update={"content_extent": current.content_extent})
            address = read.model_dump(mode="json", exclude={"text"})
        if current != read:
            raise ValueError("Reader slice differs from the persisted original")
        indexes = self.builder._manifest_indexes(self.paper_id, [read])
        index = indexes[read.namespace]
        try:
            self.builder._matching_reads(
                EvidenceQuoteDraft(quote=read.text, interpretation="source admission", confidence=0),
                [read], indexes, self.request, exact_selection=True,
            )
        except CodedFailure as exc:
            if exc.code in {FailureCode.BUILDER_WEB_SUPPLEMENT, FailureCode.BUILDER_QUOTE_GENERATED}:
                return None
            raise
        artifact = index.artifacts[read.artifact_id]
        record = index.records.get(artifact.source_record_id)
        work = index.works.get(read.work_id)
        if legacy_record and work is not None:
            # Only the original legacy Builder contract admits a canonical Work record.
            record = _resolve_source_record(artifact, work, index.records)
        bound_record = record.source_record_id if record else artifact.source_record_id
        if record_id is not None and bound_record != record_id:
            raise ValueError("source record differs from the Reader artifact")
        if not work or (record and record.work_id != read.work_id):
            raise ValueError("missing or mismatched source work")
        if record is None and any(r.work_id == read.work_id for r in index.records.values()):
            # Legacy Builder can infer one of several records. That is insufficient
            # to establish the actual origin of a specific standard selection.
            raise ValueError("artifact lacks an explicit source record binding")
        if self.target is None:
            raise PermissionError("target identity unavailable for original-source verification")
        if any(match_target(self.target, item.model_dump(mode="json")) for item in (work, record) if item):
            raise PermissionError("target paper cannot be submitted as prior work")
        timing = publication_timing(self.cutoff, [item.publication_year for item in (work, record) if item])
        if timing["time_reason"] == "after_cutoff":
            raise PermissionError("source year exceeds the publication cutoff")

        store = self.store(read.namespace)
        if page is not None and not (
            artifact.source_field == "abstract" or artifact.provenance.get("material_representation") == "parsed"
        ):
            raise ValueError("candidate address cannot be attached to an unrelated text artifact")
        result = {
            "read": address, "source_record_id": bound_record,
            "source_field": artifact.source_field, "version_label": artifact.version_label,
            "artifact_version_sha256": digest(artifact.model_dump(mode="json")),
            "source_identity_sha256": digest(record.model_dump(mode="json", include={
                "source_id", "external_id", "source_kind", "identifiers",
            })) if record else None,
            **timing,
            "candidate_page": _verify_blocks(store, self.paper_id, read, artifact.source_record_id, page)
            if page is not None else None,
        }
        if artifact.provenance.get("material_representation") == "parsed":
            ref = MaterialRef.model_validate(artifact.provenance["material_ref"])
            if (ref.subject_paper_id != self.paper_id or ref.namespace != read.namespace
                    or ref.artifact_id != read.artifact_id or ref.sha256 != read.sha256):
                raise ValueError("parsed material address differs from the Reader artifact")
            parsed, _, mapping = MaterialStore(store).parsed(ref)
            if parsed.work_id != read.work_id or parsed.source_record_id != artifact.source_record_id:
                raise ValueError("parsed material belongs to a different source")
            result["source_ref"] = mapping.source_ref.model_dump(mode="json")
            result["map_sha256"] = parsed.source_map.sha256
            result["origins"] = [
                row.model_dump(mode="json") for row in mapping.entries
                if row.parsed_char_start < read.char_end and row.parsed_char_end > read.char_start
            ]
        return result


def location_for_span(facts, start: int, end: int) -> dict:
    """Keep only raw origins that intersect these decoded, half-open character coordinates."""
    location = {key: facts[key] for key in ("source_ref", "map_sha256") if key in facts}
    if "origins" in facts:
        location["origins"] = [row for row in facts["origins"]
                               if row["parsed_char_start"] < end and row["parsed_char_end"] > start]
    if page := facts["candidate_page"]:
        location["handle"] = page["handle"]
        location["citations"] = [row for row in page["citations"]
                                 if row["locator"]["start"] < end and row["locator"]["end"] > start]
    return location
