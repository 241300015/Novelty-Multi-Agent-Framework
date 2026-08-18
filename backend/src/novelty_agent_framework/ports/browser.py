"""供应商无关的受限浏览器端口。"""

from typing import Protocol

from ..schemas.web_tools import BrowserClientRequest, BrowserClientResponse


class BrowserClient(Protocol):
    async def acquire(self, request: BrowserClientRequest) -> BrowserClientResponse:
        ...
