from typing import Protocol

from ..schemas.scholarly import BibliographicCandidate, ResolvedScholarlyMetadata


class ScholarlyMetadataResolver(Protocol):
    async def resolve_doi(self, doi: str) -> ResolvedScholarlyMetadata | None:
        ...

    async def match_bibliographic(
        self, candidate: BibliographicCandidate
    ) -> list[ResolvedScholarlyMetadata]:
        ...
