"""Durable experiment dispatch guard and publication of data-minimized receipts."""

from __future__ import annotations

import argparse
import contextvars
import gzip
import hashlib
import json
import os
import re
import sqlite3
import tempfile
import urllib.parse
from collections import defaultdict
from collections.abc import Iterator, Mapping, Sequence
from contextlib import contextmanager
from datetime import datetime, timezone
from math import isfinite
from pathlib import Path
from typing import Any

from backend.env.model_client import (
    ModelCallBudgetExceeded,
    ModelCallEvent,
    reset_model_call_budget,
    set_model_call_budget,
)
from novelty_agent_framework.core.runtime_artifacts import _current_scope, _current_stage, _current_stage_id

from .ledger_pricing import (
    LONG_CONTEXT_ABOVE,
    LUNA_MODEL,
    RATES,
    SOURCE,
    USD_TO_CNY_SCENARIO,
    estimate_usage,
    token_int,
    token_parts,
)

REPO = Path(__file__).resolve().parents[2]
PRIVATE_ROOT = REPO / "outputs" / "cross-domain" / "ledger"
PUBLIC_DIR = REPO / "docs" / "experiments" / "cross-domain-generalization"
LUNA_ENDPOINT = "https://api.openai.com/v1/chat/completions"
_ROLE: contextvars.ContextVar[str | None] = contextvars.ContextVar("formal_experiment_role", default=None)
_SIMPLE_ID = re.compile(r"[\w.:@-]{1,155}", re.ASCII)
_SCHEMA = """
CREATE TABLE IF NOT EXISTS runs (
    run_id TEXT PRIMARY KEY,
    manifest TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS calls (
    run_id TEXT NOT NULL,
    call_id TEXT NOT NULL,
    admitted INTEGER NOT NULL,
    request_sha256 TEXT,
    receipt TEXT NOT NULL,
    PRIMARY KEY (run_id, call_id),
    FOREIGN KEY (run_id) REFERENCES runs(run_id)
);
CREATE INDEX IF NOT EXISTS calls_request ON calls(run_id, request_sha256);
"""


