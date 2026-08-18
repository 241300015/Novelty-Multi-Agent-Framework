"""OpenAlex 结构化来源：中文友好查询与开放元数据检索。"""

from __future__ import annotations

import json
import os
import time
from collections.abc import Mapping, Sequence
from typing import Any

from ..ports import SearchHit, SearchTool
from ..schemas import RetrievalSourceDescriptor
from .openalex_adapter import OpenAlexQueryAdapter, map_openalex_work
from .retrieval_sources import RetrievalSource
from .web_security import redact_web_error


class OpenAlexSearchTool(SearchTool):
    source_id = "openalex"

    def __init__(
        self,
        *,
        api_key: str | None = None,
        require_api_key: bool = True,
        base_url: str = "https://api.openalex.org",
        timeout: float = 20,
        max_retries: int = 2,
        per_page: int = 50,
        max_results: int = 50,
        client: Any = None,
        user_agent: str = "NoveltyResearchBot/0.1",
    ) -> None:
        if require_api_key and not api_key:
            raise ValueError("OPENALEX_API_KEY is required for the configured OpenAlex source")
        import httpx

        self.api_key = api_key
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.max_retries = max_retries
        self.per_page = min(per_page, max_results)
        self.max_results = max_results
        self.client = client or httpx.Client(timeout=timeout, trust_env=False)
        self.user_agent = user_agent

    def search(self, query: str, *, limit: int = 10) -> Sequence[SearchHit]:
        payload = json.loads(query)
        filters = []
        params: dict[str, Any] = {
            "per-page": min(limit, self.per_page, self.max_results),
            "select": payload["select"],
        }
        if payload.get("exact"):
            filters.append(f'default.search.exact:{payload["search"]}')
        else:
            params["search"] = payload["search"]
        if payload.get("language"):
            filters.append(f'language:{payload["language"]}')
        if filters:
            params["filter"] = ",".join(filters)
        headers = {"User-Agent": self.user_agent}
        if self.api_key:
            headers["Authorization"] = f"Bearer {self.api_key}"
        response = self._get(f"{self.base_url}/works", params=params, headers=headers)
        hits: list[SearchHit] = []
        for item in response.json().get("results", []):
            hit, _ = map_openalex_work(item)
            if hit is not None:
                hits.append(hit)
        return hits

    def _get(self, url: str, *, params: dict, headers: dict):
        import httpx

        last: Exception | None = None
        for attempt in range(self.max_retries + 1):
            try:
                response = self.client.get(url, params=params, headers=headers, timeout=self.timeout)
                if response.status_code in {429} or response.status_code >= 500:
                    raise RuntimeError(f"OpenAlex temporary HTTP {response.status_code}")
                response.raise_for_status()
                return response
            except (httpx.TimeoutException, httpx.TransportError, RuntimeError) as exc:
                last = exc
                if attempt >= self.max_retries:
                    break
                time.sleep(min(0.25 * (2**attempt), 1.0))
            except httpx.HTTPStatusError as exc:
                raise RuntimeError(redact_web_error(f"OpenAlex HTTP {exc.response.status_code}")) from exc
        raise RuntimeError(redact_web_error(last or "OpenAlex request failed"))


def build_openalex_source(config: Mapping[str, Any]) -> RetrievalSource:
    env_name = str(config.get("api_key_env", "OPENALEX_API_KEY"))
    key = os.getenv(env_name)
    tool = OpenAlexSearchTool(
        api_key=key,
        require_api_key=bool(config.get("require_api_key", True)),
        base_url=str(config.get("base_url", "https://api.openalex.org")),
        timeout=float(config.get("timeout", 20)),
        max_retries=int(config.get("max_retries", 2)),
        per_page=int(config.get("per_page", 50)),
        max_results=int(config.get("max_results", 50)),
        user_agent=str(config.get("user_agent", "NoveltyResearchBot/0.1")),
    )
    return RetrievalSource(
        source_id="openalex",
        query_adapter=OpenAlexQueryAdapter(),
        search_tool=tool,
        descriptor=RetrievalSourceDescriptor(
            source_id="openalex",
            display_name="OpenAlex",
            languages=["zh", "en", "multilingual"],
            document_types=["article", "conference_paper", "preprint", "report"],
            access_model="free_quota",
            has_structured_api=True,
            has_metadata=True,
            has_abstract=True,
            has_full_text=False,
            notes=["language detection may be incomplete", "OA URLs require independent access validation"],
        ),
    )
