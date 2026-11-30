"""Run one registered original PDF through the standard workflow in a fresh process."""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import logging
import os
import re
import shutil
import sqlite3
import time
from collections import Counter, defaultdict
from contextlib import redirect_stderr, redirect_stdout
from datetime import UTC, datetime
from gzip import decompress
from pathlib import Path
from typing import Any

import novelty_agent_framework
from backend.env import ModelCallBudgetExceeded
from novelty_agent_framework.config import (
    build_model_registry,
    build_standard_full_workflow,
    load_application_config,
)
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.run_identity import sha256_file
from novelty_agent_framework.processing import DefaultPaperProcessor, MineruSettings
from novelty_agent_framework.tools.metadata_retrieval import DEFAULT_METADATA_SOURCE_IDS

from .ledger import LedgerBoundaryError, _group_summary, phase as ledger_phase, run_budget
from .ledger_pricing import estimate_usage
from .providers import count_provider_http, observe_provider_http

ROOT = Path(__file__).resolve().parents[2]
MODELS = {
    "luna": ("gpt-6-luna", "https://api.openai.com/v1", "OPENAI_API_KEY"),
    "lab": ("qwen2.5-7b-instruct", "http://127.0.0.1:8000/v1", "LOCAL_VLLM_API_KEY"),
}
ROLE_NAMES = ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
SAFE_ID = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,119}")
CONTEXT_FAILURE = re.compile(
    r"context[_-](?:length[_-]exceeded|limit(?:ed)?)"
    r"|maximum context length|max(?:imum)? (?:sequence|model) length"
    r"|(?:exceeds?|exceeding|longer than) [^.\n]{0,60}context (?:length|window)"
    r"|reduce the length of the messages", re.I,
)


def now() -> str:
    return datetime.now(UTC).isoformat()


def read_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, value: Any) -> None:
    temporary = path.with_name(f".{path.name}.tmp")
    with temporary.open("x", encoding="utf-8") as output:
        json.dump(value, output, ensure_ascii=False, indent=2)
        output.write("\n")
        output.flush()
        os.fsync(output.fileno())
    temporary.replace(path)


def resolve_path(raw: str) -> Path:
    return (ROOT / raw).resolve()


def validate_spec(spec: dict[str, Any]) -> None:
    for key in ("run_id", "sample_id"):
        if not isinstance(spec[key], str) or not SAFE_ID.fullmatch(spec[key]):
            raise ValueError(f"invalid {key}")
    if (spec["phase"], spec["model_family"]) not in {
        ("P1", "luna"), ("P2", "luna"), ("P3", "lab"),
    }:
        raise ValueError("phase and model family differ from the registered matrix")
    if not re.fullmatch(r"[0-9a-f]{64}", spec["pdf_sha256"]):
        raise ValueError("expected the registered SHA-256")
    expected_source = (ROOT / "backend/src/novelty_agent_framework").resolve()
    if Path(novelty_agent_framework.__file__).resolve().parent != expected_source:
        raise RuntimeError("production framework was imported from another worktree")


