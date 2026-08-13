"""X-MOL 真实网络冒烟测试。

需要外网可访问 www.x-mol.net，且环境变量 XMOL_COOKIES 提供含
ACCESS_TOKEN_NAME_FOR_EN 的会话：

    pytest -m live tests/test_live_xmol_tools.py -s
"""

from __future__ import annotations

import os

import pytest

from novelty_agent_framework.tools import XmolSearchTool

pytestmark = pytest.mark.live


def test_live_xmol_search_zh_returns_hits() -> None:
    cookie = os.getenv("XMOL_COOKIES")
    if not cookie:
        pytest.skip("需要 XMOL_COOKIES 环境变量")

    tool = XmolSearchTool(cookie_string=cookie, min_interval=0.6)
    hits = tool.search("图神经网络", limit=5)

    assert hits, "中文查询应返回非空命中"
    first = hits[0]
    assert first.document_id
    assert first.title
    assert first.url
    assert first.language in {"zh", "en"}
