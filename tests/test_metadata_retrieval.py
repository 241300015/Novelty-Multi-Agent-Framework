"""Offline contracts, search boundaries and cross-provider assembly."""
from dataclasses import asdict
import asyncio
from concurrent.futures import ThreadPoolExecutor
import json
import socket
from types import SimpleNamespace

import httpx
import pytest

from novelty_agent_framework.ports import DoiMetadataRecord, MetadataQuery, ProviderMetadataResult
from novelty_agent_framework.tools.metadata_retrieval import (
    MetadataRetrievalService, build_metadata_retrieval_service,
)
from novelty_agent_framework.tools.database_search.providers.arxiv_web import (
    ArxivEditionMetadataTool, ArxivWebSession,
)
from novelty_agent_framework.tools.database_search.providers.crossref import CrossrefMetadataTool
from novelty_agent_framework.tools.database_search.providers.datacite import DataCiteMetadataTool
from novelty_agent_framework.tools.database_search.providers.doi_org import DoiOrgLookupTool
from test_doi_metadata_providers import DOI, TOOLS, success, tool_with_handler


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    def forbidden(*args, **kwargs):
        raise AssertionError("no live network in metadata contract tests")
    monkeypatch.setattr(socket, "getaddrinfo", forbidden)


def record(source="crossref", **changes):
    return DoiMetadataRecord(**dict(dict(source_id=source, doi=DOI,
        record_kind="bibliographic"), **changes))


def provider(source, records=(), *, status=None, callback=None):
    def retrieve(query):
        if callback:
            callback(query)
        return ProviderMetadataResult(source, query, status or ("found" if records else "not_found"),
                                      source, tuple(records))
    return SimpleNamespace(source_id=source, retrieve=retrieve)


def search_payload(tool_type, items=None, total=None):
    if items is None:
        items = [success(tool_type)["message" if tool_type is CrossrefMetadataTool else "data"]]
    if total is None:
        total = len(items)
    if tool_type is CrossrefMetadataTool:
        return {"status": "ok", "message-type": "work-list", "message": {
            "items": items, "total-results": total}}
    return {"data": items, "meta": {"total": total}}


@pytest.mark.parametrize("tool_type", TOOLS)
def test_uniform_exact_lookup(tool_type):
    query = MetadataQuery(doi=DOI)
    calls = []
    def handler(request):
        calls.append(request)
        return httpx.Response(200, json=success(tool_type))
    result = tool_with_handler(tool_type, handler).retrieve(query)
    assert result.query == query and result.status == "found"
    assert result.records[0].doi == DOI and len(calls) == 1


def test_handle_title_search_explicitly_unsupported():
    def forbidden(request):
        pytest.fail("Handle registry must not pretend to support title search")
    result = tool_with_handler(DoiOrgLookupTool, forbidden).retrieve(MetadataQuery(title="Deep learning"))
    assert result.status == "unsupported" and result.records == () and result.http_status is None


@pytest.mark.parametrize("tool_type", [CrossrefMetadataTool, DataCiteMetadataTool])
def test_bibliographic_search_params_and_candidates(tool_type):
    query = MetadataQuery(title='A "quoted" title', authors=("A Person",), year=2026, limit=2)
    calls = []
    def handler(request):
        calls.append(request)
        params = request.url.params
        assert request.url.path == ("/works" if tool_type is CrossrefMetadataTool else "/dois")
        if tool_type is CrossrefMetadataTool:
            assert params["rows"] == "2"
            assert params["query.bibliographic"] == 'A "quoted" title'
            assert params["filter"] == "from-pub-date:2026-01-01,until-pub-date:2026-12-31"
            assert params["query.author"] == "A Person"
        else:
            assert params["page[size]"] == "2"
            assert params["query"] == 'titles.title:"A \\"quoted\\" title" AND (creators.name:"A Person" OR creators.name:"Person, A") AND publicationYear:2026'
        return httpx.Response(200, json=search_payload(tool_type, total=20))
    result = tool_with_handler(tool_type, handler).retrieve(query)
    assert result.status == "found" and result.truncated and len(calls) == 1
    assert result.records[0].doi == DOI
    assert result.records[0].title != query.title  # queries are not source facts


