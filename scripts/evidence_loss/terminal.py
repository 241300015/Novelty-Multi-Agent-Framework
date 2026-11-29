"""Replay only the final Researcher turn while retaining the formal post-harness flow."""
from __future__ import annotations

from dataclasses import replace
from hashlib import sha256
import json
from pathlib import Path
from typing import Any

from backend.env import ChatMessage
from backend.env.model_client import OpenAICompatibleChatClient, _model_call_budget
from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.config.factory import _typed_model_options, build_model_registry
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.core.failure_classification import model_failure_code
from novelty_agent_framework.core.tool_call_harness import (
    ToolCallHarnessError,
    ToolCallHarnessEvent,
    ToolCallHarnessResult,
)
from novelty_agent_framework.persistence import ReferenceStore, _atomic_write_json
from novelty_agent_framework.schemas import ResearcherToolObservation, TaskResearchRequest
from novelty_agent_framework.schemas.failures import CodedFailure, FailureCode
from novelty_agent_framework.tools import EvidenceCardBuilder, ResearcherToolRegistry
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from novelty_agent_framework.workflows.research_task import TaskResearcherConfig, TaskResearcherWorkflow

from .budget import model_step

ROOT = Path(__file__).resolve().parents[2]
HISTORICAL_ARCHIVE = Path("docs/experiments/retrieval-return-count")
HISTORICAL_PROFILE = ROOT / HISTORICAL_ARCHIVE / "luna-profile.json"


def _json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _payload_hash(payload):
    return sha256(json.dumps(payload, ensure_ascii=False).encode("utf-8")).hexdigest()


class _ArchivedWireClient(OpenAICompatibleChatClient):
    """Use the official lifecycle, with an already-serialized first request."""

    def __init__(self, profile, payload):
        super().__init__(profile, fallback_profiles=())
        self.payload = payload

    def _build_payload(self, messages, options):
        return self.payload


class _ObservedBuilder(EvidenceCardBuilder):
    def __init__(self, store, result_dir):
        super().__init__(store)
        self.result_dir = result_dir
        self.drafts = []

    def build(self, draft, *, scope, read_results):
        self.drafts.append(draft.model_dump(mode="json"))
        _atomic_write_json(self.result_dir / "card-drafts.json", self.drafts)
        return super().build(draft, scope=scope, read_results=read_results)


class _RepairClient:
    """Label the two production recovery calls and reject repeated dispatches."""

    def __init__(self, client):
        self.client = client
        self.calls = []
        self.step = "format_repair"

    async def acomplete(self, messages, *, options=None):
        if self.step in self.calls:
            raise RuntimeError(f"Repeated terminal stage: {self.step}")
        if options is None or options.tools or options.tool_choice != "none":
            raise RuntimeError("Terminal recovery requires a tool-free request")
        self.calls.append(self.step)
        with model_step(self.step):
            return await self.client.acomplete(messages, options=options)


class _TerminalWorkflow(TaskResearcherWorkflow):
    async def _correct_rejected_cards(self, *args):
        self.model_client.step = "quote_correction"
        return await super()._correct_rejected_cards(*args)


