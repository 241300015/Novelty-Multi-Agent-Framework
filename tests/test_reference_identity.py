from datetime import datetime, timezone

import pytest

from novelty_agent_framework.schemas import (
    Artifact,
    ArtifactRole,
    ContentExtent,
    ExternalIdentifier,
    ReferenceManifest,
    Work,
)
from novelty_agent_framework.tools.reference_identity import (
    merge_manifest,
    normalize_doi,
    normalize_url,
    stable_id,
    work_identity,
)


def test_url_and_doi_identity_are_cross_source_stable():
    assert normalize_doi("https://doi.org/10.1000/XYZ") == "10.1000/xyz"
    canonical = normalize_url("HTTPS://Example.COM:443/a?utm_source=x&id=1#part")
    assert canonical == "https://example.com/a?id=1"
    assert work_identity(source_id="web:tavily", external_id="one", url=canonical) == work_identity(
        source_id="other", external_id="two", url="https://example.com/a?id=1"
    )
    doi = [ExternalIdentifier(namespace="doi", value="10.1000/xyz")]
    assert work_identity(source_id="x", external_id="one", url=canonical, identifiers=doi) == "doi:10.1000/xyz"


def test_manifest_merge_is_idempotent_and_rejects_artifact_conflict():
    now = datetime.now(timezone.utc)
    work = Work(work_id="wrk_1", work_type="webpage", title="Page")
    manifest = ReferenceManifest(subject_paper_id="p", updated_at=now, works=[work])
    artifact = Artifact(
        artifact_id="art_1",
        work_id="wrk_1",
        role=ArtifactRole.EXTRACTED_TEXT,
        media_type="text/plain",
        relative_path="documents/wrk_1/art_1.txt",
        sha256="a" * 64,
        content_extent=ContentExtent.UNKNOWN,
        acquired_at=now,
    )
    merged = merge_manifest(manifest, artifacts=[artifact])
    assert merge_manifest(merged, artifacts=[artifact]).artifacts == [artifact]
    with pytest.raises(ValueError, match="hash conflict"):
        merge_manifest(
            merged,
            artifacts=[artifact.model_copy(update={"sha256": "b" * 64})],
        )
    assert stable_id("wrk", "url:x") == stable_id("wrk", "url:x")