@pytest.mark.parametrize("tool_type", [CrossrefMetadataTool, DataCiteMetadataTool])
def test_missing_search_fields_remain_empty(tool_type):
    item = {} if tool_type is CrossrefMetadataTool else {"type": "dois", "attributes": {}}
    tool = tool_with_handler(tool_type, lambda _: httpx.Response(200, json=search_payload(tool_type, [item])))
    result = tool.retrieve(MetadataQuery(title="Claimed title", year=2026))
    assert result.status == "found"
    actual = result.records[0]
    assert actual.doi is None and actual.title is None and actual.year is None
    assert actual.authors == () and actual.url is None


@pytest.mark.parametrize("tool_type", [CrossrefMetadataTool, DataCiteMetadataTool])
@pytest.mark.parametrize("mode", ["empty", "unavailable", "invalid_json", "malformed", "wrong_endpoint"])
def test_search_miss_is_distinct_from_failure(tool_type, mode):
    responses = {
        "empty": httpx.Response(200, json=search_payload(tool_type, [])),
        "unavailable": httpx.Response(503, text="unavailable"),
        "invalid_json": httpx.Response(200, text="not json"),
        "malformed": httpx.Response(200, json={}),
        "wrong_endpoint": httpx.Response(404, text="not found"),
    }
    result = tool_with_handler(tool_type, lambda _: responses[mode]).retrieve(MetadataQuery(title="Title"))
    assert result.status == ("not_found" if mode == "empty" else "error")
    assert result.records == ()
    assert bool(result.error_type) == (mode != "empty")


def test_merge_fills_only_same_identity_and_tracks_every_field():
    service = MetadataRetrievalService([
        provider("doi_org", [record("doi_org", record_kind="handle", url="https://publisher.test/work")]),
        provider("crossref", [record(title="Work", authors=("Alice",), year=2026)]),
        provider("datacite", [record("datacite", title=" work ", publisher="Publisher", abstract="Abstract")]),
    ])
    result = service.retrieve(MetadataQuery(doi=DOI))
    card = result.card
    assert len(result.providers) == 3 and result.status == "complete"
    assert card.metadata.title == "Work" and card.metadata.year == 2026
    assert card.metadata.publisher == "Publisher" and card.metadata.url == "https://publisher.test/work"
    assert card.field_sources["title"] == ("crossref:0", "datacite:0")
    assert card.field_sources["year"] == ("crossref:0",)
    assert card.metadata.venue is None and "venue" in card.missing_fields
    assert len(card.records) == 3 and card.conflicts == {}
    assert json.loads(json.dumps(asdict(result)))["cards"][0]["metadata"]["title"] == "Work"


def test_conflicting_facts_are_not_silently_selected():
    result = MetadataRetrievalService([
        provider("crossref", [record(title="First", year=2025, url="https://a.test")]),
        provider("datacite", [record("datacite", title="Second", year=2026, url="https://b.test")]),
    ]).retrieve(MetadataQuery(doi=DOI))
    assert len(result.cards) == 2
    assert {card.metadata.title for card in result.cards} == {"First", "Second"}
    for card in result.cards:
        assert set(card.conflicts) == {"title", "year"}
        assert card.conflicts["year"][0].record_refs == ("crossref:0",)


def test_same_title_with_different_or_missing_doi_remains_separate():
    result = MetadataRetrievalService([
        provider("crossref", [record(title="Same"), record(doi=None, title="Same")]),
        provider("datacite", [record("datacite", doi="10.1234/other", title="Same"),
                              record("datacite", doi=None, title="Same")]),
    ]).retrieve(MetadataQuery(title="Same"))
    assert result.card is None and len(result.cards) == 4


def test_failure_does_not_erase_other_results_or_leak_exception_details():
    calls = []
    def failure(query):
        calls.append("failed")
        raise RuntimeError("secret-token-do-not-serialize")
    result = MetadataRetrievalService([
        provider("broken", callback=failure), provider("crossref", [record(title="Work")]),
    ]).retrieve(MetadataQuery(doi=DOI))
    assert result.status == "partial" and result.card.metadata.title == "Work"
    assert result.providers[0].status == "error" and calls == ["failed"]
    assert "secret-token" not in json.dumps(asdict(result))


@pytest.mark.parametrize("status, expected", [("error", "failed"), ("unsupported", "unsupported"),
                                               ("not_found", "complete")])
def test_empty_aggregate_distinguishes_execution_status(status, expected):
    result = MetadataRetrievalService([provider("test", status=status)]).retrieve(MetadataQuery(title="Work"))
    assert result.status == expected and result.card is None and result.cards == ()


