"""Default arXiv clients reach the socket layer with an IPv4 source binding."""
import socket

import httpx
import pytest

from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivFullTextTool
from novelty_agent_framework.tools.database_search.providers.arxiv_scheduler import ArxivRequestScheduler
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivWebSession


@pytest.mark.parametrize('factory', [ArxivWebSession, ArxivRequestScheduler, ArxivFullTextTool])
def test_default_client_binds_ipv4_without_environment_proxy(monkeypatch, factory):
    calls = []

    def connect(address, timeout=None, source_address=None, **kwargs):
        calls.append((address, source_address))
        raise ConnectionRefusedError('offline socket boundary')

    monkeypatch.setenv('HTTPS_PROXY', 'http://proxy.invalid:8888')
    monkeypatch.setattr(socket, 'create_connection', connect)
    instance = factory()
    try:
        with pytest.raises(httpx.ConnectError):
            instance._client.get('https://arxiv.org/search/')
    finally:
        instance._client.close()
    assert calls == [(('arxiv.org', 443), ('0.0.0.0', 0))]


@pytest.mark.parametrize('factory', [ArxivWebSession, ArxivRequestScheduler, ArxivFullTextTool])
def test_injected_client_remains_usable(factory):
    with httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(200))) as client:
        instance = factory(client=client)
        assert instance._client.get('https://arxiv.org/search/').status_code == 200
