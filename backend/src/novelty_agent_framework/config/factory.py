"""配置驱动的组合根。

读取 ``models`` / ``agents`` 配置，构建 ModelRegistry、PromptLibrary 和各角色
Agent，最后装配成 NoveltyWorkflow。Demo 装配仍由 ``NoveltyWorkflow.default``
保留，供测试和无模型环境使用。
"""

from __future__ import annotations

import copy
import json
import os
from pathlib import Path
from typing import Any, Mapping

from backend.env import ModelProfile, ModelRegistry, PromptLibrary

from ..agents import (
    NoveltyCoordinatorAgent,
    NoveltyPointExtractorAgent,
    NoveltyResearchAgent,
    SearchPlannerAgent,
)
from ..tools import (
    BrowserResearcherTool,
    BrowserTool,
    PlaywrightBrowserClient,
    PlaywrightBrowserConfig,
    ReferenceArtifactReaderTool,
    ReferenceReaderResearcherTool,
    ResearcherToolRegistry,
    RetrievalSource,
    RetrievalSourceRegistry,
    StructuredSourceRetrievalTool,
    StructuredRetrievalResearcherTool,
    WebSearchResearcherTool,
    WebSearchTool,
    WebSearchProviderRegistry,
    default_web_search_provider_registry,
    build_null_catalog_source,
    build_crossref_resolver,
    build_route_catalog,
)
from ..sandbox import ResearcherSandbox
from ..persistence import ReferenceStore
from ..workflows import (
    NoveltyWorkflow,
    NoveltyWorkflowConfig,
    NoveltyWorkflowServices,
    TaskResearcherConfig,
    TaskResearcherWorkflow,
)

CONFIG_DIR = Path(__file__).resolve().parent
DEFAULT_CONFIG_PATH = CONFIG_DIR / "settings.example.json"
PROMPTS_ROOT = Path(__file__).resolve().parents[1] / "prompts"


def load_config(path: str | Path | None = None) -> dict[str, Any]:
    config_path = Path(path) if path is not None else DEFAULT_CONFIG_PATH
    with config_path.open(encoding="utf-8") as fh:
        return json.load(fh)


def build_model_registry(config: Mapping[str, Any]) -> ModelRegistry:
    profiles: dict[str, ModelProfile] = {}
    for alias, raw in config.get("models", {}).items():
        profiles[alias] = ModelProfile(
            alias=alias,
            provider=raw.get("provider", "openai_compatible"),
            model=raw["model"],
            base_url=raw.get("base_url", "https://api.openai.com/v1"),
            api_key=_resolve_api_key(raw),
            context_window=int(raw.get("context_window", 128_000)),
            supported_params=frozenset(raw.get("supported_params", [])),
            defaults=dict(raw.get("defaults", {})),
        )
    return ModelRegistry(profiles)


def _resolve_api_key(raw: Mapping[str, Any]) -> str | None:
    env_name = raw.get("api_key_env")
    if env_name:
        value = os.getenv(env_name)
        if value:
            return value
    return os.getenv("NOVELTY_API_KEY") or os.getenv("LLM_API_KEY")


def build_prompt_library(root: str | Path | None = None) -> PromptLibrary:
    return PromptLibrary(root or PROMPTS_ROOT)


def build_web_search_provider_registry() -> WebSearchProviderRegistry:
    return default_web_search_provider_registry()


def build_web_search_provider(
    config: Mapping[str, Any],
    *,
    provider_registry: WebSearchProviderRegistry | None = None,
):
    web_cfg = copy.deepcopy(dict(config.get("web_search", {})))
    if not web_cfg.get("enabled", False):
        return None
    provider_id = str(web_cfg.get("provider", "tavily"))
    return (provider_registry or build_web_search_provider_registry()).build(
        provider_id, web_cfg
    )


def build_web_search_tool(
    config: Mapping[str, Any],
    *,
    reference_store: ReferenceStore | None = None,
    provider_registry: WebSearchProviderRegistry | None = None,
):
    provider = build_web_search_provider(
        config, provider_registry=provider_registry
    )
    if provider is None:
        return None
    web_cfg = config.get("web_search", {})
    route_catalog = build_route_catalog(
        copy.deepcopy(dict(config.get("chinese_open_literature", {})))
    )
    return WebSearchTool(
        provider,
        reference_store or ReferenceStore(),
        max_results=int(web_cfg.get("max_results", 5)),
        max_raw_content_chars=int(web_cfg.get("max_raw_content_chars", 50_000)),
        route_catalog=route_catalog,
    )