def check_profile(config, baseline, spec: dict[str, Any]) -> int:
    expected_model, expected_url, expected_key_env = MODELS[spec["model_family"]]
    processing = config.project.processing
    for role in ROLE_NAMES:
        alias = getattr(config, role).model.alias
        model = config.models[alias]
        if (model.model, model.base_url.rstrip("/"), model.api_key_env) != (
            expected_model, expected_url, expected_key_env,
        ):
            raise ValueError(f"unexpected model endpoint or credential reference for {role}")
    title_model = config.models[processing["llm_model"]]
    if (title_model.model, title_model.base_url.rstrip("/"), title_model.api_key_env) != (
        expected_model, expected_url, expected_key_env,
    ) or processing.get("ocr_fallback_enabled"):
        raise ValueError("PDF processing can dispatch outside the assigned model")
    db = config.researcher.tools.database_search
    if (
        config.search_planner.strategy_mode != "independent_routes"
        or db.active_source != "arxiv"
        or {name for name, p in db.providers.items() if p.get("enabled") and not p.get("testing_only")} != {"arxiv"}
        or db.candidate_limit_per_task != 8
        or db.per_query_limit != 8
        or config.project.workflow.recovery_provider_order
        or config.researcher.tools.web_search.enabled
        or config.researcher.tools.browser.enabled
        or not config.project.workflow.metadata_verification_enabled
        or config.project.workflow.metadata_sources is not None
        or set(DEFAULT_METADATA_SOURCE_IDS) != {"doi_org", "crossref", "datacite", "arxiv"}
    ):
        raise ValueError("Planner, Provider, query limits or default metadata sources differ from protocol")

    # Accept per-model wire adaptation and local parser resolver settings. The production
    # roles, reading, candidate work, metadata and stage budgets must otherwise match main.
    pinned = baseline.model_dump(mode="json")
    actual = config.model_dump(mode="json")
    pinned["models"] = actual["models"]
    wire_options = {"enable_thinking": None, "thinking_budget": None, "reasoning_effort": "none"}
    for name in ROLE_NAMES:
        baseline_model = pinned[name]["model"]
        invocation = actual[name]["model"]
        baseline_model["alias"] = invocation["alias"]
        if spec["model_family"] == "luna" and all(
            invocation[key] == value for key, value in wire_options.items()
        ):
            baseline_model.update(wire_options)
    baseline_processing = pinned["project"]["processing"]
    for field in ("llm_model", "mineru_python", "mineru_model_source"):
        if field in processing:
            baseline_processing[field] = processing[field]
    baseline_search = pinned["researcher"]["tools"]["database_search"]
    baseline_search["per_query_limit"] = 8
    baseline_search["candidate_limit_per_task"] = 8
    for name, opts in baseline_search["providers"].items():
        if opts.get("testing_only"):
            opts["enabled"] = actual["researcher"]["tools"]["database_search"]["providers"][name]["enabled"]
    if processing.get("mineru_model_source") != "local" or not os.access(
        processing.get("mineru_python") or "", os.X_OK,
    ):
        raise ValueError("the frozen local PDF parser executable is unavailable")
    if pinned != actual:
        raise ValueError("effective profile changes a frozen production workflow setting")
    official_limit = baseline.project.runtime_debug.max_model_calls
    if spec.get("max_calls", official_limit) != official_limit:
        raise ValueError("per-run safety guard must match the formal model-call limit")
    return official_limit


def build_processor(config) -> DefaultPaperProcessor:
    """Use the PDF-processing options of the standard Web workflow."""
    registry = build_model_registry(config)
    options = config.project.processing
    return DefaultPaperProcessor(
        parser=options["parser"],
        llm_client=registry.client_for(options["llm_model"]),
        dpi=int(options["dpi"]),
        min_chars_per_page=int(options["quality_min_chars_per_page"]),
        mineru_settings=MineruSettings(
            python_path=options.get("mineru_python"),
            env_name=options["mineru_env"],
            worker_path=options["mineru_worker"],
            backend=options["mineru_backend"],
            method=options["mineru_method"],
            lang=options["mineru_lang"],
            effort=options["mineru_effort"],
            timeout_seconds=options["mineru_timeout_seconds"],
            work_root=options["mineru_work_root"],
            model_source=options.get("mineru_model_source"),
        ),
    )


def scoped_report(value: str | Path, work: Path) -> dict[str, str | int]:
    report = Path(value).resolve()
    if not report.is_relative_to(work) or not report.is_file() or report.stat().st_size == 0:
        raise RuntimeError("standard workflow report is missing, empty or outside this run")
    return {
        "path": report.relative_to(work).as_posix(),
        "sha256": sha256_file(report),
        "bytes": report.stat().st_size,
    }


