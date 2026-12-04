"""One model call for an initial or follow-up literature search plan."""

from __future__ import annotations

from contextlib import nullcontext
from dataclasses import replace
import json
from pathlib import Path

from backend.env import ChatMessage, PromptLibrary
from backend.env.chat_history import ChatHistory, HandoffRequired

from ..core.failure_classification import model_failure_code, output_failure_code
from ..core.runtime_artifacts import current_runtime_artifacts
from ..schemas import NoveltyPoint, ResearchTask, SearchPlan
from ..schemas.failures import FailureCode as C
from ..schemas.search_routes import FB4RouteDraftSet, RouteDraftSet, validate_fb4_plan
from .search_planner import SearchPlannerAgent, SearchPlannerExhaustedError


class IndependentSearchPlannerAgent(SearchPlannerAgent):
    def __init__(self, *args, execution_mode="legacy", standard=None, **kwargs):
        super().__init__(*args, **kwargs)
        if execution_mode not in {"legacy", "standard"}:
            raise ValueError("unknown Planner execution mode")
        self.execution_mode = execution_mode
        self.standard = standard

    async def _plan(
        self, point: NoveltyPoint, task: ResearchTask, *, use_async_client: bool,
    ) -> SearchPlan:
        if task.novelty_point_id != point.point_id:
            raise ValueError("ResearchTask.novelty_point_id must match NoveltyPoint.point_id")

        if self.execution_mode == "standard":
            from ..core.standard_single import invocation
            with invocation(point_id=point.point_id, task_id=task.task_id, attempt=task.attempt):
                return await self._routes(point, task, use_async_client)
        return await self._routes(point, task, use_async_client)

    async def _routes(self, point, task, use_async_client):
        runtime = current_runtime_artifacts()

        def record(step, payload):
            if runtime is not None:
                runtime.record_planner_event({
                    "point_id": point.point_id, "task_id": task.task_id,
                    "task_attempt": task.attempt, "attempt": 1,
                    "strategy_mode": "independent_routes", "step": step, "payload": payload,
                })

        payload = _route_input(point, task)
        if self.execution_mode == "standard":
            rendered = _standard_routes(self._prompts, task, payload)
        else:
            prompts = self._prompts or PromptLibrary(Path(__file__).parents[1] / "prompts")
            rendered = prompts.render(
                self.prompt_name,
                payload=json.dumps(payload, ensure_ascii=False),
                schema=json.dumps(RouteDraftSet.model_json_schema(), ensure_ascii=False),
            )
        messages = [ChatMessage(role="system", content=rendered.system),
                    ChatMessage(role="user", content=rendered.user)]
        record("prepared_input", payload)
        phase = "model_call"
        try:
            client = self._client()
            options = self._call_options("")
            history = ChatHistory() if self.execution_mode == "standard" else None
            if history:
                options = replace(options, tool_choice=None, standard_admission=True)
            with (history.activate() if history else nullcontext()):
                response = (await client.acomplete(messages, options=options) if use_async_client
                            else client.complete(messages, options=options))
            phase = "draft_validation"
            if history:
                from ..core.standard_single import bind_response
                bind_response(history, response, forbidden=C.PLANNER_TOOL_CALL_FORBIDDEN)
            data = self._parse_model_response(response)
            record("parsed_model_json", data)
            contract = FB4RouteDraftSet if history is not None else RouteDraftSet
            plan = contract.model_validate(data).bind(task)
            if plan.route_policy == "fb4":
                record("route_policy", {
                    "policy": plan.route_policy,
                    "ordered_groups": {k: list(v) for k, v in validate_fb4_plan(plan).items()},
                    "third_group_requires_pair_hit": True,
                })
        except HandoffRequired:
            raise
        except Exception as exc:
            code = (model_failure_code(exc) if phase == "model_call" else output_failure_code(exc))
            event = {"attempt": 1, "node": phase, "code": code.value, "action": "stop",
                     "terminal_reason": "single_call", "issues": [{"detail": str(exc)}]}
            error = SearchPlannerExhaustedError(
                novelty_point_id=point.point_id, task_id=task.task_id, attempts=1,
                last_error=str(exc), failure_category=phase, code=code,
                terminal_reason="single_call", history=[event],
            )
            record("planning_terminated", error.audit)
            raise error from exc
        record("compiled_plan", plan)
        return plan


