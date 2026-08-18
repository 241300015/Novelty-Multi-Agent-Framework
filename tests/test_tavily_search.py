import asyncio
import json

import httpx
import pytest

from novelty_agent_framework.schemas import WebSearchProviderRequest
from novelty_agent_framework.tools.tavily_search import TavilySearchProvider
from novelty_agent_framework.tools.web_search_providers import (
    WebSearchAuthenticationError,
    WebSearchProviderError,
    WebSearchRateLimitError,
)


def request():
    return WebSearchProviderRequest(query="official report", max_results=7)


def test_tavily_request_and_stable_response_mapping():
    captured = {}

    def handler(req):
        captured["authorization"] = req.headers["authorization"]
        captured["json"] = json.loads(req.content)
        return httpx.Response(
            200,
            json={
                "request_id": "req-1",
                "answer": "must be discarded",
                "response_time": 0.3,
                "results": [
                    {
                        "title": "Official Report",
                        "url": "https://example.com/report",
                        "content": "snippet",
                        "raw_content": "body",
                        "score": 0.9,
                        "published_date": "2026-01-02T00:00:00Z",
                    }
                ],
            },
        )

    provider = TavilySearchProvider(
        "top-secret", max_results=5, transport=httpx.MockTransport(handler)
    )
    response = asyncio.run(provider.search(request()))
    assert captured["authorization"] == "Bearer top-secret"
    assert captured["json"]["include_answer"] is False
    assert captured["json"]["include_images"] is False
    assert captured["json"]["include_raw_content"] == "markdown"
    assert captured["json"]["max_results"] == 5
    assert response.request_id == "req-1"
    assert response.hits[0].raw_content == "body"
    assert "answer" not in response.metadata


@pytest.mark.parametrize("status,exception", [(401, WebSearchAuthenticationError), (400, WebSearchProviderError)])
def test_non_retryable_http_errors(status, exception):
    calls = 0

    def handler(req):
        nonlocal calls
        calls += 1
        return httpx.Response(status, text="Authorization: Bearer leaked")

    provider = TavilySearchProvider("secret", max_retries=2, transport=httpx.MockTransport(handler))
    with pytest.raises(exception) as raised:
        asyncio.run(provider.search(request()))
    assert calls == 1
    assert "secret" not in str(raised.value) and "leaked" not in str(raised.value)


def test_rate_limit_and_server_errors_retry_with_bound(monkeypatch):
    calls = 0

    def handler(req):
        nonlocal calls
        calls += 1
        return httpx.Response(429 if calls == 1 else 503)

    async def no_sleep(delay):
        return None

    monkeypatch.setattr("novelty_agent_framework.tools.tavily_search.asyncio.sleep", no_sleep)
    provider = TavilySearchProvider("secret", max_retries=1, transport=httpx.MockTransport(handler))
    with pytest.raises(WebSearchProviderError):
        asyncio.run(provider.search(request()))
    assert calls == 2
