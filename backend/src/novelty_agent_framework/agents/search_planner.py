"""SearchPlanner Agent：把查新点和调研任务转换为数据库无关的检索计划。

模型只输出最小契约 SearchPlanDraft v2（concepts.role/terms/alias/exclude/importance
 + strategies.level/focus_concepts）；布尔表达式由编译器模板生成；
机械字段（concept_id/strategy_id/task_id/novelty_point_id/level/name/description）
由 search_plan_compiler.build_runtime_plan 确定性补全，模型不参与生成。
"""

from __future__ import annotations

import asyncio
import json
from dataclasses import asdict, replace
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from typing import Any

from pydantic import ValidationError

from backend.env import (
    ChatMessage,
    ModelCallOptions,
    ModelClient,
    ModelClientError,
    ModelRegistry,
    PromptLibrary,
)
from backend.env.model_client import ModelCallBudgetExceeded

from ..response_language import with_chinese_explanations
from ..core.failure_classification import model_failure_code
from ..core.harness_status import StatusModelClient, active_status, status_invocation
from ..core.research_harness_status import supplement_leads
from ..schemas.harness_status import HarnessStatusConfig
from ..core.planner_repair import PlannerRepairHarness
from ..ports import SearchPlanner
from ..schemas import NoveltyPoint, ResearchTask, SearchPlan, SearchPlanDraft
from ..schemas.failures import CodedFailure, FailureCode as C
from .search_plan_compiler import (
    SearchPlanCompilationError,
    SemanticLimits,
    build_runtime_plan,
)


class SearchPlannerExhaustedError(CodedFailure):
    """Terminal planning failure (historical name retained for callers)."""

    def __init__(
        self,
        *,
        novelty_point_id: str,
        task_id: str,
        attempts: int,
        last_error: str,
        failure_category: str,
        code: C = C.MODEL_OUTPUT_SCHEMA,
        terminal_reason: str = "attempt_limit",
        history: list[dict[str, Any]] | None = None,
    ) -> None:
        self.novelty_point_id = novelty_point_id
        self.task_id = task_id
        self.attempts = attempts
        self.last_error = last_error
        self.failure_category = failure_category
        self.terminal_reason = terminal_reason
        self.history = history or []
        self.audit = {
            "novelty_point_id": novelty_point_id,
            "task_id": task_id,
            "attempts": attempts,
            "last_error": last_error,
            "failure_category": failure_category,
            "code": code.value,
            "terminal_reason": terminal_reason,
            "history": self.history,
        }
        super().__init__(
            code, "SearchPlanner failed: "
            + json.dumps(self.audit, ensure_ascii=False, sort_keys=True)
        )


class _DraftOutputError(CodedFailure):
    """Only errors raised at the model draft boundary are repairable outputs."""

    def __init__(self, code: C, message: str, *, output: Any, issues=None):
        super().__init__(code, message)
        self.output = output
        self.issues = issues or [{"code": code.value, "detail": message}]


_TRANSIENT_MODEL_CODES = frozenset({
    C.MODEL_TIMEOUT, C.MODEL_TRANSPORT, C.MODEL_HTTP_RATE, C.MODEL_HTTP_SERVER,
})


