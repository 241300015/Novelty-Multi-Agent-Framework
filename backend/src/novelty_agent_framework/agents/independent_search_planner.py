"""One model call for an initial or follow-up literature search plan."""

from __future__ import annotations

import json
from dataclasses import replace
from pathlib import Path

from backend.env import ChatMessage, PromptLibrary

from ..core.failure_classification import model_failure_code, output_failure_code
from ..core.harness_status import active_status
from ..core.runtime_artifacts import current_runtime_artifacts
from ..schemas import NoveltyPoint, ResearchTask, SearchPlan
from ..schemas.domain import INDEPENDENT_ROUTE_LEVELS
from ..schemas.search_routes import FB4RouteDraftSet, RouteDraftSet
from .search_planner import SearchPlannerAgent, SearchPlannerExhaustedError


class IndependentSearchPlannerAgent(SearchPlannerAgent):
    strategy_mode = "independent_routes"
    draft_schema = RouteDraftSet
    concept_group_instruction = "Use one or two concept groups per route."

    def _ordered_route_schema(self):
        """Constrain the three wire slots to the same levels used by bind()."""
        schema = self.draft_schema.model_json_schema()
        route_ref = schema["properties"]["routes"]["items"]["$ref"]
        route = schema["$defs"][route_ref.split("/")[-1]]
        del route["properties"]["level"]
        route["required"].remove("level")
        return {"type": "object", "additionalProperties": False,
                "properties": {level: route for level in INDEPENDENT_ROUTE_LEVELS},
                "required": list(INDEPENDENT_ROUTE_LEVELS)}

    @staticmethod
    def _bind_slots(data):
        if not isinstance(data, dict) or set(data) != set(INDEPENDENT_ROUTE_LEVELS):
            raise ValueError("Provide exactly one route per semantic level")
        if any(not isinstance(row, dict) or "level" in row for row in data.values()):
            raise ValueError("Route identity must be supplied only by the slot")
        return {"routes": [{"level": level, **data[level]} for level in INDEPENDENT_ROUTE_LEVELS]}

    async def _plan(
        self, point: NoveltyPoint, task: ResearchTask, *, use_async_client: bool,
    ) -> SearchPlan:
        if task.novelty_point_id != point.point_id:
            raise ValueError("ResearchTask.novelty_point_id must match NoveltyPoint.point_id")

        runtime = current_runtime_artifacts()

        def record(step, payload):
            if runtime is not None:
                runtime.record_planner_event({
                    "point_id": point.point_id, "task_id": task.task_id,
                    "task_attempt": task.attempt, "attempt": 1,
                    "strategy_mode": self.strategy_mode, "step": step, "payload": payload,
                })

        payload = _route_input(point, task)
        prompts = self._prompts or PromptLibrary(Path(__file__).parents[1] / "prompts")
        record("prepared_input", payload)
        phase = "model_call"
        try:
            client = self._client()
            options = self._call_options("")
            profile = getattr(client, "profile", None)
            structured = ("json_schema" in getattr(profile, "supported_params", ())
                          and (options.response_format or {}).get("type") in {None, "json_object"})
            schema = self._ordered_route_schema() if structured else self.draft_schema.model_json_schema()
            rendered = prompts.render(
                self.prompt_name,
                payload=json.dumps(payload, ensure_ascii=False),
                schema=json.dumps(schema, ensure_ascii=False),
            )
            slot = "{concept_group_instruction}"
            system = rendered.system.replace(slot, self.concept_group_instruction)
            if self.strategy_mode == "fb4" and slot not in rendered.system:
                system = f"{system}\n{self.concept_group_instruction}"
            messages = [ChatMessage(role="system", content=system),
                        ChatMessage(role="user", content=rendered.user)]
            if structured:
                options = replace(options, response_format={
                    "type": "json_schema",
                    "json_schema": {"name": self.draft_schema.__name__, "strict": True,
                                    "schema": schema},
                })
            response = (await client.acomplete(messages, options=options) if use_async_client
                        else client.complete(messages, options=options))
            phase = "draft_validation"
            data = self._parse_model_response(response)
            record("parsed_model_json", data)
            if structured:
                data = self._bind_slots(data)
            plan = self.draft_schema.model_validate(data).bind(task)
        except Exception as exc:
            code = (model_failure_code(exc) if phase == "model_call" else output_failure_code(exc))
            status = active_status("planner")
            if status is not None:
                status.failure(code.value)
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


class FB4SearchPlannerAgent(IndependentSearchPlannerAgent):
    strategy_mode = "fb4"
    draft_schema = FB4RouteDraftSet
    concept_group_instruction = (
        "Use one to three concept groups per route. For three groups, place the two groups "
        "that form a meaningful broader query first and the narrowing group third. "
        "The third group is queried only if the broader query succeeds and returns candidates."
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
            fields(search, "source_id", "query", "status", "candidate_count")
            for search in records(attempt.get("searches"))
        ]
        attempts.append(previous)
    return {
        **fields(context, "legacy_raw_context"),
        "decision": fields(context.get("decision"), "action", "reason", "review_reason",
                           "trigger_codes", "missing_feature_ids", "missing_aspects", "suggested_focus"),
        "previous_attempts": attempts,
        "count_gaps": [fields(gap, "required_card_count", "valid_card_count")
                       for gap in records(context.get("count_gaps"))],
    }
