"""No network, target papers, or model calls. Originals are deliberately synthetic."""

import json
from contextlib import contextmanager
from dataclasses import replace
from pathlib import Path
from types import SimpleNamespace
from urllib.parse import parse_qs, urlsplit
from xml.sax.saxutils import escape

import httpx
import pytest

from novelty_agent_framework.schemas import ExternalIdentifier
from novelty_agent_framework.core.metadata_verification import _bound_edition_comparison, compare_metadata
from scripts import holdout_snapshot as study
from scripts import holdout_snapshot_sources as sources
from scripts.collect_holdout_snapshot import Collector


FIRST = "1905.02793v1"
SECOND = "1906.02793v1"
TITLES = {FIRST: "Work 1", SECOND: "Graph pooling"}
ABSTRACT = "Graph pooling counts nodes."


def atom(rows, *, total=None, doi=None):
    body = ""
    for key, title in rows:
        identifier = (f'<doi xmlns="http://arxiv.org/schemas/atom">{escape(doi)}</doi>'
                      if doi and key == FIRST else "")
        body += f"""<entry><id>http://arxiv.org/abs/{key}</id><title>{escape(title)}</title>
          <published>2019-05-07T01:02:03Z</published><updated>2019-05-07T01:02:03Z</updated>
          <author><name>Alice</name></author><summary>{ABSTRACT}</summary>{identifier}</entry>"""
    return f"""<feed xmlns="http://www.w3.org/2005/Atom" xmlns:o="http://a9.com/-/spec/opensearch/1.1/">
      <o:startIndex>0</o:startIndex><o:totalResults>{len(rows) if total is None else total}</o:totalResults>
      {body}</feed>""".encode()


def page(key):
    return f"""<html><head><meta name="citation_arxiv_id" content="{key}">
      <meta name="citation_title" content="{TITLES[key]}"><meta name="citation_author" content="Alice">
      </head><body><div class="submission-history"><strong>[v1]</strong> Tue, 7 May 2019 01:02:03 UTC
      <a>[v2]</a> Sat, 4 Jan 2020 01:02:03 UTC</div></body></html>""".encode()


def original(root, url, payload, *, status=200):
    digest = sources.sha(payload)
    ext = ".atom" if url.startswith(sources.API) else ".html"
    path = "raw/" + digest + ext
    (root / "raw").mkdir(parents=True, exist_ok=True)
    (root / path).write_bytes(payload)
    return {"url": url, "status": status, "at": sources.now(), "path": path, "sha256": digest}


def make_snapshot(tmp_path, *, unavailable=False, atom_verification=False, doi=None):
    root = tmp_path / "snapshot"
    plan = {"directions": {"example": [["graphs", "all:graph"]]}, "limit": 20,
            "through": {"example": "20260331"}}
    search = sources.search_url("(all:graph) AND submittedDate:[199101010000 TO 202603312359]", 20)
    latest = list(TITLES.items()) + [("2604.12648v2", "Alias")]
    for url, payload in [(search, atom(latest, doi=doi)),
                         (sources.ids_url(list(TITLES)), atom(list(TITLES.items()), doi=doi))]:
        sources.append(root / "requests.jsonl", original(root, url, payload))
    for key in TITLES:
        source = original(root, sources.ABS + key, page(key))
        if unavailable and key == FIRST:
            source = original(root, sources.ABS + key, b"unavailable", status=503)
        sources.append(root / "requests.jsonl", source)
        sources.append(root / "editions.jsonl", {
            "id": key, "source": source, "status": "available" if source["status"] == 200 else "HTTPStatusError",
        })
    if atom_verification:
        url = sources.confirmation_url(sorted(TITLES, reverse=True))
        sources.append(root / "requests.jsonl", original(root, url, atom(list(reversed(TITLES.items())), doi=doi)))
    collector = Collector(root)
    collector.index(plan)
    if atom_verification:
        collector.confirm()
    collector.freeze()
    path = root / "manifest.json"
    return path, sources.sha(path.read_bytes())


def audit(tmp_path):
    return [json.loads(line) for line in (tmp_path / "retrieval.jsonl").read_text().splitlines()]


def service(tmp_path, *, live=False, unavailable=False, atom_verification=False):
    path, digest = make_snapshot(tmp_path, unavailable=unavailable, atom_verification=atom_verification)
    options = {"expected_sha256": digest, "audit_path": tmp_path / "retrieval.jsonl"}
    return study.LiveArxiv(snapshot_path=path, **options) if live else study.HoldoutSnapshot(path, **options)