class _RecordedTerminalHarness:
    """Replace only the historical exploration, not post-harness drafting or compilation."""

    def __init__(self, archived_client, wire, archive_result, registry, result_dir, timeout):
        self.client = archived_client
        self.messages = tuple(ChatMessage(role=m["role"], content=m["content"]) for m in wire["messages"])
        self.registry = registry
        self.result_dir = result_dir
        self.timeout = timeout
        self.attempted = False
        self.read_trace = tuple(
            ToolCallHarnessEvent(kind="tool_result", observation=ResearcherToolObservation(
                tool_name="reader", arguments={}, succeeded=True, payload={"read_result": read}))
            for read in archive_result["read_results"]
        )

    async def run(self, *, system_prompt, initial_user_message, scope, options):
        if self.attempted:
            raise RuntimeError("Terminal first draft already attempted")
        self.attempted = True
        options = replace(options, tools=(), tool_choice="none", timeout_seconds=self.timeout)
        try:
            with model_step("draft"):
                response = await self.client.acomplete(self.messages, options=options)
        except Exception as exc:
            event = ToolCallHarnessEvent(kind="error", failure_code=model_failure_code(exc),
                                         detail=type(exc).__name__)
            raise ToolCallHarnessError("archived final model call failed",
                                       trace=(*self.read_trace, event)) from exc
        _atomic_write_json(self.result_dir / "first-response.json", response.raw)
        decision = None
        try:
            decision = json.loads(response.content or "")
        except (TypeError, ValueError):
            pass
        if response.tool_calls or (isinstance(decision, dict) and "option_id" in decision):
            code = FailureCode.HARNESS_NATIVE_CALL if response.tool_calls else FailureCode.HARNESS_DECISION_SCHEMA
            event = ToolCallHarnessEvent(kind="error", failure_code=code,
                                         detail="attempted selection at an empty archived terminal menu")
            raise ToolCallHarnessError("terminal selection cannot execute",
                                       trace=(*self.read_trace, event)) from CodedFailure(
                                           code, "attempted selection at an empty archived terminal menu")
        return ToolCallHarnessResult(final_content=response.content, trace=self.read_trace,
                                     tool_calls_used=0, turns_used=1)


def _validator_inputs(archived_run, scope, store, pool_map, materials):
    pool = pool_map[archived_run["case_id"]][archived_run["strategy"]]
    allowed = {pool["works"][a]["work_id"] for a in archived_run["selected_ids"]}
    store_works = {work.work_id for work in store.load_manifest(scope.subject_paper_id).works}
    if store_works != allowed:
        raise ValueError("Archived isolated SourceStore differs from the frozen candidate prefix")
    lookup = {pool["works"][a]["work_id"]: a for a in archived_run["selected_ids"]}
    selected = {a: materials[a] for a in archived_run["selected_ids"]}
    return lookup, selected, pool


