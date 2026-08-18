"""arXiv 检索、全文与元数据工具实现。"""

from __future__ import annotations

from .adapter import (
    AdapterFactory,
    CompiledQuery,
    QueryAdapter,
    QueryAdapterError,
    compile_search_plan,
)
from .null_catalog import NullQueryAdapter, NullSearchTool, build_null_catalog_source
from .retrieval_sources import RetrievalSource, RetrievalSourceRegistry
from .reference_reader import ReferenceArtifactReaderTool
from .researcher_registry import (
    BrowserResearcherTool,
    ReferenceReaderResearcherTool,
    ResearcherTool,
    ResearcherToolRegistry,
    StructuredRetrievalResearcherTool,
    WebSearchResearcherTool,
)
from .browser import BrowserTool
from .playwright_browser import PlaywrightBrowserClient, PlaywrightBrowserConfig
from .reference_identity import merge_manifest, normalize_doi, normalize_url, stable_id, work_identity
from .tavily_search import TavilySearchProvider
from .web_search import WebSearchTool
from .web_search_providers import (
    WebSearchAuthenticationError,
    WebSearchProviderError,
    WebSearchProviderRegistry,
    WebSearchRateLimitError,
    WebSearchTimeoutError,
    default_web_search_provider_registry,
)
from .web_security import WebSecurityError, redact_web_error, validate_public_url
from .openalex import OpenAlexSearchTool, build_openalex_source
from .openalex_adapter import OpenAlexQueryAdapter, map_openalex_work, reconstruct_abstract
from .crossref import CrossrefMetadataResolver, build_crossref_resolver
from .chinese_open_routes import (
    ChineseOpenRoute,
    ScholarlyPageMetadata,
    ScholarlyPageMetadataExtractor,
    build_route_catalog,
)
from .structured_retrieval import (
    StructuredRetrievalAdapter,
    StructuredSourceRetrievalTool,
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
    "BrowserResearcherTool",
    "BrowserTool",
    "ArxivFullTextTool",
    "ArxivMetadataTool",
    "ArxivQueryAdapter",
    "ArxivSearchTool",
    "CompiledQuery",
    "MarkdownRenderer",
    "NullQueryAdapter",
    "NullSearchTool",
    "QueryAdapter",
    "QueryAdapterError",
    "RetrievalSource",
    "RetrievalSourceRegistry",
    "ReferenceArtifactReaderTool",
    "ReferenceReaderResearcherTool",
    "ResearcherTool",
    "ResearcherToolRegistry",
    "StructuredRetrievalResearcherTool",
    "StructuredSourceRetrievalTool",
    "StructuredRetrievalAdapter",
    "WebSearchResearcherTool",
    "WebSearchTool",
    "WebSearchProviderRegistry",
    "WebSearchAuthenticationError",
    "WebSearchProviderError",
    "WebSearchRateLimitError",
    "WebSearchTimeoutError",
    "TavilySearchProvider",
    "PlaywrightBrowserClient",
    "PlaywrightBrowserConfig",
    "WebSecurityError",
    "validate_public_url",
    "redact_web_error",
    "default_web_search_provider_registry",
    "merge_manifest",
    "normalize_doi",
    "normalize_url",
    "stable_id",
    "work_identity",
    "OpenAlexSearchTool",
    "OpenAlexQueryAdapter",
    "build_openalex_source",
    "map_openalex_work",
    "reconstruct_abstract",
    "CrossrefMetadataResolver",
    "build_crossref_resolver",
    "ChineseOpenRoute",
    "ScholarlyPageMetadata",
    "ScholarlyPageMetadataExtractor",
    "build_route_catalog",
    "RendererFactory",
    "ReportRenderer",
    "ReportRenderError",
    "compile_search_plan",
    "build_arxiv_source",
    "build_null_catalog_source",
    "render_report",
]

# Null Object 随核心安装；arXiv 具体实现则按需延迟导入。
AdapterFactory.register("null_catalog", NullQueryAdapter)


def __getattr__(name: str):
    """延迟暴露 arXiv 兼容 API，避免通用包导入时绑定具体来源。"""

    arxiv_names = {
        "ArxivFullTextTool",
        "ArxivMetadataTool",
        "ArxivQueryAdapter",
        "ArxivSearchTool",
        "build_arxiv_source",
    }
    if name not in arxiv_names:
        raise AttributeError(name)
    from . import arxiv

    value = getattr(arxiv, name)
    if name == "ArxivQueryAdapter":
        AdapterFactory.register("arxiv", value)
    globals()[name] = value
    return value
