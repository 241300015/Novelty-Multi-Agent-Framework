"""Replay the registered P3 subset on the laboratory's port-8000 vLLM service."""

from __future__ import annotations

import argparse
import asyncio
from contextlib import contextmanager
import fcntl
from functools import lru_cache
import json
import os
from pathlib import Path
from unittest.mock import patch
import urllib.request

from dotenv import dotenv_values

from backend.env.context_admission import ContextAdmissionConfig, count_vllm_tokens
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.persistence import _atomic_write_json

from . import frozen, qwen_recovery as replay
from .frozen_archive import digest, fingerprint

PROTOCOL = "qwen-lab-8000-v1"
EXP = frozen.EXP / "qwen" / "lab-8000-v1"
PRIVATE = frozen.OUT.parent / PROTOCOL
BASE_URL = "http://127.0.0.1:8000/v1"
MODEL_ALIAS = "local-qwen2.5-7b"
MODEL_ID = "qwen2.5-7b-instruct"
API_KEY_ENV = "LOCAL_VLLM_API_KEY"
CONTEXT_WINDOW = 65536
VLLM_VERSION = "0.8.5.post1"


@lru_cache(maxsize=1)
def configuration(model):
    if model != "qwen":
        raise ValueError("The laboratory replay only accepts its registered Qwen cells")
    profile = frozen.archive_json("luna-profile.json")
    profile["models"]["gpt-6-luna"].pop("service_tier")
    profile["project"]["runtime_debug"]["max_model_calls"] = frozen.MAX_MODEL_CALLS
    profile["project"]["processing"].update(llm_model=MODEL_ALIAS, ocr_model=MODEL_ALIAS,
                                             ocr_fallback_enabled=False)
    for name in ("coordinator", "point_extractor", "researcher", "reviewer", "search_planner"):
        profile[name]["model"].update(alias=MODEL_ALIAS, reasoning_effort="none",
                                      enable_thinking=None, thinking_budget=None)
    profile["reviewer"]["model"]["max_tokens"] = 2048
    profile["models"][MODEL_ALIAS] = {
        "provider": "openai_compatible",
        "base_url": BASE_URL,
        "model": MODEL_ID,
        "api_key_env": API_KEY_ENV,
        "context_window": CONTEXT_WINDOW,
        "supported_params": [],
        "context_admission": {
            "mode": "enforce", "counter": "vllm", "on_unavailable": "reject",
            "vllm_tools_mode": "v0_8_5_kwargs", "timeout_seconds": 10.0,
        },
        "capabilities": {
            "tool_calling": True, "json_object": True, "vision": False,
            "tool_choices": ["auto", "none"],
        },
    }
    cfg = load_application_config(environ={}, overrides=profile)
    if not cfg.researcher.harness.guided_reading or not cfg.reviewer.enabled:
        raise ValueError("The laboratory replay requires formal guided Researcher and Reviewer")
    return cfg


def _code_sha():
    return fingerprint({
        "protocol": PROTOCOL, "frozen_core_sha256": frozen.executable_hash(),
        "adapter_sha256": digest(Path(__file__).read_bytes()),
        "replay_runner_sha256": digest(Path(replay.__file__).read_bytes()),
    })


@contextmanager
def _lab_runner():
    with patch.multiple(
        replay, PROTOCOL=PROTOCOL, EXP=EXP, PRIVATE=PRIVATE, OUT=PRIVATE / "runs",
        JOURNAL=PRIVATE / "journal", LEDGER=PRIVATE / "ledger", MODEL_ALIAS=MODEL_ALIAS,
        MODEL_ID=MODEL_ID, _code_sha=_code_sha, run_cell=run_cell,
    ), patch.object(frozen, "configuration", configuration):
        yield