def extract_searches(attempts: list[dict[str, Any]], destination: Path) -> dict[str, Any]:
    executions: dict[tuple[str, str], dict[str, Any]] = {}
    for result in attempts:
        for bundle in (result, *result.get("research_bundles", [])):
            for item in bundle.get("search_executions", []):
                executions[item["execution_id"], item["started_at"]] = item
    counts, failure_codes = Counter(), Counter()
    hits = set()
    with destination.open("x", encoding="utf-8") as output:
        for item in sorted(executions.values(), key=lambda row: (row["started_at"], row["execution_id"])):
            output.write(json.dumps(item, ensure_ascii=False) + "\n")
            counts[item["status"]] += 1
            if failure := item.get("failure"):
                failure_codes[failure["code"]] += 1
            observations = item.get("parameters", {}).get("observed_hits")
            if isinstance(observations, list):
                if item["status"] == "succeeded":
                    counts["successful_nonempty" if observations else "successful_empty"] += 1
                for hit in observations:
                    identity = hit.get("candidate_key") or hit.get("document_id")
                    if identity:
                        hits.add(identity)
                counts["observed_hit_rows"] += len(observations)
    return {
        "logical_count": len(executions),
        "statuses": dict(counts),
        "failure_codes": dict(failure_codes),
        "observed_unique_works": len(hits),
        "raw_executions_sha256": sha256_file(destination),
    }


def research_metrics(attempts: list[dict[str, Any]]) -> dict[str, Any]:
    reads, read_chars, works, card_results = Counter(), Counter(), defaultdict(set), Counter()
    for attempt in attempts:
        for record in attempt.get("read_results", []):
            extent = record["content_extent"]
            reads[extent] += 1
            read_chars[extent] += len(record["text"])
            works[extent].add(record["work_id"])
        for result in attempt.get("card_generation_audit", []):
            card_results[result["status"]] += 1
    return {
        "task_attempt_statuses": dict(Counter(attempt["status"] for attempt in attempts)),
        "reads_by_extent": dict(reads),
        "read_chars_by_extent": dict(read_chars),
        "unique_read_works_by_extent": {extent: len(group) for extent, group in works.items()},
        "per_work_card_outcomes": dict(card_results),
        "built_card_count_across_attempts": sum(len(attempt.get("evidence_cards", [])) for attempt in attempts),
        "card_build_rejections": sum(len(attempt.get("card_build_rejections", [])) for attempt in attempts),
        "card_correction_rejections": sum(len(attempt.get("card_correction_rejections", [])) for attempt in attempts),
    }


