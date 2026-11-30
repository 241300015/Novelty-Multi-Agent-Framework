"""Collect sanitized P3 runtime and published-ledger observations. No generation."""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError
from urllib.request import HTTPRedirectHandler, ProxyHandler, build_opener

from .qwen import MODEL_ALIAS, MODEL_ID, PROFILE, resolve_qwen_overlay

DIGEST = "e737aff7b8d457961517eb4895c0c1c597867d943a7f8dc82965eb826de324b8"
WINDOW = 8192
PUBLIC_LEDGER = PROFILE.parent / "calls.jsonl"
JOURNAL_MARKERS = {
    "chat_history_truncation": "truncating input messages",
    "runner_prompt_truncation": "truncating input prompt",
    "context_shift": "shifting context",
    "cache_shift": "shifting cache",
    "context_overflow": "context overflow",
    "context_per_sequence": "n_ctx_per_seq",
}
LENGTH_FIELDS = re.compile(r"\b(limit|prompt|keep|new|n_ctx_per_seq)\s*[:=]\s*(\d+)")
OUTCOMES = {
    "pending", "admitted", "dispatched", "response_received", "late_response",
    "failed", "cancelled", "not_dispatched",
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def integer(value):
    return value if type(value) is int and value >= 0 else None


def _model_metadata(opener, base, path):
    try:
        with opener.open(base + path, timeout=8) as response:
            models = json.load(response)["models"]
            row = next((m for m in models if m.get("name") == MODEL_ID), None)
            return response.status, row
    except HTTPError as exc:
        return exc.code, None
    except (OSError, ValueError, KeyError, TypeError):
        return "unavailable", None


def _digest(row):
    digest = row.get("digest", "")
    return digest if isinstance(digest, str) and re.fullmatch("[0-9a-f]{64}", digest) else None


def runtime_snapshot():
    local_base = resolve_qwen_overlay()["models"][MODEL_ALIAS]["base_url"].removesuffix("/v1")
    direct = build_opener(ProxyHandler({}), NoRedirect())
    tags_status, installed = _model_metadata(direct, local_base, "/api/tags")
    ps_status, loaded = _model_metadata(direct, local_base, "/api/ps")
    installed_digest = _digest(installed or {})
    loaded_digest = _digest(loaded or {})
    runtime_window = integer((loaded or {}).get("context_length"))
    return {
        "tags_http_status": tags_status,
        "ps_http_status": ps_status,
        "model_listed": installed is not None,
        "installed_digest": installed_digest,
        "installed_digest_matches": installed_digest == DIGEST,
        "model_loaded": loaded is not None,
        "loaded_digest": loaded_digest,
        "runtime_context_tokens": runtime_window,
        "runtime_vram_bytes": integer((loaded or {}).get("size_vram")),
        "runtime_digest_and_window_match": loaded_digest == DIGEST and runtime_window == WINDOW,
    }


def _utc(value):
    moment = datetime.fromisoformat(value)
    if moment.utcoffset() is None:
        raise ValueError("journal boundary requires an ISO timestamp with UTC offset")
    return moment.astimezone(timezone.utc)


def _journal_time(record):
    try:
        micros = int(record["__REALTIME_TIMESTAMP"])
        return datetime.fromtimestamp(micros // 1_000_000, timezone.utc) + timedelta(
            microseconds=micros % 1_000_000
        )
    except (KeyError, TypeError, ValueError, OSError, OverflowError):
        return None


def _run_intervals(path):
    """Number published completed runs chronologically, independent of private IDs."""
    intervals = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line:
            continue
        row = json.loads(line)
        start, end = _utc(row["started_at"]), _utc(row["ended_at"])
        if start >= end:
            raise ValueError("run interval requires start strictly before end")
        intervals.append((start, end))
    return sorted(intervals)


def journal_summary(since, until, *, run_intervals=()):
    start, end = _utc(since), _utc(until)
    if start > end:
        raise ValueError("journal start must precede end")
    cmd = [
        "journalctl", "--no-pager", "--output=json", "--unit=ollama",
        f"--since=@{int(start.timestamp())}", f"--until=@{int(end.timestamp()) + 1}",
        "--grep=" + "|".join(JOURNAL_MARKERS.values()), "--case-sensitive=no",
    ]
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=20, check=False)
    except (OSError, subprocess.TimeoutExpired):
        return {"status": "journal_unavailable"}
    events = []
    for line in result.stdout.splitlines():
        try:
            record = json.loads(line)
            message = record["MESSAGE"]
        except (ValueError, KeyError, TypeError):
            continue
        if not isinstance(message, str):
            continue
        match = next((key for key, phrase in JOURNAL_MARKERS.items() if phrase in message.lower()), None)
        if match:
            occurred_at = _journal_time(record)
            if occurred_at is not None and not start <= occurred_at <= end:
                continue
            candidates = [
                (ordinal, run_start, run_end) for ordinal, (run_start, run_end)
                in enumerate(run_intervals, 1)
                if occurred_at is not None and run_start <= occurred_at <= run_end
            ]
            event = {
                "category": match,
                "observed_at_utc": occurred_at.isoformat() if occurred_at else None,
                "lengths": {key: int(num) for key, num in LENGTH_FIELDS.findall(message)},
                "run_interval": None,
            }
            if len(candidates) == 1:
                ordinal, run_start, run_end = candidates[0]
                event["run_interval"] = {"chronological_ordinal": ordinal,
                                         "started_at_utc": run_start.isoformat(),
                                         "ended_at_utc": run_end.isoformat()}
            events.append(event)
    return {
        "status": "read" if result.returncode == 0 else "no_matching_records_or_unavailable",
        "since_utc": start.isoformat(),
        "until_utc": end.isoformat(),
        "event_counts": dict(Counter(event["category"] for event in events)),
        "observed_lengths": events,
        "unique_run_interval_matches": sum(event["run_interval"] is not None for event in events),
        "scope": "ollama_service_window_unattributed_to_individual_requests",
        "no_match_does_not_prove_no_truncation": True,
    }


