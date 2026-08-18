import asyncio
import json

import httpx

from novelty_agent_framework.schemas import BibliographicCandidate
from novelty_agent_framework.tools.crossref import CrossrefMetadataResolver


def test_crossref_doi_resolution_cleans_jats_and_uses_real_mailto_only():
    captured = {}

    def handler(request):
        captured["url"] = str(request.url)
        return httpx.Response(
            200,
            json={
                "message": {
                    "DOI": "10.1/ABC",
                    "title": ["论文标题"],
                    "author": [{"given": "San", "family": "Zhang"}],
                    "published-online": {"date-parts": [[2025, 1, 2]]},
                    "container-title": ["期刊"],
                    "ISSN": ["1234-5678"],
                    "type": "journal-article",
                    "abstract": "<jats:p>安全 &amp; 摘要</jats:p>",
                }
            },
        )

    resolver = CrossrefMetadataResolver(
        contact_email="maintainer@example.org",
        min_interval=0,
        transport=httpx.MockTransport(handler),
    )
    value = asyncio.run(resolver.resolve_doi("https://doi.org/10.1/ABC"))
    assert value.doi == "10.1/abc"
    assert value.abstract == "安全 & 摘要"
    assert value.publication_stage.value == "published"
    assert "mailto=maintainer%40example.org" in captured["url"]


def test_crossref_without_contact_does_not_invent_mailto_and_matches_conservatively():
    captured = {}

    def handler(request):
        captured["url"] = str(request.url)
        return httpx.Response(
            200,
            json={"message": {"items": [{"DOI": "10.1/x", "title": ["Exact Title"], "author": [{"family": "Li"}], "issued": {"date-parts": [[2024]]}}]}},
        )

    resolver = CrossrefMetadataResolver(min_interval=0, transport=httpx.MockTransport(handler))
    matches = asyncio.run(
        resolver.match_bibliographic(
            BibliographicCandidate(title="Exact Title", authors=["Li"], publication_year=2024)
        )
    )
    assert matches[0].match_confidence == 1
    assert "mailto=" not in captured["url"]