async def prepare():
    originals = replay._original_mapping()
    cells, proofs = [], {}
    with replay._replay_context(originals) as (sha, cfg), \
            patch.object(urllib.request, "urlopen", frozen._no_network):
        for phase, model, case, strategy, k, repeat in frozen._matrix(("qwen",)):
            old = originals[(case, strategy, k, repeat)]
            ids = old["selected_ids"]
            key = case, strategy, tuple(ids)
            if key not in proofs:
                proofs[key] = await frozen.verify(case, strategy, ids, model)
            cells.append(frozen._cell(phase, model, case, strategy, k, repeat, proofs[key]))
    amount = len({row["physical_run_id"] for row in cells})
    if len(cells) != 12 or amount != 12 or any(
        row["baseline_input_fingerprint"] == row["input_fingerprint"] for row in cells
    ):
        raise ValueError("Expected twelve unchanged nominal inputs with distinct laboratory run identifiers")
    table = b"".join((json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n").encode() for row in cells)
    manifest = {
        "protocol": PROTOCOL, "phase": "P3", "model": MODEL_ID,
        "expected_server_version": VLLM_VERSION, "expected_context_window": CONTEXT_WINDOW,
        "base_url": BASE_URL, "case_strategy_K_repeat_count": len(cells),
        "physical_count": amount, "max_calls": frozen.MAX_MODEL_CALLS,
        "max_parallel_physical_runs": 1, "cells_sha256": digest(table),
        "executable_sha256": sha,
        "baseline_matrix_sha256": digest((frozen.EXP / "cells.jsonl").read_bytes()),
        "effective_configuration": frozen._public_config(cfg),
        "boundary_proofs": list(proofs.values()),
        "scope": "Same twelve P3 assignments on the user-designated lab vLLM backend. No fallback.",
        "validation": "Canonical card schema, P0 selection, exact context admission and production Validator.",
    }
    EXP.mkdir(parents=True, exist_ok=True)
    replay._install(EXP / "cells.jsonl", table)
    replay._install(EXP / "manifest.json", (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2)
                                            + "\n").encode())
    return digest((EXP / "manifest.json").read_bytes())


async def run_cell(case, strategy, k, repeat, model, run_id):
    originals = replay._original_mapping()
    with replay._replay_context(originals):
        return await frozen.run_cell(case, strategy, k, repeat, model, run_id)


def probe(api_key=None):
    # Fixed, innocuous text verifies this service's tokenizer without generation.
    origin = BASE_URL.removesuffix("/v1")
    request = urllib.request.Request(origin + "/v1/models", headers={"Authorization": f"Bearer {api_key}"}
                                     if api_key else {})
    with urllib.request.urlopen(request, timeout=10) as response:
        models = json.load(response)["data"]
    entry = next((model for model in models if model["id"] == MODEL_ID and model.get("owned_by") == "vllm"), None)
    if entry is None or entry.get("max_model_len") != CONTEXT_WINDOW:
        raise ValueError("Laboratory vLLM model identity or advertised context changed")
    cfg = configuration("qwen").models[MODEL_ALIAS].context_admission
    measurement = count_vllm_tokens(
        {"model": MODEL_ID, "messages": [{"role": "user", "content": "A short tokenization probe."}],
         "max_tokens": 1, "tool_choice": "auto",
         "tools": [{"type": "function", "function": {"name": "control", "parameters": {"type": "object"}}}]},
        base_url=BASE_URL, api_key=api_key, config=ContextAdmissionConfig(**cfg.model_dump()),
    )
    if (not measurement.exact or measurement.server_context_window != CONTEXT_WINDOW
            or measurement.details.get("server_version") != VLLM_VERSION):
        raise ValueError("Laboratory tokenizer identity or measured context changed")
    return {"model": MODEL_ID, "vllm_version": VLLM_VERSION, "base_url": BASE_URL,
            "context_window": CONTEXT_WINDOW, "probe_input_tokens": measurement.input_tokens,
            "tokenizer_mode": cfg.vllm_tools_mode, "generation_requests": 0,
            "credentials_supplied": bool(api_key)}


async def run(manifest_sha, api_key):
    rows = replay._registration(manifest_sha)
    cfg = configuration("qwen")
    replay._private_directory(PRIVATE)
    replay._private_directory(replay.JOURNAL)
    with (replay.JOURNAL / "dispatch.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        _atomic_write_json(EXP / "lab-preflight.json", probe(api_key))
        previous = None
        try:
            for row in rows:
                outcome = await replay._attempt([row], cfg, manifest_sha)
                fatal = tuple(outcome["fatal_signal"]) if outcome["fatal_signal"] else None
                print(outcome["physical_run_id"], outcome["status"], flush=True)
                replay.publish()
                if fatal and (fatal == previous or fatal[1] in {"http_401", "http_403"}):
                    _atomic_write_json(EXP / "dispatch-status.json",
                                       {"status": "paused_after_fatal", "fatal_signal": fatal})
                    return 2
                previous = fatal
        finally:
            replay.publish()
        _atomic_write_json(EXP / "dispatch-status.json", {"status": "all_registered_rows_terminal"})
        return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prepare")
    sub.add_parser("publish")
    sub.add_parser("probe")
    launch = sub.add_parser("run")
    launch.add_argument("--manifest-sha256", required=True)
    launch.add_argument("--env-file", type=Path)
    args = parser.parse_args()
    with _lab_runner():
        if args.command == "prepare":
            print(asyncio.run(prepare()))
        elif args.command == "publish":
            print(replay.publish())
        elif args.command == "probe":
            print(json.dumps(probe(), sort_keys=True))
        else:
            key = (dotenv_values(args.env_file, interpolate=False).get(API_KEY_ENV)
                   if args.env_file else os.environ.get(API_KEY_ENV))
            if not key:
                parser.error(f"Load {API_KEY_ENV} or provide an existing private --env-file")
            with patch.dict(os.environ, {API_KEY_ENV: key}):
                raise SystemExit(asyncio.run(run(args.manifest_sha256, key)))


if __name__ == "__main__":
    main()
