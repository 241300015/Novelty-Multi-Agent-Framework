"""Resolve dates only from a bound artifact's Work and its own source record."""
from __future__ import annotations

from ..persistence import reference_store_for_artifact_namespace
from .publication_timing import publication_timing
from .review_validation import has_complete_work_coverage


class ReviewDates:
    """Per-invocation lookup. A checked checkpoint supplies the same source metadata."""

    def __init__(self, paper_id, cutoff, *, root=None, snapshot=None):
        self.paper_id = paper_id
        self.cutoff = cutoff
        self.root = root
        self.snapshot = snapshot
        self.manifests = {}

    @classmethod
    def for_request(cls, request, reader, *, snapshot=None):
        store = getattr(getattr(reader, "reader", None), "reference_store", None)
        return cls(request.subject_paper_id, request.publication_cutoff_year,
                   root=getattr(store, "output_root", None), snapshot=snapshot)

    def _metadata(self, namespace, artifact_id):
        if self.snapshot is not None:
            entry = self.snapshot.get(f"{namespace}:{artifact_id}")
            if entry is None:
                raise ValueError("missing verified publication source")
            return entry["artifact"], entry["work"], entry["source_record"]
        if self.root is None:
            return None
        if namespace not in self.manifests:
            store = reference_store_for_artifact_namespace(namespace, output_root=self.root)
            try:
                manifest = store.load_manifest(self.paper_id)
            except (OSError, ValueError):
                return None
            self.manifests[namespace] = (
                {a.artifact_id: a for a in manifest.artifacts},
                {w.work_id: w for w in manifest.works},
                {r.source_record_id: r for r in manifest.source_records},
            )
        artifacts, works, records = self.manifests[namespace]
        artifact = artifacts.get(artifact_id)
        if artifact is None or artifact.work_id not in works:
            # Opening an authorized original can register a parsed artifact on demand.
            self.manifests.pop(namespace, None)
            return None
        record = records.get(artifact.source_record_id)
        return (artifact.model_dump(mode="json"), works[artifact.work_id].model_dump(mode="json"),
                record.model_dump(mode="json") if record else None)

    def material_fingerprint(self, namespace, artifact_id):
        """Bind the live artifact, Work and record across report dispatches."""
        from .evidence_log import digest
        metadata = self._metadata(namespace, artifact_id)
        if metadata is None:
            raise ValueError("missing report material")
        return digest(metadata)

    def source_version(self, namespace, artifact_id):
        """Pin the material binding and the publication facts used for this comparison."""
        metadata = self._metadata(namespace, artifact_id)
        if metadata is None:
            return None
        artifact, work, record = metadata
        fields = ("sha256", "work_id", "source_record_id", "version_label", "role", "content_extent")
        return {
            **{key: artifact[key] for key in fields},
            "work_year": work.get("publication_year"),
            "record": (record["work_id"], record.get("publication_year")) if record else None,
        }

    def resolve(self, namespace, artifact_id, work_id, *, sha256=None, provenance=None):
        known = (provenance or {}).get("publication_years")
        if provenance and provenance.get("publication_cutoff_year", self.cutoff) != self.cutoff:
            raise ValueError("publication cutoff differs from the source receipt")
        metadata = self._metadata(namespace, artifact_id)
        if metadata is None:
            # Old receipts may retain a useful year even after the original is
            # unavailable. A copied time_relation is never proof of precedence.
            timing = publication_timing(self.cutoff, known if isinstance(known, list) else [], verified=False)
        else:
            artifact, work, record = metadata
            if (artifact["artifact_id"] != artifact_id or artifact["work_id"] != work_id
                    or work["work_id"] != work_id or (sha256 and artifact["sha256"] != sha256)
                    or (provenance and provenance.get("source_record_id", artifact["source_record_id"])
                        != artifact["source_record_id"])
                    or (record and (record["work_id"] != work_id
                                    or record["source_record_id"] != artifact["source_record_id"]))):
                raise ValueError("publication metadata does not belong to this evidence")
            timing = publication_timing(self.cutoff, [s.get("publication_year") for s in (work, record) if s])
            if known is not None and known != timing["publication_years"]:
                raise ValueError("publication years differ from the source receipt")
            if timing["time_reason"] == "after_cutoff":
                raise ValueError("source year exceeds the publication cutoff")
        return {"work_id": work_id, **timing}

    def evidence(self, item):
        provenance = getattr(item, "provenance", {})
        namespace = getattr(item, "namespace", provenance.get("artifact_namespace", "research_reference"))
        return self.resolve(namespace, item.artifact_id, item.work_id, provenance=provenance,
                            sha256=getattr(item, "artifact_hash", provenance.get("artifact_hash")))

    def verify_review(self, review, point, evidence):
        """Rebuild every adopted date at publication, including incremental Reviewer reads."""
        claimed = review.summary_harness_state["publication_timing"]
        available = {item.evidence_id: item for item in (*evidence, *review.review_evidence)}
        ids = {eid for work in review.highly_relevant_works for eid in work.evidence_ids}
        ids.update(eid for item in review.feature_comparisons for eid in item.evidence_refs)
        actual = {eid: self.evidence(available[eid]) for eid in ids}
        if claimed != actual:
            raise ValueError("publication facts do not match adopted evidence")
        if review.verdict and review.verdict.value == "not_novel":
            if not has_earlier_coverage(review, point, actual):
                raise ValueError("technical coverage does not establish publication order")


def has_earlier_coverage(review, point, timing):
    authors = [item for item in review.feature_comparisons if item.source_context == "author_method"
               and all(timing[eid]["time_relation"] == "earlier_year" for eid in item.evidence_refs)]
    return has_complete_work_coverage(review.model_copy(update={"feature_comparisons": authors}), point)