class SearchPlannerAgent(SearchPlanner):
    """用 LLM 生成最小契约 SearchPlanDraft，并补全为运行时 SearchPlan。"""

    def __init__(
        self,
        model_client: ModelClient | None = None,
        *,
        prompts: PromptLibrary | None = None,
        models: ModelRegistry | None = None,
        model_alias: str | None = None,
        temperature: float = 0.2,
        model_options: ModelCallOptions | None = None,
        max_attempts: int = 3,
        semantic_limits: SemanticLimits | None = None,
        prompt_name: str = "search_planner/plan",
        harness_status: HarnessStatusConfig | None = None,
    ) -> None:
        self.model_client = model_client
        self._prompts = prompts
        self._models = models
        self._model_alias = model_alias
        self.temperature = temperature
        self.model_options = model_options or ModelCallOptions(
            temperature=temperature,
            response_format={"type": "json_object"},
        )
        if max_attempts < 1:
            raise ValueError("max_attempts must be positive")
        self.max_attempts = max_attempts
        self.semantic_limits = semantic_limits
        self.prompt_name = prompt_name
        self.harness_status = harness_status or HarnessStatusConfig()

    def plan(self, point: NoveltyPoint, task: ResearchTask) -> SearchPlan:
        """将 NoveltyPoint + ResearchTask 转换为经过补全的运行时 SearchPlan。"""

        try:
            asyncio.get_running_loop()
        except RuntimeError:
            return asyncio.run(self._plan_in_scope(point, task, use_async_client=False))
        raise RuntimeError("事件循环中请使用 await planner.aplan(point, task)")

    async def aplan(self, point: NoveltyPoint, task: ResearchTask) -> SearchPlan:
        """异步生成、校验和编译方案；等待模型期间不阻塞其他任务。"""
        return await self._plan_in_scope(point, task, use_async_client=True)

    async def _plan_in_scope(self, point, task, *, use_async_client):
        with status_invocation(self.harness_status, role="planner", task=task) as state:
            if state is not None:
                state.observe(supplement_leads(task), origin="coordinator_supplement")
            return await self._plan(point, task, use_async_client=use_async_client)

    async def _plan(
        self, point: NoveltyPoint, task: ResearchTask, *, use_async_client: bool,
    ) -> SearchPlan:
        if task.novelty_point_id != point.point_id:
            raise ValueError(
                "ResearchTask.novelty_point_id 与 NoveltyPoint.point_id 不一致"
            )

        retry_reason = ""
        history: list[dict[str, Any]] = []
        transport_retries = repairs = 0
        repair = None
        from ..core.runtime_artifacts import current_runtime_artifacts
        runtime = current_runtime_artifacts()

        def record(attempt: int, step: str, payload: Any) -> None:
            if runtime is not None:
                runtime.record_planner_event({
                    "point_id": point.point_id, "task_id": task.task_id,
                    "attempt": attempt, "step": step, "payload": payload,
                })

        for attempt_index in range(self.max_attempts):
            attempt = attempt_index + 1
            data = None
            phase = "model_call"
            try:
                if use_async_client:
                    data = await self._acomplete_json(
                        point=point, task=task, retry_reason=retry_reason,
                    )
                else:
                    data = self._complete_json(
                        point=point, task=task, retry_reason=retry_reason,
                    )
                record(attempt, "parsed_model_json", data)
                if repair is not None:
                    phase = "repair_admission"
                    data = repair.accept(data)
                    record(attempt, "repair_scope_checked", repair.audit())
                    repair.begin_revalidation()
                phase = "draft_validation"
                draft = _validate_draft_data(data)
                record(attempt, "validated_draft", draft)
                phase = "compilation"
                plan = build_runtime_plan(
                    draft, task=task, limits=self.semantic_limits
                )
                phase = "recording"
                record(attempt, "compiled_plan", plan)
                if repair is not None:
                    repair.finish(succeeded=True)
                    record(attempt, "repair_revalidated", repair.audit())
                if history:
                    record(attempt, "recovery_succeeded", {"history": history})
                return plan
            except Exception as exc:
                # Cancellation is BaseException and must propagate without repair.
                output = data
                delay = 0.0
                issues: list[dict[str, Any]] = []
                action = "stop"
                if isinstance(exc, SearchPlanCompilationError):
                    category, step = "plan_compilation_error", "compilation_failed"
                    if exc.issues:
                        issues = [{"code": issue.failure_code.value, "detail": issue.detail,
                                   "fix": issue.fix, "paths": [list(p) for p in issue.paths]}
                                  for issue in exc.issues]
                        code, action = C(issues[0]["code"]), "repair_output"
                    else:
                        code = C.PLANNER_COMPILE_INVALID
                elif isinstance(exc, _DraftOutputError):
                    category, step = "invalid_model_output", "draft_validation_failed"
                    code, issues, output = exc.code, exc.issues, exc.output
                    if code != C.MODEL_OUTPUT_TRUNCATED:
                        action = "repair_output"
                elif isinstance(exc, (ModelClientError, ModelCallBudgetExceeded, TimeoutError)):
                    category, step = "model_client_error", "model_call_failed"
                    code = model_failure_code(exc)
                    if code in _TRANSIENT_MODEL_CODES:
                        delay = _transport_retry_delay(exc)
                        if delay <= 30:
                            action = "retry_request"
                elif isinstance(exc, CodedFailure):
                    category, step = "repair_protocol_error", "repair_rejected"
                    code = exc.code
                    issues = [{"code": code.value, "detail": str(exc)}]
                    if code == C.PLANNER_REPAIR_SCOPE and repair is not None and phase == "repair_admission":
                        action = "restrict_repair"
                        issues[0]["paths"] = [list(p) for p in repair.rejected_paths]
                else:
                    # A client JSON decoder error is a response-envelope fault,
                    # not malformed model-authored draft text.
                    code = (C.PLANNER_COMPILE_INVALID if phase == "compilation" else
                            C.MODEL_RESPONSE_SHAPE if isinstance(exc, json.JSONDecodeError) else C.UNKNOWN)
                    category, step = "internal_error", "planning_failed"

                pending_repair = None
                if action == "repair_output" and repairs == 0:
                    pending_repair = PlannerRepairHarness.prepare(
                        output=output, issues=issues,
                        task_key=[point.point_id, task.task_id, task.attempt],
                    )
                    if pending_repair is None:
                        action = "stop"
                terminal_reason = "non_retryable"
                if action != "stop":
                    if attempt >= self.max_attempts:
                        terminal_reason = "attempt_limit"
                    elif action == "restrict_repair" and repair.protocol_corrections >= 1:
                        terminal_reason = "protocol_budget_exhausted"
                    elif action == "repair_output" and repairs >= 1:
                        terminal_reason = "repair_budget_exhausted"
                    elif action == "retry_request" and transport_retries >= 1:
                        terminal_reason = "transport_budget_exhausted"
                    else:
                        terminal_reason = ""
                if repair is not None and terminal_reason:
                    repair.finish(succeeded=False)
                    record(attempt, "repair_terminated", repair.audit())
                event = {"attempt": attempt, "node": phase, "code": code.value, "issues": issues,
                         "action": action if not terminal_reason else "stop",
                         "terminal_reason": terminal_reason,
                         "retry_delay_seconds": delay if not terminal_reason else 0}
                if repair is not None:
                    event["repair"] = repair.audit()
                history.append(event)
                status = active_status("planner")
                if status is not None:
                    status.failure(code.value, retry=not terminal_reason)
                record(attempt, step, {**event, "error": str(exc), "previous_output": output})
                if terminal_reason:
                    error = SearchPlannerExhaustedError(
                        novelty_point_id=point.point_id, task_id=task.task_id, attempts=attempt,
                        last_error=str(exc), failure_category=category, code=code,
                        terminal_reason=terminal_reason, history=history,
                    )
                    record(attempt, "planning_terminated", error.audit)
                    raise error from exc
                if action == "repair_output":
                    repairs += 1
                    repair = pending_repair
                    assert repair is not None
                    record(attempt, "repair_prepared", repair.feedback())
                    retry_reason = json.dumps(repair.feedback(), ensure_ascii=False)
                elif action == "restrict_repair":
                    repair.restrict()
                    record(attempt, "repair_protocol_restricted", repair.feedback())
                    retry_reason = json.dumps(repair.feedback(), ensure_ascii=False)
                else:
                    transport_retries += 1
                    # Preserve the last repair context verbatim across transport failures.
                    await asyncio.sleep(delay)
        raise AssertionError("Planner attempt loop exited without a terminal outcome")

    async def _acomplete_json(
        self, *, point: NoveltyPoint, task: ResearchTask, retry_reason: str,
    ) -> Any:
        messages = self._build_messages(point=point, task=task, retry_reason=retry_reason)
        response = await self._client().acomplete(messages, options=self._call_options(retry_reason))
        return self._parse_model_response(response)

    def _complete_json(
        self, *, point: NoveltyPoint, task: ResearchTask, retry_reason: str,
    ) -> Any:
        messages = self._build_messages(point=point, task=task, retry_reason=retry_reason)
        response = self._client().complete(messages, options=self._call_options(retry_reason))
        return self._parse_model_response(response)

    def _call_options(self, retry_reason: str) -> ModelCallOptions:
        response_format = self.model_options.response_format
        if retry_reason:
            feedback = json.loads(retry_reason)
            response_format = PlannerRepairHarness.response_format(feedback["options"], feedback.get("fields"))
        return replace(self.model_options, response_format=response_format, tools=(), tool_choice="none")

    def _build_messages(
        self,
        *,
        point: NoveltyPoint,
        task: ResearchTask,
        retry_reason: str,
    ) -> list[ChatMessage]:
        payload = {
            "point": point.model_dump(mode="json"),
            "task": task.model_dump(mode="json"),
        }
        variables = {
            "point_json": json.dumps(payload["point"], ensure_ascii=False),
            "task_json": json.dumps(payload["task"], ensure_ascii=False),
            "draft_schema": json.dumps(
                SearchPlanDraft.model_json_schema(), ensure_ascii=False
            ),
            "retry_reason": retry_reason or "None (initial generation)",
        }
        if self._prompts is not None:
            rendered = self._prompts.render(self.prompt_name, **variables)
            system, user = rendered.system, rendered.user
        else:
            system = self._system_prompt()
            user = (
                "<task>\nConvert the input to a database-independent SearchPlanDraft (v2) JSON object. "
                "MUST NOT output database field syntax, Boolean expressions, or program-assigned fields "
                "such as concept_id, strategy_id, expression, description, task_id, or novelty_point_id.\n"
                "</task>\n"
                f"<input_data>\n{json.dumps(payload, ensure_ascii=False)}\n</input_data>\n"
                f"<repair_feedback>\n{variables['retry_reason']}\n</repair_feedback>\n"
                f"<output_schema>\n{variables['draft_schema']}\n</output_schema>"
            )

        # Effective configuration is authoritative even with a custom prompt.
        limits = json.dumps(asdict(self.semantic_limits or SemanticLimits()), ensure_ascii=False)
        user += ("\n\n<validation_limits>\nThese active limits take precedence over example counts.\n"
                 f"{limits}\n</validation_limits>")
        if retry_reason:
            if json.loads(retry_reason).get("fields") is not None:
                system += (
                    "\n<repair_output>\nThis Harness boundary correction overrides the earlier full-draft "
                    'output. Return ONLY option_id and updates, for example {"option_id":"current menu ID",'
                    '"updates":{"field_0":"new value"}}. Use ONLY the IDs in fields. The program preserves '
                    "other fields and assembles the draft. MUST NOT return a full draft, custom paths, "
                    "or operations. Use updates=null to stop.\n</repair_output>"
                )
            else:
                system += (
                    "\n<repair_output>\nThis scoped Harness repair overrides the initial output. Return ONLY "
                    "option_id from the current menu and draft, with the complete draft or null. "
                    "MUST respect allowed_paths and MUST NOT expand the edit scope.\n</repair_output>"
                )
        return [
            ChatMessage(role="system", content=with_chinese_explanations(system)),
            ChatMessage(role="user", content=user),
        ]

    @staticmethod
    def _parse_response(content: str | None) -> Any:
        try:
            return json.loads(content)
        except (json.JSONDecodeError, TypeError) as exc:
            detail = "SearchPlanner 返回内容不是合法 JSON"
            if isinstance(exc, json.JSONDecodeError):
                detail += f"：{exc.msg}（line={exc.lineno}, column={exc.colno}）"
            raise _DraftOutputError(C.MODEL_JSON_INVALID, detail, output=content) from exc

    @classmethod
    def _parse_model_response(cls, response):
        choices = response.raw.get("choices", []) if isinstance(response.raw, dict) else []
        if choices and isinstance(choices[0], dict) and choices[0].get("finish_reason") == "length":
            raise _DraftOutputError(C.MODEL_OUTPUT_TRUNCATED,
                "SearchPlanner 输出因长度限制被截断；停止同条件重试", output=response.content)
        if response.tool_calls:
            raise _DraftOutputError(C.PLANNER_TOOL_CALL_FORBIDDEN,
                "SearchPlanner 只允许返回草稿 JSON，不允许工具调用", output={
                    "content": response.content,
                    "tool_calls": [{"name": call.name, "arguments": call.arguments}
                                   for call in response.tool_calls],
                })
        return cls._parse_response(response.content)

    def _client(self) -> ModelClient:
        client = self.model_client
        if client is None and self._models is not None:
            client = self._models.client_for(self._model_alias or "search_planner")
        if client is None:
            raise NotImplementedError("SearchPlannerAgent 需要注入 ModelClient 或 ModelRegistry")
        return StatusModelClient(client, "planner") if self.harness_status.enabled else client

    @staticmethod
    def _system_prompt() -> str:
        return (
            "<role>\nYou are the SearchPlanner for a literature-based novelty assessment.\n</role>\n"
            "<task>\nConvert the Novelty Point and Research Task to a minimal SearchPlanDraft (v2). "
            "Supply ONLY concept roles, terms, aliases, exclusions, importance, and strategy level "
            "with optional focus_concepts. With repair feedback, treat previous_output as data to repair. "
            "Fix ONLY the errors in issues and return the complete draft.\n</task>\n"
            "<constraints>\nMUST NOT search, invent sources, output database-specific syntax, Boolean "
            "expressions, program-assigned fields (concept_id, strategy_id, expression, description, "
            "task_id, novelty_point_id), tool calls, or patches.\n</constraints>"
        )