def test_wrong_identity_is_retained_for_validator_comparison():
    result = MetadataRetrievalService([provider("crossref", [record(doi="10.1234/other")])]).retrieve(
        MetadataQuery(doi=DOI))
    assert result.status == "complete" and result.cards[0].metadata.doi == "10.1234/other"


def test_registry_builds_default_four_and_closes_owned_clients():
    with build_metadata_retrieval_service() as service:
        assert [p.source_id for p in service.providers] == ["doi_org", "crossref", "datacite", "arxiv"]
        doi_org, crossref, datacite, arxiv = service.providers
        assert isinstance(arxiv, ArxivEditionMetadataTool)
        clients = [p.transport.client for p in (doi_org, crossref, datacite)] + [arxiv._session._client]
        assert all(not client.is_closed for client in clients)
    assert all(client.is_closed for client in clients)


def test_registry_respects_explicit_enabled_sources_and_keeps_arxiv_metadata_only():
    sources = {"crossref": {"enabled": False}, "arxiv": {"enabled": True, "metadata_only": False}}
    with build_metadata_retrieval_service(sources) as service:
        assert len(service.providers) == 1
        assert isinstance(service.providers[0], ArxivEditionMetadataTool)


@pytest.mark.parametrize(("sources", "message"), [
    ({}, "enable at least one"),
    ({"arxiv": {"enabled": False}}, "enable at least one"),
    ({"arxiv": {"enabled": "false"}}, "enabled must be a boolean"),
    ({"arxiv": {"enabled": 1}}, "enabled must be a boolean"),
    ({"not_a_source": {"enabled": True}}, "has no metadata retrieval capability"),
    ({"springer": {"enabled": True}}, "has no metadata retrieval capability"),
    ({"arxiv": None}, "source names to option mappings"),
])
def test_registry_rejects_invalid_sources_before_building_clients(monkeypatch, sources, message):
    def forbidden():
        pytest.fail("invalid configuration reached the source registry")
    monkeypatch.setattr("novelty_agent_framework.tools.database_search.build_source_registry", forbidden)
    with pytest.raises(ValueError, match=message):
        build_metadata_retrieval_service(sources)


def test_bound_arxiv_result_reaches_validator_without_title_fanout():
    query = MetadataQuery(title="Expected title", arxiv_id="2607.05736", arxiv_version=1)
    calls = []
    # Even a conflicting title makes this an exact lookup. Verification decides
    # on the evidence; retrieval does not turn a conflict into a title search.
    actual = record("arxiv", doi=None, title="Observed title",
                    arxiv_id=query.arxiv_id, arxiv_version=query.arxiv_version)
    service = MetadataRetrievalService([
        provider("crossref", callback=lambda _: calls.append("crossref")),
        provider("datacite", callback=lambda _: calls.append("datacite")),
        provider("arxiv", [actual], callback=lambda _: calls.append("arxiv")),
    ], prefer_exact_arxiv=True)

    result = service.retrieve(query)

    assert calls == ["arxiv"]
    assert [response.source_id for response in result.providers] == ["arxiv"]
    assert result.status == "complete"
    assert result.card.metadata.title == "Observed title"
    assert result.card.metadata.arxiv_version == 1


@pytest.mark.parametrize("arxiv_status", ["not_found", "error", "unsupported"])
def test_bound_arxiv_failure_keeps_other_supported_source_lookups(arxiv_status):
    query = MetadataQuery(title="Title", arxiv_id="2607.05736", arxiv_version=1)
    calls = []
    service = MetadataRetrievalService([
        provider("crossref", [record(title="Title")], callback=lambda _: calls.append("crossref")),
        provider("arxiv", status=arxiv_status, callback=lambda _: calls.append("arxiv")),
    ], prefer_exact_arxiv=True)

    result = service.retrieve(query)

    assert calls == ["arxiv", "crossref"]
    assert result.providers[0].status == arxiv_status
    assert result.status == ("partial" if arxiv_status == "error" else "complete")
    assert result.card.metadata.title == "Title"


