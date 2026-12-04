"""Opt-in static HTML acquisition with one budget reservation per HTTP hop.

Only direct connections to verified public addresses are supported. No proxy,
automatic retries, script execution, linked resources, cookies or credentials.
"""

from __future__ import annotations

import asyncio
from dataclasses import dataclass
from http.client import HTTPConnection
from ipaddress import ip_address
from socket import AF_INET, AF_INET6, IPPROTO_TCP, SOCK_STREAM, socket
from ssl import create_default_context
from urllib.parse import quote, urljoin, urlsplit

from lxml import html

from ..core.runtime_artifacts import current_runtime_artifacts
from .browser_backend import BrowserFetchResult, PlaywrightBrowserBackend, _validate_public_url
from .provider_http import HttpOutcome, physical_request


def browser_backend_for(name, network_mode, *, standard):
    """Use the same capability check for startup and direct factory calls."""
    if name == "http" and network_mode == "direct":
        return HttpBrowserBackend
    if name == "playwright" and not standard:
        return PlaywrightBrowserBackend
    raise ValueError(
        "Only backend=http with network_mode=direct supports a reservation before each HTTP request. "
        "Playwright can initiate unmetered redirects and subresource requests. "
        "Disable browser or explicitly select direct static HTML."
    )


@dataclass(frozen=True)
class _Target:
    host: str
    port: int
    tls: bool
    path: str
    family: int
    address: tuple


def _check_syntax(value: str) -> str:
    if "\\" in value or any(ord(ch) < 33 or ord(ch) == 127 for ch in value):
        raise ValueError("invalid browser URL")
    return value


async def _resolve(url: str) -> _Target:
    parts = urlsplit(_validate_public_url(_check_syntax(url)))
    host = parts.hostname.encode("idna").decode("ascii")
    tls = parts.scheme == "https"
    port = parts.port if parts.port is not None else (443 if tls else 80)
    if "%" in host or not port:
        raise ValueError("invalid browser destination")
    path = quote(parts.path or "/", safe="/%:@!$&'()*+,;=-._~")
    if parts.query:
        path += "?" + quote(parts.query, safe="/?%:@!$&'()*+,;=-._~")
    answers = await asyncio.get_running_loop().getaddrinfo(
        host, port, type=SOCK_STREAM, proto=IPPROTO_TCP,
    )
    if not answers:
        raise ValueError("browser destination could not be verified")
    for family, _, _, _, address in answers:
        ip = ip_address(address[0])
        if (family not in (AF_INET, AF_INET6) or address[1] != port or not ip.is_global
                or ip.is_multicast or ip.is_reserved):
            raise ValueError("browser requires exclusively public destinations")
    # Pin one verified answer. No second name lookup, fallback or implicit retry.
    return _Target(host, port, tls, path, answers[0][0], answers[0][4])


@dataclass(frozen=True)
class _Document:
    source: str
    content_type: str


def _request(target: _Target, timeout: float, max_bytes: int, outcome: HttpOutcome) -> _Document | str:
    """A single GET. Return a redirect location or a bounded HTML document."""
    connection = HTTPConnection(target.host, target.port, timeout=timeout)
    connection.auto_open = False
    try:
        with socket(target.family, SOCK_STREAM, IPPROTO_TCP) as stream:
            stream.settimeout(timeout)
            stream.connect(target.address)
            connection.sock = (create_default_context().wrap_socket(stream, server_hostname=target.host)
                               if target.tls else stream)
            host = f"[{target.host}]" if ":" in target.host else target.host
            connection.request("GET", target.path, headers={
                "Host": f"{host}:{target.port}", "Connection": "close", "Accept": "text/html",
            })
            with connection.getresponse() as response:
                outcome.status_code = response.status
                if response.status in {301, 302, 303, 307, 308}:
                    locations = response.headers.get_all("Location", [])
                    if len(locations) != 1 or not locations[0]:
                        raise ValueError("browser redirect lacks a unique destination")
                    return _check_syntax(locations[0])
                if response.status != 200:
                    raise ValueError(f"browser HTTP status {response.status}")
                if (response.headers.get_content_type() not in {"text/html", "application/xhtml+xml"}
                        or response.headers.get("Content-Encoding", "identity").lower() != "identity"):
                    raise ValueError("browser requires uncompressed HTML")
                body = response.read(max_bytes + 1)
                length = response.headers.get("Content-Length")
                if len(body) > max_bytes or (length is not None and int(length) != len(body)):
                    raise ValueError("oversized or incomplete browser response")
                try:
                    source = body.decode(response.headers.get_content_charset() or "utf-8")
                except LookupError:
                    raise ValueError("unsupported HTML encoding") from None
                return _Document(source, response.headers["Content-Type"])
    finally:
        connection.close()


class HttpBrowserBackend:
    """Fetch only static text. Every redirect goes through a new admission check."""

    name = "http"

    def __init__(self, *, network_mode: str, navigation_timeout_ms: int = 30_000,
                 max_html_chars: int = 2_000_000, max_text_chars: int = 500_000):
        if network_mode != "direct" or min(navigation_timeout_ms, max_html_chars, max_text_chars) <= 0:
            raise ValueError("static browser requires explicit direct mode and positive limits")
        self.timeout = navigation_timeout_ms / 1000
        self.max_html = max_html_chars
        self.max_text = max_text_chars

    async def fetch(self, url: str) -> BrowserFetchResult:
        if current_runtime_artifacts() is None:
            raise RuntimeError("static browser requires an active request budget")
        current = url
        async with asyncio.timeout(self.timeout):
            for hop in range(6):
                target = await _resolve(current)
                with physical_request(self.name, "browser") as outcome:
                    result = await asyncio.to_thread(_request, target, self.timeout, 4 * self.max_html, outcome)
                if isinstance(result, _Document):
                    return self._extract(url, current, result, hop)
                destination = urljoin(current, result)
                if target.tls and urlsplit(destination).scheme != "https":
                    raise ValueError("browser HTTPS downgrade refused")
                current = destination
        raise ValueError("too many browser redirects")

    def _extract(self, requested, final, document, redirects):
        tree = html.document_fromstring(document.source, parser=html.HTMLParser(no_network=True))
        for node in tree.xpath("//script|//style|//template|//noscript"):
            node.drop_tree()
        title = (tree.findtext(".//title") or "").strip() or None
        body = tree.find(".//body")
        text = " ".join(s.strip() for s in body.itertext() if s.strip()) if body is not None else ""
        if not text:
            raise ValueError("no static HTML text available")
        warnings = ["Static HTML only. No scripts or subresources were loaded."]
        if len(document.source) > self.max_html or len(text) > self.max_text:
            warnings.append("Stored page truncated to the configured limits.")
        return BrowserFetchResult(
            requested_url=requested, final_url=final, title=title, html=document.source[:self.max_html],
            text=text[:self.max_text], content_type=document.content_type, warnings=warnings,
            metadata={"status": 200, "redirects": redirects, "physical_requests": redirects + 1},
        )
