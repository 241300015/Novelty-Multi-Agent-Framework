import asyncio

import pytest

from novelty_agent_framework.tools.web_security import WebSecurityError, redact_web_error, validate_public_url


async def resolver_public(host):
    return ["93.184.216.34"]


@pytest.mark.parametrize(
    "url",
    [
        "file:///etc/passwd",
        "http://user:pass@example.com",
        "http://localhost/x",
        "http://service.local/x",
        "http://169.254.169.254/latest/meta-data",
        "http://[::1]/",
        "http://127.0.0.1/",
    ],
)
def test_rejects_dangerous_urls(url):
    with pytest.raises(WebSecurityError):
        asyncio.run(validate_public_url(url, resolver=resolver_public))


@pytest.mark.parametrize("address", ["10.0.0.1", "127.0.0.1", "169.254.1.1", "224.0.0.1", "::1", "::ffff:127.0.0.1", "2001:db8::1"])
def test_dns_private_or_non_global_result_is_rejected(address):
    async def resolver(host):
        return ["93.184.216.34", address]

    with pytest.raises(WebSecurityError):
        asyncio.run(validate_public_url("https://example.com/a", resolver=resolver))


def test_normalizes_tracking_but_keeps_business_query():
    value = asyncio.run(
        validate_public_url(
            "HTTPS://Example.COM:443/path?utm_source=x&id=42&tokenized=ok#frag",
            resolver=resolver_public,
        )
    )
    assert value == "https://example.com/path?id=42&tokenized=ok"


def test_redaction_masks_credentials():
    text = redact_web_error("Authorization: Bearer secret api_key=abc Cookie=session")
    assert "secret" not in text and "abc" not in text and "session" not in text