def test_doi_with_bound_arxiv_retains_exact_doi_lookup():
    query = MetadataQuery(doi=DOI, arxiv_id="2607.05736", arxiv_version=1)
    seen = []
    service = MetadataRetrievalService([
        provider("crossref", [record(title="Published")], callback=seen.append),
        provider("arxiv", [record("arxiv", title="Preprint", arxiv_id="2607.05736", arxiv_version=1)],
                 callback=seen.append),
    ], prefer_exact_arxiv=True)

    result = service.retrieve(query)

    assert seen == [query, query]
    assert {card.metadata.title for card in result.cards} == {"Published", "Preprint"}


def test_manually_assembled_service_preserves_its_provider_order():
    query = MetadataQuery(title="Preprint", arxiv_id="2607.05736", arxiv_version=1)
    result = MetadataRetrievalService([
        provider("crossref", [record(title="Published")]),
        provider("arxiv", [record("arxiv", title="Preprint", arxiv_id=query.arxiv_id,
                                  arxiv_version=query.arxiv_version)]),
    ]).retrieve(query)
    assert [response.source_id for response in result.providers] == ["crossref", "arxiv"]


@pytest.mark.parametrize("query", [MetadataQuery(title="Title"), MetadataQuery(arxiv_id="2607.05736")])
def test_arxiv_without_a_bound_version_never_fetches_latest(query):
    def forbidden(request):
        pytest.fail(f"unbound metadata query sent request {request.url}")
    with httpx.Client(transport=httpx.MockTransport(forbidden)) as client:
        arxiv = ArxivEditionMetadataTool(session=ArxivWebSession(client=client, min_interval=0))
        assert arxiv.retrieve(query).status == "unsupported"


def test_bound_arxiv_redirect_does_not_fetch_unversioned_page(monkeypatch):
    from novelty_agent_framework.tools.database_search.providers import arxiv_web
    monkeypatch.setattr(arxiv_web, "_WEB_GATE", arxiv_web._WebGate())
    calls = []
    def redirect(request):
        calls.append(request.url.path)
        return httpx.Response(302, headers={"location": "/abs/2607.05736"})
    with httpx.Client(transport=httpx.MockTransport(redirect), follow_redirects=False) as client:
        arxiv = ArxivEditionMetadataTool(session=ArxivWebSession(client=client, min_interval=0))
        query = MetadataQuery(arxiv_id="2607.05736", arxiv_version=1)
        result = MetadataRetrievalService([arxiv], prefer_exact_arxiv=True).retrieve(query)
    assert calls == ["/abs/2607.05736v1"]
    assert result.providers[0].status == "error"
    assert not result.cards


def test_arxiv_edition_constructor_defers_shared_throttle_until_a_request(monkeypatch):
    from novelty_agent_framework.tools.database_search.providers import arxiv_web

    gate = arxiv_web._WebGate()
    monkeypatch.setattr(arxiv_web, "_WEB_GATE", gate)
    requests = []

    def handle(request):
        requests.append((request.url.path, gate.min_interval))
        return httpx.Response(404)

    client = httpx.Client(transport=httpx.MockTransport(handle))
    monkeypatch.setattr(arxiv_web.httpx, "Client", lambda **_kwargs: client)
    interval = 1.25
    with ThreadPoolExecutor(max_workers=1) as executor:
        # An unrelated arXiv request may hold this lock during its HTTP call.
        with gate.lock:
            future = executor.submit(ArxivEditionMetadataTool, {
                "web_min_interval_seconds": interval, "web_max_retries": 0,
            })
            tool = future.result(timeout=2)
            assert gate.min_interval == 0
            assert tool.retrieve(MetadataQuery(title="Only a title")).status == "unsupported"
    try:
        assert not requests
        query = MetadataQuery(arxiv_id="2607.05736", arxiv_version=1)
        assert tool.retrieve(query).status == "not_found"
        assert requests == [("/abs/2607.05736v1", interval)]
    finally:
        tool.close()


def test_async_service():
    result = asyncio.run(MetadataRetrievalService([provider("crossref", [record(title="Work")])]).aretrieve(
        MetadataQuery(doi=DOI)))
    assert result.card.metadata.title == "Work"


@pytest.mark.parametrize("values", [{}, {"title": " "}, {"title": "T", "limit": 0},
                                    {"title": "T", "year": True}, {"title": "T", "authors": "Alice"}])
def test_invalid_query(values):
    with pytest.raises(ValueError):
        MetadataQuery(**values)


