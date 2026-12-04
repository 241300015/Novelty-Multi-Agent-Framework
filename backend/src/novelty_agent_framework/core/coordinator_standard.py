"""Standard Coordinator inputs retain provenance through reading and report handoff."""
from __future__ import annotations

import asyncio
from dataclasses import replace
import json

from backend.env import ChatMessage, ModelCallOptions

from ..schemas import ReportNarrativeDraft
from ..schemas.failures import FailureCode as C, FailureScope, make_failure
from ..tools.researcher_registry import ResearcherToolRegistry
from .coordinator_harness import CoordinatorPlanningError, TriggerPlanningHarness, _AsyncClient
from .coordinator_policy import DEFAULT_MATERIAL_READ_CHARS, DEFAULT_MATERIAL_READS, work_spec
from .coordinator_standard_binding import StandardSupplementDraft, SupplementVerifier
from .coordinator_standard_reader import StandardCoordinatorReader, authorize_read, verify_read
from .runtime_artifacts import provider_request_budget_task
from .standard_loop import LoopLimits, run_standard
from .standard_status import StatusBar
from .standard_single import invocation
from .standard_prompts import Source, freeze_standard_prompt, prompt_root


def _source(value, origin, source_id, trust="external"):
    return Source(json.dumps(value, ensure_ascii=False), origin, source_id, trust)


def render_report(prompts, payload, *, single_point=False):
    frozen = freeze_standard_prompt(
        "coordinator_synthesize", None, ReportNarrativeDraft, root=prompt_root(prompts)
    )
    return frozen.render(
        objective=Source(
            "本次只撰写所列一个查新点的叙述。结论、证据与限制只适用于该点。"
            "保留条件、反证、未知和时间限制。拒绝记录来自全篇，只有明确属于本点的才能归于本点。"
            "不得推断其他点或全篇的覆盖情况。"
            if single_point else "按点级审核结果撰写报告叙述。", "workflow", "goal", "runtime"),
        scope=_source([p["point_id"] for p in payload["brief"]["novelty_points"]],
                      "workflow", "point_ids", "runtime"),
        constraints=[
            _source(payload["insufficient_final_evidence_points"], "workflow", "count_gaps", "runtime"),
            _source(payload["rejected_evidence"], "validator", "rejections"),
        ],
        plan=_source(payload["brief"], "coordinator", "brief", "proposal"),
        materials=[
            _source(payload["paper"], "paper", "metadata"),
            _source(payload["novelty_reviews"], "reviewer", "adopted_reviews"),
            _source(payload["evidence"], "validator", "adopted_cards"),
        ],
    )


def _render_supplement(frozen, request, guidance, limits):
    payload = request.model_dump(mode="json")
    materials = [{k: v for k, v in ref.items() if k not in {"path", "json_pointer"} and v is not None}
                 for ref in payload["material_index"]]
    return frozen.render(
        objective=Source("仅针对本次授权的缺口制定补检计划。", "workflow", "goal", "runtime"),
        scope=_source({
            "trigger_code": guidance["trigger_code"], "point_ids": guidance["point_ids"],
            "paper_id": request.paper.paper_id, "attempt": request.attempt,
            "research_languages": request.research_languages, **guidance["specification"],
        }, "workflow", "authorization", "runtime"),
        constraints=[
            _source({"max_turns": limits.max_turns,
                     "max_reads": min(limits.max_tool_calls,
                                      limits.per_tool_limits.get("reader", limits.max_tool_calls)),
                     "max_read_chars": limits.max_read_chars}, "workflow", "limits", "runtime"),
            _source(materials, "workflow", "material_index", "runtime"),
        ],
        plan=[
            _source(payload["recovery_decisions"], "recovery", "trigger_facts"),
            _source(payload["insufficient_final_evidence_points"], "workflow", "count_gaps"),
        ],
        materials=[
            _source(payload["paper"], "paper", "metadata"),
            _source(payload["brief"], "coordinator", "brief"),
            _source(payload["existing_evidence"], "validator", "cards"),
            _source(payload["research_history"], "researcher", "attempts"),
        ],
    )


def _failure_code(reason):
    try:
        return C(reason)
    except ValueError:
        return {
            "model_call_budget_exhausted": C.MODEL_CALL_BUDGET,
            "invalid_native_envelope": C.MODEL_RESPONSE_SHAPE,
            "deadline_exhausted": C.MODEL_TIMEOUT,
        }.get(reason, C.UNKNOWN)


