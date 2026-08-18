"""供应商无关的网页搜索端口。"""

from typing import Protocol

from ..schemas.web_tools import WebSearchProviderRequest, WebSearchProviderResponse


class WebSearchProvider(Protocol):
    provider_id: str

    async def search(self, request: WebSearchProviderRequest) -> WebSearchProviderResponse:
        ...