def _standard_routes(prompts, task, payload):
    from ..core.standard_prompts import Source, freeze_standard_prompt, prompt_root

    prompt = freeze_standard_prompt("planner_routes", None, FB4RouteDraftSet, root=prompt_root(prompts))
    scope = {"point_id": task.novelty_point_id, "task_id": task.task_id, "attempt": task.attempt,
             "task_type": task.task_type, "language": task.language}
    history = []
    if "follow_up" in payload:
        history.append(Source(json.dumps(payload["follow_up"], ensure_ascii=False),
                              "coordinator", "follow_up", via=("supplement_context",)))
    return prompt.render(
        objective=Source("为本任务生成三条独立检索路线。", "workflow", "goal", "runtime"),
        scope=Source(json.dumps(scope, ensure_ascii=False), "workflow", "task", "runtime"),
        constraints=[
            Source(
                "For all three routes, write concepts, purpose and verify_on_read entirely in English. "
                "Translate the input. No Chinese characters in these fields."
                if task.language == "en" else "三条路线的检索词、目的和阅读核对项均用中文。",
                "workflow", "route_language", "runtime",
            ),
            Source(
                "Check all 3 routes. Each concepts array has 1 to 3 ordered groups. "
                "Each group has 1 to 3 interchangeable phrases. For FB4, choose a useful first pair. "
                "Only a successful search with hits for that pair triggers a second search with all 3 groups. "
                "Put any further conditions in verify_on_read."
                if task.language == "en" else
                "逐条检查三条路线。每条 concepts 含 1 至 3 个有序组，每组含 1 至 3 个可替换短语。"
                "三组时按 FB4 先检索前两组，成功且有命中才追加三组检索。更多条件写入 verify_on_read。",
                "workflow", "route_limits", "runtime",
            ),
        ],
        plan=Source(task.description, "coordinator", task.task_id, "proposal"),
        materials=[Source(json.dumps(payload["novelty_point"], ensure_ascii=False),
                          "point_extractor", task.novelty_point_id), *history],
    )


def _route_input(point: NoveltyPoint, task: ResearchTask) -> dict:
    claim, features = point.claim, point.technical_features
    if task.language == "en":
        claim = point.claim_en or claim
        if len(point.technical_features_en) == len(features):
            features = point.technical_features_en
    payload = {
        "novelty_point": {"claim": claim, "technical_features": features},
        "task": {"language": task.language, "description": task.description,
                 "task_type": task.task_type},
    }
    if task.supplement_context:
        payload["follow_up"] = _follow_up_facts(task.supplement_context)
    return payload


def _follow_up_facts(context: dict) -> dict:
    """Give the planner search outcomes and evidence gaps from Coordinator."""
    def fields(value, *keys):
        if not isinstance(value, dict):
            return {}
        return {key: value[key] for key in keys if key in value}

    def records(value):
        return [item for item in value if isinstance(item, dict)] if isinstance(value, list) else []

    attempts = []
    for attempt in records(context.get("previous_attempts")):
        previous = fields(attempt, "task_type", "language", "description", "status", "attempt",
                          "produced_card_count", "failure_codes")
        previous["searches"] = [
            fields(search, "source_id", "query", "status", "candidate_count", "observed_hit_count")
            for search in records(attempt.get("searches"))
        ]
        report = attempt.get("researcher_self_report")
        if isinstance(report, dict):
            previous["researcher_self_report"] = {
                "authority": "researcher_self_report_only",
                **fields(report, "scope_note", "open_questions", "no_evidence_reason"),
                "withdraw": [fields(w, "receipt_id", "reason") for w in records(report.get("withdraw"))],
            }
        attempts.append(previous)
    return {
        **fields(context, "legacy_raw_context"),
        "decision": fields(context.get("decision"), "action", "reason", "review_reason",
                           "trigger_codes", "missing_feature_ids", "missing_aspects", "suggested_focus"),
        "previous_attempts": attempts,
        "count_gaps": [fields(gap, "required_card_count", "valid_card_count")
                       for gap in records(context.get("count_gaps"))],
    }