def test_no_common_doi_requires_full_identity_to_merge():
    query = MetadataQuery(title="Work")
    first = record(doi=None, title="Work", authors=("Alice",), year=2020)
    same = record("datacite", doi=DOI, title=" work ", authors=("alice",), year=2020)
    missing = record("datacite", doi=None, title="Work", authors=("Alice",))
    result = MetadataRetrievalService([provider("crossref", [first]),
                                       provider("datacite", [same, missing])]).retrieve(query)
    assert len(result.cards) == 2
    assert len(result.cards[0].records) == 2
    assert result.cards[0].field_sources["title"] == ("crossref:0", "datacite:0")
    assert len(result.cards[1].records) == 1


def test_same_doi_conflict_splits_candidates_without_mixing_unique_fields():
    result = MetadataRetrievalService([
        provider("crossref", [record(title="Work", year=2020, pages="1-3")]),
        provider("datacite", [record("datacite", title="Work", year=2021, page_count=10)]),
    ]).retrieve(MetadataQuery(title="Work"))
    assert len(result.cards) == 2
    assert all("year" in card.conflicts for card in result.cards)
    assert result.cards[0].metadata.page_count is None
    assert result.cards[1].metadata.pages is None


def test_page_metadata_is_mapped_without_assuming_file_size_is_page_count():
    crossref = success(CrossrefMetadataTool)
    crossref["message"]["page"] = "10-14"
    crossref["message"]["page-count"] = 5
    cross = tool_with_handler(CrossrefMetadataTool, lambda _: httpx.Response(200, json=crossref)).retrieve(MetadataQuery(doi=DOI))
    assert cross.records[0].pages == "10-14" and cross.records[0].page_count == 5
    datacite = success(DataCiteMetadataTool)
    datacite["data"]["attributes"]["container"] = {"firstPage": "10", "lastPage": "14"}
    datacite["data"]["attributes"]["sizes"] = ["5 pages", "1.2 MB"]
    data = tool_with_handler(DataCiteMetadataTool, lambda _: httpx.Response(200, json=datacite)).retrieve(MetadataQuery(doi=DOI))
    assert data.records[0].pages == "10-14" and data.records[0].page_count == 5
    datacite["data"]["attributes"]["sizes"] = ["1.2 MB"]
    data = tool_with_handler(DataCiteMetadataTool, lambda _: httpx.Response(200, json=datacite)).retrieve(MetadataQuery(doi=DOI))
    assert data.records[0].page_count is None


def test_no_doi_conflicting_pages_stay_separate_and_record_both_values():
    result = MetadataRetrievalService([
        provider("crossref", [record(doi=None, title="Work", authors=("Alice",), year=2020, pages="1-5")]),
        provider("datacite", [record("datacite", doi=None, title="Work", authors=("Alice",), year=2020, pages="1-6")]),
    ]).retrieve(MetadataQuery(title="Work"))
    assert len(result.cards) == 2
    for card in result.cards:
        assert {item.value for item in card.conflicts["pages"]} == {"1-5", "1-6"}
        assert {item.record_refs for item in card.conflicts["pages"]} == {("crossref:0",), ("datacite:0",)}


def test_exact_doi_response_without_identifier_falls_back_to_bibliographic_search():
    singleton = success(CrossrefMetadataTool)
    singleton["message"].pop("DOI")
    search_item = dict(singleton["message"])
    search_item.update(title=["Work"], author=[{"given": "Alice", "family": "Smith"}],
                       published={"date-parts": [[2020]]})
    calls = []
    def handler(request):
        calls.append(request.url.path)
        return httpx.Response(200, json=singleton if len(calls) == 1 else search_payload(CrossrefMetadataTool, [search_item]))
    query = MetadataQuery(doi=DOI, title="Work", authors=("Alice Smith",), year=2020)
    result = tool_with_handler(CrossrefMetadataTool, handler).retrieve(query)
    assert result.status == "found" and result.query == query and result.records[0].doi is None
    assert [attempt["status"] for attempt in result.attempts] == ["missing_identifier", "found"]
    assert calls == ["/works/" + DOI, "/works"]


def test_owned_close_attempts_every_provider_on_one_close_failure():
    calls = []
    first = provider("first")
    second = provider("second")
    def broken_close():
        calls.append("first")
        raise RuntimeError("close failed")
    first.close = broken_close
    second.close = lambda: calls.append("second")
    service = MetadataRetrievalService([first, second], owns_providers=True)
    with pytest.raises(RuntimeError, match="close failed"):
        service.close()
    assert calls == ["first", "second"] and service._closed