def ledger_summary(path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    if not path.is_file():
        return {}, {}
    rows, by_role, by_stage = [], defaultdict(list), defaultdict(list)
    status_codes, reasons = Counter(), Counter()
    with sqlite3.connect(f"{path.as_uri()}?mode=ro", uri=True) as connection:
        for admitted, raw in connection.execute("SELECT admitted, receipt FROM calls ORDER BY rowid"):
            row = json.loads(raw)
            row["admitted"] = bool(admitted)
            row.update(estimate_usage(row))
            rows.append(row)
            by_role[row["phase"]].append(row)
            if row["stage"]:
                by_stage[row["stage"]].append(row)
            if row["http_status"] is not None:
                status_codes[str(row["http_status"])] += 1
            if row.get("failure_reason"):
                reasons[row["failure_reason"]] += 1
            if (row.get("context_admission") or {}).get("status") == "context_limit":
                reasons["context_limit"] += 1
            if row["http_status"] == 400 and row.get("failure_receipt_sha256"):
                receipt = path.parent / "raw" / f'{row["failure_receipt_sha256"]}.json.gz'
                failure = json.loads(decompress(receipt.read_bytes()))
                if CONTEXT_FAILURE.search(failure.get("message", "")):
                    reasons["server_context_limit"] += 1
    return (
        {
            **_group_summary(rows),
            "by_role": {role: _group_summary(group) for role, group in sorted(by_role.items())},
            "by_stage": {name: _group_summary(group) for name, group in sorted(by_stage.items())},
        },
        {"model_http_statuses": dict(status_codes), "model_failure_reasons": dict(reasons)},
    )


def collect_metrics(spec: dict[str, Any], physical_root: Path, work: Path, row: dict[str, Any]) -> None:
    workspace = work / spec["run_id"]
    metrics = row.setdefault("metrics", {})
    if receipts := sorted(workspace.glob("runtime/*/summary.json")):
        if len(receipts) != 1:
            raise RuntimeError("unexpected multiple copies of the workflow in this physical run")
        summary = read_json(receipts[0])
        stages = {}
        for event in summary.get("stages", []):
            stage = stages.setdefault(event["stage_name"], {"statuses": Counter(), "elapsed_ms_sum": 0.0})
            stage["statuses"][event["status"]] += 1
            stage["elapsed_ms_sum"] += float(event.get("duration_ms") or 0)
        metrics.update(
            stages=stages,
            runtime_status=summary.get("run", {}).get("status"),
            last_completed_stage=summary.get("last_completed_stage"),
            runtime_summary_sha256=sha256_file(receipts[0]),
            tool_calls=[{key: item[key] for key in ("tool_name", "calls", "empty", "failed", "success")}
                        for item in summary.get("tool_calls", [])],
            integrity_gates=[{key: value for key, value in gate.items()
                              if isinstance(value, (int, bool)) or key in {"stage_name", "report_sha256"}}
                             for gate in summary.get("integrity_gates", [])],
        )
    attempts = [read_json(path) for path in sorted((workspace / "research-runs").glob("*/*/attempt-*.json"))]
    metrics["searches"] = extract_searches(attempts, physical_root / "search-executions.private.jsonl")
    metrics["research"] = research_metrics(attempts)
    http_receipts = physical_root / "provider-http.jsonl"
    if http_receipts.is_file():
        metrics["provider_http"] = count_provider_http(http_receipts)
        metrics["provider_http_sha256"] = sha256_file(http_receipts)
    metrics["ledger"], row["health"] = ledger_summary(physical_root / "ledger/dispatch.sqlite3")
    if (result_path := work / "result.json").is_file():
        result = read_json(result_path)
        metrics["result_sha256"] = sha256_file(result_path)
        metrics["rounds"] = result["rounds"]
        metrics["novelty_points"] = len(result["brief"]["novelty_points"])
        metrics["accepted_cards"] = len(result["evidence_cards"])
        metrics["accepted_cards_source"] = "workflow_result_evidence_cards"
        metrics["rejected_cards"] = len(result["rejected_evidence"])
        metrics["reviews"] = len(result["novelty_reviews"])
        metrics["failure_codes"] = dict(Counter(event["code"] for event in result["failure_events"]))
        metrics["insufficient_final_evidence_points"] = len(result["insufficient_final_evidence_points"])


def terminal_classification(exc: BaseException | None, row: dict[str, Any], stage: str) -> tuple[str, str | None]:
    health, metrics = row.get("health", {}), row.get("metrics", {})
    statuses = health.get("model_http_statuses", {})
    reasons = health.get("model_failure_reasons", {})
    searches = metrics.get("searches", {}).get("statuses", {})
    discoveries = searches.get("successful_nonempty", 0)
    zero_hits = searches.get("successful_empty", 0)
    if isinstance(exc, KeyboardInterrupt):
        return "interrupted", "operator_interrupt"
    if isinstance(exc, sqlite3.Error) or isinstance(exc, LedgerBoundaryError):
        return "failed", "ledger_boundary_or_integrity"
    if exc is not None and (statuses.get("401") or statuses.get("403")):
        return "technical_failed", "model_authentication"
    if reasons.get("context_limit") or reasons.get("server_context_limit") or (
        exc is not None and CONTEXT_FAILURE.search(str(exc))
    ):
        return ("context_limited" if exc is not None else "completed"), "context_limited"
    if isinstance(exc, ModelCallBudgetExceeded) or reasons.get("call_limit_reached"):
        return ("budget_exhausted" if exc is not None else "completed"), "model_budget_exhausted"
    if exc is not None and statuses.get("429"):
        return "technical_failed", "model_rate_limited"
    if exc is not None and (
        statuses.get("503") or statuses.get("502") or reasons.get("model.transport")
        or reasons.get("model.transport.timeout") or isinstance(exc, TimeoutError)
    ):
        return "technical_failed", "model_transport"
    if exc is not None:
        return {
            "prepare": ("technical_failed", "startup_preflight"),
            "parse_paper": ("technical_failed", "pdf_parse"),
        }.get(stage, ("failed", "workflow_stage_failure"))
    if not discoveries and zero_hits and not searches.get("failed") and not searches.get("partial"):
        return "completed", "source_returned_no_candidates"
    if metrics.get("accepted_cards") == 0:
        return "completed", "no_accepted_evidence"
    return "completed", None


def execute(spec: dict[str, Any], physical_root: Path, work: Path, row: dict[str, Any]) -> None:
    model, endpoint, _ = MODELS[spec["model_family"]]
    profile = resolve_path(spec["profile"])
    source = resolve_path(spec["pdf_path"])
    if not source.is_relative_to(ROOT / "examples/paper-samples") or source.suffix != ".pdf":
        raise ValueError("PDF must be a registered repository sample")
    if sha256_file(source) != spec["pdf_sha256"]:
        raise ValueError("registered original PDF hash changed")
    profile_sha = sha256_file(profile)
    if spec.get("profile_sha256", profile_sha) != profile_sha:
        raise ValueError("frozen profile fingerprint changed")
    config = load_application_config(profile_path=profile, environ={})
    baseline = load_application_config(environ={})
    limit = check_profile(config, baseline, spec)
    actual_pdf = work / "input/paper.pdf"
    actual_pdf.parent.mkdir()
    shutil.copyfile(source, actual_pdf)
    if sha256_file(actual_pdf) != spec["pdf_sha256"]:
        raise ValueError("original PDF changed while preparing the isolated copy")
    config.project.processing["mineru_work_root"] = str(physical_root / "mineru")
    config.project.runtime_debug.output_root = str(work)
    config.project.runtime_debug.archive_root = str(work / "runtime-archive")
    frozen = prepare_startup(
        config,
        entrypoint="pdf",
        output_root=work,
        snapshot_dir=work / "startup",
        input_path=actual_pdf,
        include_processing=True,
        runtime_controls={"physical_model_call_limit": limit},
    )
    write_json(work / "experiment-manifest.json", frozen)
    row.update({
        "effective_config_sha256": frozen["effective_config_sha256"],
        "profile_sha256": profile_sha,
        "production_source_sha256": frozen["code"]["python_sources_sha256"],
        "prompt_fingerprints_sha256": hashlib.sha256(
            json.dumps(frozen["prompt_sha256"], sort_keys=True).encode()
        ).hexdigest(),
        "max_calls": limit,
    })
    names = [spec.get("nominal_cell_id", spec["run_id"])]
    shared_dir = resolve_path(spec.get("shared_provider_dir") or spec["shared_dir"])
    shared_dir.parent.mkdir(parents=True, exist_ok=True)
    with run_budget(
        spec["run_id"], experiment_phase=spec["phase"], model=model,
        max_calls=limit, expected_endpoint=endpoint,
        nominal_cells=names, private_root=physical_root / "ledger",
    ), observe_provider_http(
        physical_root / "provider-http.jsonl",
        shared_dir=shared_dir,
    ):
        workflow = build_standard_full_workflow(config, output_root=work)
        row["_active_stage"] = "parse_paper"
        parse_queue = time.monotonic()
        with (shared_dir.parent / "mineru.lock").open("a+b") as parse_lock:
            fcntl.flock(parse_lock, fcntl.LOCK_EX)
            parse_start = time.monotonic()
            with ledger_phase("pdf_processing"):
                processor = build_processor(config)
                document = processor.process(actual_pdf, paper_id=spec["run_id"])
                paper = processor.to_paper_input(document)
        row["pdf"] = {
            "sha256": spec["pdf_sha256"], "bytes": actual_pdf.stat().st_size,
            "actual_parser": document.source, "configured_parser": config.project.processing["parser"],
            "parse_status": "parsed", "pages": len(document.pages), "language": document.metadata.get("language"),
            "warnings": len(document.parse_warnings), "input_chars": len(document.full_text),
            "parse_queue_seconds": round(parse_start - parse_queue, 3),
            "parse_wall_seconds": round(time.monotonic() - parse_start, 3),
        }
        # textify can return a page list with no readable text. Mark it explicitly.
        if not document.pages or not any(page.text.strip() for page in document.pages):
            row["pdf"]["parse_status"] = "no_readable_text"
            raise ValueError("PDF has no readable source material after production processing")
        write_json(work / "paper-input.json", paper.model_dump(mode="json"))
        row["_active_stage"] = "workflow"
        result = workflow.run(paper, run_identity={
            "entrypoint": "pdf",
            "input_identity": {"paper_pdf": "input/paper.pdf", "paper_sha256": spec["pdf_sha256"]},
            "physical_run_id": spec["run_id"],
        })
        row["runtime_run_id"] = workflow.last_runtime_run_id
        write_json(work / "result.json", result.model_dump(mode="json"))
        row["_active_stage"] = "report_integrity"
        row["reports"] = {
            name: scoped_report(path, work)
            for name, path in workflow.last_rendered_report_paths.items()
        }
        primary = scoped_report(workflow.last_rendered_report_path, work)
        row["reports"]["primary"] = primary


def run(spec: dict[str, Any]) -> dict[str, Any]:
    validate_spec(spec)
    physical_root = resolve_path(spec["run_private_root"])
    if physical_root.name != spec["run_id"]:
        raise ValueError("physical directory must be named by its immutable run ID")
    physical_root.mkdir(parents=True, mode=0o700, exist_ok=False)
    work = physical_root / "workflow"
    work.mkdir()
    row = {key: spec.get(key) for key in ("run_id", "phase", "sample_id", "repeat", "model_family")}
    row.update(schema_version=1, started_at=now(), _active_stage="prepare")
    start = time.monotonic()
    failure: BaseException | None = None
    with (physical_root / "workflow.log").open("x", encoding="utf-8") as output:
        with redirect_stdout(output), redirect_stderr(output):
            logging.basicConfig(stream=output)
            try:
                execute(spec, physical_root, work, row)
            except (Exception, KeyboardInterrupt) as exc:
                failure = exc
                logging.exception("The registered physical run did not finish normally")
            try:
                collect_metrics(spec, physical_root, work, row)
            except Exception as exc:
                failure = failure or exc
                row["receipt_error_type"] = type(exc).__name__
                logging.exception("Physical run receipts could not be summarized")
    stage = row.pop("_active_stage")
    row["status"], row["stop_reason"] = terminal_classification(failure, row, stage)
    row.update(ended_at=now(), run_wall_seconds=round(time.monotonic() - start, 3))
    if failure is not None:
        row.update(failure_type=type(failure).__name__, failed_stage=stage)
    write_json(work / "run.json", {
        "paper_id": spec["run_id"], "status": row["status"], "runtime_run_id": row.get("runtime_run_id"),
        "rendered_report_path": row.get("reports", {}).get("primary", {}).get("path"),
        "rendered_report_paths": {name: info["path"] for name, info in row.get("reports", {}).items()},
    })
    write_json(physical_root / "terminal.json", row)
    return row


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assignment", required=True, type=Path)
    args = parser.parse_args()
    # All PDF, model, HTTP, annotations and material receipts live only in this run.
    os.umask(0o077)
    row = run(read_json(args.assignment))
    print(json.dumps({key: row.get(key) for key in ("run_id", "status", "stop_reason")}))
    if row["status"] != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
