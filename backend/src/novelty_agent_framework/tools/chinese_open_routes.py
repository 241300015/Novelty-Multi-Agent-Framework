"""受审查的中文开放文献 route 与通用学术网页元数据提取。"""

from __future__ import annotations

import json
from html.parser import HTMLParser
from typing import Literal

from pydantic import Field

from ..schemas import PublicationStage, StrictModel
from ..schemas.references import NonEmptyStr


class ChineseOpenRoute(StrictModel):
    route_id: NonEmptyStr
    domains: list[NonEmptyStr]
    disciplines: list[NonEmptyStr] = Field(default_factory=list)
    publication_stage: PublicationStage = PublicationStage.UNKNOWN
    access_model: NonEmptyStr
    automation: Literal["web_search_browser", "public_metadata_only"]


class ScholarlyPageMetadata(StrictModel):
    title: str | None = None
    authors: list[str] = Field(default_factory=list)
    publication_date: str | None = None
    venue: str | None = None
    doi: str | None = None
    abstract: str | None = None
    keywords: list[str] = Field(default_factory=list)
    pdf_url: str | None = None
    canonical_url: str | None = None
    license_url: str | None = None
    provenance: dict[str, str] = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)


class ScholarlyPageMetadataExtractor(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.meta: dict[str, list[str]] = {}
        self.json_ld: list[str] = []
        self._in_json_ld = False
        self._json_parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        values = {key.lower(): value or "" for key, value in attrs}
        if tag.lower() == "meta":
            key = (values.get("name") or values.get("property") or "").lower()
            if key and values.get("content"):
                self.meta.setdefault(key, []).append(values["content"].strip())
        elif tag.lower() == "link" and values.get("rel", "").lower() == "canonical":
            self.meta.setdefault("canonical", []).append(values.get("href", ""))
        elif tag.lower() == "script" and "ld+json" in values.get("type", "").lower():
            self._in_json_ld = True
            self._json_parts = []

    def handle_data(self, data):
        if self._in_json_ld:
            self._json_parts.append(data)

    def handle_endtag(self, tag):
        if tag.lower() == "script" and self._in_json_ld:
            self.json_ld.append("".join(self._json_parts))
            self._in_json_ld = False

    @classmethod
    def extract(cls, html: str) -> ScholarlyPageMetadata:
        parser = cls()
        parser.feed(html)
        warnings: list[str] = []
        json_data = _scholarly_json_ld(parser.json_ld, warnings)

        def first(*keys):
            for key in keys:
                values = parser.meta.get(key.lower())
                if values and values[0]:
                    return values[0], key
            return None, None

        title, title_source = first("citation_title", "dc.title", "og:title")
        doi, doi_source = first("citation_doi", "dc.identifier")
        abstract, abstract_source = first("citation_abstract", "dc.description", "description")
        date, date_source = first("citation_publication_date", "dc.date")
        venue, venue_source = first("citation_journal_title", "dc.source")
        pdf, pdf_source = first("citation_pdf_url")
        canonical, canonical_source = first("canonical", "og:url")
        license_url, license_source = first("citation_license", "dc.rights")
        authors = parser.meta.get("citation_author", []) or parser.meta.get("dc.creator", [])
        if not title and json_data:
            title = json_data.get("headline") or json_data.get("name")
            title_source = "json-ld"
        if not authors and json_data:
            raw_authors = json_data.get("author", [])
            if isinstance(raw_authors, dict):
                raw_authors = [raw_authors]
            authors = [value.get("name", "") for value in raw_authors if isinstance(value, dict)]
        provenance = {
            key: source
            for key, source in {
                "title": title_source, "doi": doi_source, "abstract": abstract_source,
                "publication_date": date_source, "venue": venue_source,
                "pdf_url": pdf_source, "canonical_url": canonical_source,
                "license_url": license_source,
            }.items()
            if source
        }
        return ScholarlyPageMetadata(
            title=title,
            authors=[value for value in authors if value],
            publication_date=date,
            venue=venue,
            doi=doi,
            abstract=abstract,
            keywords=parser.meta.get("citation_keywords", []),
            pdf_url=pdf,
            canonical_url=canonical,
            license_url=license_url,
            provenance=provenance,
            warnings=warnings,
        )


def build_route_catalog(config: dict) -> dict[str, ChineseOpenRoute]:
    if not config.get("enabled", False):
        return {}
    routes = [ChineseOpenRoute.model_validate(value) for value in config.get("routes", [])]
    if len({item.route_id for item in routes}) != len(routes):
        raise ValueError("duplicate chinese open literature route_id")
    return {item.route_id: item for item in routes}


def _scholarly_json_ld(values: list[str], warnings: list[str]) -> dict:
    for raw in values:
        try:
            data = json.loads(raw)
        except (TypeError, ValueError):
            warnings.append("invalid scholarly JSON-LD was ignored")
            continue
        candidates = data if isinstance(data, list) else [data]
        for item in candidates:
            if isinstance(item, dict) and str(item.get("@type", "")).lower() in {
                "scholarlyarticle", "article", "techarticle"
            }:
                return item
    return {}
