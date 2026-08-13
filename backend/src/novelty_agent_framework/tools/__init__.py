"""arXiv 与 X-MOL 检索、全文与元数据工具实现。"""

from __future__ import annotations

from .adapter import (
    AdapterFactory,
    ArxivQueryAdapter,
    CompiledQuery,
    QueryAdapter,
    QueryAdapterError,
    compile_search_plan,
)
from .arxiv import ArxivFullTextTool, ArxivMetadataTool, ArxivSearchTool
from .xmol import (
    XmolAuthError,
    XmolError,
    XmolMetadataTool,
    XmolQueryAdapter,
    XmolRateLimitError,
    XmolSearchTool,
    decode_jwt_exp,
)
from .renderer import (
    MarkdownRenderer,
    RendererFactory,
    ReportRenderer,
    ReportRenderError,
    render_report,
)

__all__ = [
    "AdapterFactory",
    "ArxivFullTextTool",
    "ArxivMetadataTool",
    "ArxivQueryAdapter",
    "ArxivSearchTool",
    "CompiledQuery",
    "MarkdownRenderer",
    "QueryAdapter",
    "QueryAdapterError",
    "RendererFactory",
    "ReportRenderer",
    "ReportRenderError",
    "XmolAuthError",
    "XmolError",
    "XmolMetadataTool",
    "XmolQueryAdapter",
    "XmolRateLimitError",
    "XmolSearchTool",
    "decode_jwt_exp",
    "compile_search_plan",
    "render_report",
]

AdapterFactory.register("xmol", XmolQueryAdapter)
