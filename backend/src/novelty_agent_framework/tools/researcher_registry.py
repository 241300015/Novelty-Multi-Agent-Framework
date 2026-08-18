"""任务级 Researcher 的可扩展工具端口、注册表和作用域适配器。"""

from __future__ import annotations

import json
import time
from typing import Any, Protocol

from ..schemas import (
    ReferenceReaderToolArguments,
    ReferenceReadRequest,
    ResearcherToolObservation,
    StrictModel,
    StructuredRetrievalToolArguments,
    StructuredSourceRetrievalRequest,
    TaskResearchRequest,
    BrowserAcquisitionRequest,
    BrowserToolArguments,
    WebSearchRequest,
    WebSearchToolArguments,
    ResearchExecutionContext,
)
from .browser import BrowserTool
from .reference_reader import ReferenceArtifactReaderTool
from .structured_retrieval import StructuredSourceRetrievalTool
from .web_search import WebSearchTool
from .web_security import redact_web_error
from .chinese_open_routes import ChineseOpenRoute


class ResearcherTool(Protocol):
    name: str
    description: str
    args_schema: type[StrictModel]

    async def ainvoke(
        self, arguments: StrictModel, *, scope: TaskResearchRequest
    ) -> ResearcherToolObservation: ...


class ResearcherToolRegistry:
    def __init__(self, tools: list[ResearcherTool] | None = None) -> None:
        self._tools: dict[str, ResearcherTool] = {}
        for tool in tools or []:
            self.register(tool)

    def register(self, tool: ResearcherTool) -> None:
        name = tool.name.strip()
        if not name:
            raise ValueError("tool name cannot be empty")
        if name in self._tools:
            raise ValueError(f"duplicate researcher tool {name!r}")
        self._tools[name] = tool

    def get(self, name: str) -> ResearcherTool:
        try:
            return self._tools[name]
        except KeyError as exc:
            raise ValueError(f"unregistered researcher tool {name!r}") from exc

    def descriptions(self) -> list[dict[str, Any]]:
        return [
            {
                "name": tool.name,
                "description": tool.description,
                "arguments_schema": tool.args_schema.model_json_schema(),
            }
            for tool in self._tools.values()
        ]

    @property
    def names(self) -> tuple[str, ...]:
        return tuple(self._tools)

    async def execute(
        self,
        tool_name: str,
        arguments: dict[str, Any],
        *,
        scope: TaskResearchRequest | None = None,
        context: ResearchExecutionContext | None = None,
    ) -> ResearcherToolObservation:
        started = time.monotonic()
        try:
            if context is None:
                if scope is None:
                    raise ValueError("research execution context is required")
                request = scope
            else:
                request = context.request
                if tool_name not in context.sandbox_policy.allowed_tools:
                    raise PermissionError(f"tool {tool_name!r} is not allowed by sandbox policy")
            tool = self.get(tool_name)
            validated = tool.args_schema.model_validate(arguments)
            if context is not None:
                _enforce_sandbox_arguments(tool_name, validated, context)
            return await tool.ainvoke(validated, scope=request)
        except Exception as exc:
            return ResearcherToolObservation(
                tool_name=tool_name,
                arguments=_json_arguments(arguments),
                succeeded=False,
                error=_safe_error(exc),
                elapsed_ms=int((time.monotonic() - started) * 1000),
            )


class StructuredRetrievalResearcherTool:
    name = "structured_source_retrieval"
    description = "在一个已配置结构化来源中检索并保存候选文献。"
    args_schema = StructuredRetrievalToolArguments

    def __init__(self, tools_by_source: dict[str, StructuredSourceRetrievalTool]) -> None:
        self.tools_by_source = dict(tools_by_source)
        descriptors = [
            tool.source.descriptor.model_dump(mode="json")
            for tool in self.tools_by_source.values()
            if tool.source.descriptor is not None
        ]
        if descriptors:
            self.description = (
                "按 source_id 调用已启用的结构化学术来源。安全来源能力："
                + json.dumps(descriptors, ensure_ascii=False, sort_keys=True)
            )

    async def ainvoke(
        self,
        arguments: StructuredRetrievalToolArguments,
        *,
        scope: TaskResearchRequest,
    ) -> ResearcherToolObservation:
        source_id = arguments.source_id.strip().lower()
        try:
            tool = self.tools_by_source[source_id]
        except KeyError as exc:
            raise ValueError(f"structured source {source_id!r} is unavailable") from exc
        started = time.monotonic()
        bundle = await tool.ainvoke(
            StructuredSourceRetrievalRequest(
                subject_paper_id=scope.subject_paper_id,
                source_id=source_id,
                novelty_point=scope.novelty_point,
                research_task=scope.research_task,
                run_id=scope.run_id,
            )
        )
        return ResearcherToolObservation(
            tool_name=self.name,
            arguments=arguments.model_dump(mode="json"),
            succeeded=True,
            summary=(
                f"发现 {len(bundle.works)} 个作品，保存 {len(bundle.artifacts)} 个制品"
            ),
            payload={"bundle": bundle.model_dump(mode="json")},
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )


