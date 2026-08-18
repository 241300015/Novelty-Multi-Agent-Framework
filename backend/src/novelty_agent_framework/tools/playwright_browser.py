"""延迟加载的 Playwright Chromium BrowserClient。"""

from __future__ import annotations

import re
import time
import asyncio
from dataclasses import dataclass
from urllib.parse import urlsplit

from ..schemas import (
    BrowserActionLog,
    BrowserClientRequest,
    BrowserClientResponse,
    BrowserStatus,
    ClickAction,
    ScrollAction,
    WaitForAction,
)
from .web_security import validate_public_url


@dataclass(frozen=True)
class PlaywrightBrowserConfig:
    headless: bool = True
    navigation_timeout_ms: int = 20_000
    action_timeout_ms: int = 5_000
    block_resource_types: tuple[str, ...] = ("image", "media", "font")
    same_origin_navigation: bool = True
    user_agent: str = "NoveltyResearchBot/0.1"
    locale: str = "zh-CN"
    timezone_id: str = "Asia/Shanghai"


class PlaywrightBrowserClient:
    def __init__(self, config: PlaywrightBrowserConfig | None = None) -> None:
        self.config = config or PlaywrightBrowserConfig()
        try:
            import playwright.async_api  # noqa: F401
        except ImportError as exc:
            raise RuntimeError(
                'Browser requires pip install -e ".[webtools]" and '
                "python -m playwright install chromium"
            ) from exc

    async def acquire(self, request: BrowserClientRequest) -> BrowserClientResponse:
        from playwright.async_api import async_playwright

        started = time.monotonic()
        logs: list[BrowserActionLog] = []
        warnings: list[str] = []
        async with async_playwright() as manager:
            try:
                browser = await manager.chromium.launch(
                    headless=self.config.headless,
                    args=["--no-proxy-server"],
                )
            except Exception as exc:
                raise RuntimeError(
                    "Chromium is unavailable; run python -m playwright install chromium"
                ) from exc
            context = await browser.new_context(
                accept_downloads=False,
                service_workers="block",
                user_agent=self.config.user_agent,
                locale=self.config.locale,
                timezone_id=self.config.timezone_id,
            )
            page = await context.new_page()
            initial_origin = _origin(request.url)

            async def route_handler(route):
                try:
                    await validate_public_url(route.request.url)
                    if (
                        self.config.same_origin_navigation
                        and route.request.resource_type == "document"
                        and _origin(route.request.url) != initial_origin
                    ):
                        await route.abort()
                        return
                    if route.request.resource_type in self.config.block_resource_types:
                        await route.abort()
                    else:
                        await route.continue_()
                except Exception:
                    await route.abort()

            await context.route("**/*", route_handler)
            page.on("popup", lambda popup: asyncio.create_task(popup.close()))
            try:
                response = await page.goto(
                    request.url,
                    wait_until="domcontentloaded",
                    timeout=self.config.navigation_timeout_ms,
                )
                final_url = await validate_public_url(page.url)
                if self.config.same_origin_navigation and _origin(final_url) != initial_origin:
                    raise RuntimeError("cross-origin top-level navigation was blocked")
                for action in request.actions:
                    action_started = time.monotonic()
                    try:
                        if isinstance(action, WaitForAction):
                            await page.locator(action.selector).wait_for(
                                state="visible", timeout=min(action.timeout_ms, self.config.action_timeout_ms)
                            )
                        elif isinstance(action, ClickAction):
                            locator = page.locator(action.selector)
                            await locator.wait_for(state="visible", timeout=self.config.action_timeout_ms)
                            unsafe = await locator.evaluate(
                                """el => ({
                                  tag: el.tagName.toLowerCase(),
                                  href: el.href || '',
                                  type: (el.type || '').toLowerCase(),
                                  download: el.hasAttribute('download'),
                                  inForm: Boolean(el.closest('form'))
                                })"""
                            )
                            if unsafe["download"] or unsafe["type"] == "submit" or unsafe["inForm"]:
                                raise RuntimeError("form submission or download click is blocked")
                            if unsafe["href"]:
                                await validate_public_url(unsafe["href"])
                            await locator.click(timeout=self.config.action_timeout_ms, no_wait_after=True)
                        elif isinstance(action, ScrollAction):
                            await page.mouse.wheel(0, 800 * action.screens)
                        logs.append(_log(action, action_started, True))
                    except Exception as exc:
                        logs.append(_log(action, action_started, False, type(exc).__name__))
                        warnings.append(f"browser action {action.action} failed")
                await page.locator("script,style,noscript,[hidden],input[type=hidden]").evaluate_all(
                    "els => els.forEach(el => el.remove())"
                )
                await page.locator("body *").evaluate_all(
                    """els => els.forEach(el => {
                      [...el.attributes].forEach(a => {
                        if (a.name.toLowerCase().startsWith('on') || a.name.toLowerCase() === 'value') {
                          el.removeAttribute(a.name)
                        }
                      })
                    })"""
                )
                html = await page.content()
                text = ""
                for selector in ("article", "main", "body"):
                    locator = page.locator(selector).first
                    if await locator.count():
                        text = await locator.inner_text()
                        if text.strip():
                            break
                title = await page.title()
                status = BrowserStatus.REQUIRES_HUMAN if _requires_human(text, title) else BrowserStatus.SUCCEEDED if text.strip() else BrowserStatus.PARTIAL
                return BrowserClientResponse(
                    initial_url=request.url,
                    final_url=final_url,
                    status_code=response.status if response else None,
                    title=title,
                    content_type=(response.headers.get("content-type", "text/html") if response else "text/html"),
                    status=status,
                    html=html,
                    text="\n".join(line.strip() for line in text.splitlines() if line.strip()),
                    action_log=logs,
                    warnings=warnings,
                    elapsed_ms=int((time.monotonic() - started) * 1000),
                )
            finally:
                await page.close()
                await context.close()
                await browser.close()


def _log(action, started: float, succeeded: bool, error: str | None = None) -> BrowserActionLog:
    selector = getattr(action, "selector", None)
    return BrowserActionLog(
        action=action.action,
        selector_summary=(selector[:80] if selector else None),
        elapsed_ms=int((time.monotonic() - started) * 1000),
        succeeded=succeeded,
        error=error,
    )


def _requires_human(text: str, title: str) -> bool:
    value = f"{title}\n{text}".casefold()
    return bool(re.search(r"captcha|verify you are human|sign in to continue|paywall", value))


def _origin(url: str) -> tuple[str, str, int | None]:
    parts = urlsplit(url)
    return parts.scheme.lower(), (parts.hostname or "").lower(), parts.port