class LedgerBoundaryError(RuntimeError):
    """A configured experiment request or receipt violates its audited boundary."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _safe_id(value: Any) -> str | None:
    return value if isinstance(value, str) and _SIMPLE_ID.fullmatch(value) else None


def _seconds(value: Any) -> int | float | None:
    return value if type(value) in {int, float} and isfinite(value) and value > 0 else None


def _json(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False).encode("utf-8")


def _sha(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _hash_text(value: Any) -> str | None:
    return _sha(value.encode("utf-8")) if isinstance(value, str) else None


def _prepare_private(root: Path) -> None:
    root.mkdir(parents=True, exist_ok=True, mode=0o700)
    root.chmod(0o700)
    raw = root / "raw"
    raw.mkdir(exist_ok=True, mode=0o700)
    db = root / "dispatch.sqlite3"
    db.touch(mode=0o600, exist_ok=True)
    db.chmod(0o600)


@contextmanager
def _connect(root: Path, *, writing: bool = False) -> Iterator[sqlite3.Connection]:
    connection = sqlite3.connect(root / "dispatch.sqlite3", timeout=30)
    try:
        connection.executescript(_SCHEMA)
        if writing:
            connection.execute("BEGIN IMMEDIATE")
        with connection:
            yield connection
    finally:
        connection.close()


def _archive(root: Path, value: Any) -> str:
    body = _json(value)
    checksum = _sha(body)
    path = root / "raw" / f"{checksum}.json.gz"
    if not path.is_file():
        with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
            staging = Path(tmp.name)
            try:
                tmp.write(gzip.compress(body, mtime=0))
                tmp.flush()
                os.fsync(tmp.fileno())
                staging.replace(path)
                directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY)
                try:
                    os.fsync(directory)
                finally:
                    os.close(directory)
            finally:
                staging.unlink(missing_ok=True)
    return checksum


def _resolve_endpoint(value: str) -> str:
    parts = urllib.parse.urlsplit(value)
    if parts.username or parts.password or parts.query or parts.fragment:
        raise ValueError("Experiment endpoint cannot contain credentials or options")
    path = parts.path.rstrip("/")
    if not path.endswith("/chat/completions"):
        path += "/chat/completions"
    return urllib.parse.urlunsplit((parts.scheme, parts.netloc, path, "", ""))


def _configuration(experiment_phase: str, model: str, endpoint: str | None) -> str:
    if experiment_phase in {"P1", "P2"}:
        if model != LUNA_MODEL or endpoint and _resolve_endpoint(endpoint) != LUNA_ENDPOINT:
            raise ValueError("P1/P2 require the frozen Luna profile and official OpenAI endpoint")
        return LUNA_ENDPOINT
    lab_endpoint = "http://127.0.0.1:8000/v1/chat/completions"
    if (experiment_phase != "P3" or model != "qwen2.5-7b-instruct"
            or not endpoint or _resolve_endpoint(endpoint) != lab_endpoint):
        raise ValueError("P3 is restricted to the registered lab vLLM SSH tunnel on port 8000")
    return lab_endpoint


def _event_role(stage: str | None, alias: str | None) -> str:
    if _ROLE.get():
        return _ROLE.get() or "unscoped"
    combined = " ".join(item for item in (stage, alias) if item).lower()
    for role, markers in (
        ("validator", ("validat", "verifier")),
        ("reviewer", ("review",)),
        ("planner", ("plan_", "planner")),
        ("researcher", ("research", "evidence_card")),
        ("extractor", ("extract",)),
        ("scribe", ("scribe", "report")),
        ("controller", ("controller", "orchestrat")),
    ):
        if any(marker in combined for marker in markers):
            return role
    return stage or alias or "unscoped"


@contextmanager
def phase(role: str) -> Iterator[None]:
    if not _safe_id(role):
        raise ValueError("A stable model role identifier is required")
    token = _ROLE.set(role)
    try:
        yield
    finally:
        _ROLE.reset(token)


class RunBudget:
    def __init__(self, root: Path, run_id: str, config: Mapping[str, Any], endpoint: str):
        self.root = root
        self.run_id = run_id
        self.config = config
        self.endpoint = endpoint

    def _new_row(self, event: ModelCallEvent) -> dict[str, Any]:
        scope = _current_scope.get()
        stage = _safe_id(_current_stage.get())
        alias = _safe_id(event.alias)
        options = event.request_options or {}
        payload = event.request_payload or {}
        return {
            "physical_run_id": self.run_id,
            "experiment_phase": self.config["experiment_phase"],
            "call_id": event.call_id,
            "phase": _event_role(stage, alias),
            "stage": stage,
            "stage_id": _safe_id(_current_stage_id.get()),
            "point_id": _safe_id(scope.get("point_id")),
            "task_id": _safe_id(scope.get("task_id")),
            "task_attempt": token_int(scope.get("attempt")),
            "model": _safe_id(event.model),
            "alias": alias,
            "provider": _safe_id(event.provider),
            "response_model": None,
            "started_at": event.started_at.isoformat(),
            "finished_at": None,
            "latency_ms": None,
            "outcome": "pending",
            "transport_invoked": False,
            "request_sha256": _archive(self.root, payload) if event.request_payload is not None else None,
            "response_sha256": None,
            "response_id_sha256": None,
            "provider_request_id_sha256": None,
            "usage_receipt_sha256": None,
            "request_message_count": event.message_count,
            "request_timeout_seconds": _seconds(options.get("timeout_seconds")),
            "requested_output_token_limit": token_int(payload.get("max_completion_tokens", payload.get("max_tokens"))),
            "requested_service_tier": _safe_id(payload.get("service_tier")),
            "response_service_tier": None,
            "requested_reasoning_effort": _safe_id(payload.get("reasoning_effort")),
            "endpoint_sha256": _hash_text(options.get("endpoint")),
            "http_status": None,
            "retry_of": None,
            "retry_attribution": None,
            "usage_state": "not_dispatched",
            "prompt_token_integrity": ("server_receipt_only_no_truncation_verification"
                                       if self.config["experiment_phase"] == "P3" else None),
            "milestones": [],
            **token_parts({}),
        }

    def _begin(self, connection: sqlite3.Connection, row: dict[str, Any],
               event: ModelCallEvent, known: bool) -> BaseException | None:
        if known:
            return LedgerBoundaryError("Duplicate or cancelled experiment call identifier")
        endpoint = (event.request_options or {}).get("endpoint")
        payload = event.request_payload or {}
        model = self.config["model"]
        if event.model != model or payload.get("model") != model or endpoint != self.endpoint:
            row.update(outcome="not_dispatched", failure_reason="model_or_endpoint_mismatch")
            return LedgerBoundaryError("Experiment model/endpoint differs from the frozen configuration")
        if payload.get("stream"):
            row.update(outcome="not_dispatched", failure_reason="unsupported_streaming_request")
            return LedgerBoundaryError("The experiment requires a complete model response receipt")
        if self.config["experiment_phase"] == "P3":
            tool_choice = payload.get("tool_choice")
            supported = tool_choice is None or tool_choice == "auto" or (
                tool_choice == "none" and not payload.get("tools")
            )
            if not supported:
                row.update(outcome="not_dispatched", failure_reason="p3_unsupported_tool_choice")
                return LedgerBoundaryError("The frozen local server cannot enforce this tool_choice")
        count = connection.execute(
            "SELECT count(*) FROM calls WHERE run_id=? AND admitted=1", (self.run_id,),
        ).fetchone()[0]
        if count >= self.config["max_calls"]:
            row.update(outcome="not_dispatched", failure_reason="call_limit_reached")
            return ModelCallBudgetExceeded("Experiment model-call safety limit reached before dispatch")
        rows = connection.execute(
            "SELECT receipt FROM calls WHERE run_id=? AND request_sha256=? ORDER BY rowid DESC",
            (self.run_id, row["request_sha256"]),
        )
        for (previous_text,) in rows:
            previous = json.loads(previous_text)
            if previous["phase"] != row["phase"] or previous["task_id"] != row["task_id"]:
                continue
            if previous["outcome"] in {"failed", "cancelled"} and previous["transport_invoked"]:
                row.update(retry_of=previous["call_id"], retry_attribution="same_wire_payload_after_failure")
            break
        row["outcome"] = "admitted"
        return None

    def _update(self, row: dict[str, Any], event: ModelCallEvent) -> None:
        name = event.phase
        details = event.details
        if name == "TRANSPORT_INVOKED":
            row.update(transport_invoked=True, outcome="dispatched", usage_state="unknown")
        elif name == "RESPONSE_HEADERS":
            row["http_status"] = token_int(details.get("http_status"))
            row["provider_request_id_sha256"] = _hash_text(details.get("provider_request_id"))
        elif name == "RESPONSE_BODY_COMPLETE":
            row["response_body_bytes"] = token_int(details.get("body_bytes"))
        elif name == "RESPONSE_PARSED":
            row["response_id_sha256"] = _hash_text(details.get("response_id"))
        elif name == "CONTEXT_ADMISSION":
            row["context_admission"] = {
                key: value for key, value in details.items()
                if key in {"mode", "decision", "status", "code", "reason", "counter", "exact",
                           "input_tokens", "output_tokens_reserved", "requested_total_tokens",
                           "profile_context_window", "server_context_window", "effective_context_window",
                           "window_source", "output_reservation_field", "would_reject", "payload_sha256"}
                and (type(value) in {int, bool} or _safe_id(value))
            }
        if event.response is not None:
            raw = event.response.raw
            row["response_sha256"] = _archive(self.root, raw)
            row["response_model"] = _safe_id(raw.get("model"))
            row["response_service_tier"] = _safe_id(raw.get("service_tier"))
            row["response_id_sha256"] = _hash_text(raw.get("id")) or row["response_id_sha256"]
        usage = event.response.usage if event.response and event.response.usage else event.provider_usage
        if usage:
            row.update(token_parts(usage))
            row["usage_receipt_sha256"] = _archive(self.root, usage)
            row["usage_state"] = ("reported" if row["input_tokens"] is not None and row["output_tokens"] is not None
                                  else "incomplete")
        if name in {"COMPLETE", "CANCELLED"}:
            if row["outcome"] not in {"response_received", "late_response"}:
                row.update(finished_at=_now(), latency_ms=event.duration_ms)
            if event.error is not None:
                milestones = row["milestones"]
                if (type(event.error).__name__ == "ModelTraceError" and milestones
                        and milestones[-1]["event"] == "TRANSPORT_INVOKED"
                        and not row.get("cancelled_at")):
                    # Main calls its trace observer before entering urllib.
                    row.update(transport_invoked=False, usage_state="not_dispatched")
                reason = _safe_id(getattr(event.error, "failure_reason", None))
                row["failure_reason"] = reason or type(event.error).__name__
                row["failure_receipt_sha256"] = _archive(
                    self.root, {"type": type(event.error).__name__, "message": str(event.error)},
                )
                status = getattr(event.error.__cause__, "code", None)
                if isinstance(status, int) and row["http_status"] is None:
                    row["http_status"] = status
            if name == "CANCELLED":
                row["cancelled_at"] = _now()
                if row["outcome"] not in {"response_received", "late_response"}:
                    row["outcome"] = "cancelled" if row["transport_invoked"] else "not_dispatched"
            elif event.response is not None:
                row["outcome"] = "late_response" if row.get("cancelled_at") else "response_received"
            elif row["outcome"] not in {"response_received", "late_response"}:
                row["outcome"] = "failed" if row["transport_invoked"] else "not_dispatched"

    def observe(self, event: ModelCallEvent) -> None:
        if not _safe_id(event.call_id):
            raise LedgerBoundaryError("Missing or invalid experiment call identifier")
        error: BaseException | None = None
        with _connect(self.root, writing=True) as connection:
            old = connection.execute(
                "SELECT admitted, receipt FROM calls WHERE run_id=? AND call_id=?",
                (self.run_id, event.call_id),
            ).fetchone()
            admitted, row = (old[0], json.loads(old[1])) if old else (0, self._new_row(event))
            if event.phase == "START":
                error = self._begin(connection, row, event, old is not None)
                if error is None:
                    admitted = 1
            elif event.phase == "TRANSPORT_INVOKED" and (
                not admitted or row.get("cancelled_at") or row["transport_invoked"]
            ):
                error = LedgerBoundaryError("Transport attempted without a fresh audited admission")
            else:
                self._update(row, event)
            row["milestones"].append({"event": event.phase, "at": _now(), "blocked": error is not None})
            connection.execute(
                """INSERT INTO calls VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(run_id, call_id) DO UPDATE SET admitted=excluded.admitted,
                request_sha256=excluded.request_sha256, receipt=excluded.receipt""",
                (self.run_id, event.call_id, admitted, row["request_sha256"], _json(row).decode("utf-8")),
            )
        if error is not None:
            raise error

    def close(self, error: BaseException | None) -> None:
        manifest = dict(self.config, ended_at=_now(),
                        exit_type=type(error).__name__ if error is not None else None)
        with _connect(self.root, writing=True) as connection:
            connection.execute("UPDATE runs SET manifest=? WHERE run_id=?",
                               (_json(manifest).decode("utf-8"), self.run_id))


@contextmanager
def run_budget(
    physical_run_id: str, *, experiment_phase: str, model: str, max_calls: int,
    nominal_cells: Sequence[str] = (), expected_endpoint: str | None = None,
    private_root: Path | str | None = None,
) -> Iterator[RunBudget]:
    """Protect one physical runtime. Reuse the receipts, never its run identifier."""
    if not _safe_id(physical_run_id) or type(max_calls) is not int or max_calls < 1:
        raise ValueError("A valid physical run identifier and finite positive call limit are required")
    if any(not _safe_id(cell) for cell in nominal_cells):
        raise ValueError("Nominal cell identifiers must be stable identifiers")
    endpoint = _configuration(experiment_phase, model, expected_endpoint)
    root = Path(private_root) if private_root is not None else PRIVATE_ROOT
    _prepare_private(root)
    manifest = {
        "physical_run_id": physical_run_id,
        "experiment_phase": experiment_phase,
        "model": model,
        "endpoint_sha256": _hash_text(endpoint),
        "max_calls": max_calls,
        "nominal_cells": list(nominal_cells),
        "started_at": _now(),
        "ended_at": None,
    }
    with _connect(root, writing=True) as connection:
        try:
            connection.execute("INSERT INTO runs VALUES (?, ?)",
                               (physical_run_id, _json(manifest).decode("utf-8")))
        except sqlite3.IntegrityError as exc:
            raise LedgerBoundaryError("A physical run identifier can only be used once") from exc
    budget = RunBudget(root, physical_run_id, manifest, endpoint)
    token = set_model_call_budget(budget.observe)
    error: BaseException | None = None
    try:
        yield budget
    except BaseException as exc:
        error = exc
        raise
    finally:
        reset_model_call_budget(token)
        budget.close(error)


def _group_summary(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    dispatched = [row for row in rows if row["transport_invoked"]]
    estimated = [row for row in dispatched if row["usage_estimated_charge"] is not None]
    unknown = [row for row in dispatched if row["usage_state"] in {"unknown", "incomplete"}]
    token_keys = ("input_tokens", "output_tokens", "cached_input_tokens",
                  "cache_write_input_tokens", "reasoning_tokens", "total_tokens")
    result = {
        "logical_calls": len(rows),
        "admitted_logical_calls": sum(row["admitted"] for row in rows),
        "real_dispatches": len(dispatched),
        "not_dispatched": len(rows) - len(dispatched),
        "pre_dispatch_call_limit_rejections": sum(
            row.get("failure_reason") == "call_limit_reached" for row in rows),
        "retry_candidates": sum(bool(row["retry_of"]) for row in dispatched),
        "unknown_or_incomplete_usage": len(unknown),
        "successful_responses": sum(row["outcome"] in {"response_received", "late_response"}
                                    for row in dispatched),
        "late_responses": sum(row["outcome"] == "late_response" for row in dispatched),
        "filtered_or_failed_dispatches": sum(row["outcome"] == "failed" for row in dispatched),
        "dispatches_without_usage_estimate": len(dispatched) - len(estimated),
        "paid_dispatches_without_usage_estimate": sum(
            row["experiment_phase"] != "P3" and row["usage_estimated_charge"] is None
            for row in dispatched),
        "local_dispatches_unpriced": sum(row["experiment_phase"] == "P3" for row in dispatched),
        "usage_estimated_charge_usd_known_subtotal": (
            round(sum(row["usage_estimated_charge"] for row in estimated), 12) if estimated else None
        ),
        "usage_estimated_charge_cny_scenario_known_subtotal": (
            round(sum(row["usage_estimated_charge_cny"] for row in estimated), 12) if estimated else None
        ),
        "actual_bill": None,
    }
    result["reported_token_subtotals"] = {
        key: {
            "tokens": sum(row[key] for row in dispatched if row[key] is not None)
                      if any(row[key] is not None for row in dispatched) else None,
            "reporting_dispatches": sum(row[key] is not None for row in dispatched),
        }
        for key in token_keys
    }
    return result


def _atomic_write(path: Path, data: bytes) -> None:
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as tmp:
        staging = Path(tmp.name)
        try:
            tmp.write(data)
            tmp.flush()
            staging.chmod(0o644)
            staging.replace(path)
        finally:
            staging.unlink(missing_ok=True)


def _archive_check(root: Path, rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
    checksums = {row[key] for row in rows for key in ("request_sha256", "response_sha256",
                 "usage_receipt_sha256", "failure_receipt_sha256") if row.get(key)}
    invalid: list[str] = []
    for checksum in sorted(checksums):
        raw_path = root / "raw" / f"{checksum}.json.gz"
        try:
            if _sha(gzip.decompress(raw_path.read_bytes())) != checksum:
                invalid.append(checksum)
        except (OSError, EOFError):
            invalid.append(checksum)
    return {"total_indexed_files": len(checksums), "missing_or_invalid_sha256": invalid}


def publish(
    *, private_root: Path | str | None = None, public_dir: Path | str | None = None,
) -> dict[str, Any]:
    """Export metadata and indexed receipt hashes. Raw content stays local."""
    root = Path(private_root) if private_root is not None else PRIVATE_ROOT
    target = Path(public_dir) if public_dir is not None else PUBLIC_DIR
    _prepare_private(root)
    target.mkdir(parents=True, exist_ok=True)
    groups: dict[tuple[str, str, str], list[dict[str, Any]]] = defaultdict(list)
    by_run: dict[str, list[dict[str, Any]]] = defaultdict(list)
    rows: list[dict[str, Any]] = []
    # Serialize snapshots with lifecycle updates and exports in other processes.
    with _connect(root, writing=True) as connection:
        manifests = {
            row_id: json.loads(manifest)
            for row_id, manifest in connection.execute("SELECT run_id, manifest FROM runs ORDER BY rowid")
        }
        for admitted, receipt in connection.execute("SELECT admitted, receipt FROM calls ORDER BY rowid"):
            row = json.loads(receipt)
            row["admitted"] = bool(admitted)
            row["predispatch_blocked"] = not row["transport_invoked"]
            manifest = manifests[row["physical_run_id"]]
            if row["outcome"] in {"admitted", "pending"} and manifest["ended_at"]:
                row.update(outcome="not_dispatched", failure_reason="run_closed_before_transport")
            row.update(estimate_usage(row))
            rows.append(row)
            by_run[row["physical_run_id"]].append(row)
            groups[(row["experiment_phase"], row["model"], row["phase"])].append(row)

        run_summaries = []
        for run_id, manifest in manifests.items():
            totals = _group_summary(by_run[run_id])
            started = datetime.fromisoformat(manifest["started_at"])
            ended = manifest["ended_at"]
            run_summaries.append({
                **manifest,
                **totals,
                "wall_clock_seconds": round((datetime.fromisoformat(ended) - started).total_seconds(), 3)
                                      if ended else None,
                "unused_call_admissions": manifest["max_calls"] - totals["admitted_logical_calls"],
                "call_limit_reached": totals["admitted_logical_calls"] >= manifest["max_calls"],
            })

        index = _archive_check(root, rows)
        envelope = b"".join(_json(row) + b"\n" for row in rows)
        summary = {
            "schema_version": 1,
            "generated_at": _now(),
            "calls_sha256": _sha(envelope),
            "physical_run_count": len(manifests),
            "open_physical_runs": sorted(run_id for run_id, manifest in manifests.items()
                                         if not manifest["ended_at"]),
            "total": _group_summary(rows),
            "runs": run_summaries,
            "by_model_phase_role": [
                {"experiment_phase": exp, "model": model, "phase": role, **_group_summary(group_rows)}
                for (exp, model, role), group_rows in groups.items()
            ],
            "pricing_source": SOURCE,
            "pricing_currency": "USD",
            "luna_standard_rates_per_million_tokens": {key: float(rate) for key, rate in RATES.items()},
            "luna_long_context_above_input_tokens": LONG_CONTEXT_ABOVE,
            "usd_to_cny_scenario_rate": float(USD_TO_CNY_SCENARIO),
            "actual_provider_invoice_supplied": False,
            "private_archive": {
                "repository_relative": "outputs/formal-revalidation-ledger/private",
                "content_address_pattern": "raw/{sha256}.json.gz",
                **index,
            },
        }
        _atomic_write(target / "calls.jsonl", envelope)
        _atomic_write(target / "budget-reconciliation.json", _json(summary) + b"\n")
    if index["missing_or_invalid_sha256"]:
        raise LedgerBoundaryError("The experiment's private receipts failed hash reconciliation")
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--publish", action="store_true", required=True)
    parser.add_argument("--private-root", type=Path)
    parser.add_argument("--public-dir", type=Path)
    args = parser.parse_args()
    report = publish(private_root=args.private_root, public_dir=args.public_dir)
    totals = report["total"]
    print(f'{report["physical_run_count"]} physical runs, {totals["real_dispatches"]} dispatches, '
          f'{totals["unknown_or_incomplete_usage"]} unknown or incomplete usages')


if __name__ == "__main__":
    main()
