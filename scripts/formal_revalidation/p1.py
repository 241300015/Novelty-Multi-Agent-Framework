"""Prepare and execute the registered full PaperInput workflows in isolated workspaces."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import sys
import traceback
from collections import Counter
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from scripts.run_full_workflow_live import main as formal_cli
from scripts.formal_revalidation.p1_providers import count_provider_http, observe_provider_http
from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.persistence import ReferenceStore, SubjectReferenceStore
from novelty_agent_framework.processing.paper_input_bootstrap import _load_valid_cache
from novelty_agent_framework.schemas import PaperInput, TaskResearchResult
from novelty_agent_framework.tools.metadata_retrieval import DEFAULT_METADATA_SOURCE_IDS

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs/experiments/formal-workflow-revalidation"
PRIVATE = ROOT / "outputs/formal-workflow-revalidation/p1"
INPUTS = PRIVATE / "inputs"
PROFILE = DOCS / "full-workflow/luna-profile.json"
MODEL = "gpt-6-luna"
BASE_URL = "https://api.openai.com/v1"
MAX_MODEL_CALLS = 630
CREDENTIALS = (
    "OPENAI_API_KEY",
    "SPRINGER_NATURE_META_API_KEY",
    "SPRINGER_NATURE_OPEN_ACCESS_API_KEY",
)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def relative(path):
    return str(path.resolve().relative_to(ROOT))


def registered():
    return read_json(DOCS / "p1-inputs.json")["samples"]


def physical_attempt(sample, attempt):
    if attempt == 1:
        return sample
    if sample["sample_id"] != "mf" or attempt not in {2, 3}:
        raise ValueError("The restart register allows only the two MF recovery attempts")
    return {
        **sample,
        "physical_run_id": f'p1-mf-{attempt:02d}',
        "run_number": attempt + 1,
    }


def input_path(sample):
    return INPUTS / sample["paper_id"] / "paper-input/others/paper.json"


def load_credentials(env_file, openai_env_file=None):
    from dotenv import dotenv_values

    if env_file:
        available = dotenv_values(env_file.resolve(strict=True))
        for name in CREDENTIALS:
            if available.get(name):
                os.environ[name] = available[name]
    if openai_env_file:
        key = dotenv_values(openai_env_file.resolve(strict=True)).get("OPENAI_API_KEY")
        if not key or not key.strip():
            raise RuntimeError("Explicit OpenAI configuration has no OPENAI_API_KEY")
        os.environ["OPENAI_API_KEY"] = key
    missing = [name for name in CREDENTIALS if not os.environ.get(name, "").strip()]
    if missing:
        raise RuntimeError("Missing credential names: " + ", ".join(missing))


def confirm_config():
    config = load_application_config(profile_path=PROFILE, environ={})
    db = config.researcher.tools.database_search
    model = config.models[MODEL]
    aliases = {
        name: getattr(config, name).model.alias
        for name in ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
    }
    if (
        set(aliases.values()) != {MODEL}
        or model.model != MODEL
        or model.base_url != BASE_URL
        or model.provider != "openai_compatible"
        or config.project.runtime_debug.max_model_calls != MAX_MODEL_CALLS
        or db.candidate_limit_per_task != 8
        or db.per_query_limit != 8
        or not config.project.workflow.metadata_verification_enabled
        or config.project.workflow.metadata_sources is not None
        or not config.researcher.harness.guided_reading
        or not config.reviewer.enabled
    ):
        raise RuntimeError("The formal configuration no longer matches the registered P1 profile")
    enabled = sorted(name for name, value in db.providers.items() if value.get("enabled"))
    if enabled != ["arxiv", "springer"]:
        raise RuntimeError("P1 requires both real database Providers")
    return {
        "model": model.model,
        "model_provider": model.provider,
        "model_base_url": model.base_url,
        "roles": aliases,
        "sampling_by_role": {
            name: getattr(config, name).model.model_dump(
                include={"temperature", "max_tokens", "reasoning_effort", "timeout_seconds", "tool_choice"}
            )
            for name in aliases
        },
        "configuration_sha256": digest(PROFILE),
        "context_window": model.context_window,
        "candidate_limit_per_discovery_invocation": db.candidate_limit_per_task,
        "per_query_limit": db.per_query_limit,
        "logical_request_limit_per_discovery": db.max_provider_requests,
        "database_providers_enabled": enabled,
        "resolved_default_metadata_sources": list(DEFAULT_METADATA_SOURCE_IDS),
        "metadata_source_setting": config.project.workflow.metadata_sources,
        "arxiv_search_transport": db.providers["arxiv"]["search_transport"],
        "springer_full_text_mode": db.providers["springer"]["full_text_mode"],
        "harness": config.researcher.harness.model_dump(),
        "reader_budget": config.researcher.tools.reader.model_dump(),
        "research_rounds": config.project.workflow.max_rounds,
        "intra_run_concurrency": config.project.workflow.max_concurrency,
        "physical_run_concurrency": 1,
        "max_model_calls": MAX_MODEL_CALLS,
        "max_physical_provider_requests_per_stage_invocation_task": (
            config.project.runtime_debug.max_physical_provider_requests
        ),
        "provider_request_limits_by_stage": config.project.runtime_debug.provider_request_limits_by_stage,
    }


def verify_input(path, sample):
    source = sample["source"]
    if digest(path) != source["sha256"] or path.stat().st_size != source["size_bytes"]:
        raise ValueError("Registered source bytes changed for " + sample["sample_id"])
    paper = PaperInput.model_validate_json(path.read_bytes())
    if paper.paper_id != sample["paper_id"] or not paper.full_text or paper.claimed_contributions:
        raise ValueError("PaperInput cannot validate independent full extraction for " + sample["sample_id"])
    return paper


def prepare_input(sample, cache_root):
    source = ROOT / sample["source"]["repository_path"]
    paper = verify_input(source, sample)
    pdf_path = ROOT / sample["source"]["original_pdf_repository_path"]
    if digest(pdf_path) != sample["source"]["original_pdf_sha256"]:
        raise ValueError("The original PDF bytes changed for " + sample["sample_id"])
    frozen = input_path(sample)
    frozen.parent.mkdir(parents=True, exist_ok=True)
    if not frozen.exists():
        shutil.copyfile(source, frozen)
    verify_input(frozen, sample)

    cached = _load_valid_cache(SubjectReferenceStore(INPUTS), paper)
    cache_scope = "isolated_p1_input"
    if cached is None and cache_root is not None:
        cached = _load_valid_cache(SubjectReferenceStore(cache_root), paper)
        if cached is not None:
            workspace = Path(paper.paper_id) / "subject_references"
            shutil.copytree(cache_root / workspace, INPUTS / workspace, dirs_exist_ok=True)
            cached = _load_valid_cache(SubjectReferenceStore(INPUTS), paper)
            if cached is None:
                raise RuntimeError("Subject-reference cache failed validation after isolation")
            cache_scope = "copied_local_historical_cache"
    cache = {
        "status": cache_scope if cached is not None else "normal_live_bootstrap_if_needed",
        "reference_entries": len(paper.references),
        "bootstrap_sha256": (
            digest(INPUTS / paper.paper_id / "subject_references/bootstrap.json") if cached is not None else None
        ),
    }
    return {
        "physical_run_id": sample["physical_run_id"],
        "input_sha256": sample["source"]["sha256"],
        "input_bytes": sample["source"]["size_bytes"],
        "full_text_characters": len(paper.full_text),
        "subject_reference_cache": cache,
    }


def call_formal_cli(sample, *, preflight):
    group = PRIVATE / ("preflight" if preflight else "runs")
    target = group / f'{sample["run_number"]:04d}'
    log = PRIVATE / "logs" / f'{group.name}-{sample["physical_run_id"]}.log'
    log.parent.mkdir(parents=True, exist_ok=True)
    args = [
        "run_full_workflow_live.py", "--paper-json", str(input_path(sample)),
        "--runs-root", str(group), "--run-number", str(sample["run_number"]),
        "--profile", str(PROFILE), "--isolated-config",
    ]
    if preflight:
        args.append("--check-config")
        if target.is_dir():
            previous = read_json(target / "run.json")
            if previous.get("status") != "PREFLIGHT_PASSED":
                raise RuntimeError("Prior P1 preflight failed. See the isolated preflight workspace")
            preflight_config = read_json(target / "effective-config.json")
            live_config = load_application_config(profile_path=PROFILE, environ={})
            from novelty_agent_framework.config.experiment import freeze_config

            current = freeze_config(
                live_config, entrypoint="paper_input", input_path=input_path(sample), output_root=target,
            )
            if preflight_config != current["effective_config"]:
                raise RuntimeError("P1 profile changed after preflight")
            return target
    with log.open("x", encoding="utf-8") as output, redirect_stdout(output), redirect_stderr(output):
        with patch.object(sys, "argv", args):
            try:
                formal_cli()
            except BaseException:
                traceback.print_exc(file=output)
                raise
    return target


def prepare(env_file, cache_root):
    load_credentials(env_file)
    verification = confirm_config()
    samples = []
    for sample in registered():
        row = prepare_input(sample, cache_root)
        target = call_formal_cli(sample, preflight=True)
        preflight = read_json(target / "run.json")
        issues = read_json(target / "preflight.json")
        row.update(
            status=preflight["status"],
            real_requests=0,
            effective_config_sha256=preflight["effective_config_sha256"],
            experiment_manifest_sha256=digest(target / "experiment-manifest.json"),
            preflight_issue_codes=[item["code"] for item in issues],
        )
        samples.append(row)
    prepared = {"settings": verification, "samples": samples}
    write_json(PRIVATE / "prepared.json", prepared)
    return prepared


def provider_receipts(sample):
    return PRIVATE / "http" / f'{sample["physical_run_id"]}.jsonl'


def search_metrics(run_dir, sample):
    try:
        manifest = ReferenceStore(run_dir).load_manifest(sample["paper_id"])
    except FileNotFoundError:
        return None
    results = {}
    runs = run_dir / sample["paper_id"] / "research-runs"
    executions = {}
    for path in runs.glob("*/*/attempt-*.json"):
        task = TaskResearchResult.model_validate_json(path.read_bytes())
        for item in task.search_executions:
            executions[item.execution_id, item.started_at] = item
        for bundle in task.research_bundles:
            for item in bundle.search_executions:
                executions[item.execution_id, item.started_at] = item
    for item in executions.values():
        row = results.setdefault(item.source_id, {
            "statuses": Counter(), "failure_codes": Counter(), "observed_hit_rows": 0,
        })
        row["statuses"][item.status.value] += 1
        if item.failure is not None:
            row["failure_codes"][item.failure.code.value] += 1
        observed = item.parameters.get("observed_hits")
        if isinstance(observed, list):
            row["observed_hit_rows"] += len(observed)
            if item.status.value == "succeeded":
                outcome = "successful_nonempty" if observed else "successful_empty"
                row["statuses"][outcome] += 1
    for source_id, row in results.items():
        records = [item for item in manifest.source_records if item.source_id == source_id]
        row["source_records"] = len(records)
        row["distinct_works"] = len({item.work_id for item in records})
    return results


def summary_paths(run_dir, sample):
    return sorted((run_dir / sample["paper_id"] / "runtime").glob("*/summary.json"))


def terminal_row(sample):
    run_dir = PRIVATE / "runs" / f'{sample["run_number"]:04d}'
    manifest_path = run_dir / "run.json"
    manifest = read_json(manifest_path) if manifest_path.is_file() else {}
    status = manifest.get("status", "NOT_STARTED")
    metrics = {
        "formal_cli_status": status,
        "run_wall_seconds": manifest.get("duration"),
        "configuration_sha256": manifest.get("effective_config_sha256"),
        "paper_sha256": manifest.get("paper_sha256"),
        "report_files": {},
    }
    for role, raw_path in manifest.get("rendered_report_paths", {}).items():
        path = Path(raw_path)
        if path.is_file() and path.resolve().is_relative_to(run_dir):
            metrics["report_files"][role] = {"path": relative(path), "sha256": digest(path)}
    actual_snapshot = run_dir / "experiment-manifest.json"
    if actual_snapshot.is_file():
        frozen = read_json(actual_snapshot)
        metrics["source_versions"] = frozen.get("code")
        fingerprints = frozen.get("prompt_sha256")
        if fingerprints is not None:
            encoded = json.dumps(fingerprints, sort_keys=True, separators=(",", ":")).encode()
            metrics["prompt_fingerprints_sha256"] = hashlib.sha256(encoded).hexdigest()
        metrics["experiment_manifest_sha256"] = digest(actual_snapshot)
    trusted_report = manifest.get("rendered_report_path")
    if trusted_report:
        path = Path(trusted_report)
        if path.is_file() and path.resolve().is_relative_to(run_dir):
            metrics["report_files"].setdefault("primary", {"path": relative(path), "sha256": digest(path)})
    summaries = summary_paths(run_dir, sample)
    if len(summaries) == 1:
        summary = read_json(summaries[0])
        stages = {}
        for event in summary.get("stages", []):
            row = stages.setdefault(event["stage_name"], {"statuses": Counter(), "observed_elapsed_ms": 0.0})
            row["statuses"][event["status"]] += 1
            row["observed_elapsed_ms"] += float(event.get("duration_ms") or 0)
        metrics.update(
            runtime_status=summary.get("run", {}).get("status"),
            runtime_summary_sha256=digest(summaries[0]),
            runtime_summary_path=relative(summaries[0]),
            stages=stages,
        )
        for call_path in summaries[0].parent.glob("llm_calls/*.json"):
            call = read_json(call_path)
            error_text = str(call.get("error") or "")
            if "expired_secret_key" in error_text:
                metrics["terminal_failure_code"] = "model.request.authentication_failed"
                metrics["model_http_status"] = 401
                metrics["model_provider_error_code"] = "expired_secret_key"
    receipts = provider_receipts(sample)
    if receipts.is_file():
        metrics.update(
            provider_http_statuses=count_provider_http(receipts),
            provider_http_receipts_sha256=digest(receipts),
            provider_http_receipts_path=relative(receipts),
            validation_http_statuses=count_provider_http(receipts, stage="validate_evidence"),
        )
    if status in {"SUCCESS", "FAILED", "INTERRUPTED"}:
        metrics["logical_searches_by_source"] = search_metrics(run_dir, sample)
    result_path = run_dir / "result.json"
    if result_path.is_file():
        result = read_json(result_path)
        metrics["result_sha256"] = digest(result_path)
        metrics["result_list_sizes"] = {key: len(value) for key, value in result.items() if isinstance(value, list)}
    return {
        "physical_run_id": sample["physical_run_id"],
        "phase": "P1",
        "sample_id": sample["sample_id"],
        "status": {"SUCCESS": "completed", "FAILED": "failed", "INTERRUPTED": "interrupted"}.get(
            status, status.lower()
        ),
        "stop_reason": None if status == "SUCCESS" else metrics.get("terminal_failure_code", status.lower()),
        "raw_dir": relative(run_dir),
        "metrics": metrics,
    }


def run(sample, env_file, openai_env_file=None):
    from scripts.formal_revalidation.ledger import run_budget

    load_credentials(env_file, openai_env_file)
    if (PRIVATE / "runs" / f'{sample["run_number"]:04d}').exists():
        raise RuntimeError("Existing physical run is immutable. Inspect its current status.")
    if not (PRIVATE / "prepared.json").is_file():
        raise RuntimeError("Run P1 prepare before any dispatch")
    prepared = read_json(PRIVATE / "prepared.json")
    if prepared["settings"] != confirm_config():
        raise RuntimeError("Effective settings changed after preparation")
    verify_input(input_path(sample), sample)
    try:
        with run_budget(
            sample["physical_run_id"], experiment_phase="P1", model=MODEL,
            max_calls=MAX_MODEL_CALLS, expected_endpoint=BASE_URL,
        ), observe_provider_http(provider_receipts(sample)):
            call_formal_cli(sample, preflight=False)
    except KeyboardInterrupt:
        raise
    except Exception as error:
        raise RuntimeError(
            f'Formal CLI exited with {type(error).__name__}. See the isolated run and log.'
        ) from None
    finally:
        row = terminal_row(sample)
        if row["status"] in {"completed", "failed", "interrupted"}:
            write_json(PRIVATE / "status" / f'{sample["physical_run_id"]}.json', row)
            print(json.dumps(row, ensure_ascii=False))
    return row


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subcommands = parser.add_subparsers(dest="action", required=True)
    check = subcommands.add_parser("prepare", help="Freeze inputs and verify both CLI configurations offline")
    check.add_argument("--env-file", type=Path)
    check.add_argument("--subject-cache-root", type=Path)
    launch = subcommands.add_parser("run", help="Invoke one real formal full workflow")
    launch.add_argument("--env-file", type=Path)
    launch.add_argument("--openai-env-file", type=Path, help="Explicit OpenAI-only credential source")
    launch.add_argument("--sample", choices=[item["sample_id"] for item in registered()], required=True)
    launch.add_argument("--attempt", type=int, choices=(1, 2, 3), default=1,
                        help="Use a fresh physical ID for a registered recovery attempt")
    subcommands.add_parser("status", help="Refresh privacy-safe metrics from existing run artifacts")
    args = parser.parse_args()
    if args.action == "prepare":
        print(json.dumps(prepare(args.env_file, args.subject_cache_root), ensure_ascii=False, indent=2))
    elif args.action == "run":
        sample = next(item for item in registered() if item["sample_id"] == args.sample)
        if any(terminal_row(physical_attempt(sample, previous))["status"] not in {"completed", "failed", "interrupted"}
               for previous in range(1, args.attempt)):
            parser.error("A recovery attempt requires all prior physical attempts to be terminal")
        run(physical_attempt(sample, args.attempt), args.env_file, args.openai_env_file)
    else:
        rows = [terminal_row(item) for item in registered()]
        mf = next(item for item in registered() if item["sample_id"] == "mf")
        for attempt in (2, 3):
            row = terminal_row(physical_attempt(mf, attempt))
            if row["status"] != "not_started":
                rows.append(row)
        for row in rows:
            if row["status"] in {"completed", "failed", "interrupted"}:
                write_json(PRIVATE / "status" / f'{row["physical_run_id"]}.json', row)
        print(json.dumps(rows, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
