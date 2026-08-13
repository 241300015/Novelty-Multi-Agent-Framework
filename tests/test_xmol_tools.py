"""X-MOL 工具的离线单测（httpx MockTransport，不联网）。"""

from __future__ import annotations

import base64
import json
import threading
from datetime import UTC, datetime

import httpx
import pytest

from novelty_agent_framework.schemas import (
    SearchConcept,
    SearchPlan,
    SearchStrategy,
)
from novelty_agent_framework.tools import (
    XmolAuthError,
    XmolQueryAdapter,
    XmolRateLimitError,
    XmolSearchTool,
    decode_jwt_exp,
)
from novelty_agent_framework.tools.adapter import QueryAdapterError


def xmol_search_payload(results: list[dict]) -> dict:
    return {
        "jsonType": "JsonResult",
        "value": {
            "paperSimpleSearchResult": {
                "pageResults": {
                    "pageNo": 1,
                    "pageSize": 30,
                    "totalRecord": len(results),
                    "totalPage": 1,
                    "results": results,
                },
                "simpleSearch": True,
                "totalCount": len(results),
            }
        },
    }


def sample_raw(**overrides: object) -> dict:
    raw = {
        "paperId": "111",
        "thesisId": "111",
        "title": "Graph <span style='color:#ff0000'>Neural</span> Network",
        "titleZh": "图<span>神经</span>网络",
        "summary": "English <span>abstract</span>",
        "summaryZh": "中文摘要",
        "authorList": ["张三", "Li Si"],
        "year": "2024",
        "pubDate": "2024-05-01",
        "doi": "10.1000/test",
        "url": "https://publisher.example/111",
        "isChinese": True,
    }
    raw.update(overrides)
    return raw


def make_tool(handler, **kwargs: object) -> XmolSearchTool:
    transport = httpx.MockTransport(handler)
    client = httpx.Client(transport=transport)
    return XmolSearchTool(client=client, min_interval=0.0, **kwargs)


def json_response(payload: dict, status: int = 200) -> httpx.Response:
    return httpx.Response(status, json=payload)


def test_search_maps_fields_and_strips_html() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        assert request.url.path == "/api/u/paper/search"
        assert "图神经网络" in request.url.params["option"]
        return json_response(xmol_search_payload([sample_raw()]))

    tool = make_tool(handler)
    hits = tool.search("图神经网络", limit=5)

    assert len(hits) == 1
    hit = hits[0]
    assert hit.document_id == "111"
    assert hit.title == "图神经网络"
    assert hit.abstract == "中文摘要"
    assert hit.authors == ("张三", "Li Si")
    assert hit.year == 2024
    assert hit.doi == "10.1000/test"
    assert hit.url == "https://publisher.example/111"
    assert hit.language == "zh"


def test_url_falls_back_to_detail_page() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return json_response(xmol_search_payload([sample_raw(url=None)]))

    tool = make_tool(handler)
    hits = tool.search("查询", limit=5)

    assert hits[0].url == "https://www.x-mol.net/paper/detail/111"


def test_non_chinese_language_marker_and_english_title() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return json_response(
            xmol_search_payload(
                [sample_raw(isChinese=False, titleZh=None, title="Graph Neural <span>Net</span>")]
            )
        )

    tool = make_tool(handler)
    hit = tool.search("graph neural", limit=5)[0]

    assert hit.language == "en"
    assert hit.title == "Graph Neural Net"


def test_pagination_when_limit_exceeds_page_size() -> None:
    pages_requested: list[int] = []

    def handler(request: httpx.Request) -> httpx.Response:
        page = int(request.url.params["pageIndex"])
        pages_requested.append(page)
        if page == 1:
            results = [sample_raw(paperId=str(i), title=f"p1-{i}", url=None) for i in range(30)]
        else:
            results = [sample_raw(paperId=str(i), title=f"p2-{i}", url=None) for i in range(30, 40)]
        return json_response(xmol_search_payload(results))

    tool = make_tool(handler)
    hits = tool.search("query", limit=40)

    assert len(hits) == 40
    assert pages_requested == [1, 2]


