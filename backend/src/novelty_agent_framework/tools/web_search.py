"""网页发现工具：Provider 响应到可审计参考文献 Bundle。"""

from __future__ import annotations

import hashlib
from datetime import datetime, timezone
from typing import Awaitable, Callable
from urllib.parse import urlsplit

from ..persistence import ReferenceStore
from ..ports import WebSearchProvider
from ..schemas import (
    AccessStatus,
    Artifact,
    ArtifactRole,
    ContentExtent,
    ExternalIdentifier,
    ResearchBundle,
    SearchExecution,
    SearchExecutionStatus,
    SearchResultRef,
    SourceKind,
    SourceRecord,
    WebSearchProviderRequest,
    WebSearchRequest,
    Work,
    WorkType,
    PublicationStage,
)
from .chinese_open_routes import ChineseOpenRoute
from .reference_identity import merge_manifest, normalize_doi, stable_id, work_identity
from .web_security import redact_web_error, validate_public_url


class WebSearchTool:
    name = "web_search"

    def __init__(
        self,
        provider: WebSearchProvider,
        reference_store: ReferenceStore,
        *,
        max_results: int = 5,
        max_raw_content_chars: int = 50_000,
        url_validator: Callable[[str], Awaitable[str]] = validate_public_url,
        route_catalog: dict[str, ChineseOpenRoute] | None = None,
    ) -> None:
        self.provider = provider
        self.reference_store = reference_store
        self.max_results = max_results
        self.max_raw_content_chars = max_raw_content_chars
        self.url_validator = url_validator
        self.route_catalog = dict(route_catalog or {})

    async def ainvoke(self, request: WebSearchRequest) -> ResearchBundle:
        request = WebSearchRequest.model_validate(request)
        args = request.arguments
        route = self.route_catalog.get(args.route_id or "")
        if args.route_id and route is None:
            raise ValueError(f"unknown web route {args.route_id!r}")
        if route is not None and set(args.include_domains) - set(route.domains):
            raise ValueError("web route domains cannot be expanded by tool arguments")
        started = datetime.now(timezone.utc)
        execution_id = stable_id(
            "exec", request.run_id, self.provider.provider_id, args.query,
            str(started.timestamp()),
        )
        try:
            provider_args = args.model_dump(mode="python", exclude={"route_id"})
            provider_args["max_results"] = min(args.max_results, self.max_results)
            response = await self.provider.search(WebSearchProviderRequest(**provider_args))
        except Exception as exc:
            execution = SearchExecution(
                execution_id=execution_id,
                run_id=request.run_id,
                tool_name=self.name,
                source_id=f"web:{self.provider.provider_id}",
                query=args.query,
                parameters=_parameters(args),
                status=SearchExecutionStatus.FAILED,
                started_at=started,
                completed_at=datetime.now(timezone.utc),
                error=redact_web_error(exc),
            )
            return ResearchBundle(
                bundle_id=stable_id("bnd", execution_id),
                producer=self.name,
                search_executions=[execution],
                evidence=[],
                warnings=[execution.error or "web search failed"],
            )

        works: list[Work] = []
        records: list[SourceRecord] = []
        artifacts: list[Artifact] = []
        result_refs: list[SearchResultRef] = []
        warnings: list[str] = []
        seen_urls: set[str] = set()
        now = datetime.now(timezone.utc)
        for rank, hit in enumerate(response.hits, start=1):
            try:
                url = await self.url_validator(hit.url)
            except Exception as exc:
                warnings.append(f"result {rank} URL rejected: {redact_web_error(exc)}")
                continue
            if url in seen_urls:
                warnings.append(f"duplicate result URL skipped at rank {rank}")
                continue
            seen_urls.add(url)
            source_id = f"web:{self.provider.provider_id}"
            identifiers = _identifiers_from_url(url)
            identity = work_identity(
                source_id=source_id,
                external_id=url,
                url=url,
                identifiers=identifiers,
            )
            work_id = stable_id("wrk", identity)
            record_id = stable_id("src", source_id, url)
            stage = route.publication_stage if route else PublicationStage.UNKNOWN
            work = Work(
                work_id=work_id,
                work_type=WorkType.WEBPAGE,
                title=hit.title,
                identifiers=identifiers,
                publication_stage=stage,
                publication_stage_provenance=(f"configured web route {route.route_id}" if route else None),
            )
            record = SourceRecord(
                source_record_id=record_id,
                work_id=work_id,
                source_id=source_id,
                source_kind=SourceKind.WEB,
                external_id=url,
                title=hit.title,
                abstract=hit.snippet or None,
                identifiers=identifiers,
                landing_url=url,
                access_status=(AccessStatus.FULL_TEXT_ACQUIRED if hit.raw_content else AccessStatus.METADATA_ONLY),
                observed_at=now,
                raw_metadata=hit.metadata,
                provenance={"provider": self.provider.provider_id, "original_url": hit.url},
                publication_stage=stage,
                publication_stage_provenance=(f"configured web route {route.route_id}" if route else None),
            )
            if route:
                record = record.model_copy(
                    update={
                        "provenance": {
                            **record.provenance,
                            "web_route_id": route.route_id,
                            "route_automation": route.automation,
                        }
                    }
                )
            works.append(work)
            records.append(record)
            result_refs.append(
                SearchResultRef(
                    source_record_id=record_id,
                    rank=rank,
                    score=hit.score,
                    snippet=(hit.snippet[:1000] if hit.snippet else None),
                )
            )
            if hit.snippet:
                artifacts.append(
                    self._save_text(
                        request.subject_paper_id, work_id, record_id,
                        ArtifactRole.SEARCH_SNIPPET, "text/plain", hit.snippet,
                        "txt", now, ContentExtent.PARTIAL,
                    )
                )
            if hit.raw_content:
                content = hit.raw_content[: self.max_raw_content_chars]
                truncated = len(content) < len(hit.raw_content)
                artifacts.append(
                    self._save_text(
                        request.subject_paper_id, work_id, record_id,
                        ArtifactRole.EXTRACTED_TEXT, "text/markdown", content,
                        "md", now,
                        ContentExtent.PARTIAL if truncated else ContentExtent.UNKNOWN,
                        ["provider raw content truncated"] if truncated else [],
                    )
                )
        status = (
            SearchExecutionStatus.SUCCEEDED
            if result_refs and not warnings
            else SearchExecutionStatus.PARTIAL
            if result_refs
            else SearchExecutionStatus.FAILED
        )
        execution = SearchExecution(
            execution_id=execution_id,
            run_id=request.run_id,
            tool_name=self.name,
            source_id=f"web:{self.provider.provider_id}",
            query=args.query,
            parameters=_parameters(args),
            status=status,
            started_at=started,
            completed_at=datetime.now(timezone.utc),
            results=result_refs,
            error=(warnings[0] if status == SearchExecutionStatus.FAILED and warnings else None),
        )
        original_manifest = self.reference_store.load_manifest(request.subject_paper_id)
        manifest = merge_manifest(
            original_manifest,
            works=works, source_records=records, artifacts=artifacts,
        )
        try:
            self.reference_store.persist_manifest(request.subject_paper_id, manifest)
        except Exception:
            existing_ids = {item.artifact_id for item in original_manifest.artifacts}
            for artifact in artifacts:
                if artifact.artifact_id not in existing_ids:
                    self.reference_store.discard_document(request.subject_paper_id, artifact)
            raise
        return ResearchBundle(
            bundle_id=stable_id("bnd", execution_id),
            producer=self.name,
            search_executions=[execution],
            works=works,
            source_records=records,
            artifacts=artifacts,
            evidence=[],
            warnings=warnings,
        )

    def _save_text(
        self, paper_id: str, work_id: str, record_id: str,
        role: ArtifactRole, media_type: str, content: str, extension: str,
        acquired_at: datetime, extent: ContentExtent,
        warnings: list[str] | None = None,
    ) -> Artifact:
        digest = hashlib.sha256(content.encode()).hexdigest()
        artifact_id = stable_id("art", work_id, role.value, digest)
        path = self.reference_store.write_document(
            paper_id, work_id=work_id, artifact_id=artifact_id,
            extension=extension, content=content,
        )
        return Artifact(
            artifact_id=artifact_id,
            work_id=work_id,
            source_record_id=record_id,
            role=role,
            media_type=media_type,
            relative_path=f"documents/{work_id}/{path.name}",
            sha256=digest,
            byte_size=len(content.encode()),
            version_label=f"sha256:{digest[:12]}",
            content_extent=extent,
            acquired_at=acquired_at,
            extraction_warnings=warnings or [],
            provenance={"producer": self.name},
        )


def _parameters(args) -> dict:
    return args.model_dump(mode="json", exclude={"query"}, exclude_none=True)


def _identifiers_from_url(url: str) -> list[ExternalIdentifier]:
    parts = urlsplit(url)
    if (parts.hostname or "").lower() in {"doi.org", "dx.doi.org"}:
        doi = normalize_doi(parts.path.lstrip("/"))
        if doi:
            return [ExternalIdentifier(namespace="doi", value=doi)]
    return []
