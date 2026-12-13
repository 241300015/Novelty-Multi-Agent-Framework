"""Exercise JSON → workflow → Validator → real providers without network access."""

import json
import socket
from pathlib import Path
from types import SimpleNamespace

import httpx
import pytest

from backend.env import ModelResponse
from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.tools.database_search.providers import arxiv_web
from test_independent_search_routes import route_payload


FIXTURES = Path(__file__).parent / "fixtures" / "arxiv_web"
ARXIV_ID = "2607.05736"
TITLE = ("Multimodal Molecular Representation Learning with Graph Neural Networks, "
         "Deep & Cross Networks, and SMILES Embeddings")
AUTHORS = ["Qiwei Han", "Chi Zhou", "Ruobing Wang", "Zheng Ma"]
DEFAULT_SOURCES = {"arxiv", "doi_org", "crossref", "datacite"}


class FixtureModel:
    """Supply model responses while leaving all workflow stages in place."""

    def __init__(self):
        self.selected_excerpt = None
        self.point_id = None

    def complete(self, messages, *, options):
        name = (options.response_format or {}).get("json_schema", {}).get("name", "")
        last_text = messages[-1].content
        if name.startswith("extractor_"):
            context, _ = json.JSONDecoder().raw_decode(last_text[last_text.index("{"):])
            assert context["phase"] == "full_paper"
            self.point_id = "NP-1"
            response = {"points": [{
                "claim": "提出分子表示融合机制", "technical_features": ["融合多个分支的表示"],
                "source_locations": [context["sources"][-1]["source_location"]],
            }]}
        elif name == "research_card_selection":
            payload, _ = json.JSONDecoder().raw_decode(messages[1].content)
            assert payload["candidate"]["title"] == TITLE
            option, excerpt = next(iter(payload["quotation_options"].items()))
            self.selected_excerpt = excerpt["text"]
            response = {
                "card": {
                    "main_contribution": "Molecular representation",
                    "overlaps": [],
                    "differences": [],
                    "possible_baseline": True,
                    "relevance": 0.9,
                    "confidence": 0.9,
                    "quote_selections": [{
                        "option_id": option, "interpretation": "Scoped comparison", "confidence": 0.9,
                    }],
                },
                "no_evidence_reason": None,
            }
        elif last_text.startswith("Current Harness choices"):
            menu_text = last_text.split("valid):\n", 1)[1]
            menu, _ = json.JSONDecoder().raw_decode(menu_text)
            skip = next((item for item, label in menu.items() if "纳入证据卡候选" in label), None)
            response = {"option_id": skip or next(iter(menu))}
        elif "ReportNarrativeDraft" in last_text:
            response = {
                "conclusions": [{
                    "novelty_point_id": self.point_id,
                    "summary": "Scoped comparison.",
                    "supporting_card_ids": [],
                    "counter_card_ids": [],
                }],
                "limitations": [],
            }
        else:
            assert "Translate input phrases" in messages[0].content
            response = route_payload()
        return ModelResponse(content=json.dumps(response))

    async def acomplete(self, messages, *, options):
        return self.complete(messages, options=options)


@pytest.fixture
def mock_http(monkeypatch):
    requests = []
    search_html = (FIXTURES / "search_advanced.html").read_text(encoding="utf-8")
    old_edition = (FIXTURES / "abs_page.html").read_text(encoding="utf-8")
    # Extend the fixture's history with a later revision while serving the
    # selected v1 page. An unversioned or latest-edition request is unexpected.
    old_edition = old_edition.replace(
        "Tue, 7 Jul 2026 01:47:44 UTC (98 KB)<br/>",
        'Tue, 7 Jul 2026 01:47:44 UTC (98 KB)<br/>'
        '<a href="/abs/2607.05736v2">[v2]</a> Wed, 8 Jul 2026 01:47:44 UTC (99 KB)<br/>',
    )

    def handle(request):
        requests.append((request.url.host, request.url.path))
        if request.url.host == "api.crossref.org" and request.url.path == "/works":
            assert request.url.params["query.bibliographic"] == TITLE
            return httpx.Response(200, json={
                "status": "ok", "message-type": "work-list",
                "message": {"total-results": 1, "items": [{
                    "title": [TITLE], "author": [{"name": author} for author in AUTHORS],
                    "published": {"date-parts": [[2026, 7, 7]]},
                }]},
            })
        assert request.url.host == "arxiv.org", f"Unexpected metadata request: {request.url}"
        if request.url.path == "/search/advanced":
            return httpx.Response(200, text=search_html)
        if request.url.path == f"/abs/{ARXIV_ID}v1":
            return httpx.Response(200, text=old_edition)
        if request.url.path == f"/html/{ARXIV_ID}v1":
            return httpx.Response(
                200, text='<article class="ltx_document"><p>Full text fixture.</p></article>',
                headers={"content-type": "text/html; charset=utf-8"},
            )
        pytest.fail(f"Unregistered offline fixture: {request.url}")

    initialize = httpx.Client.__init__
    transport = httpx.MockTransport(handle)

    def initialize_with_transport(self, *args, **kwargs):
        kwargs["transport"] = transport
        initialize(self, *args, **kwargs)

    monkeypatch.setattr(httpx.Client, "__init__", initialize_with_transport)
    monkeypatch.setattr(socket, "getaddrinfo", lambda *args, **kwargs: pytest.fail("Unexpected DNS"))
    monkeypatch.setattr(arxiv_web, "DEFAULT_MIN_INTERVAL_SECONDS", 0.0)
    arxiv_web.reset_shared_arxiv_web_gate()
    yield requests
    arxiv_web.reset_shared_arxiv_web_gate()