def test_search_resolve_and_independent_verification(tmp_path, monkeypatch):
    monkeypatch.setattr(httpx.Client, "send", lambda *a, **k: pytest.fail("unexpected network"))
    with service(tmp_path) as client:
        source = client.registry().build("arxiv", {})
        assert source.material_provider_factory is None
        hits = source.search_tool.search('all:"graph pooling"', limit=2)
        assert [h.external_id for h in hits] == [SECOND, FIRST]
        assert all(h.abstract == ABSTRACT and h.full_text_url is None for h in hits)
        assert client.search('(ti:"work" OR abs:nodes) ANDNOT ti:GRAPH')[0].external_id == FIRST
        assert client.search("all:graph", limit=1) == hits[:1]
        assert client.search("id:" + FIRST) == hits[1:]
        assert client.search('abs:"pooling graph"') == []
        assert source.metadata_tool.resolve(FIRST[:-2]).url == sources.ABS + FIRST
        assert client.resolve_identifier(ExternalIdentifier(namespace="arxiv", value=FIRST)) == hits[1]
        result = client.validator().metadata_retrieval.retrieve(sources.edition_query(FIRST))
        assert result.status == "complete"
        record = client.retrieve(sources.edition_query(FIRST)).records[0]
        assert record.arxiv_version_history == ((1, "2019-05-07"), (2, "2020-01-04"))
        assert record.arxiv_history_sha256 == sources.sha(page(FIRST))
        assert not client.fixture_misses["hits"]
    rows = audit(tmp_path)
    assert all(r["physical_requests"] == 0 for r in rows)
    assert [r["outcome"] for r in rows].count("empty") == 1


def test_misses_are_not_negative_results_or_verified_editions(tmp_path):
    client = service(tmp_path, unavailable=True)
    for query in ("", "au:Alice", "all:graph OR cat:cs.LG", "all:*", "ti:graph AND", "id:1905.02793v2"):
        with pytest.raises(study.FixtureMiss):
            client.search(query)
    for action in (lambda: client.resolve("2604.12648"), lambda: client.resolve(FIRST[:-1] + "2"),
                   lambda: client.fetch(FIRST), lambda: client.search("ti:test", limit=0)):
        with pytest.raises(study.FixtureMiss):
            action()
    result = client.validator().metadata_retrieval.retrieve(sources.edition_query(FIRST))
    assert result.status == "failed"
    assert client.fixture_misses == {"hits": 11, "total": 11}
    assert study.summarize_audit(client.audit)["unavailable"] == {"hits": 4, "total": 4}
    assert all(row["outcome"] == "fixture_miss" for row in audit(tmp_path))


@pytest.mark.parametrize("part", ["manifest", "index", "atom", "page", "requests", "records"])
def test_all_originals_are_pinned(tmp_path, part):
    path, digest = make_snapshot(tmp_path)
    manifest = json.loads(path.read_bytes())
    original_path = {
        "manifest": path.name, "index": "index.json", "atom": manifest["queries"][0]["source"]["path"],
        "page": manifest["records"][0]["source"]["path"], "requests": "requests.jsonl", "records": "records.jsonl",
    }[part]
    changed = path.parent / original_path
    changed.write_bytes(changed.read_bytes() + b" ")
    with pytest.raises(ValueError, match="digest"):
        study.verify_snapshot(path, digest)


def test_resigned_index_cannot_forge_original_ranking_or_edition(tmp_path):
    path, _ = make_snapshot(tmp_path)
    manifest = json.loads(path.read_bytes())
    manifest["queries"][0]["ids"].reverse()
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="original Atom"):
        study.verify_snapshot(path, sources.sha(path.read_bytes()))
    manifest["queries"][0]["ids"].reverse()
    manifest["records"][0]["source"] = manifest["records"][1]["source"]
    log = path.parent / "editions.jsonl"
    log.write_text("".join(json.dumps(row) + "\n" for row in manifest["records"]))
    manifest["files"][-1]["sha256"] = sources.sha(log.read_bytes())
    path.write_text(json.dumps(manifest))
    with pytest.raises(ValueError, match="unbound edition"):
        study.verify_snapshot(path, sources.sha(path.read_bytes()))


def test_loaded_service_detects_changed_original_on_use(tmp_path):
    client = service(tmp_path)
    (client.root / client.pages[FIRST]["source"]["path"]).write_bytes(page(SECOND))
    with pytest.raises(ValueError, match="digest"):
        client.retrieve(sources.edition_query(FIRST))
    (client.root / client.frozen[FIRST]["atom"]["path"]).write_bytes(b"changed")
    with pytest.raises(ValueError, match="digest"):
        client.search("all:graph")
    assert [r["outcome"] for r in audit(tmp_path)] == ["error", "error"]


