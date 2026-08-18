"""Manifest 约束下的网页获取、Artifact 持久化与 Bundle 映射。"""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from typing import Awaitable, Callable

from ..persistence import ReferenceStore
from ..ports import BrowserClient
from ..schemas import (
    AccessStatus,
    Artifact,
    ArtifactRole,
    BrowserAcquisitionRequest,
    BrowserAcquisitionResult,
    BrowserActionLog,
    BrowserClientRequest,
    BrowserStatus,
    ContentExtent,
    ResearchBundle,
    SourceRecord,
    ExternalIdentifier,
)
from .chinese_open_routes import ScholarlyPageMetadataExtractor
from .reference_identity import normalize_doi
from .reference_identity import merge_manifest, stable_id
from .web_security import redact_web_error, validate_public_url


class BrowserTool:
    name = "browser"

    def __init__(
        self,
        client: BrowserClient,
        reference_store: ReferenceStore,
        *,
        max_html_bytes: int = 2_000_000,
        max_text_chars: int = 100_000,
        max_actions: int = 5,
        url_validator: Callable[[str], Awaitable[str]] = validate_public_url,
    ) -> None:
        self.client = client
        self.reference_store = reference_store
        self.max_html_bytes = max_html_bytes
        self.max_text_chars = max_text_chars
        self.max_actions = min(max_actions, 5)
        self.url_validator = url_validator

    async def ainvoke(self, request: BrowserAcquisitionRequest) -> tuple[ResearchBundle, BrowserAcquisitionResult]:
        request = BrowserAcquisitionRequest.model_validate(request)
        if len(request.arguments.actions) > self.max_actions:
            raise ValueError("browser action budget exceeded")
        manifest = self.reference_store.load_manifest(request.subject_paper_id)
        record = next(
            (item for item in manifest.source_records if item.source_record_id == request.arguments.source_record_id),
            None,
        )
        if record is None:
            raise ValueError(f"unknown source_record_id {request.arguments.source_record_id!r}")
        target = record.full_text_url or record.landing_url
        if not target:
            raise ValueError(f"source record {record.source_record_id!r} has no browseable URL")
        if record.provenance.get("route_automation") == "public_metadata_only":
            warning = "this source route permits public metadata only; login or application requires human handling"
            result = BrowserAcquisitionResult(
                source_record_id=record.source_record_id,
                initial_url=target,
                final_url=target,
                status=BrowserStatus.REQUIRES_HUMAN,
                warnings=[warning],
            )
            return ResearchBundle(
                bundle_id=stable_id("bnd", request.run_id, record.source_record_id, "requires-human"),
                producer=self.name,
                works=[item for item in manifest.works if item.work_id == record.work_id],
                source_records=[record],
                warnings=[warning],
            ), result
        initial_url = await self.url_validator(target)
        response = await self.client.acquire(
            BrowserClientRequest(url=initial_url, actions=request.arguments.actions)
        )
        final_url = await self.url_validator(response.final_url)
        now = datetime.now(timezone.utc)
        warnings = list(response.warnings)
        scholarly = ScholarlyPageMetadataExtractor.extract(response.html)
        warnings.extend(scholarly.warnings)
        canonical_url = final_url
        if scholarly.canonical_url:
            try:
                canonical_url = await self.url_validator(scholarly.canonical_url)
            except Exception:
                warnings.append("scholarly canonical URL failed safety validation")
        pdf_url = record.full_text_url
        if scholarly.pdf_url:
            try:
                pdf_url = await self.url_validator(scholarly.pdf_url)
            except Exception:
                warnings.append("scholarly PDF URL failed safety validation")
        identifiers = list(record.identifiers)
        if scholarly.doi:
            doi = ExternalIdentifier(namespace="doi", value=normalize_doi(scholarly.doi))
            if (doi.namespace, doi.value) not in {(item.namespace, item.value) for item in identifiers}:
                identifiers.append(doi)
        artifacts: list[Artifact] = []
        if response.status in {BrowserStatus.SUCCEEDED, BrowserStatus.PARTIAL}:
            html = response.html.encode()[: self.max_html_bytes].decode("utf-8", errors="ignore")
            text = response.text[: self.max_text_chars]
            if len(html.encode()) < len(response.html.encode()):
                warnings.append("HTML content truncated")
            if len(text) < len(response.text):
                warnings.append("visible text truncated")
            html_artifact = self._save(
                request.subject_paper_id, record, ArtifactRole.RAW_HTML,
                "text/html", "html", html, now, None, warnings,
            )
            artifacts.append(html_artifact)
            if text.strip():
                artifacts.append(
                    self._save(
                        request.subject_paper_id, record, ArtifactRole.EXTRACTED_TEXT,
                        "text/plain", "txt", text, now,
                        html_artifact.artifact_id, warnings,
                    )
                )
            else:
                warnings.append("browser extracted no visible text")
        updated_record = record.model_copy(
            update={
                "title": scholarly.title or response.title.strip() or record.title,
                "landing_url": canonical_url,
                "full_text_url": pdf_url,
                "identifiers": identifiers,
                "access_status": (
                    AccessStatus.FULL_TEXT_ACQUIRED
                    if any(item.role == ArtifactRole.EXTRACTED_TEXT for item in artifacts)
                    else AccessStatus.AUTH_REQUIRED
                    if response.status == BrowserStatus.REQUIRES_HUMAN
                    else AccessStatus.FAILED
                    if response.status == BrowserStatus.FAILED
                    else record.access_status
                ),
                "observed_at": now,
                "provenance": {
                    **record.provenance,
                    "browser_final_url": final_url,
                    "scholarly_metadata": scholarly.model_dump(mode="json"),
                },
            }
        )
        if artifacts or updated_record != record:
            merged = merge_manifest(
                manifest, source_records=[updated_record], artifacts=artifacts
            )
            try:
                self.reference_store.persist_manifest(request.subject_paper_id, merged)
            except Exception:
                existing_ids = {item.artifact_id for item in manifest.artifacts}
                for artifact in artifacts:
                    if artifact.artifact_id not in existing_ids:
                        self.reference_store.discard_document(request.subject_paper_id, artifact)
                raise
        safe_logs = [
            BrowserActionLog(
                action=item.action,
                selector_summary=(item.selector_summary or "")[:80] or None,
                elapsed_ms=item.elapsed_ms,
                succeeded=item.succeeded,
                error=(redact_web_error(item.error) if item.error else None),
            )
            for item in response.action_log
        ]
        result = BrowserAcquisitionResult(
            source_record_id=record.source_record_id,
            initial_url=initial_url,
            final_url=final_url,
            status_code=response.status_code,
            title=response.title,
            content_type=response.content_type,
            status=response.status,
            artifact_ids=[item.artifact_id for item in artifacts],
            action_log=safe_logs,
            warnings=warnings,
            elapsed_ms=response.elapsed_ms,
        )
        bundle = ResearchBundle(
            bundle_id=stable_id("bnd", request.run_id, record.source_record_id, *(item.artifact_id for item in artifacts)),
            producer=self.name,
            works=[item for item in manifest.works if item.work_id == record.work_id],
            source_records=[updated_record],
            artifacts=artifacts,
            evidence=[],
            warnings=warnings,
        )
        return bundle, result

    def _save(
        self, paper_id: str, record: SourceRecord, role: ArtifactRole,
        media_type: str, extension: str, content: str, acquired_at: datetime,
        derived_from: str | None, warnings: list[str],
    ) -> Artifact:
        if record.work_id is None:
            raise ValueError("browser source record is not bound to a work")
        digest = hashlib.sha256(content.encode()).hexdigest()
        artifact_id = stable_id("art", record.work_id, role.value, digest)
        path = self.reference_store.write_document(
            paper_id, work_id=record.work_id, artifact_id=artifact_id,
            extension=extension, content=content,
        )
        return Artifact(
            artifact_id=artifact_id,
            work_id=record.work_id,
            source_record_id=record.source_record_id,
            role=role,
            media_type=media_type,
            relative_path=f"documents/{record.work_id}/{path.name}",
            sha256=digest,
            byte_size=len(content.encode()),
            version_label=f"sha256:{digest[:12]}",
            content_extent=ContentExtent.PARTIAL,
            derived_from_artifact_id=derived_from,
            acquired_at=acquired_at,
            extraction_warnings=list(dict.fromkeys(warnings)),
            provenance={"producer": self.name, "untrusted_external_content": True},
        )
