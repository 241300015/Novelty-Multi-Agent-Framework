import asyncio
from datetime import datetime, timezone

import pytest

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import (
    AccessStatus,
    BrowserAcquisitionRequest,
    BrowserActionLog,
    BrowserClientResponse,
    BrowserStatus,
    BrowserToolArguments,
    NoveltyPoint,
    ReferenceManifest,
    ResearchTask,
    SourceKind,
    SourceRecord,
    Work,
)
from novelty_agent_framework.tools import BrowserTool


class FakeBrowserClient:
    def __init__(self, response):
        self.response = response
        self.requests = []

    async def acquire(self, request):
        self.requests.append(request)
        return self.response


async def safe_url(url):
    if "localhost" in url:
        raise ValueError("restricted URL")
    return url


def prepare(tmp_path):
    store = ReferenceStore(tmp_path)
    now = datetime.now(timezone.utc)
    work = Work(work_id="wrk_1", work_type="webpage", title="Page")
    record = SourceRecord(
        source_record_id="src_1",
        work_id=work.work_id,
        source_id="web:fake",
        source_kind=SourceKind.WEB,
        external_id="https://example.com/page",
        title="Page",
        landing_url="https://example.com/page",
        access_status=AccessStatus.METADATA_ONLY,
        observed_at=now,
    )
    store.persist_manifest(
        "paper-1",
        ReferenceManifest(
            subject_paper_id="paper-1", updated_at=now, works=[work], source_records=[record]
        ),
    )
    return store


def scope(record_id="src_1"):
    point = NoveltyPoint(point_id="NP-1", claim="一种方法", technical_features=["特征"])
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="web", language="en")
    return BrowserAcquisitionRequest(
        subject_paper_id="paper-1",
        run_id="run-1",
        novelty_point=point,
        research_task=task,
        arguments=BrowserToolArguments(source_record_id=record_id),
    )


def response(text="Visible grounded body", status=BrowserStatus.SUCCEEDED):
    return BrowserClientResponse(
        initial_url="https://example.com/page",
        final_url="https://example.com/final",
        status_code=200,
        title="Final Page",
        status=status,
        html="<html><main>Visible grounded body</main></html>",
        text=text,
        action_log=[
            BrowserActionLog(
                action="click", selector_summary="button.more", succeeded=False,
                error="Authorization: Bearer secret",
            )
        ],
    )


def test_browser_only_uses_manifest_record_and_persists_derived_artifacts(tmp_path):
    store = prepare(tmp_path)
    client = FakeBrowserClient(response())
    bundle, result = asyncio.run(
        BrowserTool(client, store, url_validator=safe_url).ainvoke(scope())
    )
    assert client.requests[0].url == "https://example.com/page"
    assert bundle.evidence == []
    assert [item.role.value for item in bundle.artifacts] == ["raw_html", "extracted_text"]
    assert bundle.artifacts[1].derived_from_artifact_id == bundle.artifacts[0].artifact_id
    assert result.artifact_ids == [item.artifact_id for item in bundle.artifacts]
    assert "secret" not in result.action_log[0].error
    manifest = store.load_manifest("paper-1")
    assert manifest.source_records[0].landing_url == "https://example.com/final"
    assert manifest.source_records[0].access_status == AccessStatus.FULL_TEXT_ACQUIRED


def test_unknown_record_or_missing_url_fails_before_browser(tmp_path):
    store = prepare(tmp_path)
    client = FakeBrowserClient(response())
    tool = BrowserTool(client, store, url_validator=safe_url)
    with pytest.raises(ValueError, match="unknown source_record"):
        asyncio.run(tool.ainvoke(scope("missing")))
    assert client.requests == []


@pytest.mark.parametrize("status,expected", [(BrowserStatus.PARTIAL, "partial"), (BrowserStatus.REQUIRES_HUMAN, "requires_human"), (BrowserStatus.FAILED, "failed")])
def test_browser_status_is_preserved(status, expected, tmp_path):
    store = prepare(tmp_path)
    client_response = response(status=status)
    if status in {BrowserStatus.REQUIRES_HUMAN, BrowserStatus.FAILED}:
        client_response = client_response.model_copy(update={"html": "", "text": ""})
    bundle, result = asyncio.run(
        BrowserTool(FakeBrowserClient(client_response), store, url_validator=safe_url).ainvoke(scope())
    )
    assert result.status.value == expected
    assert bundle.evidence == []
    if status == BrowserStatus.REQUIRES_HUMAN:
        assert bundle.source_records[0].access_status == AccessStatus.AUTH_REQUIRED


def test_browser_repeated_content_is_idempotent_and_changes_version(tmp_path):
    store = prepare(tmp_path)
    client = FakeBrowserClient(response())
    tool = BrowserTool(client, store, url_validator=safe_url)
    first, _ = asyncio.run(tool.ainvoke(scope()))
    second, _ = asyncio.run(tool.ainvoke(scope()))
    assert [item.artifact_id for item in first.artifacts] == [item.artifact_id for item in second.artifacts]
    assert len(store.load_manifest("paper-1").artifacts) == 2
    client.response = response(text="Changed visible body")
    third, _ = asyncio.run(tool.ainvoke(scope()))
    assert third.artifacts[1].artifact_id != first.artifacts[1].artifact_id
    assert len(store.load_manifest("paper-1").artifacts) == 3