def ledger_summary(path):
    rows = []
    with Path(path).open(encoding="utf-8") as handle:
        for line in handle:
            row = json.loads(line)
            if row.get("experiment_phase") == "P3":
                rows.append(row)
    dispatched = [row for row in rows if row.get("transport_invoked") is True]
    reported = [row for row in dispatched if integer(row.get("input_tokens")) is not None]
    prompt = [row["input_tokens"] for row in reported]
    totals = [
        row["input_tokens"] + row["requested_output_token_limit"]
        for row in reported if integer(row.get("requested_output_token_limit")) is not None
    ]
    actual_totals = [
        row["input_tokens"] + row["output_tokens"]
        for row in reported if integer(row.get("output_tokens")) is not None
    ]
    limits = Counter(row["requested_output_token_limit"] for row in dispatched
                     if integer(row.get("requested_output_token_limit")) is not None)
    return {
        "p3_calls": len(rows),
        "transport_invoked": len(dispatched),
        "response_receipts": sum(bool(row.get("response_sha256")) for row in dispatched),
        "usage_receipts": sum(bool(row.get("usage_receipt_sha256")) for row in dispatched),
        "server_reported_prompt_token_calls": len(reported),
        "unknown_prompt_token_calls": len(dispatched) - len(reported),
        "reported_prompt_tokens_max": max(prompt, default=None),
        "reported_prompt_tokens_at_or_above_window": sum(n >= WINDOW for n in prompt),
        "reported_prompt_plus_requested_output_known_calls": len(totals),
        "reported_prompt_plus_requested_output_over_window": sum(n > WINDOW for n in totals),
        "reported_prompt_plus_reported_output_known_calls": len(actual_totals),
        "reported_prompt_plus_reported_output_over_window": sum(n > WINDOW for n in actual_totals),
        "requested_output_token_limits": {str(cap): count for cap, count in sorted(limits.items())},
        "outcomes": dict(Counter(row["outcome"] if row.get("outcome") in OUTCOMES else "other"
                                 for row in rows)),
        "http_4xx_or_5xx": sum(400 <= (integer(row.get("http_status")) or 0) < 600
                               for row in dispatched),
        "unexpected_requested_model": sum(row.get("model") != MODEL_ID for row in dispatched),
        "unexpected_reported_model": sum(row.get("response_model") not in (None, MODEL_ID)
                                         for row in dispatched),
        "prompt_integrity": "server_receipt_only_no_truncation_verification",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skip-runtime", action="store_true", help="Skip both local metadata GETs.")
    parser.add_argument("--require-loaded", action="store_true", help="Require matching live model and window.")
    parser.add_argument("--ledger", nargs="?", type=Path, const=PUBLIC_LEDGER,
                        help="Summarize published P3 rows. Defaults to the experiment ledger when passed without a path.")
    parser.add_argument("--journal-since", help="ISO timestamp with UTC offset.")
    parser.add_argument("--journal-until", help="ISO timestamp with UTC offset. Defaults to sampling time.")
    parser.add_argument("--run-intervals", type=Path,
                        help="Published runs.jsonl for unique chronological time correlation.")
    parser.add_argument("--output", type=Path, help="Save the sanitized JSON to a chosen path.")
    args = parser.parse_args()
    if args.require_loaded and args.skip_runtime:
        parser.error("--require-loaded requires runtime capture")
    if (args.journal_until or args.run_intervals) and not args.journal_since:
        parser.error("--journal-until and --run-intervals require --journal-since")
    now = datetime.now(timezone.utc).isoformat()
    results = {"sampled_at_utc": now, "expected_model": MODEL_ID,
               "expected_digest": DIGEST, "expected_context_tokens": WINDOW}
    if not args.skip_runtime:
        results["runtime"] = runtime_snapshot()
    if args.journal_since:
        run_intervals = _run_intervals(args.run_intervals) if args.run_intervals else ()
        results["journal"] = journal_summary(args.journal_since, args.journal_until or now,
                                             run_intervals=run_intervals)
    if args.ledger:
        results["ledger"] = ledger_summary(args.ledger)
    payload = json.dumps(results, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(payload, encoding="utf-8")
    else:
        print(payload, end="")
    if args.require_loaded and not results["runtime"]["runtime_digest_and_window_match"]:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
