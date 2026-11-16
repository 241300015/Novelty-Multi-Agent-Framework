"""Frozen-material continuation of the captured NP-1 long-reading failure.

No search or cloud fallback. Prefix model decisions and database observations
are replayed verbatim; the unchanged Reader reads copied, hash-checked originals.
Every generated request uses the unified client's exact admission.
"""
from __future__ import annotations

import argparse
import asyncio
import dataclasses
import hashlib
import json
import shutil
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "backend/src"), str(ROOT)]

from backend.env import ModelCallOptions, ModelProfile, ModelResponse, PromptLibrary
from backend.env.context_admission import (
    ContextAdmissionConfig, ContextTokenMeasurement, count_vllm_tokens, evaluate_context_admission)
from backend.env.model_client import OpenAICompatibleChatClient, set_model_call_observer, reset_model_call_observer
from novelty_agent_framework.agents.context_compressor import ContextCompressorAgent
from novelty_agent_framework.core.context_session import ContextStopped, digest, jsonable
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import DatabaseSearchArguments, ResearcherToolObservation, TaskResearchRequest
from novelty_agent_framework.schemas.context_memory import ContextCompressionPolicy
from novelty_agent_framework.tools import EvidenceCardBuilder, ReaderTool, ReferenceArtifactReaderTool, ResearcherToolRegistry
from novelty_agent_framework.workflows.research_task import TaskResearcherConfig, TaskResearcherWorkflow


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(jsonable(value), ensure_ascii=False, indent=2, default=str) + "\n")


class FrozenDatabase:
    name = "database_search"
    description = "Frozen original database observations; no network retrieval"
    args_schema = DatabaseSearchArguments
    tools_by_source = {"arxiv": object()}

    def __init__(self, records, store):
        self.records = records
        self.reference_store = store
        self.index = 0
        self.latest = None

    async def ainvoke(self, arguments, *, scope):
        record = self.records[self.index]
        if arguments.model_dump(mode="json") != record["resolved_arguments"]:
            raise ValueError("replay database arguments diverged")
        self.index += 1
        self.latest = record
        return ResearcherToolObservation.model_validate(record["raw_result"])

    def project_model_context(self, observation):
        return self.latest["normalized_result"]


class ReplayClient(OpenAICompatibleChatClient):
    def __init__(self, profile, calls, prefix_turns, output, *, generate):
        super().__init__(profile)
        self.calls = calls
        self.prefix_turns = prefix_turns
        self.turn = 0
        self.output = output
        self.generate = generate
        self.replay_matches = []
        self.live_calls = 0

    async def ameasure_request(self, messages, *, options=None):
        if self.turn < self.prefix_turns:
            original = self.calls[self.turn]
            payload = self.prepare_request(messages, options=options)
            if payload == original["request_payload"]:
                # Nothing is generated for a frozen prefix. Reuse its observed
                # provider count only after exact payload equality, never for a
                # new/compressed request. Live requests use fresh tokenization.
                return evaluate_context_admission(payload, profile_context_window=32768,
                    config=self.profile.context_admission, counter=lambda _: ContextTokenMeasurement(
                        original["tokens"]["input_tokens"], "recorded_provider_usage_replay",
                        server_context_window=32768))
        return await super().ameasure_request(messages, options=options)

    async def acomplete(self, messages, *, options=None):
        self.turn += 1
        if self.turn <= self.prefix_turns:
            original = self.calls[self.turn - 1]
            actual = self.prepare_request(messages, options=options)
            expected = original["request_payload"]
            equal = actual == expected
            self.replay_matches.append(equal)
            if not equal:
                write(self.output / "replay-mismatch.json", {"turn": self.turn,
                      "expected": expected, "actual": actual})
                raise ContextStopped("replay_prefix_payload_mismatch")
            return ModelResponse(content=original["response"]["content"], raw={"context_replay": True})
        if not self.generate:
            actual = self.prepare_request(messages, options=options)
            expected = self.calls[self.turn - 1]["request_payload"]
            write(self.output / "offline-boundary.json", {"turn": self.turn,
                "payload_matches_original": actual == expected, "payload_sha256": digest(actual)})
            if actual != expected:
                raise ContextStopped("offline_boundary_payload_mismatch")
            raise ContextStopped("offline_boundary_reached")
        self.live_calls += 1
        return await super().acomplete(messages, options=options)


