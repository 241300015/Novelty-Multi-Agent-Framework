"""跨来源稳定身份、URL 规范化和 Manifest 幂等合并。"""

from __future__ import annotations

import hashlib
import posixpath
import re
from datetime import datetime, timezone
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from ..schemas import Artifact, ExternalIdentifier, ReferenceManifest, SourceRecord, Work

_TRACKING = {"gclid", "fbclid", "dclid", "msclkid"}


def stable_id(prefix: str, *parts: str) -> str:
    return f"{prefix}_{hashlib.sha256(chr(31).join(parts).encode()).hexdigest()[:24]}"


def normalize_doi(value: str) -> str:
    text = value.strip().lower()
    text = re.sub(r"^https?://(?:dx\.)?doi\.org/", "", text)
    return re.sub(r"^doi:\s*", "", text).strip()


def normalize_text(value: str) -> str:
    return " ".join(value.casefold().split())


def normalize_url(value: str) -> str:
    parts = urlsplit(value.strip())
    scheme = parts.scheme.lower()
    host = (parts.hostname or "").encode("idna").decode("ascii").lower()
    port = parts.port
    netloc = host
    if port is not None and not ((scheme == "http" and port == 80) or (scheme == "https" and port == 443)):
        netloc = f"{host}:{port}"
    path = parts.path or "/"
    path = posixpath.normpath(path)
    if parts.path.endswith("/") and not path.endswith("/"):
        path += "/"
    query = urlencode(
        [
            (key, item)
            for key, item in parse_qsl(parts.query, keep_blank_values=True)
            if not key.lower().startswith("utm_") and key.lower() not in _TRACKING
        ],
        doseq=True,
    )
    return urlunsplit((scheme, netloc, path, query, ""))


def work_identity(*, source_id: str, external_id: str, url: str | None = None, identifiers: list[ExternalIdentifier] | None = None) -> str:
    doi = next(
        (normalize_doi(item.value) for item in identifiers or [] if item.namespace == "doi"),
        None,
    )
    if doi:
        return f"doi:{doi}"
    if source_id == "arxiv" and external_id:
        return f"arxiv:{external_id}"
    if url:
        return f"url:{normalize_url(url)}"
    return f"{source_id}:{external_id}"


def merge_manifest(
    manifest: ReferenceManifest,
    *,
    works: list[Work] | None = None,
    source_records: list[SourceRecord] | None = None,
    artifacts: list[Artifact] | None = None,
) -> ReferenceManifest:
    """按稳定 ID 合并；Artifact 同 ID 不同哈希时失败关闭。"""

    work_map = {item.work_id: item for item in manifest.works}
    record_map = {item.source_record_id: item for item in manifest.source_records}
    artifact_map = {item.artifact_id: item for item in manifest.artifacts}
    for item in works or []:
        work_map[item.work_id] = _prefer_work(work_map.get(item.work_id), item)
    for item in source_records or []:
        record_map[item.source_record_id] = item
    for item in artifacts or []:
        old = artifact_map.get(item.artifact_id)
        if old is not None and old.sha256 != item.sha256:
            raise ValueError(f"artifact {item.artifact_id} content hash conflict")
        artifact_map[item.artifact_id] = item
    return ReferenceManifest(
        schema_version=manifest.schema_version,
        subject_paper_id=manifest.subject_paper_id,
        updated_at=datetime.now(timezone.utc),
        works=list(work_map.values()),
        source_records=list(record_map.values()),
        artifacts=list(artifact_map.values()),
    )


def _prefer_work(old: Work | None, new: Work) -> Work:
    if old is None:
        return new
    identifiers = list(old.identifiers)
    known = {(item.namespace, item.value) for item in identifiers}
    identifiers.extend(item for item in new.identifiers if (item.namespace, item.value) not in known)
    return old.model_copy(
        update={
            "title": new.title if len(new.title) > len(old.title) else old.title,
            "authors": old.authors or new.authors,
            "publication_year": old.publication_year or new.publication_year,
            "identifiers": identifiers,
        }
    )