def test_401_raises_auth_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(401, json={"error": "unauthorized"})

    tool = make_tool(handler)
    with pytest.raises(XmolAuthError):
        tool.search("query", limit=5)


def test_429_retries_then_succeeds() -> None:
    calls = {"count": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["count"] += 1
        if calls["count"] == 1:
            return httpx.Response(429, json={"error": "too many"})
        return json_response(xmol_search_payload([sample_raw()]))

    tool = make_tool(handler)
    hits = tool.search("query", limit=5)

    assert calls["count"] == 2
    assert len(hits) == 1


def test_429_exhausted_raises_rate_limit_error() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(429, json={"error": "too many"})

    tool = make_tool(handler, max_retries=1)
    with pytest.raises(XmolRateLimitError):
        tool.search("query", limit=5)


def test_5xx_retries_then_succeeds() -> None:
    calls = {"count": 0}

    def handler(request: httpx.Request) -> httpx.Response:
        calls["count"] += 1
        if calls["count"] == 1:
            return httpx.Response(500, json={"error": "boom"})
        return json_response(xmol_search_payload([sample_raw()]))

    tool = make_tool(handler)
    hits = tool.search("query", limit=5)

    assert calls["count"] == 2
    assert len(hits) == 1


def test_adapter_keyword_mode_never_emits_boolean_tokens() -> None:
    plan = SearchPlan(
        task_id="T-1",
        novelty_point_id="NP-1",
        concepts=[
            SearchConcept(concept_id="C1", name="核心", terms=["图", "神经网络"]),
            SearchConcept(concept_id="C2", name="扩展", terms=["动态图"]),
        ],
        strategies=[
            SearchStrategy(strategy_id="S1", level="strict", expression="C1"),
            SearchStrategy(strategy_id="S2", level="medium", expression="C1 OR C2"),
            SearchStrategy(strategy_id="S3", level="broad", expression="C1 AND C2"),
        ],
    )

    compiled = XmolQueryAdapter().compile(plan)

    assert [item.database for item in compiled] == ["xmol"] * 3
    assert [item.query for item in compiled] == [
        "图 神经网络",
        "图 神经网络 动态图",
        "图 神经网络 动态图",
    ]
    assert all(" AND " not in item.query and " OR " not in item.query for item in compiled)


def test_adapter_rejects_unknown_concept() -> None:
    plan = SearchPlan(
        task_id="T-1",
        novelty_point_id="NP-1",
        concepts=[SearchConcept(concept_id="C1", name="核心", terms=["图"])],
        strategies=[SearchStrategy(strategy_id="S1", level="strict", expression="C9")],
    )

    with pytest.raises(QueryAdapterError):
        XmolQueryAdapter().compile(plan)


def make_jwt(exp: int) -> str:
    def encode(data: dict) -> str:
        raw = json.dumps(data, separators=(",", ":")).encode()
        return base64.urlsafe_b64encode(raw).rstrip(b"=").decode()

    return f"{encode({'alg': 'HS256', 'typ': 'JWT'})}.{encode({'exp': exp})}.sig"


def test_decode_jwt_exp() -> None:
    expected = datetime.fromtimestamp(1_812_564_122, tz=UTC)
    assert decode_jwt_exp(make_jwt(1_812_564_122)) == expected
    assert decode_jwt_exp("not-a-jwt") is None
    assert decode_jwt_exp(None) is None


def test_token_expiry_reads_access_token_cookie() -> None:
    jwt = make_jwt(1_812_564_122)
    tool = XmolSearchTool(
        cookie_string=f"ACCESS_TOKEN_NAME_FOR_EN={jwt}; other=1",
        min_interval=0.0,
    )

    assert tool.token_expiry() == datetime.fromtimestamp(1_812_564_122, tz=UTC)


def test_thread_safety_smoke() -> None:
    def handler(request: httpx.Request) -> httpx.Response:
        return json_response(xmol_search_payload([sample_raw()]))

    tool = make_tool(handler)
    errors: list[Exception] = []

    def worker() -> None:
        try:
            assert len(tool.search("query", limit=5)) == 1
        except Exception as exc:  # pragma: no cover - 仅当并发出错时触发
            errors.append(exc)

    threads = [threading.Thread(target=worker) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert not errors
