import asyncio
import pytest

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import (
    ArtifactRole,
    NoveltyPoint,
    ResearchTask,
    WebSearchProviderHit,
    WebSearchProviderResponse,
    WebSearchRequest,
    WebSearchToolArguments,
)
from novelty_agent_framework.tools import WebSearchTool


class FakeProvider:
    provider_id = "fake"

    def __init__(self, hits=None, error=None):
        self.hits = hits or []
        self.error = error
        self.requests = []

    async def search(self, request):
        self.requests.append(request)
        if self.error:
            raise self.error
        return WebSearchProviderResponse(provider_id=self.provider_id, hits=self.hits)


async def safe_url(value):
    from novelty_agent_framework.tools.reference_identity import normalize_url

    if "localhost" in value:
        raise ValueError("restricted")
    return normalize_url(value)


def scope(query="official report"):
    point = NoveltyPoint(point_id="NP-1", claim="一种方法", technical_features=["特征"])
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="web", language="en")
    return WebSearchRequest(
        subject_paper_id="paper-1",
        run_id="run-1",
        novelty_point=point,
        research_task=task,
        arguments=WebSearchToolArguments(query=query),
    )


def test_web_search_maps_bundle_artifacts_and_manifest(tmp_path):
    provider = FakeProvider(
        [
            WebSearchProviderHit(
                title="Official Report",
                url="HTTPS://Example.COM:443/report?utm_source=x&id=42#part",
                snippet="short discovery text",
                raw_content="Grounded full body.",
                score=0.8,
                metadata={"kind": "report"},
            )
        ]
    )
    store = ReferenceStore(tmp_path)
    tool = WebSearchTool(provider, store, url_validator=safe_url)
    bundle = asyncio.run(tool.ainvoke(scope()))
    assert bundle.evidence == []
    assert bundle.search_executions[0].status.value == "succeeded"
    assert bundle.source_records[0].landing_url == "https://example.com/report?id=42"
    assert {item.role for item in bundle.artifacts} == {
        ArtifactRole.SEARCH_SNIPPET,
        ArtifactRole.EXTRACTED_TEXT,
    }
    assert all(item.sha256 for item in bundle.artifacts)
    manifest = store.load_manifest("paper-1")
    assert len(manifest.works) == len(manifest.source_records) == 1
    assert len(manifest.artifacts) == 2


def test_invalid_urls_are_partial_or_failed_but_audited(tmp_path):
    provider = FakeProvider(
        [
            WebSearchProviderHit(title="bad", url="http://localhost/x"),
            WebSearchProviderHit(title="good", url="https://example.com/x", snippet="s"),
        ]
    )
    tool = WebSearchTool(provider, ReferenceStore(tmp_path), url_validator=safe_url)
    partial = asyncio.run(tool.ainvoke(scope()))
    assert partial.search_executions[0].status.value == "partial"
    assert len(partial.works) == 1 and partial.warnings

    failed = asyncio.run(
        WebSearchTool(
            FakeProvider([WebSearchProviderHit(title="bad", url="http://localhost/x")]),
            ReferenceStore(tmp_path / "failed"),
            url_validator=safe_url,
        ).ainvoke(scope())
    )
    assert failed.search_executions[0].status.value == "failed"
    assert failed.search_executions[0].results == []


def test_provider_failure_is_a_redacted_failed_execution(tmp_path):
    tool = WebSearchTool(
        FakeProvider(error=RuntimeError("Authorization: Bearer abc")),
        ReferenceStore(tmp_path),
        url_validator=safe_url,
    )
    bundle = asyncio.run(tool.ainvoke(scope()))
    execution = bundle.search_executions[0]
    assert execution.status.value == "failed"
    assert "abc" not in execution.error
    assert bundle.evidence == []


def test_repeated_search_is_manifest_idempotent_and_content_versions(tmp_path):
    store = ReferenceStore(tmp_path)
    provider = FakeProvider(
        [WebSearchProviderHit(title="Page", url="https://example.com/page", raw_content="version one")]
    )
    tool = WebSearchTool(provider, store, url_validator=safe_url)
    first = asyncio.run(tool.ainvoke(scope()))
    second = asyncio.run(tool.ainvoke(scope()))
    manifest = store.load_manifest("paper-1")
    assert len(manifest.works) == len(manifest.source_records) == len(manifest.artifacts) == 1
    assert first.artifacts[0].artifact_id == second.artifacts[0].artifact_id

    provider.hits[0] = provider.hits[0].model_copy(update={"raw_content": "version two"})
    third = asyncio.run(tool.ainvoke(scope()))
    assert third.artifacts[0].artifact_id != first.artifacts[0].artifact_id
    assert len(store.load_manifest("paper-1").artifacts) == 2


def test_manifest_failure_rolls_back_new_artifact_files(tmp_path):
    class FailingStore(ReferenceStore):
        def persist_manifest(self, paper_id, manifest):
            if manifest.artifacts:
                raise RuntimeError("manifest write failed")
            return super().persist_manifest(paper_id, manifest)

    store = FailingStore(tmp_path)
    provider = FakeProvider(
        [WebSearchProviderHit(title="Page", url="https://example.com/page", raw_content="body")]
    )
    with pytest.raises(RuntimeError, match="manifest write failed"):
        asyncio.run(WebSearchTool(provider, store, url_validator=safe_url).ainvoke(scope()))
    documents = tmp_path / "paper-1" / "references" / "documents"
    assert not list(documents.rglob("*.*"))