async def run(args):
    if args.mode != "off" and not args.generate:
        raise ValueError("compression replay requires --generate; use off for an offline prefix audit")
    source = args.source_run.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    paper = source / "MF2033k6lC"
    runtime = next((paper / "runtime").glob("run-*"))
    original_input = json.loads((runtime / "stages/0021_run_research_task/input.json").read_text())
    request = TaskResearchRequest.model_validate({
        "subject_paper_id": original_input["subject_paper_id"], "run_id": original_input["run_id"],
        "novelty_point": original_input["current_point"], "research_task": original_input["current_task"],
        "search_plan": original_input["current_search_plan"], "recovery": original_input["current_recovery"],
        "target_identity": original_input["target_identity"]})
    cfg = json.loads((source / "startup/effective-config.json").read_text())["researcher"]
    scope = {"attempt": 2, "point_id": "NP-1", "task_id": "T-R2-COUNT-1"}
    calls = [json.loads(p.read_text()) for p in sorted((runtime / "llm_calls").glob("*.json"))]
    calls = [v for v in calls if v["scope"] == scope and v["parent_stage_id"] == "stage_0021"]
    failed = calls[-1]
    assert failed["message_count"] == 47 and failed["status"] == "FAILED"
    config = ContextAdmissionConfig(mode="enforce", counter="vllm", vllm_tools_mode="v0_8_5_kwargs",
                                    timeout_seconds=30)
    measurement = evaluate_context_admission(failed["request_payload"], profile_context_window=32768,
        config=config, counter=lambda p: count_vllm_tokens(p, base_url="http://127.0.0.1:8000/v1",
                                                           api_key="local", config=config))
    write(output / "original-overflow.json", measurement)
    if not measurement["exact"] or measurement["input_tokens"] != 30484:
        raise RuntimeError("cannot verify the original model/template; no generation authorized by this replay")
    assert measurement["decision"] == "reject"
    materials = output / "workspace/MF2033k6lC/references"
    shutil.copytree(paper / "references", materials)
    hashes = {str(p.relative_to(materials)): hashlib.sha256(p.read_bytes()).hexdigest()
              for p in sorted(materials.rglob("*")) if p.is_file()}
    store = ReferenceStore(output / "workspace")
    observations = [json.loads(p.read_text()) for p in sorted((runtime / "tools").glob("*.json"))]
    observations = [v for v in observations if v["scope"] == scope and v["parent_stage_id"] == "stage_0021"]
    db = FrozenDatabase([v for v in observations if v["tool_name"] == "database_search"], store)
    reader_config = cfg["tools"]["reader"]
    reader = ReaderTool(ReferenceArtifactReaderTool(store, max_chars_per_read=reader_config["max_chars_per_read"]),
                        default_chars_per_read=reader_config["default_chars_per_read"])
    registry = ResearcherToolRegistry([db, reader])
    base_profile = ModelProfile(alias="replay-main", model="qwen2.5-7b-instruct", api_key="local",
                                context_window=32768, context_admission=config)
    client = ReplayClient(base_profile, calls, args.prefix_turns, output, generate=args.generate)
    compressor = ContextCompressorAgent(OpenAICompatibleChatClient(dataclasses.replace(base_profile,
        alias="context-compressor")), memory_protocol=args.memory_protocol,
        prompt_name="context_compressor/indexed" if args.memory_protocol == "indexed" else "context_compressor/continue",
        options=ModelCallOptions(temperature=0, max_tokens=4096, timeout_seconds=180))
    policy = ContextCompressionPolicy(mode=args.mode, manual_turns=args.manual_turns if args.mode == "manual" else [],
        target_memory_tokens=args.memory_tokens, trigger_total_tokens=21000, max_compactions=6)
    workflow = TaskResearcherWorkflow(client, registry, EvidenceCardBuilder(store),
        prompts=PromptLibrary(ROOT / "backend/src/novelty_agent_framework/prompts"), context_compressor=compressor,
        config=TaskResearcherConfig(compression=policy, prompt_name=cfg["prompt"],
            guided_reading=True, text_choices=True, max_steps=cfg["harness"]["max_turns"],
            max_tool_calls=cfg["harness"]["max_total_tool_calls"],
            per_tool_limits=cfg["harness"]["per_tool_limits"],
            max_chars_per_read=reader_config["max_chars_per_read"],
            max_total_read_chars=reader_config["max_total_read_chars"],
            model_options=ModelCallOptions(temperature=cfg["model"]["temperature"],
                max_tokens=cfg["model"]["max_tokens"], timeout_seconds=cfg["model"]["timeout_seconds"],
                tool_choice=cfg["model"]["tool_choice"], extra_body={"enable_thinking": False})))
    write(output / "replay-manifest.json", {"source_run": str(source), "scope": scope,
        "main_model": base_profile.model, "mode": args.mode, "policy": policy,
        "command_arguments": sys.argv[1:],
        "compressor_prompt": {"name": compressor.prompt_name,
            "version": compressor.prompts.render(compressor.prompt_name, input_json="{}").version,
            "text": (ROOT / "backend/src/novelty_agent_framework/prompts" / (compressor.prompt_name + ".md")).read_text()},
        "code_sha256": {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                        for p in sorted((ROOT / "backend").rglob("*.py"))},
        "config": cfg, "prefix_turns": args.prefix_turns, "fixed_material_hashes": hashes,
        "imports": {"research_task": sys.modules[TaskResearcherWorkflow.__module__].__file__,
                    "model_client": sys.modules[OpenAICompatibleChatClient.__module__].__file__},
        "source_call_hashes": [digest(v) for v in calls], "source_tool_hashes": [digest(v) for v in observations]})
    events = []
    def observe(event):
        value = jsonable(event)
        if event.error is not None:
            value["error"] = {"type": type(event.error).__name__, "message": str(event.error)}
        events.append(value)
        with (output / "model-events.jsonl").open("a") as stream:
            stream.write(json.dumps(value, ensure_ascii=False, default=str) + "\n")
    token = set_model_call_observer(observe)
    started = time.monotonic()
    try:
        result = await workflow.ainvoke(request)
    finally:
        reset_model_call_observer(token)
    write(output / "result.json", result)
    final_hashes = {str(p.relative_to(materials)): hashlib.sha256(p.read_bytes()).hexdigest()
                    for p in sorted(materials.rglob("*")) if p.is_file()}
    complete = [e for e in events if e["phase"] in {"COMPLETE", "CANCELLED"}]
    usage = {}
    for alias in ("replay-main", "context-compressor"):
        selected = [e for e in complete if e["alias"] == alias]
        attempts = sum(e["phase"] == "START" and e["alias"] == alias for e in events)
        available = sum(bool((e.get("response") or {}).get("usage")) for e in selected)
        usage[alias] = {"calls": attempts, "usage_unavailable_calls": attempts - available,
            "errors": sum(e["error"] is not None for e in selected),
            "input_tokens": sum((e.get("response") or {}).get("usage", {}).get("prompt_tokens", 0) for e in selected),
            "output_tokens": sum((e.get("response") or {}).get("usage", {}).get("completion_tokens", 0) for e in selected),
            "duration_ms": sum(e["duration_ms"] for e in selected)}
    admissions = [e["details"] for e in events if e["phase"] == "CONTEXT_ADMISSION"]
    context = None
    for path in (output / "workspace/context-sessions").glob("*/active.json"):
        pointer = json.loads(path.read_text())
        data = json.loads((path.parent / pointer["file"]).read_text())["data"]
        context = {key: data[key] for key in ("compactions", "attempts", "stopped", "metrics")}
        context["directory"] = str(path.parent)
    summary = {"status": result.status, "warnings": result.warnings,
        "prefix_exact_matches": client.replay_matches, "source_materials_unchanged": hashes == final_hashes,
        "generated_usage": usage, "wall_seconds": round(time.monotonic() - started, 3),
        "main_peak_input": max((m["input_tokens"] for e, m in [(e, e["details"]) for e in events
            if e["phase"] == "CONTEXT_ADMISSION" and e["alias"] == "replay-main"] if m["exact"]), default=0),
        "all_generated_requests_admitted": all(m["decision"] == "allow" for m in admissions),
        "read_ranges": [{k: getattr(r, k) for k in ("namespace", "work_id", "artifact_id", "read_id",
            "char_start", "char_end", "has_more", "sha256")} for r in result.read_results],
        "cards": len(result.evidence_cards), "evidence": len(result.evidence),
        "card_build_rejections": jsonable(result.card_build_rejections),
        "context": context,
        "historical_main_usage": {"calls": len(calls), "successful_calls": len(calls) - 1,
            "input_tokens": sum(v["tokens"]["input_tokens"] for v in calls),
            "output_tokens": sum(v["tokens"]["output_tokens"] for v in calls),
            "duration_ms": sum(v["duration_ms"] for v in calls)}}
    write(output / "summary.json", summary)
    print(json.dumps({k: v for k, v in summary.items() if k not in {"read_ranges", "warnings", "prefix_exact_matches"}},
                     ensure_ascii=False, indent=2, default=str))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-run", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mode", choices=["off", "manual", "auto"], required=True)
    parser.add_argument("--prefix-turns", type=int, default=19)
    parser.add_argument("--manual-turns", type=int, nargs="+", default=[20, 22])
    parser.add_argument("--memory-tokens", type=int, default=6000)
    parser.add_argument("--generate", action="store_true")
    parser.add_argument("--memory-protocol", choices=["quotes", "indexed"], default="quotes")
    asyncio.run(run(parser.parse_args()))