@pytest.mark.parametrize("selection,source_ids", [
    ("omitted", DEFAULT_SOURCES),
    ("null", DEFAULT_SOURCES),
    ("arxiv-only", {"arxiv"}),
    ("arxiv-disabled", {"crossref"}),
])
def test_application_config_routes_bound_edition_and_preserves_original_material(
    tmp_path, monkeypatch, mock_http, selection, source_ids,
):
    workflow_settings = {"max_rounds": 1}
    if selection == "null":
        workflow_settings["metadata_sources"] = None
    elif selection == "arxiv-only":
        workflow_settings["metadata_sources"] = {
            "arxiv": {"enabled": True, "web_min_interval_seconds": 0},
            "crossref": {"enabled": False},
        }
    elif selection == "arxiv-disabled":
        workflow_settings["metadata_sources"] = {
            "arxiv": {"enabled": False},
            "crossref": {"enabled": True},
        }
    overlay = {
        "project": {
            "workflow": workflow_settings,
            "runtime_debug": {"enabled": False, "archive_root": str(tmp_path / "archive")},
        },
        "reviewer": {"enabled": False},
        "researcher": {"tools": {"database_search": {
            "candidate_limit_per_task": 1,
            "providers": {"arxiv": {"web_min_interval_seconds": 0, "web_max_retries": 0}},
        }}},
    }
    path = tmp_path / "fixture-profile.json"
    path.write_text(json.dumps(overlay), encoding="utf-8")
    app = load_application_config(profile_path=path, environ={})
    model = FixtureModel()
    monkeypatch.setattr(factory, "build_model_registry",
                        lambda config: SimpleNamespace(client_for=lambda alias: model))

    workflow = factory.build_workflow(app, output_root=tmp_path / "outputs")
    assert workflow.services.validator is None
    result = workflow.run(PaperInput(
        paper_id="metadata-roundtrip",
        title="A molecular architecture",
        abstract="We combine molecular representations.",
        full_text="本文提出一种分子表示机制，对多个分支的表示进行融合。" * 12,
    ))

    recovery = (workflow.output_root / "metadata-roundtrip" / "recovery" /
                workflow.last_runtime_run_id)
    startup = json.loads((recovery / "metadata-service-startup.json").read_text(encoding="utf-8"))
    assert startup["mode"] == "external"
    assert set(startup["source_ids"]) == source_ids
    audit = json.loads((recovery / "round-1-validator.json").read_text(encoding="utf-8"))
    card, = result.evidence_cards
    observed = audit["validator_integrity"]["metadata_authenticity"][card.card_id]
    assert observed["final_result"] == "accepted"
    source, = observed["sources"]
    assert (source["query"]["arxiv_id"], source["query"]["arxiv_version"]) == (ARXIV_ID, 1)
    observed_metadata = [(host, path) for host, path in mock_http
                         if path not in {"/search/advanced", f"/html/{ARXIV_ID}v1"}]
    if "arxiv" in source_ids:
        assert source["arxiv_identity"] == {
            "status": "same_version",
            "arxiv_id": ARXIV_ID,
            "first_public_date": "2026-07-07",
            "material_version": 1,
            "material_version_date": "2026-07-07",
            "external_version": 1,
            "external_version_date": "2026-07-07",
            "changed_fields": [],
        }
        assert observed_metadata == [("arxiv.org", f"/abs/{ARXIV_ID}v1")]
    else:
        assert "arxiv_identity" not in source
        assert observed_metadata == [("api.crossref.org", "/works")]

    manifest = workflow.reference_store.load_manifest("metadata-roundtrip")
    original, = [record for record in manifest.source_records if record.external_id == ARXIV_ID + "v1"]
    work = next(item for item in manifest.works if item.work_id == original.work_id)
    assert (original.title, original.authors, original.publication_year) == (TITLE, AUTHORS, 2026)
    assert (work.title, work.authors, work.publication_year) == (TITLE, AUTHORS, 2026)
    evidence_source, = card.sources
    assert evidence_source.title == TITLE
    assert evidence_source.quote == model.selected_excerpt == original.abstract[:len(model.selected_excerpt)]
    assert evidence_source.location.endswith(f"chars:0-{len(model.selected_excerpt)}")
