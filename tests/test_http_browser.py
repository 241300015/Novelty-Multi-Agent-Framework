"""Exercise the static HTTP client without resolver or socket I/O."""

import asyncio
from io import BytesIO
from pathlib import Path
import socket

import pytest

from novelty_agent_framework.config import build_workflow, load_application_config
from novelty_agent_framework.config.experiment import preflight_config
from novelty_agent_framework.core.runtime_artifacts import ProviderPhysicalBudgetExceeded
from novelty_agent_framework.tools import HttpBrowserBackend, PlaywrightBrowserBackend
from novelty_agent_framework.tools import http_browser
from test_provider_dispatches import charges, run


START = "https://example.org/start"
PAGE = (b"HTTP/1.1 200 OK\r\nContent-Type: text/html; charset=utf-8\r\n\r\n"
        b"<title>Page</title><body>Public <script>ignored</script>text<img src='/asset'></body>")


def redirect(location):
    return b"HTTP/1.1 302 Found\r\nLocation: " + location.encode() + b"\r\n\r\n"


@pytest.fixture
def wire(monkeypatch):
    class Wire:
        replies = []
        addresses = ["8.8.8.8"]
        resolved = []
        connected = []
        sent = []
        tls = []

        def __init__(self, *args):
            pass

        def __enter__(self):
            return self

        def __exit__(self, *args):
            self.close()

        def close(self):
            pass

        def settimeout(self, seconds):
            assert seconds > 0

        def connect(self, address):
            self.connected.append(address)

        def sendall(self, data):
            self.sent.append(data)

        def makefile(self, mode):
            assert mode == "rb"
            return BytesIO(self.replies.pop(0))

        @classmethod
        def wrap_socket(cls, stream, *, server_hostname):
            cls.tls.append(server_hostname)
            return stream

    async def resolve(self, host, port, **kwargs):
        Wire.resolved.append(host)
        return [(socket.AF_INET, socket.SOCK_STREAM, socket.IPPROTO_TCP, "", (ip, port)) for ip in Wire.addresses]

    monkeypatch.setattr(asyncio.BaseEventLoop, "getaddrinfo", resolve)
    monkeypatch.setattr(http_browser, "socket", Wire)
    monkeypatch.setattr(http_browser, "create_default_context", lambda: Wire)
    return Wire


def fetch(url=START, **options):
    return asyncio.run(HttpBrowserBackend(network_mode="direct", **options).fetch(url))


def test_each_redirect_rechecks_and_pins_destination_without_subresources(wire, tmp_path):
    wire.replies = [redirect("/next"), redirect("https://other.example/end"), PAGE]
    with run(tmp_path, 3) as runtime:
        result = fetch()
    assert result.text == "Public text" and result.title == "Page"
    assert result.final_url == "https://other.example/end" and result.metadata["physical_requests"] == 3
    assert wire.tls == wire.resolved == ["example.org", "example.org", "other.example"]
    assert wire.connected == [("8.8.8.8", 443)] * 3 and len(wire.sent) == 3
    assert [item["operation"] for item in charges(runtime)] == ["browser"] * 3


def test_static_browser_keeps_handle_only_input_and_partial_web_evidence_boundary(wire, tmp_path):
    from novelty_agent_framework.persistence import ReferenceStore
    from novelty_agent_framework.tools import BrowserTool, ReferenceArtifactReaderTool, ResearcherToolRegistry
    from novelty_agent_framework.tools.standard_reader import ReadAccess, StandardReaderTool
    from test_browser_core import execute, scope, seed
    from test_standard_reader import invoke

    store = ReferenceStore(tmp_path)
    record = seed(store, full_text_url=START)
    registry = ResearcherToolRegistry([BrowserTool(HttpBrowserBackend(network_mode="direct"), store)])
    with pytest.raises(ValueError):
        registry.validate_arguments("browser", {"source_record_id": record.source_record_id, "url": START})
    wire.replies = [PAGE]
    with run(tmp_path, 1) as runtime:
        result = execute(registry, {"source_record_id": record.source_record_id})
        artifact, = result.payload["browser_result"]["artifacts"]
        assert artifact["content_extent"] == "partial"
        reader = ReferenceArtifactReaderTool(store, max_chars_per_read=100)
        access = ReadAccess(reader, scope=scope())
        access.observe(result, scope=scope())
        tool = StandardReaderTool(reader, scope=scope(), authorize=access,
                                  issue_spans=lambda *a, **kw: pytest.fail("web evidence issued"))
        _, view = invoke(tool, namespace="research_reference", artifact_id=artifact["artifact_id"])
        assert view["text"] == "Public text" and not view["spans"]
    assert len(charges(runtime)) == 1