async def replay_terminal(*, source: Path, historical_run_id: str, wire_request: dict,
                          result_dir: Path, timeout_seconds: float | None = None,
                          use_v1: bool = True, offline_client: Any = None) -> dict:
    """Execute at most a first draft, format repair and quote correction for one frozen view."""
    if _model_call_budget.get() is None and offline_client is None:
        raise RuntimeError("The experiment-wide ledger must be installed before terminal replay")
    endpoint = ("gpt-6-luna", "default", "none", 0.3, 4096)
    if tuple(wire_request.get(k) for k in ("model", "service_tier", "reasoning_effort",
                                          "temperature", "max_completion_tokens")) != endpoint:
        raise ValueError("Frozen request has an unexpected deployment or sampling configuration")
    if (set(wire_request) != {"model", "service_tier", "reasoning_effort", "temperature",
                              "max_completion_tokens", "messages"}
            or not all(set(m) == {"role", "content"} and isinstance(m["content"], str)
                       for m in wire_request["messages"])
            or 'Current Harness choices (only these option_id values are valid):\n{}\n'
               not in wire_request["messages"][-1]["content"]):
        raise ValueError("The frozen first call must be a tool-free text terminal snapshot")

    source = Path(source)
    archived = source / HISTORICAL_ARCHIVE
    result_dir = Path(result_dir)
    result_dir.mkdir(parents=True, exist_ok=True)
    if (result_dir / "wire-request.json").exists():
        raise FileExistsError("A replay has already attempted this terminal input")
    raw = archived / "raw" / historical_run_id
    out = _json(raw / "outcome.json")
    if out["physical_run_id"] != historical_run_id or out["status"] != "completed":
        raise ValueError("Expected a verified completed historical source invocation")
    scope = TaskResearchRequest.model_validate(_json(raw / "task-request.json"))
    archived_result = _json(raw / "research-result.json")
    store = ReferenceStore(source / "outputs/return-count-stores" / historical_run_id)
    lookup, selected_materials, pool = _validator_inputs(
        out, scope, store, _json(archived / "freeze/pools.json"),
        _json(archived / "materials/index.json")["works"],
    )
    if not all(read["work_id"] in lookup for read in archived_result["read_results"]):
        raise ValueError("Archived read falls outside the historical prefix")

    cfg = load_application_config(profile_path=HISTORICAL_PROFILE, environ={})
    researcher_options = _typed_model_options(cfg.researcher.model)
    profile = build_model_registry(cfg).client_for(cfg.researcher.model.alias).profile
    timeout_seconds = timeout_seconds or researcher_options.timeout_seconds
    wire_client = offline_client if offline_client is not None else _ArchivedWireClient(profile, wire_request)
    repair_client = offline_client if offline_client is not None else OpenAICompatibleChatClient(
        profile, fallback_profiles=())
    tracked_repairs = _RepairClient(repair_client)
    tools = ResearcherToolRegistry()
    builder = _ObservedBuilder(store, result_dir)
    workflow = _TerminalWorkflow(tracked_repairs, tools, builder, config=TaskResearcherConfig(
        model_options=researcher_options, prompt_name=cfg.researcher.prompt,
        guided_reading=True, text_choices=True,
    ))
    harness = _RecordedTerminalHarness(wire_client, wire_request, archived_result, tools, result_dir, timeout_seconds)
    service = None
    if use_v1:
        from .identity_frozen import FrozenArxivIdentityMetadata

        service = MetadataRetrievalService([FrozenArxivIdentityMetadata(selected_materials, pool)])
    try:
        validator = DefaultEvidenceValidator(metadata_retrieval=service)
        _atomic_write_json(result_dir / "wire-request.json", wire_request)
        result, _ = await workflow._research(scope, harness=harness)
        _atomic_write_json(result_dir / "research-result.json", result.model_dump(mode="json"))
        evidence_id_to_work = {e.evidence_id: lookup[e.work_id] for e in result.evidence}
        if any(read.work_id not in lookup for read in result.read_results):
            raise ValueError("Unexpected new work in historical Reader view")
        validated = await validator.avalidate(
            result.evidence_cards, tasks=[scope.research_task], evidence=result.evidence,
            novelty_points=[scope.novelty_point], paper_id=scope.subject_paper_id, reference_store=store,
        )
    finally:
        if service is not None:
            service.close()
    _atomic_write_json(result_dir / "validator.json", validated.integrity)

    def work_ids(cards):
        return sorted({evidence_id_to_work[eid] for c in cards for eid in c.evidence_ids})

    failures = [*result.execution_failures]
    if result.card_correction_failure is not None:
        failures.append(result.card_correction_failure)
    return {
        "status": "completed" if result.status.value == "completed" and not failures else "technical_incomplete",
        "wire_request_sha256": _payload_hash(wire_request),
        "historical_run_id": historical_run_id,
        "read_results_replayed": len(result.read_results),
        "prior_read_work_ids": sorted({lookup[r.work_id] for r in result.read_results}),
        "new_retrieval_calls": 0, "new_reader_calls": 0,
        "draft_cards": len(builder.drafts[0]["cards"]) if builder.drafts else None,
        "no_evidence_reason": builder.drafts[0]["no_evidence_reason"] if builder.drafts else None,
        "correction_cards": len(builder.drafts[1]["cards"]) if len(builder.drafts) > 1 else None,
        "built_cards": len(result.evidence_cards),
        "built_work_ids": work_ids(result.evidence_cards),
        "validator_mode": "V1" if use_v1 else "local_offline",
        "validator_accepted_cards": len(validated.accepted),
        "validator_accepted_work_ids": work_ids(validated.accepted),
        "builder_rejected_codes": [item.code.value for item in result.card_build_rejections],
        "correction_rejected_codes": [item.code.value for item in result.card_correction_rejections],
        "terminal_failure_codes": [item.code.value for item in failures],
        "repair_steps": tracked_repairs.calls,
        "planned_api_attempt_count": int(harness.attempted) + len(tracked_repairs.calls),
        "private_file_sha256": {path.name: sha256(path.read_bytes()).hexdigest()
                                for path in sorted(result_dir.glob("*.json"))},
    }
