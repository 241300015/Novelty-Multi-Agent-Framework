"""Exact edition facts, independent metadata lookup, and binding-gated identity comparison."""
from dataclasses import replace
import hashlib
from pathlib import Path

import httpx
import pytest

from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.ports import DoiMetadataRecord, MetadataQuery
from novelty_agent_framework.schemas import ExternalIdentifier, SourceRecord
from novelty_agent_framework.tools.database_search.providers.arxiv_web import (
    ArxivEditionMetadataTool, ArxivWebSession,
)
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from test_integrity_gates import NOW, _card, _evidence, _point, _store, _task
from test_metadata_retrieval import provider


IDENT = "1905.02793"
URL = f"https://arxiv.org/abs/{IDENT}"
HISTORY = ((1, "2019-05-07"), (2, "2020-01-04"))


def _source(*, edition=1, ident=IDENT, title="Work 1", authors=("Alice",), year=2019):
    return DoiMetadataRecord(
        "arxiv", None, "bibliographic", title=title, authors=authors, year=year,
        url=f"https://arxiv.org/abs/{ident}v{edition}",
        arxiv_id=ident, arxiv_version=edition, arxiv_version_history=HISTORY,
        arxiv_history_url=f"https://arxiv.org/abs/{ident}v{edition}", arxiv_history_sha256="a"*64,
    )


def _validate(tmp_path, external, *, links=True, article_version="v1", local_id=IDENT,
              cutoff=7, modify_source=None):
    store, _ = _store(tmp_path)
    manifest = store.load_manifest("paper-1")
    work = manifest.works[0].model_copy(update={
        "identifiers": [ExternalIdentifier(namespace="arxiv", value=local_id)] if links else [],
        "authors": ["Alice"], "publication_year": 2019,
    })
    source = SourceRecord(source_record_id="source-1", work_id=work.work_id,
        source_id="arxiv" if links else "reference", source_kind="structured_database",
        external_id=IDENT+"v1", landing_url=URL+"v1", title=work.title,
        authors=work.authors, publication_year=work.publication_year, identifiers=work.identifiers,
        access_status="metadata_only", observed_at=NOW)
    if modify_source is not None:
        source = source.model_copy(update=modify_source)
    artifact = manifest.artifacts[0].model_copy(update={
        "source_record_id": source.source_record_id, "version_label": article_version,
    })
    store.persist_manifest("paper-1", manifest.model_copy(update={
        "works": [work], "source_records": [source], "artifacts": [artifact],
    }))
    calls = []
    service = MetadataRetrievalService([provider("arxiv", external, callback=calls.append)])
    evidence = _evidence(locator=_evidence().locator.model_copy(update={"char_start": cutoff}))
    card = _card()
    card = card.model_copy(update={"sources": [card.sources[0].model_copy(update={"url": URL+"v1"})]})
    result = DefaultEvidenceValidator(metadata_retrieval=service).validate(
        [card], tasks=[_task()], evidence=[evidence], novelty_points=[_point()], paper_id="paper-1",
        reference_store=store,
    )
    assert store.load_manifest("paper-1").works[0].title == work.title
    check = result.integrity["metadata_authenticity"]["card-1"]
    return result, check, calls


def test_trusted_evidence_resolves_editions_and_keeps_historical_metadata(tmp_path):
    later = _source(edition=2, title="Revised work", authors=("Alice", "Beatrice"), year=2020)
    result, check, calls = _validate(tmp_path, [later])
    assert len(result.accepted) == 1 and not result.rejected
    assert calls[0].arxiv_id == IDENT and calls[0].arxiv_version == 1
    observation = check["sources"][0]["arxiv_identity"]
    assert observation == dict(status="same_work_cross_version", arxiv_id=IDENT,
        first_public_date="2019-05-07", material_version=1, material_version_date="2019-05-07",
        external_version=2, external_version_date="2020-01-04",
        changed_fields=["title", "authors", "year"])
    assert result.accepted[0].document_title == "Work 1"
    assert result.accepted[0].sources[0].url == URL+"v1"


@pytest.mark.parametrize("external", [
    _source(ident="1905.02794"),
    _source(title="Wrong title"),
    replace(_source(edition=2, title="Revised work"), arxiv_history_url="https://example.test/abs/"+IDENT),
    replace(_source(edition=2, title="Revised work"), arxiv_version_history=((2, "2020-01-04"),)),
    replace(_source(edition=2, title="Revised work"), arxiv_history_sha256=None),
    replace(_source(edition=2, title="Revised work"), arxiv_id=None, arxiv_version=None),
])
def test_real_conflicts_and_unverified_version_chains_remain_rejected(tmp_path, external):
    result, check, _ = _validate(tmp_path, [external])
    assert not result.accepted and check["status"] == "failed"


def test_local_conflict_and_wrong_quote_do_not_request_metadata(tmp_path):
    result, check, calls = _validate(tmp_path / "inconsistent", [_source()], article_version="v2")
    assert not result.accepted and not calls and check["status"] == "failed"
    result, check, calls = _validate(tmp_path / "wrong-bound-id", [_source()], local_id="1905.02794")
    assert not result.accepted and not calls and check["status"] == "failed"
    result, check, calls = _validate(tmp_path / "wrong-quote", [_source(edition=2)], cutoff=8)
    assert not result.accepted and not calls and check["status"] == "skipped"


def test_model_url_is_not_a_bound_preprint_identifier(tmp_path):
    result, _, calls = _validate(tmp_path, [_source(edition=2, title="Revised title")], links=False)
    assert not result.accepted and calls[0].arxiv_id is None


def test_verified_other_edition_does_not_override_conflict_in_pinned_edition(tmp_path):
    result, check, _ = _validate(tmp_path, [_source(title="Conflicting title"), _source(edition=2)])
    assert not result.accepted and check["status"] == "failed"


def test_assembly_preserves_same_title_between_arxiv_work_ids_and_editions():
    service = MetadataRetrievalService([provider("arxiv", [
        _source(), _source(edition=2), _source(ident="1905.02794"),
    ])])
    result = service.retrieve(MetadataQuery(arxiv_id=IDENT, arxiv_version=1))
    assert [(card.metadata.arxiv_id, card.metadata.arxiv_version) for card in result.cards] == [
        (IDENT, 1), (IDENT, 2), ("1905.02794", 1)]
    assert all(not card.conflicts for card in result.cards)


def test_native_arxiv_adapter_reads_requested_edition_with_frozen_http_result():
    data = (Path(__file__).parent / "fixtures/arxiv_web/abs_page.html").read_bytes()
    ids = []

    def transport(request):
        ids.append(str(request.url))
        return httpx.Response(200, content=data)

    with httpx.Client(transport=httpx.MockTransport(transport)) as client:
        tool = ArxivEditionMetadataTool(session=ArxivWebSession(client=client, min_interval=0))
        assert tool.retrieve(MetadataQuery(title="Only a title")).status == "unsupported"
        result = tool.retrieve(MetadataQuery(arxiv_id="2607.05736", arxiv_version=1))
    assert ids == ["https://arxiv.org/abs/2607.05736v1"]
    assert result.status == "found" and result.http_status == 200
    edition, = result.records
    assert edition.arxiv_version_history == ((1, "2026-07-07"),)
    assert edition.arxiv_history_sha256 == hashlib.sha256(data).hexdigest()