def test_exhaustion_stops_before_redirect_connection_and_no_owner_means_no_fetch(wire, tmp_path):
    with pytest.raises(RuntimeError, match="active request budget"):
        fetch()
    assert wire.resolved == []
    wire.replies = [redirect("/next"), PAGE]
    with run(tmp_path, 1) as runtime, pytest.raises(ProviderPhysicalBudgetExceeded):
        fetch()
    assert len(wire.connected) == len(charges(runtime)) == 1


@pytest.mark.parametrize("destination", [
    "http://example.org/plain", "https://localhost/", "https://127.0.0.1/", "https://name@example.org/",
    "file:///blocked", "//[::1]/", "https://example.org/invalid path",
])
def test_unverifiable_redirect_never_reaches_transport(wire, tmp_path, destination):
    wire.replies = [redirect(destination)]
    with run(tmp_path, 3) as runtime, pytest.raises(ValueError):
        fetch()
    assert len(charges(runtime)) == len(wire.sent) == 1


def test_all_dns_answers_must_be_public_and_redirects_have_a_bound(wire, tmp_path):
    with run(tmp_path, 8) as runtime:
        wire.addresses = ["8.8.8.8", "10.0.0.2"]
        with pytest.raises(ValueError):
            fetch()
        assert not charges(runtime) and not wire.connected
        wire.addresses = ["8.8.8.8"]
        wire.replies = [redirect("/loop")] * 6
        with pytest.raises(ValueError, match="too many"):
            fetch()
    assert len(charges(runtime)) == len(wire.sent) == 6


@pytest.mark.parametrize("reply", [
    PAGE.replace(b"text/html", b"application/pdf"),
    PAGE.replace(b"200 OK", b"404 Missing"),
    PAGE.replace(b"200 OK", b"200 OK\r\nContent-Length: 900"),
    PAGE + b" " * 1024,
])
def test_rejected_response_still_consumes_the_dispatch(wire, tmp_path, reply):
    wire.replies = [reply]
    with run(tmp_path, 2) as runtime, pytest.raises(ValueError):
        fetch(max_html_chars=128)
    assert len(charges(runtime)) == 1


def test_standard_preflight_and_factory_agree_on_browser_capability(tmp_path, monkeypatch):
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture-only")
    monkeypatch.setenv("BAIDU_QIANFAN_API_KEY", "fixture-only")
    profile = Path(__file__).resolve().parents[1] / "config/profiles/local-dev-4b.json"
    config = load_application_config(environ={}, profile_path=profile, overrides={
        "researcher": {"execution_mode": "standard", "tools": {"browser": {"enabled": True}}},
    })
    browser = config.researcher.tools.browser

    def rejected():
        return any(row["code"] == "browser_dispatch_unmetered"
                   for row in preflight_config(config, environ={}, active_roles=("researcher",)))

    assert rejected()
    with pytest.raises(ValueError, match="Playwright"):
        build_workflow(config, output_root=tmp_path)
    legacy = load_application_config(environ={}, overrides={
        "researcher": {"execution_mode": "legacy", "tools": {"browser": {"enabled": True}}},
    })
    assert not any(row["code"] == "browser_dispatch_unmetered" for row in preflight_config(legacy, environ={}))
    role = build_workflow(legacy, output_root=tmp_path).services.task_researcher
    assert isinstance(role.tools.get("browser").backend, PlaywrightBrowserBackend)
    browser.backend = "http"
    browser.network_mode = "inherit"
    assert rejected()
    browser.network_mode = "direct"
    assert not rejected()
    config.researcher.tools.web_search.enabled = True
    role = build_workflow(config, output_root=tmp_path).services.task_researcher
    assert isinstance(role.tools.get("browser").backend, HttpBrowserBackend)
    assert role.tools.get("web_search").backend.require_meter
    assert role.tools.get("database_search").require_meter


def test_quota_names_match_physical_providers_and_unused_caps_are_explicit():
    config = load_application_config(environ={})
    config.project.runtime_debug.provider_totals_by_source = {"arxiv": 2, "arxiv_api": 3, "http": 1}
    issues = preflight_config(config, environ={})
    actual = {(row["path"].split(".")[-1], row["code"], row["severity"])
              for row in issues if "provider_totals_by_source" in row["path"]}
    assert actual == {("arxiv_api", "unknown_budget_source", "error"),
                      ("http", "inactive_budget_source", "warning")}