def wire(tmp_path, monkeypatch, reply):
    calls = []
    gate = tmp_path / "outputs/refactor/arxiv-holdout-rate"

    def send(transport, request):
        assert float(gate.read_text()) > sources.time.time()
        calls.append(str(request.url))
        return reply(request)

    monkeypatch.setattr(sources, "ROOT", tmp_path)
    monkeypatch.setattr(sources.time, "sleep", lambda seconds: None)
    monkeypatch.setattr(httpx.HTTPTransport, "handle_request", send)
    return calls


def test_live_preserves_order_records_drift_and_filters_all_entry_points(tmp_path, monkeypatch):
    client = service(tmp_path, live=True)
    target = "TimeSAF – Towards LLM Guided Semantic Asynchronous Fusion for Time Series Forecasting"
    renamed, earlier, direct = "2110.00001", "2110.00002", "2110.00003"

    def reply(request):
        url = str(request.url)
        if url.startswith(sources.ABS):
            assert url == sources.ABS + FIRST
            return httpx.Response(200, content=page(FIRST))
        params = parse_qs(urlsplit(url).query)
        if "search_query" in params:
            rows = [(renamed + "v3", target), (FIRST, TITLES[FIRST]), (earlier + "v3", "Alias"),
                    ("2604.12648v5", "Other title"), (SECOND[:-1] + "2", TITLES[SECOND])]
        elif params["id_list"] == [direct]:
            rows = [(direct + "v2", target)]
        else:
            assert params["id_list"] == [",".join((FIRST, earlier + "v1", SECOND))]
            rows = [(SECOND, "Graph pooling changed"), (earlier + "v1", target), (FIRST, TITLES[FIRST])]
        return httpx.Response(200, content=atom(rows))

    calls = wire(tmp_path, monkeypatch, reply)
    hits = client.search("all:graph")
    assert [r.external_id for r in hits] == [FIRST, SECOND]
    assert client.resolve(FIRST).url == sources.ABS + FIRST
    assert client.retrieve(sources.edition_query(FIRST)).status == "found"
    for identifier in (renamed, earlier, "2604.12648", direct):
        with pytest.raises(study.Unavailable, match="same-source"):
            client.resolve(identifier)
    with pytest.raises(study.Unavailable):
        client.fetch(FIRST)
    rows = audit(tmp_path)
    assert len(calls) == sum(r["physical_requests"] for r in rows) == 4
    assert all(url.startswith((sources.API + "?", sources.ABS)) for url in calls)
    assert rows[0]["ranking_differs"] and rows[0]["snapshot_ids"] == [SECOND, FIRST]
    assert rows[0]["edition_drift"][1]["changed_fields"] == ["title"]
    assert len(rows[0]["excluded"]) == 3
    assert all(row["excluded"][0]["reason"] == "same_source" for row in rows[3:7])
    assert client.fixture_misses == {"hits": 0, "total": 0}
    for row in rows:
        for source in row["sources"]:
            sources.contents(tmp_path, source)


def test_live_failures_redirects_and_rate_limits_never_fall_back(tmp_path, monkeypatch):
    responses = iter([
        httpx.Response(302, headers={"location": "https://example.invalid/"}),
        httpx.Response(429, headers={"retry-after": "300"}),
        httpx.Response(200, content=atom([], total=5)), httpx.Response(200, content=atom([])),
    ])
    calls = wire(tmp_path, monkeypatch, lambda request: next(responses))
    client = service(tmp_path, live=True)
    for error in (httpx.HTTPStatusError, httpx.HTTPStatusError, ValueError):
        with pytest.raises(error):
            client.search("all:graph")
    assert client.search("all:graph") == []
    assert len(calls) == 4 and len(set(calls)) == 1
    assert study.summarize_audit(client.audit)["throttled"] == {"hits": 1, "total": 4}
    assert [r["outcome"] for r in audit(tmp_path)] == ["error", "error", "error", "empty"]
    for url in ("https://arxiv.org/pdf/" + FIRST, "https://arxiv.org/html/" + FIRST,
                sources.ABS + FIRST + "?x", "https://example.invalid/api/query"):
        with pytest.raises(ValueError):
            sources.fetch(tmp_path, url, [])


def test_denied_budget_does_not_count_a_physical_request(tmp_path, monkeypatch):
    @contextmanager
    def reject(client, *args, **kwargs):
        def denied(request):
            raise RuntimeError("budget exhausted")

        client.event_hooks["request"].append(denied)
        yield

    monkeypatch.setattr(sources, "meter_http", reject)
    calls = wire(tmp_path, monkeypatch, lambda request: pytest.fail("no transport"))
    client = service(tmp_path, live=True)
    with pytest.raises(RuntimeError, match="budget"):
        client.search("all:graph")
    assert not calls and audit(tmp_path)[0]["physical_requests"] == 0