def _audit_tools(result):
    """Keep replay locations and costs here. Text remains in the indexed material."""
    request = result.state.scope
    code, _ = work_spec(request)
    trace, failures = [], []
    for row in result.state.records:
        view = row.view
        data = view["data"] or {}
        error = view["error"]
        trace.append({
            "kind": "tool", "call_id": row.call.id, "request_id": row.request_id,
            "tool": row.call.name, "arguments": row.arguments, "status": view["status"],
            "error": error, "cost": view["cost"], "dispatched": row.dispatched,
            "read_result": {k: v for k, v in data.items() if k not in {"text", "next_ref"}},
        })
        if error:
            failures.append(make_failure(
                _failure_code(error["code"]),
                scope=FailureScope(node="coordinator.reader", paper_id=request.paper.paper_id,
                                   run_id=request.run_id, attempt=request.attempt),
                message="Coordinator 未获得本次请求的有效读取结果。",
                occurrence_id=f"{code}:{row.call.id}",
            ))
    return trace, failures


class StandardCoordinatorHarness(TriggerPlanningHarness):
    def __init__(self, client, *, prompts, output_root, config=None, standard=None):
        from ..config.agent_modes import StandardOptions

        self.standard = StandardOptions.model_validate(standard or {})
        if self.standard.todos_enabled:
            raise ValueError("Coordinator supplement permits only its scoped reader")
        self.client = _AsyncClient(client)
        self.prompts = prompts
        self.output_root = output_root
        self.limits = (LoopLimits(max_turns=DEFAULT_MATERIAL_READS + 2,
                                  max_tool_calls=DEFAULT_MATERIAL_READS,
                                  max_read_chars=DEFAULT_MATERIAL_READ_CHARS)
                       if config is None else LoopLimits(
                           max_turns=config.max_turns, max_tool_calls=config.max_tool_calls,
                           per_tool_limits=config.per_tool_limits, max_read_chars=config.max_total_read_chars,
                       ))

    async def _run_trigger(self, *, request, brief, prompt_name, options=None):
        code, spec = work_spec(request)
        reader = StandardCoordinatorReader(self.output_root)
        registry = ResearcherToolRegistry([reader])
        frozen = freeze_standard_prompt("coordinator_supplement", registry, StandardSupplementDraft,
                                        root=prompt_root(self.prompts))
        guidance = {
            "trigger_code": code, "point_ids": [d.point_id for d in request.recovery_decisions],
            "specification": {"action": spec.action, "task_type": spec.task_type},
            "guidance_id": f"standard/coordinator_supplement/{code}@{frozen.manifest_ref}",
        }
        verifier = SupplementVerifier(brief, guidance)
        checks = []

        def record(kind, payload):
            if kind == "verify.completion":
                checks.append(payload)

        identity = f"coordinator:{request.attempt}:{code}"
        status = StatusBar(
            self.standard.status_mode, allow_replace=self.standard.allow_status_replace,
            objective_ref=guidance["guidance_id"],
            invocation_id=f"{request.run_id or request.paper.paper_id}/{identity}",
            facts=lambda state: {"verified_point_ids": list(verifier.accepted)},
        )
        with invocation(attempt=request.attempt), provider_request_budget_task(identity):
            rendered = _render_supplement(frozen, request, guidance, self.limits)
            result = await run_standard(
                client=self.client, registry=registry, scope=request, expected_tools=frozen.tools,
                messages=[ChatMessage("system", rendered.system), ChatMessage("user", rendered.user)],
                limits=self.limits, authorize=authorize_read, verify_result=verify_read,
                revalidate_history=reader.history_check(request),
                verify_completion=verifier, record=record, status=status, standard=self.standard,
                options=replace(options or ModelCallOptions(), response_format=None),
            )
        if result.status == "cancelled":
            raise asyncio.CancelledError
        trace, failures = _audit_tools(result)
        audit = {
            "policy": {"mode": "standard"}, "guidance": [guidance], "manifest": frozen.manifest,
            "status": result.status, "stop_reason": result.reason, "trace": trace,
            "completion_checks": checks, "verified_point_ids": list(verifier.accepted),
            "turns_used": result.state.turns_used, "tool_calls_used": result.state.tool_calls_used,
            "read_chars": result.state.read_chars,
        }
        if result.value is None:
            failure = _failure_code(result.reason)
            audit["failure_code"] = failure.value
            raise CoordinatorPlanningError(failure, audit, failures)
        return result.value.model_copy(update={
            "failure_events": [*failures, *result.value.failure_events], "harness_audit": audit,
        })
