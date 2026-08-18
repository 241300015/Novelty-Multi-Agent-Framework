"""OpenAlex 查询编译与响应的确定性映射。"""

from __future__ import annotations

import json
from collections.abc import Sequence

from ..ports import SearchHit
from ..schemas import SearchConcept, SearchPlan
from .adapter import CompiledQuery, QueryAdapter, QueryAdapterError

OPENALEX_SELECT = ",".join(
    [
        "id", "doi", "display_name", "publication_year", "publication_date",
        "language", "type", "authorships", "primary_location", "locations",
        "best_oa_location", "open_access", "abstract_inverted_index",
        "cited_by_count", "is_retracted", "is_paratext",
    ]
)


class OpenAlexQueryAdapter(QueryAdapter):
    database = "openalex"

    def _render_concept(self, concept: SearchConcept) -> str:
        terms = []
        for raw in concept.terms:
            term = " ".join(raw.split())
            if not term:
                raise QueryAdapterError("OpenAlex concept contains an empty term")
            escaped = term.replace('"', '\\"')
            terms.append(f'"{escaped}"' if " " in term else escaped)
        return terms[0] if len(terms) == 1 else f"({' OR '.join(dict.fromkeys(terms))})"

    def compile(self, plan: SearchPlan) -> Sequence[CompiledQuery]:
        base = super().compile(plan)
        compiled = []
        for item in base:
            strict = item.level in {"strict", "exact"}
            query_parts = _split_query(item.query, max_bytes=3000)
            for index, query in enumerate(query_parts, start=1):
                payload = {
                    "search": query,
                    "exact": strict,
                    "language": "zh" if strict else None,
                    "select": OPENALEX_SELECT,
                }
                encoded = json.dumps(payload, ensure_ascii=False, sort_keys=True)
                if len(encoded.encode()) > 3800:
                    raise QueryAdapterError("OpenAlex compiled query exceeds safe URL budget")
                strategy_id = (
                    item.strategy_id if len(query_parts) == 1
                    else f"{item.strategy_id}:part-{index}-of-{len(query_parts)}"
                )
                compiled.append(
                    item.__class__(**{**item.__dict__, "strategy_id": strategy_id, "query": encoded})
                )
        return compiled


def _split_query(query: str, *, max_bytes: int) -> list[str]:
    """只在顶层 OR 边界分片，避免改变括号内布尔语义。"""
    if len(query.encode()) <= max_bytes:
        return [query]
    terms: list[str] = []
    start = 0
    depth = 0
    index = 0
    while index < len(query):
        if query[index] == "(":
            depth += 1
        elif query[index] == ")":
            depth -= 1
        elif depth == 0 and query[index:index + 4] == " OR ":
            terms.append(query[start:index])
            start = index + 4
            index += 3
        index += 1
    terms.append(query[start:])
    if len(terms) == 1:
        raise QueryAdapterError("OpenAlex query is too long and has no safe top-level OR split")
    chunks: list[str] = []
    current = ""
    for term in terms:
        candidate = term if not current else f"{current} OR {term}"
        if len(candidate.encode()) <= max_bytes:
            current = candidate
        else:
            if not current or len(term.encode()) > max_bytes:
                raise QueryAdapterError("OpenAlex query term exceeds safe URL budget")
            chunks.append(current)
            current = term
    if current:
        chunks.append(current)
    return chunks


def reconstruct_abstract(index: dict[str, list[int]] | None) -> tuple[str, list[str]]:
    if not index:
        return "", []
    positioned: dict[int, str] = {}
    warnings: list[str] = []
    for token, positions in index.items():
        for position in positions:
            if position < 0 or position in positioned:
                warnings.append("abstract inverted index has invalid or duplicate positions")
                return "", warnings
            positioned[position] = token
    if positioned and set(positioned) != set(range(max(positioned) + 1)):
        warnings.append("abstract inverted index has gaps")
        return "", warnings
    return " ".join(positioned[index] for index in sorted(positioned)), warnings


def map_openalex_work(data: dict) -> tuple[SearchHit | None, list[str]]:
    warnings: list[str] = []
    if data.get("is_paratext"):
        return None, [f"OpenAlex work {data.get('id', '')} is paratext and was excluded"]
    abstract, abstract_warnings = reconstruct_abstract(data.get("abstract_inverted_index"))
    warnings.extend(abstract_warnings)
    openalex_id = str(data.get("id") or "").rstrip("/").rsplit("/", 1)[-1]
    if not openalex_id or not data.get("display_name"):
        return None, ["OpenAlex result is missing id or display_name"]
    authors = tuple(
        item.get("author", {}).get("display_name", "").strip()
        for item in data.get("authorships", [])
        if item.get("author", {}).get("display_name", "").strip()
    )
    location = data.get("best_oa_location") or data.get("primary_location") or {}
    landing = location.get("landing_page_url")
    pdf_url = location.get("pdf_url")
    raw = {
        "openalex_id": openalex_id,
        "language": data.get("language"),
        "type": data.get("type"),
        "publication_date": data.get("publication_date"),
        "cited_by_count": data.get("cited_by_count", 0),
        "is_retracted": bool(data.get("is_retracted")),
        "is_paratext": False,
        "oa_status": (data.get("open_access") or {}).get("oa_status"),
        "mapping_warnings": warnings,
    }
    if raw["is_retracted"]:
        warnings.append(f"OpenAlex work {openalex_id} is retracted; evidence artifacts are disabled")
    return SearchHit(
        document_id=openalex_id,
        source_id="openalex",
        external_id=openalex_id,
        title=str(data["display_name"]).strip(),
        abstract=abstract,
        authors=authors,
        year=data.get("publication_year"),
        doi=data.get("doi"),
        url=landing or data.get("doi") or data.get("id"),
        full_text_url=pdf_url or landing,
        raw_metadata=raw,
    ), warnings
