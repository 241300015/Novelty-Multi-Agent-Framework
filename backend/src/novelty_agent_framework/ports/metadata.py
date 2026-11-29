"""Shared metadata retrieval contracts; no authenticity decision in this layer."""

from __future__ import annotations

from dataclasses import dataclass, field
import re
from typing import Any, Literal, Protocol
from urllib.parse import urlsplit

from .doi import DoiMetadataRecord
from ..schemas.failures import FailureCode


_ARXIV_ID = re.compile(r"((?:[0-9]{4}\.[0-9]{4,5}|[a-z][a-z.-]*/[0-9]{7}))(?:v([1-9][0-9]*))?")


def parse_arxiv_identifier(value: str | None) -> tuple[str, int | None] | None:
    """A bare arXiv work identifier and its explicit edition, if present."""
    match = _ARXIV_ID.fullmatch(value or "")
    if not match:
        return None
    return match[1], int(match[2]) if match[2] else None


def arxiv_abs_identifier(value: str | None) -> tuple[str, int | None] | None:
    """Interpret a first-party HTTPS abstract URL, without guessing redirects."""
    try:
        parts = urlsplit(value or "")
    except ValueError:
        return None
    if parts.scheme != "https" or parts.netloc != "arxiv.org" or parts.query or parts.fragment:
        return None
    if not parts.path.startswith("/abs/"):
        return None
    return parse_arxiv_identifier(parts.path.removeprefix("/abs/"))


@dataclass(frozen=True)
class MetadataQuery:
    doi: str | None = None
    title: str | None = None
    authors: tuple[str, ...] = ()
    year: int | None = None
    venue: str | None = None
    citation: str | None = None
    limit: int = 5
    pages: str | None = None
    page_count: int | None = None
    publisher: str | None = None
    volume: str | None = None
    issue: str | None = None
    arxiv_id: str | None = None
    arxiv_version: int | None = None

    def __post_init__(self):
        for name in ("doi", "title", "venue", "citation", "pages", "publisher", "volume", "issue", "arxiv_id"):
            value = getattr(self, name)
            if value is not None:
                if not isinstance(value, str):
                    raise ValueError(f"{name} must be a string")
                object.__setattr__(self, name, value.strip() or None)
        if isinstance(self.authors, str) or any(not isinstance(a, str) for a in self.authors):
            raise ValueError("authors must be a sequence of names")
        object.__setattr__(self, "authors", tuple(a.strip() for a in self.authors if a.strip()))
        if self.year is not None and (type(self.year) is not int or not 1 <= self.year <= 9999):
            raise ValueError("year must be an integer between 1 and 9999")
        if self.page_count is not None and (type(self.page_count) is not int or self.page_count < 1):
            raise ValueError("page_count must be a positive integer")
        if type(self.limit) is not int or not 1 <= self.limit <= 10:
            raise ValueError("limit must be between 1 and 10")
        if self.arxiv_id is not None and parse_arxiv_identifier(self.arxiv_id) != (self.arxiv_id, None):
            raise ValueError("arxiv_id must be a bare work identifier")
        if self.arxiv_version is not None and (
            self.arxiv_id is None or type(self.arxiv_version) is not int or self.arxiv_version < 1
        ):
            raise ValueError("arxiv_version must be a positive integer for a bound arXiv work")
        if not any((self.doi, self.title, self.authors, self.citation, self.arxiv_id)):
            raise ValueError("provide a DOI, title, authors, citation, or arXiv identifier")


@dataclass(frozen=True)
class ProviderMetadataResult:
    source_id: str
    query: MetadataQuery
    status: Literal["found", "not_found", "unsupported", "error"]
    coverage: str
    records: tuple[DoiMetadataRecord, ...] = ()
    http_status: int | None = None
    error_type: str | None = None
    truncated: bool = False
    failure_code: FailureCode | None = None
    attempts: tuple[dict[str, Any], ...] = ()


@dataclass(frozen=True)
class MetadataFieldValue:
    value: Any
    record_refs: tuple[str, ...]


@dataclass(frozen=True)
class MetadataCard:
    """Merged facts about ONE candidate; unknown/conflicting fields remain empty.

    Source record refs point to independent responses, not to model claims.
    Different DOI identities are never merged merely because titles resemble.
    """

    candidate_id: str
    metadata: DoiMetadataRecord
    field_sources: dict[str, tuple[str, ...]] = field(default_factory=dict)
    conflicts: dict[str, tuple[MetadataFieldValue, ...]] = field(default_factory=dict)
    records: dict[str, DoiMetadataRecord] = field(default_factory=dict)
    urls: tuple[str, ...] = ()
    missing_fields: tuple[str, ...] = ()


@dataclass(frozen=True)
class MetadataRetrievalResult:
    query: MetadataQuery
    providers: tuple[ProviderMetadataResult, ...]
    cards: tuple[MetadataCard, ...]
    status: Literal["complete", "partial", "failed", "unsupported"]

    @property
    def card(self) -> MetadataCard | None:
        """A single unambiguous candidate, if present; no first-hit selection."""
        return self.cards[0] if len(self.cards) == 1 else None


class MetadataRetrievalTool(Protocol):
    source_id: str

    def retrieve(self, query: MetadataQuery) -> ProviderMetadataResult:
        ...


class MetadataRetrieval(Protocol):
    def retrieve(self, query: MetadataQuery) -> MetadataRetrievalResult:
        ...

    async def aretrieve(self, query: MetadataQuery) -> MetadataRetrievalResult:
        ...
