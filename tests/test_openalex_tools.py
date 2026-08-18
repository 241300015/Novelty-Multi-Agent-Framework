import json

import httpx
import pytest

from novelty_agent_framework.tools.openalex import OpenAlexSearchTool


def test_openalex_search_uses_bearer_select_and_safe_params():
    captured = {}

    def handler(request):
        captured["authorization"] = request.headers.get("authorization")
        captured["url"] = str(request.url)
        return httpx.Response(
            200,
            json={
                "results": [
                    {
                        "id": "https://openalex.org/W1",
                        "display_name": "中文论文",
                        "language": "zh",
                        "type": "article",
                        "authorships": [],
                        "abstract_inverted_index": {"摘要": [0]},
                    }
                ]
            },
        )

    client = httpx.Client(transport=httpx.MockTransport(handler))
    tool = OpenAlexSearchTool(api_key="secret", client=client)
    query = json.dumps({"search": "中文 方法", "exact": True, "language": "zh", "select": "id,display_name,language,type,authorships,abstract_inverted_index"})
    hits = tool.search(query, limit=3)
    assert captured["authorization"] == "Bearer secret"
    assert "api_key" not in captured["url"] and "secret" not in captured["url"]
    assert "default.search.exact" in captured["url"]
    assert "language%3Azh" in captured["url"]
    assert hits[0].source_id == "openalex"


def test_openalex_key_requirement_and_anonymous_demo_mode():
    with pytest.raises(ValueError, match="OPENALEX_API_KEY"):
        OpenAlexSearchTool(api_key=None, require_api_key=True)
    tool = OpenAlexSearchTool(
        api_key=None,
        require_api_key=False,
        client=httpx.Client(transport=httpx.MockTransport(lambda request: httpx.Response(200, json={"results": []}))),
    )
    assert tool.search(json.dumps({"search": "x", "exact": False, "language": None, "select": "id"})) == []


def test_openalex_retries_429_without_leaking_key(monkeypatch):
    calls = 0

    def handler(request):
        nonlocal calls
        calls += 1
        return httpx.Response(429)

    monkeypatch.setattr("novelty_agent_framework.tools.openalex.time.sleep", lambda _: None)
    tool = OpenAlexSearchTool(
        api_key="secret", max_retries=1,
        client=httpx.Client(transport=httpx.MockTransport(handler)),
    )
    with pytest.raises(RuntimeError) as raised:
        tool.search(json.dumps({"search": "x", "exact": False, "language": None, "select": "id"}))
    assert calls == 2 and "secret" not in str(raised.value)