def test_runner_preflight_precedes_meter_and_transport(tmp_path, monkeypatch):
    def deny(request):
        assert request.method == "GET" and request.url.params["search_query"] == "all:graph"
        raise PermissionError("outside scope")

    calls = wire(tmp_path, monkeypatch, lambda request: pytest.fail("no transport"))
    monkeypatch.setattr(sources, "meter_http", lambda *a, **k: pytest.fail("no reservation"))
    path, digest = make_snapshot(tmp_path)
    client = study.LiveArxiv(snapshot_path=path, expected_sha256=digest,
                             audit_path=tmp_path / "retrieval.jsonl", preflight=deny)
    with pytest.raises(PermissionError):
        client.search("all:graph")
    assert not calls and audit(tmp_path)[0]["physical_requests"] == 0


def bound_record(client):
    hit = client.resolve_identifier(ExternalIdentifier(namespace="arxiv", value=FIRST))
    query = replace(sources.edition_query(FIRST), title=hit.title, authors=hit.authors, year=hit.year)
    return query, SimpleNamespace(
        source_id="arxiv", source_kind="structured_database", external_id=FIRST, landing_url=hit.url,
        title=hit.title, authors=hit.authors, publication_year=hit.year, abstract=hit.abstract,
        raw_metadata=hit.raw_metadata, identifiers=[ExternalIdentifier(namespace="arxiv", value=FIRST[:-2])],
    )


def test_separate_atom_only_confirms_a_fully_bound_v1_and_default_still_rejects(tmp_path):
    client = service(tmp_path, atom_verification=True)
    validator = client.validator()
    query, bound = bound_record(client)
    result = validator.metadata_retrieval.retrieve(query)
    record = result.providers[0].records[0]
    assert not record.arxiv_version_history and not record.arxiv_history_url
    assert record.raw_metadata["confirmation_source"]["url"].startswith(sources.API)
    assert compare_metadata(query, result)[0] == "failed"

    def accepted(local):
        compare = _bound_edition_comparison(validator, local, query, result)
        return compare_metadata(query, result, compare_edition=compare)[0] == "passed"

    assert accepted(bound)
    for field, value in dict(title="Other", authors=(), publication_year=2018, abstract="Other",
                             landing_url=sources.ABS + FIRST[:-2], external_id=FIRST[:-1] + "2",
                             raw_metadata={}, identifiers=[]).items():
        assert not accepted(SimpleNamespace(**{**vars(bound), field: value})), field
    with pytest.raises(study.FixtureMiss):
        client.retrieve(replace(query, arxiv_version=2))
    original = client.root / record.raw_metadata["confirmation_source"]["path"]
    original.write_bytes(original.read_bytes() + b" ")
    assert not accepted(bound)


def test_merged_doi_case_is_compared_without_rewriting_either_original(tmp_path):
    doi = "10.1109/Example.MixedCase"
    path, digest = make_snapshot(tmp_path, atom_verification=True, doi=doi)
    client = study.HoldoutSnapshot(path, expected_sha256=digest, audit_path=tmp_path / "retrieval.jsonl")
    query, bound = bound_record(client)
    query = replace(query, doi=doi.lower())
    validator = client.validator()
    result = validator.metadata_retrieval.retrieve(query)
    original = result.providers[0].records[0]
    merged = next(iter(result.cards[0].records.values()))
    assert original.doi == doi and merged.doi == doi.lower()
    compare = _bound_edition_comparison(validator, bound, query, result)
    assert compare_metadata(query, result, compare_edition=compare)[0] == "passed"
    assert compare_metadata(query, result)[0] == "failed"
    for wrong in (None, "10.1109/other"):
        assert client._prove_first_edition(query, replace(merged, doi=wrong), bound) is None
        assert client._prove_first_edition(replace(query, doi=wrong), merged, bound) is None
    assert client._prove_first_edition(query, replace(merged, title=merged.title.upper()), bound) is None
    assert original.doi == client.frozen[FIRST]["doi"] == doi
    for source in (client.frozen[FIRST]["atom"], client.pages[FIRST]["source"]):
        assert doi.encode() in sources.contents(path.parent, source)
    study.verify_snapshot(path, digest)