def build_browser_client(config: Mapping[str, Any]):
    browser_cfg = config.get("browser", {})
    if not browser_cfg.get("enabled", False):
        return None
    engine = str(browser_cfg.get("engine", "chromium"))
    if engine != "chromium":
        raise ValueError("only the chromium browser engine is supported")
    return PlaywrightBrowserClient(
        PlaywrightBrowserConfig(
            headless=bool(browser_cfg.get("headless", True)),
            navigation_timeout_ms=int(browser_cfg.get("navigation_timeout_ms", 20_000)),
            action_timeout_ms=int(browser_cfg.get("action_timeout_ms", 5_000)),
            block_resource_types=tuple(browser_cfg.get("block_resource_types", ["image", "media", "font"])),
            same_origin_navigation=bool(browser_cfg.get("same_origin_navigation", True)),
        )
    )


def build_browser_tool(
    config: Mapping[str, Any],
    *,
    reference_store: ReferenceStore | None = None,
):
    client = build_browser_client(config)
    if client is None:
        return None
    browser_cfg = config.get("browser", {})
    return BrowserTool(
        client,
        reference_store or ReferenceStore(),
        max_html_bytes=int(browser_cfg.get("max_html_bytes", 2_000_000)),
        max_text_chars=int(browser_cfg.get("max_text_chars", 100_000)),
        max_actions=int(browser_cfg.get("max_actions", 5)),
    )


def build_agents(
    config: Mapping[str, Any],
    registry: ModelRegistry,
    prompts: PromptLibrary,
    retrieval_cfg: Mapping[str, Any] | None = None,
) -> tuple[
    NoveltyCoordinatorAgent,
    NoveltyResearchAgent,
    NoveltyPointExtractorAgent,
    SearchPlannerAgent,
]:
    agents_cfg = config.get("agents", {})
    coordinator_cfg = agents_cfg.get("coordinator", {})
    research_cfg = agents_cfg.get("research", {})
    point_extractor_cfg = agents_cfg.get("point_extractor", {})
    search_planner_cfg = agents_cfg.get("search_planner", {})
    retrieval_cfg = dict(retrieval_cfg or {})

    coordinator = NoveltyCoordinatorAgent(
        prompts=prompts,
        models=registry,
        model_alias=coordinator_cfg.get("model", "coordinator"),
        temperature=float(coordinator_cfg.get("temperature", 0.2)),
    )
    research = NoveltyResearchAgent(
        prompts=prompts,
        models=registry,
        model_alias=research_cfg.get("model", "research"),
        temperature=float(research_cfg.get("temperature", 0.2)),
        candidate_excerpt_chars=int(retrieval_cfg.get("candidate_excerpt_chars", 2000)),
    )
    point_extractor = NoveltyPointExtractorAgent(
        prompts=prompts,
        models=registry,
        model_alias=point_extractor_cfg.get("model", "point_extractor"),
        temperature=float(point_extractor_cfg.get("temperature", 0.2)),
    )
    search_planner = build_search_planner(
        config, registry, prompts, retrieval_cfg=retrieval_cfg
    )
    return coordinator, research, point_extractor, search_planner


def build_search_planner(
    config: Mapping[str, Any],
    registry: ModelRegistry,
    prompts: PromptLibrary,
    *,
    retrieval_cfg: Mapping[str, Any] | None = None,
) -> SearchPlannerAgent:
    """单独构建 SearchPlanner，供检索 Tool 组合根复用。"""

    agents_cfg = config.get("agents", {})
    research_cfg = agents_cfg.get("research", {})
    search_planner_cfg = agents_cfg.get("search_planner", {})
    return SearchPlannerAgent(
        prompts=prompts,
        models=registry,
        model_alias=search_planner_cfg.get(
            "model", research_cfg.get("model", "search_planner")
        ),
        temperature=float(search_planner_cfg.get("temperature", 0.2)),
    )


def build_source_registry() -> RetrievalSourceRegistry:
    """在组合根注册具体来源；Registry 本身没有来源条件分支。"""

    registry = RetrievalSourceRegistry()
    registry.register("arxiv", _build_arxiv_source_lazily)
    registry.register("null_catalog", build_null_catalog_source)
    registry.register("openalex", _build_openalex_source_lazily)
    return registry


def _build_arxiv_source_lazily(config: Mapping[str, Any]) -> RetrievalSource:
    """仅在 arXiv 赢得 active_source 选择后导入其具体实现。"""

    from ..tools.arxiv import build_arxiv_source

    return build_arxiv_source(config)


def _build_openalex_source_lazily(config: Mapping[str, Any]) -> RetrievalSource:
    from ..tools.openalex import build_openalex_source

    return build_openalex_source(config)


