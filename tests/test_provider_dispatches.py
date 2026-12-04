"""Offline physical request accounting. Transport handlers are the send boundary."""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from contextvars import copy_context
import json
import threading
import time
from types import SimpleNamespace

import httpx
import pytest

from novelty_agent_framework.core.runtime_artifacts import (
    ProviderPhysicalBudgetExceeded, RuntimeArtifactManager, RuntimeDebugConfig,
    provider_request_budget_task,
)
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.tools.database_search.tool import DatabaseSearchTool
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivFullTextTool
from novelty_agent_framework.tools.database_search.providers.arxiv_scheduler import ArxivRequestScheduler
from novelty_agent_framework.tools.database_search.providers.common import HttpRequestPolicy, ResilientHttpClient
from novelty_agent_framework.tools.web_search_backend import BaiduSearchBackend, BaiduSearchError


def run(tmp_path, limit, **options):
    return RuntimeArtifactManager("paper", config=RuntimeDebugConfig(
        output_root=tmp_path / "out", archive_root=tmp_path / "archive",
        max_physical_provider_requests=limit, **options,
    ), diagnostics=())


def charges(runtime):
    return [json.loads(p.read_bytes()) for p in sorted((runtime.run_dir / "provider_budget").glob("*.json"))]


@pytest.mark.parametrize("route", ["catalog", "api", "full_text"])
def test_every_automatic_redirect_requires_a_new_reservation(tmp_path, route):
    seen = []
    runtime = run(tmp_path, 2)

    def handler(request):
        seen.append(request.url.path)
        assert len(charges(runtime)) == len(seen)
        return httpx.Response(302, headers={"Location": f"/hop/{len(seen)}"})

    with runtime, httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True) as client:
        scheduler = ArxivRequestScheduler(client=client, min_interval=0)
        try:
            with pytest.raises(ProviderPhysicalBudgetExceeded):
                if route == "catalog":
                    ResilientHttpClient(client).get("https://example.org/")
                elif route == "api":
                    scheduler.search("term", limit=1)
                else:
                    ArxivFullTextTool(client=client)._try_get("https://example.org/")
        finally:
            scheduler.shutdown()
    assert len(seen) == len(charges(runtime)) == 2


def test_redirect_retry_and_independent_users_of_shared_client_are_charged_once(tmp_path):
    statuses = iter([302, 503, 200, 200])
    runtime = run(tmp_path, 4)

    def handler(request):
        return httpx.Response(next(statuses), headers={"Location": "/other", "Retry-After": "0"})

    with runtime, httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True) as client:
        first = ResilientHttpClient(client, provider="first", policy=HttpRequestPolicy(max_retries=1))
        second = ResilientHttpClient(client, provider="second")
        assert first.get("https://example.org/").status_code == 200
        assert second.get("https://example.org/").status_code == 200
    assert [r["provider"] for r in charges(runtime)] == ["first", "first", "first", "second"]


def test_arxiv_batch_retains_callers_scope_and_never_shares_across_task_budgets(tmp_path):
    runtime = run(tmp_path, 1)
    barrier = threading.Barrier(2)

    def handler(request):
        return httpx.Response(200, text='<feed xmlns="http://www.w3.org/2005/Atom"/>')

    def lookup(task_id):
        with provider_request_budget_task(task_id):
            barrier.wait(timeout=5)
            scheduler.resolve_metadata("2401.12345")
            assert runtime.budget_snapshot()["provider_requests"]["used"] == 1
            with pytest.raises(ProviderPhysicalBudgetExceeded):
                scheduler.resolve_metadata("2401.12345")

    with runtime, httpx.Client(transport=httpx.MockTransport(handler)) as client:
        scheduler = ArxivRequestScheduler(client=client, min_interval=0, metadata_batch_window_ms=30)
        stage = runtime.start_stage("run_research_task", {})
        try:
            with ThreadPoolExecutor(2) as pool:
                jobs = [pool.submit(copy_context().run, lookup, task) for task in ("T1", "T2")]
                for job in jobs:
                    job.result(timeout=10)
        finally:
            scheduler.shutdown()
            runtime.finish_stage(stage, {})
    assert sorted(r["budget_task_id"] for r in charges(runtime)) == ["T1", "T2"]
    assert all(r["stage_name"] == "run_research_task" for r in charges(runtime))


