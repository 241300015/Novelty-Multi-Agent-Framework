"""网页搜索 Provider 注册表与受控错误。"""

from __future__ import annotations

from collections.abc import Callable, Mapping
from typing import Any

from ..ports import WebSearchProvider


class WebSearchProviderError(RuntimeError):
    pass


class WebSearchAuthenticationError(WebSearchProviderError):
    pass


class WebSearchRateLimitError(WebSearchProviderError):
    pass


class WebSearchTimeoutError(WebSearchProviderError):
    pass


ProviderBuilder = Callable[[Mapping[str, Any]], WebSearchProvider]


class WebSearchProviderRegistry:
    def __init__(self) -> None:
        self._builders: dict[str, ProviderBuilder] = {}

    def register(self, provider_id: str, builder: ProviderBuilder) -> None:
        key = provider_id.strip().lower()
        if not key or key in self._builders:
            raise ValueError(f"invalid or duplicate web search provider {provider_id!r}")
        self._builders[key] = builder

    def build(self, provider_id: str, config: Mapping[str, Any]) -> WebSearchProvider:
        key = provider_id.strip().lower()
        try:
            builder = self._builders[key]
        except KeyError as exc:
            raise ValueError(f"unknown web search provider {provider_id!r}") from exc
        return builder(config)


def default_web_search_provider_registry() -> WebSearchProviderRegistry:
    registry = WebSearchProviderRegistry()

    def build_tavily(config):
        from .tavily_search import TavilySearchProvider

        return TavilySearchProvider.from_config(config)

    registry.register("tavily", build_tavily)
    return registry
