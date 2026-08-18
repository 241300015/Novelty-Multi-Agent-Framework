"""Crossref REST API 题录/DOI 校验器；不承担全文检索。"""

from __future__ import annotations

import asyncio
import html
import os
import re
import time
from collections.abc import Mapping
from urllib.parse import quote

from ..schemas import PublicationStage
from ..schemas.scholarly import BibliographicCandidate, ResolvedScholarlyMetadata
from .reference_identity import normalize_doi, normalize_text
from .web_security import redact_web_error


class CrossrefMetadataResolver:
    def __init__(
        self,
        *,
        base_url: str = "https://api.crossref.org",
        contact_email: str | None = None,
        timeout: float = 15,
        max_retries: int = 2,
        min_interval: float = 0.2,
        transport=None,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.contact_email = contact_email
        self.timeout = timeout
        self.max_retries = max_retries
        self.min_interval = min_interval
        self.transport = transport
        self._last_request = 0.0

    async def resolve_doi(self, doi: str) -> ResolvedScholarlyMetadata | None:
        normalized = normalize_doi(doi)
        data = await self._get(f"{self.base_url}/works/{quote(normalized, safe='')}")
        message = data.get("message")
        return _map_crossref(message) if isinstance(message, dict) else None

    async def match_bibliographic(self, candidate: BibliographicCandidate) -> list[ResolvedScholarlyMetadata]:
        params = {"query.bibliographic": candidate.title, "rows": 5}
        data = await self._get(f"{self.base_url}/works", params=params)
        matches = []
        for item in data.get("message", {}).get("items", []):
            resolved = _map_crossref(item)
            if resolved is None:
                continue
            confidence = _match_confidence(candidate, resolved)
            if confidence >= 0.85:
                matches.append(resolved.model_copy(update={"match_confidence": confidence}))
        return matches

    async def _get(self, url: str, params: dict | None = None) -> dict:
        import httpx

        params = dict(params or {})
        if self.contact_email:
            params["mailto"] = self.contact_email
        headers = {"User-Agent": "NoveltyResearchBot/0.1"}
        last: Exception | None = None
        for attempt in range(self.max_retries + 1):
            wait = self.min_interval - (time.monotonic() - self._last_request)
            if wait > 0:
                await asyncio.sleep(wait)
            self._last_request = time.monotonic()
            try:
                async with httpx.AsyncClient(
                    timeout=self.timeout, transport=self.transport, trust_env=False
                ) as client:
                    response = await client.get(url, params=params, headers=headers)
                if response.status_code == 404:
                    return {}
                if response.status_code == 429 or response.status_code >= 500:
                    raise RuntimeError(f"Crossref temporary HTTP {response.status_code}")
                response.raise_for_status()
                return response.json()
            except (httpx.TimeoutException, httpx.TransportError, RuntimeError) as exc:
                last = exc
                if attempt < self.max_retries:
                    await asyncio.sleep(min(0.25 * (2**attempt), 1.0))
                    continue
                break
            except httpx.HTTPStatusError as exc:
                raise RuntimeError(f"Crossref HTTP {exc.response.status_code}") from exc
        raise RuntimeError(redact_web_error(last or "Crossref request failed"))


def build_crossref_resolver(config: Mapping) -> CrossrefMetadataResolver | None:
    if not config.get("enabled", False):
        return None
    email_env = str(config.get("contact_email_env", "CROSSREF_CONTACT_EMAIL"))
    return CrossrefMetadataResolver(
        base_url=str(config.get("base_url", "https://api.crossref.org")),
        contact_email=os.getenv(email_env),
        timeout=float(config.get("timeout", 15)),
        max_retries=int(config.get("max_retries", 2)),
        min_interval=float(config.get("min_interval", 0.2)),
    )


def _map_crossref(item: dict | None) -> ResolvedScholarlyMetadata | None:
    if not item or not item.get("DOI") or not item.get("title"):
        return None
    authors = [
        " ".join(part for part in (value.get("given", ""), value.get("family", "")) if part).strip()
        for value in item.get("author", [])
    ]
    date_parts = (
        item.get("published-print", {}).get("date-parts")
        or item.get("published-online", {}).get("date-parts")
        or item.get("issued", {}).get("date-parts")
        or []
    )
    year = date_parts[0][0] if date_parts and date_parts[0] else None
    return ResolvedScholarlyMetadata(
        doi=normalize_doi(item["DOI"]),
        title=str(item["title"][0]).strip(),
        authors=[value for value in authors if value],
        publication_year=year,
        container_title=(item.get("container-title") or [None])[0],
        issn=item.get("ISSN", []),
        publisher=item.get("publisher"),
        work_type=item.get("type"),
        license_urls=[value.get("URL") for value in item.get("license", []) if value.get("URL")],
        abstract=_clean_jats(item.get("abstract")),
        publication_stage=PublicationStage.PUBLISHED,
        provenance={"source": "crossref", "member": item.get("member")},
    )


def _clean_jats(value: str | None) -> str | None:
    if not value:
        return None
    text = re.sub(r"<[^>]+>", " ", value)
    return " ".join(html.unescape(text).split()) or None


def _match_confidence(candidate: BibliographicCandidate, resolved: ResolvedScholarlyMetadata) -> float:
    title_equal = normalize_text(candidate.title) == normalize_text(resolved.title)
    if not title_equal:
        return 0.0
    score = 0.75
    if candidate.publication_year and candidate.publication_year == resolved.publication_year:
        score += 0.15
    if candidate.authors and resolved.authors:
        left = {normalize_text(value).split()[-1] for value in candidate.authors}
        right = {normalize_text(value).split()[-1] for value in resolved.authors}
        if left & right:
            score += 0.1
    return min(score, 1.0)
