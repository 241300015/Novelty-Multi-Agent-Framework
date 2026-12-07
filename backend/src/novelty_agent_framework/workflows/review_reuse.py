"""Fingerprint the exact card input and current materials for cross-round reuse."""
from hashlib import sha256
import json

from ..persistence import reference_store_for_artifact_namespace
from ..schemas.references import ArtifactNamespace


def _digest(value):
    return sha256(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":")).encode()).hexdigest()


def card_review_fingerprint(request, reference_store):
    paper_id = request.subject_paper_id
    addresses = {(e.provenance.get("artifact_namespace", "research_reference"), e.work_id)
                 for e in request.evidence}
    materials = []
    for namespace, work_id in sorted(addresses):
        store = reference_store_for_artifact_namespace(
            ArtifactNamespace(namespace), output_root=reference_store.output_root)
        try:
            manifest = store.load_manifest(paper_id)
        except (OSError, ValueError):
            materials.append([namespace, work_id, "manifest_unavailable"])
            continue
        work = next((w for w in manifest.works if w.work_id == work_id), None)
        artifacts = []
        for artifact in sorted(manifest.artifacts, key=lambda item: item.artifact_id):
            if artifact.work_id != work_id:
                continue
            try:
                _, _, contents = store.verify_artifact_file(paper_id, artifact.artifact_id)
                if artifact.media_type.startswith("text/") or artifact.media_type == "application/json":
                    contents.decode("utf-8")
                readable = True
            except (OSError, ValueError):
                readable = False
            artifacts.append([artifact.model_dump(mode="json"), readable])
        materials.append([namespace, work_id, work.publication_year if work else None, artifacts])
    return _digest([paper_id, request.novelty_point.model_dump(mode="json"),
                    request.cards[0].model_dump(mode="json"),
                    [e.model_dump(mode="json") for e in sorted(request.evidence, key=lambda e: e.evidence_id)],
                    materials])


def point_review_fingerprint(rows):
    return _digest(sorted(
        [(row["card_id"], row["input_fingerprint"], row["review"]) for row in rows],
        key=lambda row: row[0],
    ))
