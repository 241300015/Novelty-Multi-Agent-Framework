"""Tavily REST API 的供应商适配器。"""

from __future__ import annotations

import asyncio
import os
import time
from collections.abc import Mapping
from datetime import datetime
from typing import Any

from ..schemas import (
    WebSearchProviderHit,
    WebSearchProviderRequest,
    WebSearchProviderResponse,
)
from .web_search_providers import (
    WebSearchAuthenticationError,
    WebSearchProviderError,
    WebSearchRateLimitError,
    WebSearchTimeoutError,
)
from .web_security import redact_web_error


class TavilySearchProvider:
    provider_id = "tavily"

    def __init__(
        self,
        api_key: str,
        *,
        endpoint: str = "https://api.tavily.com/search",
        timeout_seconds: float = 20,
        max_retries: int = 2,
        max_results: int = 5,
        search_depth: str = "basic",
        include_raw_content: str | bool = "markdown",
        transport: Any = None,
    ) -> None:
        if not api_key.strip():
            raise ValueError("TAVILY_API_KEY is required when web_search is enabled")
        self.api_key = api_key
        self.endpoint = endpoint.rstrip("/")
        self.timeout_seconds = timeout_seconds
        self.max_retries = max_retries
        self.max_results = max_results
        self.search_depth = search_depth
        self.include_raw_content = include_raw_content
        self.transport = transport

    @classmethod
    def from_config(cls, config: Mapping[str, Any]) -> TavilySearchProvider:
        env_name = str(config.get("api_key_env", "TAVILY_API_KEY"))
        key = os.getenv(env_name, "")
        base = str(config.get("base_url", "https://api.tavily.com")).rstrip("/")
        endpoint = base if base.endswith("/search") else f"{base}/search"
        return cls(
            key,
            endpoint=endpoint,
            timeout_seconds=float(config.get("timeout_seconds", 20)),
            max_retries=int(config.get("max_retries", 2)),
            max_results=int(config.get("max_results", 5)),
            search_depth=str(config.get("search_depth", "basic")),
            include_raw_content=config.get("include_raw_content", "markdown"),
        )

    async def search(self, request: WebSearchProviderRequest) -> WebSearchProviderResponse:
        try:
            import httpx
        except ImportError as exc:
            raise WebSearchProviderError('WebSearch requires pip install -e ".[webtools]"') from exc
        payload = request.model_dump(mode="json", exclude_none=True)
        payload.update(
            {
                "max_results": min(request.max_results, self.max_results),
                "search_depth": self.search_depth,
                "include_raw_content": self.include_raw_content,
                "include_answer": False,
                "include_images": False,
            }
        )
        started = time.monotonic()
        last_error: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                async with httpx.AsyncClient(
                    timeout=httpx.Timeout(self.timeout_seconds),
                    transport=self.transport,
                    trust_env=False,
                ) as client:
                    response = await client.post(
                        self.endpoint,
                        headers={"Authorization": f"Bearer {self.api_key}"},
                        json=payload,
                    )
                if response.status_code == 401 or response.status_code == 403:
                    raise WebSearchAuthenticationError("Tavily authentication failed")
                if response.status_code == 429:
                    raise WebSearchRateLimitError("Tavily rate limit exceeded")
                if response.status_code >= 500:
                    raise WebSearchProviderError(f"Tavily temporary HTTP {response.status_code}")
                if response.status_code >= 400:
                    raise _NonRetryableError(f"Tavily HTTP {response.status_code}")
                return self._map_response(response.json(), int((time.monotonic() - started) * 1000))
            except _NonRetryableError as exc:
                raise WebSearchProviderError(redact_web_error(exc)) from exc
            except (WebSearchAuthenticationError,) as exc:
                raise exc
            except httpx.TimeoutException as exc:
                last_error = WebSearchTimeoutError("Tavily request timed out")
            except (httpx.TransportError, WebSearchRateLimitError, WebSearchProviderError) as exc:
                last_error = exc
            if attempt < self.max_retries:
                await asyncio.sleep(min(0.25 * (2**attempt), 1.0))
        assert last_error is not None
        raise type(last_error)(redact_web_error(last_error)) from last_error

    def _map_response(self, data: dict[str, Any], elapsed_ms: int) -> WebSearchProviderResponse:
        hits = []
        for item in data.get("results", []):
            published = item.get("published_date")
            try:
                published_at = datetime.fromisoformat(published.replace("Z", "+00:00")) if published else None
            except (TypeError, ValueError):
                published_at = None
            hits.append(
                WebSearchProviderHit(
                    title=item.get("title") or item.get("url") or "Untitled web result",
                    url=item["url"],
                    snippet=item.get("content") or "",
                    raw_content=item.get("raw_content"),
                    score=item.get("score"),
                    published_at=published_at,
                    metadata={key: item[key] for key in ("favicon",) if key in item},
                )
            )
        return WebSearchProviderResponse(
            provider_id=self.provider_id,
            request_id=data.get("request_id"),
            hits=hits,
            elapsed_ms=elapsed_ms,
            metadata={key: data[key] for key in ("response_time", "usage") if key in data},
        )


class _NonRetryableError(RuntimeError):
    pass