def build_retrieval_sources(
    config: Mapping[str, Any],
    *,
    source_registry: RetrievalSourceRegistry | None = None,
) -> dict[str, RetrievalSource]:
    retrieval = _normalized_retrieval_config(config)
    if "active_source" in retrieval and "enabled_sources" in retrieval:
        raise ValueError("retrieval.active_source and enabled_sources cannot both be set")
    enabled = retrieval.get("enabled_sources")
    if enabled is None:
        enabled = [str(retrieval.get("active_source", "arxiv"))]
    if not isinstance(enabled, list) or not enabled or not all(isinstance(item, str) for item in enabled):
        raise ValueError("retrieval.enabled_sources must be a non-empty string list")
    if len(set(enabled)) != len(enabled):
        raise ValueError("retrieval.enabled_sources contains duplicates")
    sources = retrieval.get("sources", {})
    if not isinstance(sources, Mapping):
        raise ValueError("retrieval.sources 必须是对象映射")
    registry = source_registry or build_source_registry()
    built: dict[str, RetrievalSource] = {}
    for source_id in enabled:
        if source_id not in sources:
            raise ValueError(f"启用检索来源 {source_id!r} 未在 retrieval.sources 中配置")
        source_config = sources[source_id]
        if not isinstance(source_config, Mapping):
            raise ValueError(f"retrieval.sources.{source_id} 必须是对象映射")
        if not source_config.get("enabled", False):
            raise ValueError(f"启用检索来源 {source_id!r} 已被禁用")
        built[source_id] = registry.build(source_id, source_config)
    for language, route in retrieval.get("source_routes", {}).items():
        if not isinstance(route, Mapping):
            raise ValueError(f"retrieval.source_routes.{language} must be an object")
        routed = [*route.get("preferred", []), *route.get("fallback", [])]
        unknown = set(routed) - set(built)
        if unknown:
            raise ValueError(f"source route {language!r} references disabled or unknown sources {sorted(unknown)}")
        limit = int(route.get("max_sources_per_task", len(routed) or len(built)))
        if limit < 1:
            raise ValueError("max_sources_per_task must be positive")
    return built


def build_retrieval_source(
    config: Mapping[str, Any],
    *,
    source_registry: RetrievalSourceRegistry | None = None,
) -> RetrievalSource:
    sources = build_retrieval_sources(config, source_registry=source_registry)
    if len(sources) != 1:
        raise ValueError("build_retrieval_source requires exactly one enabled source")
    return next(iter(sources.values()))


def build_tools(config: Mapping[str, Any]):
    """兼容旧调用者，返回活动来源的三项检索工具。"""

    source = build_retrieval_source(config)
    return source.search_tool, source.full_text_tool, source.metadata_tool


def build_structured_source_retrieval_tool(
    config: Mapping[str, Any],
    *,
    source_registry: RetrievalSourceRegistry | None = None,
) -> StructuredSourceRetrievalTool:
    """构建独立检索 Tool；不接入或修改现有 NoveltyWorkflow。"""

    raw = copy.deepcopy(dict(config))
    _apply_env_overrides(raw)
    models = build_model_registry(raw)
    prompts = build_prompt_library()
    retrieval_cfg = _normalized_retrieval_config(raw)
    search_planner = build_search_planner(
        raw, models, prompts, retrieval_cfg=retrieval_cfg
    )
    source = build_retrieval_source(raw, source_registry=source_registry)
    workflow_cfg = raw.get("workflow", {})
    return StructuredSourceRetrievalTool(
        search_planner=search_planner,
        source=source,
        candidate_limit=int(retrieval_cfg.get("candidate_limit_per_task", 8)),
        full_text_limit=int(retrieval_cfg.get("full_text_limit_per_task", 8)),
        max_concurrency=int(workflow_cfg.get("max_concurrency", 4)),
    )


