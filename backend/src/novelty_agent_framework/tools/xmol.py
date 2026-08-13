"""X-MOL 数据源工具：论文搜索、元数据核验与查询适配。

只接入 www.x-mol.net（英文站）：x-mol.com 有人机验证墙且 robots 禁止
``/paper/search``，不在自动化范围。真实搜索端点是
``GET /api/u/paper/search``，鉴权使用 Cookie ``ACCESS_TOKEN_NAME_FOR_EN``
或 ``Authorization: Bearer <JWT>``（JWT 约 30 天有效，过期需手动更新）。

X-MOL 只提供摘要级元数据（含中文翻译 ``titleZh``/``summaryZh``），不提供全文；
布尔语法实测不可用，查询固定为关键词短语模式。
"""

from __future__ import annotations

import base64
import json
import re
import threading
import time
from collections.abc import Sequence
from datetime import UTC, datetime
from typing import Any
from urllib.parse import urlparse

import httpx

from ..ports import MetadataTool, SearchHit, SearchTool
from ..schemas import EvidenceSource, SearchConcept, SearchPlan
from .adapter import CompiledQuery, QueryAdapter, QueryAdapterError

DEFAULT_BASE_URL = "https://www.x-mol.net"
SEARCH_PATH = "/api/u/paper/search"
DETAIL_PATH = "/paper/detail/"
ACCESS_TOKEN_COOKIE_NAME = "ACCESS_TOKEN_NAME_FOR_EN"
DEFAULT_MIN_INTERVAL = 1.0
DEFAULT_PAGE_SIZE = 30
_HIGHLIGHT_TAG = re.compile(r"<[^>]+>")
_CONCEPT_ID = re.compile(r"C\d+")
_COOKIE_ATTRS = {
    "httponly", "secure", "samesite", "path", "domain", "expires",
    "max-age", "priority", "version",
}


class XmolError(RuntimeError):
    """X-MOL 工具的可恢复错误。"""


class XmolAuthError(XmolError):
    """X-MOL 会话无效（401）：token 过期或被吊销。"""


class XmolRateLimitError(XmolError):
    """X-MOL 限流（429）且重试耗尽。"""


def _clean_text(text: str) -> str:
    """剥离标题/摘要里的高亮 HTML 并压缩空白。"""

    return re.sub(r"\s+", " ", _HIGHLIGHT_TAG.sub("", text or "")).strip()


def parse_cookie_string(raw: str) -> httpx.Cookies:
    """解析 'name1=v1; name2=v2' 形式的 Cookie 头字符串。"""

    cookies = httpx.Cookies()
    domain = urlparse(DEFAULT_BASE_URL).hostname or "www.x-mol.net"
    for part in raw.split(";"):
        part = part.strip()
        if not part or "=" not in part:
            continue
        name, _, value = part.partition("=")
        name, value = name.strip(), value.strip().strip('"')
        if not name or name.lower() in _COOKIE_ATTRS:
            continue
        try:
            cookies.set(name, value, domain=domain)
        except Exception:
            continue
    return cookies


def _cookie_value(cookie_string: str | None, name: str) -> str | None:
    if not cookie_string:
        return None
    for part in cookie_string.split(";"):
        part = part.strip()
        if part.lower().startswith(name.lower() + "="):
            return part.split("=", 1)[1].strip()
    return None


def decode_jwt_exp(token: str | None) -> datetime | None:
    """从 JWT payload 解码 ``exp``（UTC）；解析失败返回 None。"""

    if not token:
        return None
    try:
        payload = token.split(".")[1]
        payload += "=" * (-len(payload) % 4)
        data = json.loads(base64.urlsafe_b64decode(payload.encode("ascii")))
        exp = data.get("exp")
        if isinstance(exp, (int, float)) and exp > 0:
            return datetime.fromtimestamp(exp, tz=UTC)
    except Exception:
        return None
    return None


def _extract_results(payload: dict[str, Any]) -> list[dict[str, Any]]:
    value = payload.get("value")
    if not isinstance(value, dict):
        return []
    search = value.get("paperSimpleSearchResult")
    if not isinstance(search, dict):
        return []
    page_results = search.get("pageResults")
    if not isinstance(page_results, dict):
        return []
    results = page_results.get("results")
    return results if isinstance(results, list) else []