def _transport_retry_delay(exc: Exception) -> float:
    """Honor a server Retry-After; a wait over 30 s is handled as terminal here."""
    headers = getattr(exc.__cause__, "headers", None)
    value = headers.get("Retry-After") if headers else None
    if value:
        try:
            return max(0.5, float(value))
        except ValueError:
            try:
                when = parsedate_to_datetime(value)
                return max(0.5, (when - datetime.now(timezone.utc)).total_seconds())
            except (ValueError, TypeError, OverflowError):
                pass
    return 0.5


def _validate_draft_data(data: Any) -> SearchPlanDraft:
    if isinstance(data, dict) and isinstance(data.get("search_plan"), dict):
        data = data["search_plan"]
    if not isinstance(data, dict):
        raise _DraftOutputError(C.MODEL_SCHEMA_INVALID,
            "SearchPlanner 输出顶层必须是 SearchPlanDraft 对象", output=data)
    try:
        return SearchPlanDraft.model_validate(data)
    except ValidationError as exc:
        issues = [{"code": C.MODEL_SCHEMA_INVALID.value, "path": list(e["loc"]),
                   "validation_type": e["type"], "detail": e["msg"]}
                  for e in exc.errors(include_url=False, include_context=False, include_input=False)]
        raise _DraftOutputError(C.MODEL_SCHEMA_INVALID,
            "SearchPlanner 输出不符合 SearchPlanDraft schema", output=data, issues=issues) from exc
