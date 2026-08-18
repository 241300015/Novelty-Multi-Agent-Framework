"""学术题录合并的保守规则。"""

from __future__ import annotations

import re

from ..ports import SearchHit
from ..schemas.scholarly import ResolvedScholarlyMetadata
from .reference_identity import normalize_doi, normalize_text


def enrich_search_hit(
    hit: SearchHit, resolved: ResolvedScholarlyMetadata
) -> tuple[SearchHit, list[str]]:
    warnings: list[str] = []
    if hit.doi and normalize_doi(hit.doi) != normalize_doi(resolved.doi):
        return hit, ["Crossref DOI conflicts with candidate DOI; metadata was not merged"]
    if hit.title and normalize_text(hit.title) != normalize_text(resolved.title):
        warnings.append("Crossref title differs from candidate title; original title was retained")
    raw = dict(hit.raw_metadata)
    raw["crossref"] = resolved.model_dump(mode="json")
    return SearchHit(
        document_id=hit.document_id,
        title=hit.title or resolved.title,
        abstract=hit.abstract or resolved.abstract or "",
        authors=hit.authors or tuple(resolved.authors),
        year=hit.year or resolved.publication_year,
        doi=hit.doi or resolved.doi,
        url=hit.url,
        source_id=hit.source_id,
        external_id=hit.external_id,
        full_text_url=hit.full_text_url,
        raw_metadata=raw,
    ), warnings