def _parse_year(raw: dict[str, Any]) -> int | None:
    year = raw.get("year")
    if isinstance(year, (int, str)) and str(year).isdigit():
        return int(year)
    pub_date = raw.get("pubDate") or ""
    if isinstance(pub_date, str) and len(pub_date) >= 4 and pub_date[:4].isdigit():
        return int(pub_date[:4])
    publish_date = raw.get("publishDate")
    if isinstance(publish_date, (int, float)) and publish_date > 0:
        try:
            return datetime.fromtimestamp(publish_date / 1000, tz=UTC).year
        except (OverflowError, OSError, ValueError):
            return None
    return None


def _to_search_hit(raw: dict[str, Any], base_url: str) -> SearchHit:
    document_id = str(raw.get("paperId") or raw.get("thesisId") or raw.get("doi") or "")
    title = _clean_text(raw.get("titleZh") or raw.get("title") or "")
    abstract = _clean_text(raw.get("summaryZh") or raw.get("summary") or "")
    authors: tuple[str, ...] = ()
    author_list = raw.get("authorList")
    if isinstance(author_list, list):
        authors = tuple(item for item in author_list if isinstance(item, str) and item.strip())
    if not authors and isinstance(raw.get("author"), str):
        authors = tuple(
            part.strip()
            for part in raw["author"].split(",")
            if part.strip()
        )
    doi = raw.get("doi") or None
    url = raw.get("url") or f"{base_url}{DETAIL_PATH}{document_id}"
    language = "zh" if raw.get("isChinese") is True else "en"
    return SearchHit(
        document_id=document_id,
        title=title,
        abstract=abstract,
        authors=authors,
        year=_parse_year(raw),
        doi=doi,
        url=url,
        language=language,
    )


