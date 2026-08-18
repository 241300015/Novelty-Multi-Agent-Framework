"""WebSearch 与 Browser 共用的 URL、DNS 和凭证脱敏边界。"""

from __future__ import annotations

import asyncio
import ipaddress
import re
import socket
from collections.abc import Awaitable, Callable
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

from .reference_identity import normalize_url

_BLOCKED_HOSTS = {
    "localhost",
    "metadata.google.internal",
    "metadata.azure.internal",
    "instance-data.ec2.internal",
}


class WebSecurityError(ValueError):
    pass


async def validate_public_url(
    value: str,
    *,
    resolver: Callable[[str], Awaitable[list[str]]] | None = None,
    resolve_dns: bool = True,
) -> str:
    if len(value) > 4096:
        raise WebSecurityError("URL exceeds maximum length")
    try:
        parts = urlsplit(value)
        _ = parts.port
    except ValueError as exc:
        raise WebSecurityError("URL is malformed") from exc
    if parts.scheme.lower() not in {"http", "https"}:
        raise WebSecurityError("only http and https URLs are allowed")
    if parts.username is not None or parts.password is not None:
        raise WebSecurityError("URL userinfo is not allowed")
    try:
        host = (parts.hostname or "").rstrip(".").encode("idna").decode("ascii").lower()
    except UnicodeError as exc:
        raise WebSecurityError("URL hostname has invalid IDNA") from exc
    if not host:
        raise WebSecurityError("URL hostname is required")
    if host in _BLOCKED_HOSTS or host.endswith(".localhost") or host.endswith(".local"):
        raise WebSecurityError("URL hostname is restricted")
    try:
        ipaddress.ip_address(host)
    except ValueError:
        pass
    else:
        raise WebSecurityError("IP-literal URLs are not allowed")
    if resolve_dns:
        addresses = await (resolver or resolve_host)(host)
        if not addresses:
            raise WebSecurityError("URL hostname did not resolve")
        if any(not _is_public(address) for address in addresses):
            raise WebSecurityError("URL hostname resolves to a restricted address")
    return normalize_url(urlunsplit((parts.scheme, parts.netloc, parts.path, parts.query, "")))


async def resolve_host(host: str) -> list[str]:
    loop = asyncio.get_running_loop()
    try:
        results = await loop.getaddrinfo(host, None, type=socket.SOCK_STREAM)
    except socket.gaierror as exc:
        raise WebSecurityError("URL hostname resolution failed") from exc
    return sorted({item[4][0] for item in results})


def redact_web_error(value: object) -> str:
    text = str(value)
    text = re.sub(
        r"(?i)(authorization)\s*[:=]\s*(?:bearer\s+)?[^\s,;]+",
        r"\1=<redacted>",
        text,
    )
    text = re.sub(r"(?i)(api[_-]?key|cookie|set-cookie)\s*[:=]\s*[^\s,;]+", r"\1=<redacted>", text)
    text = re.sub(r"(?i)bearer\s+[A-Za-z0-9._~+/-]+", "Bearer <redacted>", text)
    try:
        parts = urlsplit(text)
        if parts.scheme in {"http", "https"} and parts.hostname:
            clean = [(k, "<redacted>" if re.search(r"(?i)(token|key|secret|auth)", k) else v) for k, v in parse_qsl(parts.query)]
            text = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(clean), ""))
    except ValueError:
        pass
    return text[:1000]


def _is_public(value: str) -> bool:
    address = ipaddress.ip_address(value)
    if isinstance(address, ipaddress.IPv6Address) and address.ipv4_mapped:
        address = address.ipv4_mapped
    return bool(address.is_global and not address.is_multicast)
