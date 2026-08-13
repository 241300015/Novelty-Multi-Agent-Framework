"""X-MOL 可用性探测脚本（Phase 0）。

一次性验证脚本，不入工作流。用途：
  1) 确认登录会话能否访问 X-MOL 论文搜索 JSON API；
  2) 确认返回字段能否映射为工作流的 SearchHit；
  3) 确认中文查询是否有真实命中、布尔/短语语法是否可用；
  4) 确认连续请求是否触发限流，并给出建议的 min_interval。

实测结论（2026-08-14）：
  - 真实搜索端点是 GET /api/u/paper/search（不是 /paper/search/q 也不是 loadList）；
  - 鉴权用 Cookie ACCESS_TOKEN_NAME_FOR_EN=<JWT>（或 Authorization: Bearer <JWT>）；
  - www.x-mol.com 已部署阿里云人机验证墙且 robots 禁止 /paper/search，自动化不可行，
    本脚本只探测 www.x-mol.net（其 robots.txt 未禁止 /paper/search）。

用法：
    $env:XMOL_COOKIES = "ACCESS_TOKEN_NAME_FOR_EN=...; ..."   # 或 --cookie-file
    $env:XMOL_ACCESS_TOKEN = "<JWT>"                           # 或 --access-token（Bearer）
    python scripts/probe_xmol.py [--interval 0.6]

报告不会写入 Cookie/token 内容，只记录是否提供。
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

import httpx

DEFAULT_BASE_URL = "https://www.x-mol.net"
SEARCH_PATH = "/api/u/paper/search"
SEARCH_Q_PATH = "/api/u/paper/search/q"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0 Safari/537.36"
)
_COOKIE_ATTRS = {
    "httponly", "secure", "samesite", "path", "domain", "expires",
    "max-age", "priority", "version",
}
_TOTAL_KEYS = {
    "total", "totalcount", "total_count", "count", "resultcount",
    "result_count", "papercount", "paper_count", "totalnum", "total_num",
    "totalrecord", "total_record",
}
_TITLE_KEYS = {
    "title", "papertitle", "article_title", "articletitle",
    "article_name", "articlename",
}
_ID_KEYS = {"paperid", "paper_id", "thesisid", "thesis_id", "id", "doi"}
_FIELD_CANDIDATES: dict[str, tuple[str, ...]] = {
    "document_id": ("paperId", "thesisId", "doi", "id"),
    "title": ("title", "titleZh", "paperTitle", "articleTitle"),
    "abstract": ("summary", "summaryZh", "abstract", "abstractText", "brief", "description"),
    "authors": ("author", "authorList", "authors", "authorNames"),
    "year": ("pubDate", "publishDate", "year", "publishYear", "publicationYear"),
    "doi": ("doi",),
    "url": ("url", "paperUrl", "link", "detailUrl"),
}


def strip_html(text: str) -> str:
    return re.sub(r"<[^>]+>", "", text or "").strip()


def truncate(value: Any, max_chars: int = 120) -> str:
    text = str(value)
    return text if len(text) <= max_chars else text[:max_chars] + "…"


def truncate_paper(paper: dict[str, Any], max_chars: int = 200) -> dict[str, str]:
    out: dict[str, str] = {}
    for key, value in paper.items():
        if isinstance(value, (dict, list)):
            value = json.dumps(value, ensure_ascii=False, default=str)
        out[str(key)] = truncate(value, max_chars)
    return out


def parse_cookie_string(raw: str, domain: str) -> httpx.Cookies:
    cookies = httpx.Cookies()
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


def load_cookies(
    cookie_file: str | None,
    cookie_env: str | None,
) -> tuple[httpx.Cookies | None, dict[str, Any]]:
    info: dict[str, Any] = {"cookie_provided": False}
    if cookie_file:
        raw = Path(cookie_file).read_text(encoding="utf-8").strip()
        info["cookie_source"] = f"file:{cookie_file}"
    elif cookie_env:
        raw = cookie_env.strip()
        info["cookie_source"] = "env:XMOL_COOKIES"
    else:
        return None, info

    domain = urlparse(DEFAULT_BASE_URL).hostname or "www.x-mol.net"
    try:
        parsed = json.loads(raw)
        if isinstance(parsed, dict):
            mapping = parsed.get("cookies", parsed)
            if isinstance(mapping, dict):
                cookies = httpx.Cookies()
                for key, value in mapping.items():
                    if isinstance(value, str):
                        cookies.set(str(key), value, domain=domain)
                info["cookie_provided"] = True
                info["cookie_entries"] = len(mapping)
                return cookies, info
    except json.JSONDecodeError:
        pass

    cookies = parse_cookie_string(raw, domain)
    info["cookie_provided"] = True
    info["cookie_entries"] = len(cookies)
    return cookies, info


def load_access_token(
    access_token_arg: str | None,
    access_token_env: str | None,
) -> tuple[str | None, dict[str, Any]]:
    info: dict[str, Any] = {"access_token_provided": False}
    token = access_token_arg or access_token_env
    if token and token.strip():
        info["access_token_provided"] = True
        info["access_token_source"] = "arg" if access_token_arg else "env:XMOL_ACCESS_TOKEN"
        return token.strip(), info
    return None, info


def make_client(
    base_url: str,
    cookies: httpx.Cookies | None,
    *,
    referer_path: str = "/paper/search?option=graph+neural+network",
    access_token: str | None = None,
) -> httpx.Client:
    headers = {
        "Accept": "application/json, text/plain, */*",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": base_url + referer_path,
        "User-Agent": USER_AGENT,
    }
    if access_token:
        headers["Authorization"] = "Bearer " + access_token
    return httpx.Client(
        base_url=base_url,
        cookies=cookies,
        headers=headers,
        timeout=20.0,
        follow_redirects=True,
    )


def request_once(
    client: httpx.Client,
    method: str,
    path: str,
    *,
    json_body: Any = None,
    params: dict[str, Any] | None = None,
) -> dict[str, Any]:
    start = time.monotonic()
    try:
        response = client.request(method, path, json=json_body, params=params)
        elapsed = round(time.monotonic() - start, 3)
        content_type = response.headers.get("content-type", "")
        payload: Any = None
        text_preview = ""
        if "json" in content_type or response.text.lstrip().startswith(("{", "[")):
            try:
                payload = response.json()
            except Exception:
                text_preview = response.text[:500]
        else:
            text_preview = response.text[:500]
        return {
            "status": response.status_code,
            "final_url": str(response.url),
            "elapsed_s": elapsed,
            "content_type": content_type,
            "payload": payload,
            "text_preview": text_preview,
            "ok": response.is_success,
        }
    except httpx.HTTPError as exc:
        return {
            "status": None,
            "final_url": "",
            "elapsed_s": round(time.monotonic() - start, 3),
            "content_type": "",
            "payload": None,
            "text_preview": f"HTTPError: {exc}",
            "ok": False,
        }


def search_params(
    option: str,
    *,
    page_index: int = 1,
    search_field: int = 0,
    match_phrase: str = "false",
) -> dict[str, Any]:
    """真实搜索页（/paper/search?option=...）发出的完整参数集。"""

    return {
        "option": option,
        "pageIndex": page_index,
        "searchSort": "publishDate",
        "searchField": search_field,
        "matchPhrase": match_phrase,
        "year": "",
        "impactFactorStart": "",
        "impactFactorEnd": "",
        "onlyOa": "",
        "fj": "",
    }


def extract_search(payload: Any) -> tuple[list[dict[str, Any]], int | None, str]:
    if not isinstance(payload, dict):
        return [], None, ""
    value = payload.get("value")
    if not isinstance(value, dict):
        return [], None, ""
    search = value.get("paperSimpleSearchResult")
    if not isinstance(search, dict):
        return [], None, ""
    page_results = search.get("pageResults")
    if not isinstance(page_results, dict):
        return [], None, ""
    results = page_results.get("results")
    if not isinstance(results, list):
        results = []
    return results, search.get("totalCount"), "value.paperSimpleSearchResult.pageResults.results"


def zh_native_count(papers: list[dict[str, Any]]) -> int:
    return sum(1 for paper in papers if paper.get("isChinese") is True)


def probe_search(client: httpx.Client, query: str) -> dict[str, Any]:
    """探测 A：真实搜索端点，中文查询第 1 页。"""

    result = request_once(client, "GET", SEARCH_PATH, params=search_params(query))
    papers, total, path = extract_search(result.get("payload"))
    result.update(
        {
            "name": "A_search",
            "description": f"GET {SEARCH_PATH}（option={query}, searchField=0）",
            "papers_found": len(papers),
            "total_count": total,
            "zh_native": zh_native_count(papers),
            "list_path": path,
            "first_papers": [truncate_paper(paper) for paper in papers[:3]],
        }
    )
    return result


def probe_pagination(client: httpx.Client, query: str) -> dict[str, Any]:
    """探测 B：第 2 页，确认分页可用且 totalCount 稳定。"""

    result = request_once(
        client, "GET", SEARCH_PATH, params=search_params(query, page_index=2)
    )
    papers, total, path = extract_search(result.get("payload"))
    result.update(
        {
            "name": "B_pagination",
            "description": f"GET {SEARCH_PATH}（option={query}, pageIndex=2）",
            "papers_found": len(papers),
            "total_count": total,
            "zh_native": zh_native_count(papers),
            "list_path": path,
            "first_papers": [truncate_paper(paper) for paper in papers[:2]],
        }
    )
    return result


def probe_matrix(
    client: httpx.Client,
    queries: dict[str, str],
    *,
    interval: float,
) -> list[dict[str, Any]]:
    """探测 C：查询语法矩阵（中文/短语/AND/英文），记录命中数与中文原生数。"""

    rows: list[dict[str, Any]] = []
    for label, query in queries.items():
        start = time.monotonic()
        result = request_once(client, "GET", SEARCH_PATH, params=search_params(query))
        papers, total, _ = extract_search(result.get("payload"))
        elapsed = result["elapsed_s"]
        rows.append(
            {
                "label": label,
                "query": query,
                "status": result["status"],
                "ok": result["ok"],
                "hits": len(papers),
                "total_count": total,
                "zh_native": zh_native_count(papers),
                "elapsed_s": elapsed,
            }
        )
        time.sleep(max(0.0, interval - elapsed))
    return rows


def probe_burst(
    client: httpx.Client,
    query: str,
    *,
    interval: float,
    repeat: int = 5,
) -> list[dict[str, Any]]:
    """探测 D：连续查询，检查 401/429 与耗时。"""

    rows: list[dict[str, Any]] = []
    for index in range(repeat):
        start = time.monotonic()
        result = request_once(client, "GET", SEARCH_PATH, params=search_params(query))
        elapsed = result["elapsed_s"]
        rows.append(
            {
                "index": index + 1,
                "status": result["status"],
                "elapsed_s": elapsed,
                "ok": result["ok"],
            }
        )
        if index < repeat - 1:
            time.sleep(max(0.0, interval - elapsed))
    return rows


def probe_detail_anonymous(base_url: str, paper_id: str | None) -> dict[str, Any]:
    """探测 E：匿名访问论文详情页，验证 EvidenceSource URL 可追溯性。"""

    if not paper_id:
        return {"name": "E_detail", "ok": None, "note": "无可用 paperId，跳过"}
    client = make_client(base_url, None)
    result = request_once(client, "GET", f"/paper/detail/{paper_id}")
    return {
        "name": "E_detail",
        "ok": result["ok"],
        "status": result["status"],
        "final_url": result["final_url"],
        "content_type": result["content_type"],
        "text_preview": truncate(result["text_preview"], 300),
        "note": "匿名访问详情页（SPA 壳页 200 即可判定可追溯）",
    }


def probe_anonymous_baseline(
    anonymous: httpx.Client, query: str
) -> dict[str, Any]:
    """无会话时：确认搜索端点在匿名/无 token 下的行为。"""

    search = request_once(anonymous, "GET", SEARCH_PATH, params=search_params(query))
    search_q = request_once(anonymous, "GET", SEARCH_Q_PATH, params={"option": query})
    shell = request_once(anonymous, "GET", "/paper")
    return {
        "A_search": {
            "status": search["status"],
            "final_url": search["final_url"],
            "content_type": search["content_type"],
            "text_preview": truncate(search["text_preview"], 200),
            "payload_summary": truncate(json.dumps(search.get("payload"), ensure_ascii=False), 300),
        },
        "search_q": {
            "status": search_q["status"],
            "final_url": search_q["final_url"],
            "text_preview": truncate(search_q["text_preview"], 200),
        },
        "paper_shell": {
            "status": shell["status"],
            "final_url": shell["final_url"],
            "content_type": shell["content_type"],
        },
    }


def summarize(
    session: dict[str, Any],
    probe_a: dict[str, Any] | None,
    probe_b: dict[str, Any] | None,
    matrix: list[dict[str, Any]] | None,
    burst: list[dict[str, Any]] | None,
    detail: dict[str, Any],
) -> dict[str, Any]:
    """按方案通过标准给出判定。"""

    next_steps: list[str] = []
    reasons: list[str] = []
    usable = True

    if not session.get("cookie_provided") and not session.get("access_token_provided"):
        return {
            "verdict": "blocked_no_session",
            "usable": False,
            "reasons": ["缺少 XMOL_COOKIES（ACCESS_TOKEN_NAME_FOR_EN）或 XMOL_ACCESS_TOKEN，无法访问搜索 API"],
            "next_steps": [
                "在浏览器登录 www.x-mol.net，复制 Cookie 头（含 ACCESS_TOKEN_NAME_FOR_EN）或执行 "
                "document.cookie 后设置 XMOL_COOKIES",
                "设置环境变量后重跑：python scripts/probe_xmol.py",
            ],
        }

    if probe_a is None or not probe_a.get("ok") or probe_a.get("status") != 200:
        usable = False
        reasons.append(
            f"搜索端点不可用：status={probe_a.get('status') if probe_a else None}；"
            "token 可能过期或鉴权方式不正确"
        )
        next_steps.append("重新采集 ACCESS_TOKEN_NAME_FOR_EN 后重测")
    elif probe_a.get("papers_found", 0) == 0:
        usable = False
        reasons.append("搜索端点 200 但中文查询 0 命中（token 无效或参数错误）")
        next_steps.append("检查 token 有效性；若确认有效仍为 0，说明该主题无收录，需换源")

    zh_hits: list[int] = []
    en_hits: int | None = None
    zh_native_total = 0
    if matrix:
        for row in matrix:
            if row["label"].startswith("zh"):
                zh_hits.append(row["hits"])
                zh_native_total += row.get("zh_native", 0)
            if row["label"] == "en":
                en_hits = row["hits"]
    if zh_hits and max(zh_hits) == 0:
        usable = False
        reasons.append("中文查询全部 0 命中：该主题无收录或查询构造不当")
    if zh_native_total == 0 and zh_hits:
        reasons.append(
            "首页命中中 isChinese=true 的中文原生论文为 0：EN 站以英文期刊为主，"
            "中文检索主要命中英文论文的翻译记录，中文原生文献覆盖率存疑"
        )
        next_steps.append("正式接入时对 zh 结果按 isChinese 过滤或标注，并评估是否需要中文源补充")
    if en_hits is not None and en_hits == 0:
        reasons.append("英文查询 0 命中：英文回退路径可能无效")
        next_steps.append("英文回退失效时改为纯中文查询或换源")

    boolean: str | None = None
    if matrix:
        by_label = {row["label"]: row for row in matrix}
        if {"zh_and", "zh_phrase"} <= set(by_label):
            and_hits = by_label["zh_and"]["hits"]
            phrase_hits = by_label["zh_phrase"]["hits"]
            if and_hits < phrase_hits:
                boolean = "supported(AND 命中数 < 短语命中数)"
            else:
                boolean = "unsupported_or_loose(AND 命中数 >= 短语命中数，布尔词疑似被当普通词)"
                reasons.append("布尔语法疑似不被支持，接入时置 boolean_syntax=false")
                next_steps.append("接入实现时配置 tools.xmol.boolean_syntax=false")

    statuses: list[int | None] = [row["status"] for row in burst] if burst else []
    suggested_interval = 1.0
    if statuses:
        if any(status == 429 for status in statuses):
            suggested_interval = 2.0
            reasons.append("连续查询出现 429：需要提高限流间隔")
            next_steps.append("接入实现时设置 min_interval=2.0")
        elif any(status == 401 for status in statuses):
            usable = False
            reasons.append("连续查询出现 401：会话不稳定或 token 过期")
            next_steps.append("重新采集 token")
        else:
            suggested_interval = 1.0

    verdict = "usable" if usable and not reasons else ("usable_with_caveats" if usable else "not_usable")
    if not usable and probe_a is not None and probe_a.get("status") == 401:
        verdict = "not_usable_token_invalid"

    return {
        "verdict": verdict,
        "usable": usable,
        "reasons": reasons or ["全部通过标准满足"],
        "boolean_syntax": boolean,
        "english_fallback_viable": None if en_hits is None else en_hits > 0,
        "zh_native_first_page": zh_native_total,
        "suggested_min_interval_s": suggested_interval,
        "next_steps": next_steps or ["执行完整接入计划（多库路由 + 中文优先英文回退）"],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="X-MOL 可用性探测（Phase 0）")
    parser.add_argument("--cookie-file", default=None, help="Cookie 文件（纯字符串或 {\"cookies\": {...}} JSON）")
    parser.add_argument("--access-token", default=None, help="ACCESS_TOKEN_NAME_FOR_EN JWT（Bearer 方式）")
    parser.add_argument("--base-url", default=DEFAULT_BASE_URL)
    parser.add_argument("--interval", type=float, default=0.6, help="请求最小间隔秒（默认 0.6，>= robots Crawl-delay 0.5）")
    parser.add_argument("--output", default=str(Path(__file__).resolve().parent / "probe-report.json"))
    parser.add_argument("--zh-query", default="图神经网络")
    parser.add_argument("--zh-burst", default="动态图")
    parser.add_argument("--en-query", default="graph neural network")
    args = parser.parse_args(argv)

    cookies, session_info = load_cookies(args.cookie_file, os.environ.get("XMOL_COOKIES"))
    session_info["domain"] = urlparse(args.base_url).hostname
    access_token, token_info = load_access_token(
        args.access_token, os.environ.get("XMOL_ACCESS_TOKEN")
    )
    session_info.update(token_info)

    report: dict[str, Any] = {
        "probe": "xmol-phase0",
        "generated_at": datetime.now(UTC).isoformat(),
        "base_url": args.base_url,
        "session": session_info,
        "queries": {
            "zh_primary": args.zh_query,
            "zh_burst": args.zh_burst,
            "zh_phrase": f'"{args.zh_query}"',
            "zh_and": f"{args.zh_query} AND {args.zh_burst}",
            "en": args.en_query,
        },
        "robots_note": (
            "www.x-mol.net robots.txt 未禁止 /paper/search；x-mol.com 明确 Disallow "
            "/paper/search 且部署阿里云人机验证墙，不在探测范围。间隔 >= 0.6s。"
        ),
        "known_api_facts": {
            "search_endpoint": "GET /api/u/paper/search",
            "search_params": [
                "option", "pageIndex", "searchSort", "searchField(0=all)", "matchPhrase",
                "year", "impactFactorStart", "impactFactorEnd", "onlyOa", "fj",
            ],
            "response_path": "value.paperSimpleSearchResult.pageResults.results",
            "total_count_path": "value.paperSimpleSearchResult.totalCount",
            "page_size": "固定 30 条/页",
            "paper_fields": [
                "paperId", "thesisId", "title", "titleZh", "summary", "summaryZh",
                "author", "authorList", "doi", "pubDate", "publishDate", "year",
                "journalName", "journalShortName", "url", "isChinese",
                "hasTranslation", "type", "volume", "issue", "page",
            ],
            "title_markup": "title/summary 含 <span style='color:#ff0000'> 高亮标签，接入时需剥离 HTML",
            "auth": (
                "Cookie ACCESS_TOKEN_NAME_FOR_EN=<JWT(client1)> + TOKEN_TYPE_NAME_FOR_EN=bearer；"
                "或 Authorization: Bearer <JWT>；SPA localStorage jwt_access_token 在本站实测为 null"
            ),
            "wrong_endpoints": {
                "/api/u/paper/search/q": "查询解析器（返回 fail/UNRESOLVED/JOURNAL），非结果接口",
                "/api/u/paper/loadList": "辅助列表接口，匿名/缺参返回空（paperIds=[\"-1\"]）；搜索页不走它",
            },
            "x_mol_com": "阿里云人机验证墙 + robots Disallow /paper/search，自动化不可行",
            "anonymous_behavior": "搜索端点匿名返回 401 或空结果，需登录会话",
            "source": "2026-08-14 实测 + SPA main.js 静态分析",
        },
        "probes": [],
    }

    client = (
        make_client(args.base_url, cookies, access_token=access_token)
        if (session_info["cookie_provided"] or session_info["access_token_provided"])
        else None
    )
    anonymous = make_client(args.base_url, None)
    probe_a: dict[str, Any] | None = None
    probe_b: dict[str, Any] | None = None
    matrix: list[dict[str, Any]] | None = None
    burst: list[dict[str, Any]] | None = None
    detail: dict[str, Any]
    paper_id: str | None = None

    if client is None:
        report["probes"].append(
            {
                "name": "anonymous_baseline",
                "note": "无会话：仅验证登录墙",
                "baseline": probe_anonymous_baseline(anonymous, args.zh_query),
            }
        )
        detail = {"name": "E_detail", "ok": None, "note": "无会话，未获取 paperId，跳过"}
        report["probes"].append(detail)
    else:
        probe_a = probe_search(client, args.zh_query)
        report["probes"].append(probe_a)
        time.sleep(max(0.0, args.interval - (probe_a["elapsed_s"] or 0.0)))

        probe_b = probe_pagination(client, args.zh_query)
        report["probes"].append(probe_b)
        time.sleep(max(0.0, args.interval - (probe_b["elapsed_s"] or 0.0)))

        first_papers: list[dict[str, Any]] = (
            probe_a.get("first_papers") or probe_b.get("first_papers") or []
        )
        if first_papers:
            paper_id = (
                first_papers[0].get("paperId")
                or first_papers[0].get("thesisId")
                or first_papers[0].get("id")
            )

        if probe_a.get("status") == 200:
            matrix = probe_matrix(
                client,
                {
                    "zh_plain": args.zh_query,
                    "zh_phrase": f'"{args.zh_query}"',
                    "zh_and": f"{args.zh_query} AND {args.zh_burst}",
                    "en": args.en_query,
                },
                interval=args.interval,
            )
            report["probes"].append({"name": "C_matrix", "rows": matrix})
            burst = probe_burst(
                client, args.zh_burst, interval=args.interval
            )
            report["probes"].append({"name": "D_burst", "rows": burst})
        else:
            report["probes"].append({"name": "C_matrix", "note": "skipped：搜索端点不可用", "rows": []})
            report["probes"].append({"name": "D_burst", "note": "skipped：搜索端点不可用", "rows": []})

        detail = probe_detail_anonymous(args.base_url, paper_id)
        report["probes"].append(detail)

        if first_papers:
            raw = first_papers[0]
            cleaned = dict(raw)
            for key in ("title", "titleZh", "summary", "summaryZh"):
                if isinstance(cleaned.get(key), str):
                    cleaned[key] = strip_html(cleaned[key])
            report["field_mapping"] = {
                "based_on": "first_paper",
                "paper": cleaned,
                "mapping": map_fields(raw),
                "note": "title/summary 中的 <span> 高亮标签需剥离",
            }

    report["verdict"] = summarize(session_info, probe_a, probe_b, matrix, burst, detail)

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"[probe] 报告已写入: {output}")
    print(
        "[probe] 会话: "
        + ("Cookie(条目数=%s)" % session_info.get("cookie_entries") if session_info.get("cookie_provided") else "无Cookie")
        + (" + AccessToken" if session_info.get("access_token_provided") else "")
    )
    if client is None:
        baseline = report["probes"][0]["baseline"]
        print(f"[probe] 匿名基线 search: status={baseline['A_search']['status']} "
              f"search/q: {baseline['search_q']['status']} shell: {baseline['paper_shell']['status']}")
    else:
        print(f"[probe] A 搜索端点: status={probe_a.get('status')} papers={probe_a.get('papers_found')} "
              f"total={probe_a.get('total_count')} zh_native={probe_a.get('zh_native')}")
        print(f"[probe] B 分页: status={probe_b.get('status')} papers={probe_b.get('papers_found')} total={probe_b.get('total_count')}")
        if matrix:
            for row in matrix:
                print(f"[probe] C {row['label']:<10} status={row['status']} hits={row['hits']} "
                      f"total={row['total_count']} zh_native={row['zh_native']} {row['elapsed_s']}s")
        if burst:
            print(f"[probe] D 连续{len(burst)}次 statuses={[row['status'] for row in burst]}")
        print(f"[probe] E 详情页: status={detail.get('status')} note={detail.get('note')}")

    verdict = report["verdict"]
    print(f"[probe] 判定: {verdict['verdict']} ({'可用' if verdict['usable'] else '不可用'})")
    for reason in verdict["reasons"]:
        print(f"  - {reason}")
    for step in verdict["next_steps"]:
        print(f"  -> {step}")
    return 0


def map_fields(paper: dict[str, Any]) -> dict[str, Any]:
    """启发式探测 X-MOL 字段到 SearchHit 的映射，找不到的字段标 found=false。"""

    mapping: dict[str, Any] = {}
    lower_to_actual = {str(key).lower(): key for key in paper}
    for field, candidates in _FIELD_CANDIDATES.items():
        source_key: str | None = None
        for key in candidates:
            if key in paper and paper[key] not in (None, ""):
                source_key = key
                break
        if source_key is None:
            for key in candidates:
                if key.lower() in lower_to_actual and paper[lower_to_actual[key.lower()]] not in (None, ""):
                    source_key = lower_to_actual[key.lower()]
                    break
        value = paper.get(source_key) if source_key else None
        if isinstance(value, list):
            value = ", ".join(str(item) for item in value)
        mapping[field] = {
            "found": source_key is not None,
            "source_key": source_key,
            "sample": truncate(strip_html(str(value)) if isinstance(value, str) else value, 120) if source_key else None,
        }
    return mapping


if __name__ == "__main__":
    sys.exit(main())