@pytest.mark.parametrize("conflict_at", ["candidate", "confirmation"])
def test_live_contradiction_revokes_prior_receipts_for_the_run(tmp_path, monkeypatch, conflict_at):
    client = service(tmp_path, live=True, atom_verification=True)
    bad = False

    def reply(request):
        assert str(request.url).startswith(sources.API)
        params = request.url.params
        confirm = params.get("sortBy") == "submittedDate"
        if "search_query" in params:
            rows = [(FIRST[:-1] + "2", TITLES[FIRST])]
        else:
            changed = bad and (confirm == (conflict_at == "confirmation"))
            rows = [(FIRST, "Conflicting title" if changed else TITLES[FIRST])]
        return httpx.Response(200, content=atom(rows))

    calls = wire(tmp_path, monkeypatch, reply)
    assert client.search("all:graph")
    query, bound = bound_record(client)
    proof = client.retrieve(query).records[0]
    assert client._prove_first_edition(query, proof, bound)
    assert calls[-1] == sources.confirmation_url([FIRST])
    bad = True
    with pytest.raises(study.Unavailable, match="conflicting"):
        client.retrieve(query) if conflict_at == "confirmation" else client.search("all:graph")
    bad = False
    before = len(calls)
    assert client._prove_first_edition(query, proof, bound) is None
    with pytest.raises(study.Unavailable, match="conflicting"):
        client.retrieve(query)
    with pytest.raises(study.Unavailable, match="conflicting"):
        client.resolve(FIRST)
    assert len(calls) == before
    with pytest.raises(study.Unavailable, match="conflicting"):
        client.search("all:graph")
    assert audit(tmp_path)[-1]["conflicting_ids"] == [FIRST]


@pytest.mark.parametrize("atom_verification", [False, True])
def test_production_researcher_reads_and_cites_the_versioned_abstract(tmp_path, monkeypatch, atom_verification):
    from novelty_agent_framework.config import factory, load_application_config
    from novelty_agent_framework.persistence import ReferenceStore
    from test_standard_research import FIXTURE, call, end, read, run, task_request

    client = service(tmp_path, atom_verification=atom_verification)
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture-only")
    profile = Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json"
    config = load_application_config(environ={}, profile_path=profile, overrides={
        "researcher": {"execution_mode": "standard", "tools": {
            "database_search": {"full_text_limit_per_task": 0}}},
        "project": {"workflow": {"metadata_verification_enabled": False}},
    })
    graph = factory.build_standard_full_workflow(config, output_root=tmp_path, source_registry=client.registry())
    request = task_request()
    for concept, term in zip(request.search_plan.concepts, ("graph", "counts nodes", "pooling")):
        concept.terms[:] = [term]

    def decide(turn, wire):
        if turn == 1:
            return [call("database_search", {"source_id": "arxiv"}, "find")]
        view = json.loads(wire["messages"][-1]["content"])
        assert view["status"] == "ok", view
        if turn == 2:
            rid = view["data"]["results"][0]["source_record_id"]
            return [call("reader", {"candidate": {"source_record_id": rid, "part": "abstract"}}, "read")]
        if turn == 3:
            card = read(FIXTURE / "replay.json")["calls"][9]["reply"]["card"]
            card["quote_selections"] = [{"span_ref": view["data"]["spans"][0]["span_ref"],
                                         "interpretation": "The method counts nodes.", "confidence": .9}]
            return [call("submit_evidence", {"card": card}, "submit")]
        return end(view["data"]["receipt_id"])

    result, _ = run(monkeypatch, graph.services.task_researcher, decide, request=request)
    assert result.status == "completed", result.execution_failures
    assert result.read_results[0].text == ABSTRACT
    assert result.evidence_cards[0].sources[0].url in {sources.ABS + key for key in TITLES}
    assert not any(r["operation"] == "full_text" for r in audit(tmp_path))
    validated = client.validator().validate(
        result.evidence_cards, tasks=[request.research_task], evidence=result.evidence,
        novelty_points=[request.novelty_point], paper_id=request.subject_paper_id,
        reference_store=ReferenceStore(tmp_path),
    )
    assert validated.accepted, validated.integrity
    check = validated.integrity["metadata_authenticity"][result.evidence_cards[0].card_id]
    assert check["status"] == "passed"
    assert check["sources"][0]["arxiv_identity"]["status"] == "same_version"
    if atom_verification:
        identity = check["sources"][0]["arxiv_identity"]
        assert identity["basis"] == "independent_atom_v1"
        assert not identity["version_history_verified"] and not identity["independent_publication_verified"]
        assert identity["first_submission_date"] == "2019-05-07"
        assert identity["date_basis"] == "arxiv_atom_published"
        assert "first_public_date" not in identity