def build_workflow(
    config: Mapping[str, Any] | None = None,
    *,
    config_path: str | Path | None = None,
    source_registry: RetrievalSourceRegistry | None = None,
) -> NoveltyWorkflow:
    """从配置构建完整工作流；``config`` 优先于 ``config_path``。"""

    raw = load_config(config_path) if config is None else copy.deepcopy(dict(config))
    _apply_env_overrides(raw)

    registry = build_model_registry(raw)
    prompts = build_prompt_library()
    retrieval_cfg = _normalized_retrieval_config(raw)
    coordinator, research, point_extractor, search_planner = build_agents(
        raw, registry, prompts, retrieval_cfg=retrieval_cfg
    )
    sources = build_retrieval_sources(raw, source_registry=source_registry)

    workflow_cfg = raw.get("workflow", {})
    store = ReferenceStore()
    reader = ReferenceArtifactReaderTool(store)
    researcher_tools = [ReferenceReaderResearcherTool(reader)]
    scholarly_resolver = build_crossref_resolver(raw.get("crossref", {}))
    retrieval_tools = {
        source_id: StructuredSourceRetrievalTool(
            search_planner=search_planner,
            source=source,
            reference_store=store,
            candidate_limit=int(retrieval_cfg.get("candidate_limit_per_task", 8)),
            full_text_limit=int(retrieval_cfg.get("full_text_limit_per_task", 8)),
            max_concurrency=int(workflow_cfg.get("max_concurrency", 4)),
            scholarly_metadata_resolver=scholarly_resolver,
        )
        for source_id, source in sources.items()
        if source.search_tool is not None
    }
    if retrieval_tools:
        researcher_tools.insert(
            0,
            StructuredRetrievalResearcherTool(retrieval_tools),
        )
    web_search_tool = build_web_search_tool(raw, reference_store=store)
    if web_search_tool is not None:
        researcher_tools.insert(
            -1,
            WebSearchResearcherTool(
                web_search_tool, getattr(web_search_tool, "route_catalog", {})
            ),
        )
    browser_tool = build_browser_tool(raw, reference_store=store)
    if browser_tool is not None:
        researcher_tools.insert(-1, BrowserResearcherTool(browser_tool))
    tool_registry = ResearcherToolRegistry(researcher_tools)
    budget_cfg = raw.get("task_researcher", {})
    sandbox_cfg = raw.get("researcher_sandbox", {})
    route_catalog = build_route_catalog(raw.get("chinese_open_literature", {}))
    task_researcher = TaskResearcherWorkflow(
        research,
        tool_registry,
        reference_store=store,
        config=TaskResearcherConfig(
            max_steps=int(budget_cfg.get("max_steps", 18)),
            max_tool_calls=int(budget_cfg.get("max_tool_calls", 14)),
            max_chars_per_read=int(budget_cfg.get("max_chars_per_read", 8_000)),
            max_total_read_chars=int(
                budget_cfg.get("max_total_read_chars", 48_000)
            ),
            per_tool_limits=dict(
                budget_cfg.get(
                    "per_tool_limits",
                    {
                        "structured_source_retrieval": 1,
                        "web_search": 3,
                        "browser": 4,
                        "reference_artifact_reader": 8,
                    },
                )
            ),
            per_source_limits={
                key: dict(value)
                for key, value in budget_cfg.get("per_source_limits", {}).items()
            },
        ),
        sandbox=ResearcherSandbox(
            identity_id=str(sandbox_cfg.get("identity_id", "agent_researcher_v1")),
            locale=str(sandbox_cfg.get("locale", "zh-CN")),
            timezone=str(sandbox_cfg.get("timezone", "Asia/Shanghai")),
            public_contact_uri=sandbox_cfg.get("public_contact_uri"),
        ),
        source_routes=dict(retrieval_cfg.get("source_routes", {})),
        web_route_ids=set(route_catalog),
        credential_aliases={
            value
            for value, enabled in {
                "openalex": "openalex" in sources,
                "tavily": web_search_tool is not None,
            }.items()
            if enabled
        },
    )
    return NoveltyWorkflow(
        NoveltyWorkflowServices(
            coordinator=coordinator,
            task_researcher=task_researcher,
            point_extractor=point_extractor,
        ),
        config=NoveltyWorkflowConfig(
            max_rounds=int(workflow_cfg.get("max_rounds", 2)),
            max_concurrency=int(workflow_cfg.get("max_concurrency", 4)),
            minimum_evidence_per_point=int(
                workflow_cfg.get("minimum_evidence_per_point", 1)
            ),
            candidate_limit_per_task=int(retrieval_cfg.get("candidate_limit_per_task", 8)),
        ),
    )


def _normalized_retrieval_config(config: Mapping[str, Any]) -> dict[str, Any]:
    """读取新配置，并把历史 ``tools.arxiv`` 形状映射到通用结构。"""

    if "retrieval" in config:
        retrieval = copy.deepcopy(dict(config.get("retrieval", {})))
        # 过渡期允许旧开关显式启用 arXiv，避免既有部署静默失效。
        legacy_arxiv = config.get("tools", {}).get("arxiv", {})
        if legacy_arxiv.get("enabled"):
            retrieval.setdefault("sources", {}).setdefault("arxiv", {}).update(
                legacy_arxiv
            )
        return retrieval
    arxiv = dict(config.get("tools", {}).get("arxiv", {}))
    # 旧配置没有来源选择语义：保留“Adapter 可用、网络工具关闭”的兼容行为。
    arxiv["adapter_only"] = not arxiv.get("enabled", False)
    arxiv["enabled"] = True
    return {
        "active_source": "arxiv",
        "candidate_limit_per_task": arxiv.get("candidate_limit", 8),
        "candidate_excerpt_chars": arxiv.get("candidate_excerpt_chars", 2000),
        "sources": {"arxiv": arxiv},
    }


def _apply_env_overrides(config: dict[str, Any]) -> None:
    """用 NOVELTY_<角色>_MODEL 覆盖 agents 里的模型别名。"""

    for role, agent_cfg in config.get("agents", {}).items():
        env_value = os.getenv(f"NOVELTY_{role.upper()}_MODEL")
        if env_value:
            agent_cfg["model"] = env_value