class ReferenceReaderResearcherTool:
    name = "reference_artifact_reader"
    description = "按 Artifact ID 读取可验证的文本字符片段。"
    args_schema = ReferenceReaderToolArguments

    def __init__(self, reader: ReferenceArtifactReaderTool) -> None:
        self.reader = reader

    async def ainvoke(
        self,
        arguments: ReferenceReaderToolArguments,
        *,
        scope: TaskResearchRequest,
    ) -> ResearcherToolObservation:
        started = time.monotonic()
        result = await self.reader.ainvoke(
            ReferenceReadRequest(
                subject_paper_id=scope.subject_paper_id,
                artifact_id=arguments.artifact_id,
                char_start=arguments.char_start,
                max_chars=arguments.max_chars,
            )
        )
        return ResearcherToolObservation(
            tool_name=self.name,
            arguments=arguments.model_dump(mode="json"),
            succeeded=True,
            summary=(
                f"读取 artifact {result.artifact_id} 字符 "
                f"[{result.char_start}, {result.char_end})"
            ),
            payload={"read_result": result.model_dump(mode="json")},
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )


class WebSearchResearcherTool:
    name = "web_search"
    description = "发现通用网页来源并保存可审计正文；搜索摘要不能直接引用。"
    args_schema = WebSearchToolArguments

    def __init__(self, tool: WebSearchTool, routes: dict[str, ChineseOpenRoute] | None = None) -> None:
        self.tool = tool
        self.routes = dict(routes or {})

    async def ainvoke(self, arguments: WebSearchToolArguments, *, scope: TaskResearchRequest) -> ResearcherToolObservation:
        started = time.monotonic()
        if arguments.route_id:
            try:
                route = self.routes[arguments.route_id]
            except KeyError as exc:
                raise ValueError(f"web route {arguments.route_id!r} is unavailable") from exc
            arguments = arguments.model_copy(update={"include_domains": route.domains})
        bundle = await self.tool.ainvoke(
            WebSearchRequest(
                subject_paper_id=scope.subject_paper_id,
                run_id=scope.run_id,
                novelty_point=scope.novelty_point,
                research_task=scope.research_task,
                arguments=arguments,
            )
        )
        succeeded = any(item.status.value in {"succeeded", "partial"} for item in bundle.search_executions)
        return ResearcherToolObservation(
            tool_name=self.name,
            arguments=arguments.model_dump(mode="json"),
            succeeded=succeeded,
            summary=(f"发现 {len(bundle.works)} 个网页，保存 {len(bundle.artifacts)} 个制品，{len(bundle.warnings)} 条警告"),
            payload={"bundle": bundle.model_dump(mode="json")},
            error=(None if succeeded else (bundle.warnings[0] if bundle.warnings else "web search failed")),
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )


class BrowserResearcherTool:
    name = "browser"
    description = "按已有 SourceRecord ID 受限获取网页，不接受任意 URL。"
    args_schema = BrowserToolArguments

    def __init__(self, tool: BrowserTool) -> None:
        self.tool = tool

    async def ainvoke(self, arguments: BrowserToolArguments, *, scope: TaskResearchRequest) -> ResearcherToolObservation:
        started = time.monotonic()
        bundle, result = await self.tool.ainvoke(
            BrowserAcquisitionRequest(
                subject_paper_id=scope.subject_paper_id,
                run_id=scope.run_id,
                novelty_point=scope.novelty_point,
                research_task=scope.research_task,
                arguments=arguments,
            )
        )
        succeeded = result.status.value in {"succeeded", "partial", "requires_human"}
        return ResearcherToolObservation(
            tool_name=self.name,
            arguments=arguments.model_dump(mode="json"),
            succeeded=succeeded,
            summary=f"浏览状态 {result.status.value}，保存 {len(result.artifact_ids)} 个制品",
            payload={
                "bundle": bundle.model_dump(mode="json"),
                "browser_result": result.model_dump(mode="json"),
            },
            error=(None if succeeded else "browser acquisition failed"),
            elapsed_ms=int((time.monotonic() - started) * 1000),
        )


def _safe_error(exc: Exception) -> str:
    return f"{type(exc).__name__}: {redact_web_error(exc)}"[:1000]


def _json_arguments(arguments: Any) -> dict[str, Any]:
    if not isinstance(arguments, dict):
        return {"invalid_arguments_type": type(arguments).__name__}
    return {
        str(key): value
        for key, value in arguments.items()
        if value is None or isinstance(value, (str, int, float, bool, list, dict))
    }


def _enforce_sandbox_arguments(
    tool_name: str, arguments: StrictModel, context: ResearchExecutionContext
) -> None:
    payload = arguments.model_dump(mode="python")
    forbidden = {
        "paper_id", "subject_paper_id", "run_id", "task_id", "novelty_point_id",
        "api_key", "authorization", "cookie", "path", "url",
    }
    if forbidden & {key.casefold() for key in payload}:
        raise PermissionError("tool arguments contain sandbox-controlled identity, credential, URL, or path fields")
    policy = context.sandbox_policy
    if tool_name == "structured_source_retrieval":
        source_id = str(payload.get("source_id", "")).lower()
        if not source_id or (
            policy.allowed_source_ids and source_id not in policy.allowed_source_ids
        ):
            raise PermissionError(f"source {source_id!r} is not allowed by sandbox policy")
    if tool_name == "web_search" and payload.get("route_id"):
        route_id = str(payload["route_id"])
        if route_id not in policy.allowed_web_routes:
            raise PermissionError(f"web route {route_id!r} is not allowed by sandbox policy")