def test_baidu_refuses_redirect_and_preserves_failed_request_charge(tmp_path, monkeypatch):
    seen = []
    runtime = run(tmp_path, 1)
    real = httpx.AsyncClient

    def handler(request):
        seen.append(request.url.path)
        assert len(charges(runtime)) == 1
        return httpx.Response(307, headers={"Location": "https://example.org/other"})

    monkeypatch.setattr(httpx, "AsyncClient", lambda **kw: real(transport=httpx.MockTransport(handler), **kw))
    backend = BaiduSearchBackend(api_key="offline", require_meter=True)
    with pytest.raises(BaiduSearchError, match="active request budget"):
        asyncio.run(backend.search("term", max_results=1))
    with runtime:
        with pytest.raises(BaiduSearchError):
            asyncio.run(backend.search("", max_results=1))
        assert not charges(runtime)
        with pytest.raises(BaiduSearchError, match="redirect"):
            asyncio.run(backend.search("term", max_results=1))
        with pytest.raises(ProviderPhysicalBudgetExceeded):
            asyncio.run(backend.search("term", max_results=1))
    assert len(seen) == 1


def test_http_hops_keep_sanitized_outcomes_and_shared_source_cap(tmp_path):
    runtime = run(tmp_path, 8, trajectory="approved", provider_totals_by_source={"arxiv": 2})

    def handler(request):
        if request.url.path == "/first":
            return httpx.Response(302, headers={"Location": "/second?private=not_for_journal"})
        raise httpx.ReadTimeout("not_for_journal")

    with runtime, httpx.Client(transport=httpx.MockTransport(handler), follow_redirects=True) as client:
        assert ArxivFullTextTool(client=client)._try_get("https://example.org/first") is None
        scheduler = ArxivRequestScheduler(client=client, min_interval=0)
        try:
            with pytest.raises(ProviderPhysicalBudgetExceeded):
                scheduler.search("term", limit=1)
        finally:
            scheduler.shutdown()
    events = list(replay(runtime.run_dir, run_id=runtime.run_id, paper_id="paper"))
    hops = [e for e in events if e["kind"] == "provider.http_finished"]
    assert [e["actor"] for e in hops] == ["arxiv", "arxiv"]
    assert [e["metrics"]["dispatch_index"] for e in hops] == [1, 2]
    assert [e["metrics"]["http_status"] for e in hops] == [302, None]
    assert [e["status"] for e in hops] == ["redirect", "error"]
    assert all(e["metrics"]["elapsed_ms"] >= 0 and e["payload"]["transport"] == "auxiliary" for e in hops)
    assert "not_for_journal" not in str(hops)


def test_standard_database_without_owner_stops_at_the_transport_even_in_worker():
    from test_reader_namespace_chain import _scope

    seen = []

    def handler(request):
        seen.append(request)
        return httpx.Response(200)

    with httpx.Client(transport=httpx.MockTransport(handler)) as client:
        adapter = ResilientHttpClient(client)

        async def search(request):
            await asyncio.to_thread(adapter.get, "https://example.org/")
            pytest.fail("unguarded standard send")

        store = object()
        source = SimpleNamespace(source_id="fixture", reference_store=store, ainvoke=search)
        tool = DatabaseSearchTool({"fixture": source}, store, require_meter=True)
        args = SimpleNamespace(source_id="fixture", full_text_source_record_ids=[])
        with pytest.raises(RuntimeError, match="active request budget"):
            asyncio.run(tool.ainvoke(args, scope=_scope()))
        assert not seen
        assert adapter.get("https://example.org/").status_code == 200


def test_publication_providers_charge_their_own_search_and_article_quota(monkeypatch):
    from novelty_agent_framework.tools.database_search.providers.ieee_xplore import build_ieee_xplore_source
    from novelty_agent_framework.tools.database_search.providers.sciencedirect import build_sciencedirect_source
    from novelty_agent_framework.tools.database_search.providers.springer import build_springer_source

    for name in ("IEEE_XPLORE_API_KEY", "ELSEVIER_API_KEY", "SPRINGER_NATURE_META_API_KEY",
                 "SPRINGER_NATURE_OPEN_ACCESS_API_KEY"):
        monkeypatch.setenv(name, "offline")
    for build in (build_ieee_xplore_source, build_sciencedirect_source, build_springer_source):
        source = build({"enabled": True})
        search = source.search_tool.transport
        article = source.search_tool.article_client.transport
        try:
            assert search.provider == article.provider == source.source_id
        finally:
            for client in {search.client, article.client}:
                client.close()


def test_denied_half_open_probe_does_not_block_another_budget(tmp_path):
    statuses = iter([503, 200])
    with httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(next(statuses)))) as client:
        scheduler = ArxivRequestScheduler(client=client, min_interval=0, max_retries=0,
                                          circuit_failure_threshold=1, circuit_cooldown_seconds=0.001)
        try:
            with run(tmp_path, 1):
                with pytest.raises(httpx.HTTPStatusError):
                    scheduler.search("term", limit=1)
                time.sleep(0.01)
                with pytest.raises(ProviderPhysicalBudgetExceeded):
                    scheduler.search("term", limit=1)
            with run(tmp_path / "second", 1):
                assert scheduler.search("term", limit=1).status_code == 200
        finally:
            scheduler.shutdown()
