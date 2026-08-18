import asyncio
from datetime import datetime, timezone

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import (
    AccessStatus, BrowserAcquisitionRequest, BrowserStatus, BrowserToolArguments,
    NoveltyPoint, PublicationStage, ReferenceManifest, ResearchTask, SourceKind,
    SourceRecord, Work,
)
from novelty_agent_framework.tools import BrowserTool
from novelty_agent_framework.tools.chinese_open_routes import (
    ScholarlyPageMetadataExtractor, build_route_catalog,
)


class NeverBrowser:
    def __init__(self):
        self.called = False

    async def acquire(self, request):
        self.called = True
        raise AssertionError("browser must not run for metadata-only routes")


def test_citation_dc_and_json_ld_metadata_are_extracted():
    value = ScholarlyPageMetadataExtractor.extract("""
      <meta name="citation_title" content="中文论文">
      <meta name="dc.creator" content="张三">
      <meta name="citation_doi" content="10.1/example">
      <meta name="citation_pdf_url" content="https://example.org/a.pdf">
      <script type="application/ld+json">{"@type":"ScholarlyArticle","headline":"fallback"}</script>
    """)
    assert value.title == "中文论文"
    assert value.authors == ["张三"]
    assert value.doi == "10.1/example"
    assert value.provenance["title"] == "citation_title"


def test_route_catalog_rejects_duplicate_ids():
    config = {"enabled": True, "routes": [
        {"route_id": "x", "domains": ["a.example"], "access_model": "open", "automation": "web_search_browser"},
        {"route_id": "x", "domains": ["b.example"], "access_model": "open", "automation": "web_search_browser"},
    ]}
    try:
        build_route_catalog(config)
    except ValueError as exc:
        assert "duplicate" in str(exc)
    else:
        raise AssertionError("duplicate route must fail")


def test_metadata_only_route_requires_human_before_browser(tmp_path):
    now = datetime.now(timezone.utc)
    work = Work(work_id="wrk", work_type="article", title="公开题录")
    record = SourceRecord(
        source_record_id="src", work_id="wrk", source_id="web:ncpssd",
        source_kind=SourceKind.WEB, external_id="https://www.ncpssd.cn/item",
        title="公开题录", landing_url="https://www.ncpssd.cn/item",
        access_status=AccessStatus.METADATA_ONLY, observed_at=now,
        publication_stage=PublicationStage.PUBLISHED,
        provenance={"route_automation": "public_metadata_only"},
    )
    store = ReferenceStore(tmp_path)
    store.persist_manifest("paper", ReferenceManifest(subject_paper_id="paper", updated_at=now, works=[work], source_records=[record]))
    point = NoveltyPoint(point_id="NP", claim="方法", technical_features=["方法"])
    task = ResearchTask(task_id="T", novelty_point_id="NP", task_type="web", language="zh")
    request = BrowserAcquisitionRequest(
        subject_paper_id="paper", run_id="run", novelty_point=point, research_task=task,
        arguments=BrowserToolArguments(source_record_id="src"),
    )
    client = NeverBrowser()
    bundle, result = asyncio.run(BrowserTool(client, store).ainvoke(request))
    assert result.status == BrowserStatus.REQUIRES_HUMAN
    assert not client.called and bundle.artifacts == []