class XmolSearchTool:
    """X-MOL 论文搜索薄适配器：单关键词查询、分页、限流与鉴权错误分类。"""

    def __init__(
        self,
        *,
        client: httpx.Client | None = None,
        cookie_string: str | None = None,
        access_token: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        min_interval: float = DEFAULT_MIN_INTERVAL,
        timeout: float = 20.0,
        max_retries: int = 2,
        page_size: int = DEFAULT_PAGE_SIZE,
        search_field: int = 0,
    ) -> None:
        self._base_url = base_url.rstrip("/")
        self._min_interval = min_interval
        self._max_retries = max_retries
        self._page_size = page_size
        self._search_field = search_field
        self._cookie_string = cookie_string
        self._access_token = access_token
        self._client = client or self._build_client(timeout=timeout)
        self._lock = threading.Lock()
        self._last_request_at = 0.0

    def _build_client(self, *, timeout: float) -> httpx.Client:
        headers = {
            "Accept": "application/json, text/plain, */*",
            "X-Requested-With": "XMLHttpRequest",
            "Referer": self._base_url + "/paper/search?option=graph+neural+network",
            "User-Agent": (
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
            ),
        }
        cookies = parse_cookie_string(self._cookie_string) if self._cookie_string else None
        if self._access_token:
            headers["Authorization"] = "Bearer " + self._access_token
        return httpx.Client(
            base_url=self._base_url,
            cookies=cookies,
            headers=headers,
            timeout=timeout,
            follow_redirects=True,
        )

    def token_expiry(self) -> datetime | None:
        """从配置的 ACCESS_TOKEN_NAME_FOR_EN 或 access token 解码 JWT exp。"""

        token = _cookie_value(self._cookie_string, ACCESS_TOKEN_COOKIE_NAME)
        if not token:
            token = self._access_token
        return decode_jwt_exp(token)

    def search(self, query: str, *, limit: int = 10) -> Sequence[SearchHit]:
        query = " ".join(query.split())
        if not query:
            raise XmolError("X-MOL 查询不能为空")
        hits: dict[str, SearchHit] = {}
        max_pages = max(1, (limit + self._page_size - 1) // self._page_size)
        page = 1
        while len(hits) < limit and page <= max_pages:
            payload = self._get_json(SEARCH_PATH, self._params(query, page))
            results = _extract_results(payload)
            if not results:
                break
            for raw in results:
                hit = _to_search_hit(raw, self._base_url)
                if hit.document_id:
                    hits.setdefault(hit.document_id, hit)
            if len(results) < self._page_size:
                break
            page += 1
        return list(hits.values())[:limit]

    def _params(self, option: str, page_index: int) -> dict[str, Any]:
        return {
            "option": option,
            "pageIndex": page_index,
            "searchSort": "publishDate",
            "searchField": self._search_field,
            "matchPhrase": "false",
            "year": "",
            "impactFactorStart": "",
            "impactFactorEnd": "",
            "onlyOa": "",
            "fj": "",
        }

    def _get_json(self, path: str, params: dict[str, Any]) -> dict[str, Any]:
        with self._lock:
            self._throttle()
            url = self._base_url + path
            for attempt in range(self._max_retries + 1):
                try:
                    response = self._client.get(url, params=params)
                except httpx.HTTPError as exc:
                    if attempt >= self._max_retries:
                        raise XmolError(f"X-MOL 请求失败：{exc}") from exc
                    time.sleep(1.0 * (attempt + 1))
                    continue
                if response.status_code == 401:
                    raise XmolAuthError(
                        "X-MOL 会话无效（401）：ACCESS_TOKEN_NAME_FOR_EN 缺失或已过期"
                    )
                if response.status_code == 429:
                    if attempt >= self._max_retries:
                        raise XmolRateLimitError("X-MOL 限流（429）且重试耗尽")
                    time.sleep(1.0 * (attempt + 1))
                    continue
                if response.status_code >= 500:
                    if attempt >= self._max_retries:
                        response.raise_for_status()
                    time.sleep(1.0 * (attempt + 1))
                    continue
                try:
                    response.raise_for_status()
                    payload = response.json()
                except (httpx.HTTPStatusError, ValueError) as exc:
                    raise XmolError(
                        f"X-MOL 返回异常：status={response.status_code}"
                    ) from exc
                if not isinstance(payload, dict):
                    raise XmolError("X-MOL 返回格式异常：顶层不是 JSON 对象")
                value = payload.get("value")
                if isinstance(value, dict) and value.get("code") == "fail":
                    raise XmolError(f"X-MOL 查询失败：{value.get('msg')}")
                return payload
        raise AssertionError("unreachable")

    def _throttle(self) -> None:
        elapsed = time.monotonic() - self._last_request_at
        if elapsed < self._min_interval:
            time.sleep(self._min_interval - elapsed)
        self._last_request_at = time.monotonic()


class XmolQueryAdapter(QueryAdapter):
    """X-MOL 简单搜索适配器：布尔语法不可用，固定关键词模式。

    expression 仅用于提取概念出现顺序；策略查询 = 引用概念词项空格连接并去重，
    不输出 AND/OR/括号。strict/medium/broad 的差异由 SearchPlanner 的概念集合
    决定。
    """

    database = "xmol"

    def compile(self, plan: SearchPlan) -> Sequence[CompiledQuery]:
        concepts: dict[str, SearchConcept] = {}
        for concept in plan.concepts:
            if _CONCEPT_ID.fullmatch(concept.concept_id) is None:
                raise QueryAdapterError(f"非法 Concept ID：{concept.concept_id!r}")
            if concept.concept_id in concepts:
                raise QueryAdapterError(f"重复 Concept ID：{concept.concept_id}")
            concepts[concept.concept_id] = concept

        compiled: list[CompiledQuery] = []
        for strategy in plan.strategies:
            referenced = _CONCEPT_ID.findall(strategy.expression)
            if not referenced:
                raise QueryAdapterError(
                    f"策略 {strategy.strategy_id} 未引用任何 Concept"
                )
            terms: list[str] = []
            for concept_id in referenced:
                if concept_id not in concepts:
                    raise QueryAdapterError(
                        f"检索表达式引用了未定义 Concept：{concept_id}"
                    )
                for term in concepts[concept_id].terms:
                    term = " ".join(term.split())
                    if term and term not in terms:
                        terms.append(term)
            if not terms:
                raise QueryAdapterError(f"策略 {strategy.strategy_id} 渲染后为空")
            compiled.append(
                CompiledQuery(
                    database=self.database,
                    task_id=plan.task_id,
                    novelty_point_id=plan.novelty_point_id,
                    strategy_id=strategy.strategy_id,
                    level=strategy.level,
                    query=" ".join(terms),
                )
            )
        return compiled

    def _render_concept(self, concept: SearchConcept) -> str:
        terms: list[str] = []
        for raw_term in concept.terms:
            term = " ".join(raw_term.split())
            if term and term not in terms:
                terms.append(term)
        if not terms:
            raise QueryAdapterError(f"Concept {concept.concept_id} 渲染后为空")
        return " ".join(terms)


class XmolMetadataTool:
    """X-MOL 元数据核验：缓存搜索结果映射，不发额外请求。"""

    def __init__(self) -> None:
        self._cache: dict[str, EvidenceSource] = {}

    def register_hits(self, hits: Sequence[SearchHit]) -> None:
        for hit in hits:
            if not hit.title:
                continue
            self._cache.setdefault(
                hit.document_id,
                EvidenceSource(title=hit.title, doi=hit.doi, url=hit.url),
            )

    def resolve(self, document_id: str) -> EvidenceSource | None:
        return self._cache.get(document_id)
