"""Experiment-only shared arXiv admission and physical HTTP accounting."""

from __future__ import annotations

import asyncio
import fcntl
import json
import re
import time
from collections import Counter
from contextlib import asynccontextmanager, contextmanager, nullcontext
from datetime import UTC, datetime
from pathlib import Path
from threading import Lock
from unittest.mock import patch

import httpx

from novelty_agent_framework.core.runtime_artifacts import _current_stage, _current_stage_id
from novelty_agent_framework.tools.database_search.providers.arxiv_scheduler import (
    provider_task_id,
    retry_delay,
)


ARXIV_HOSTS = {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}
DOI_HOSTS = {
    "doi.org": ("doi_org", "/api/handles/"),
    "dx.doi.org": ("doi_org", "/api/handles/"),
    "api.crossref.org": ("crossref", "/works/"),
    "api.datacite.org": ("datacite", "/dois/"),
}
OTHER_DISCOVERY_HOSTS = {
    "api.elsevier.com": "sciencedirect",
    "api.ieee.org": "ieee_xplore",
    "chinaxiv.org": "chinaxiv",
    "www.chinaxiv.org": "chinaxiv",
}
VERSION_SUFFIX = re.compile(r"v[1-9][0-9]*$", re.IGNORECASE)
DOI_PATH = re.compile(r"10\.\d{4,9}/\S+", re.IGNORECASE)
RATE_LIMITED = {429, 503}
STATE_FILE = "arxiv-gate.json"
STATUS_FILE = "arxiv-status.jsonl"


class ExperimentProviderScopeError(httpx.RequestError):
    """The requested Provider operation falls outside this experiment."""


def classify(request: httpx.Request) -> tuple[str, str, str | None] | None:
    host, path, params = request.url.host or "", request.url.path, request.url.params
    if host in ARXIV_HOSTS:
        channel = "api" if path.startswith("/api/") else "web"
        if path.startswith("/abs/"):
            operation = "exact_edition_request" if VERSION_SUFFIX.search(path) else "work_metadata"
        elif path.startswith(("/html/", "/pdf/", "/src/", "/e-print/", "/format/")):
            operation = "full_text"
        elif path.startswith("/search") or params.get("search_query"):
            operation = "discovery_search"
        elif params.get("id_list"):
            identifiers = params["id_list"].split(",")
            operation = (
                "exact_edition_request"
                if all(VERSION_SUFFIX.search(identifier) for identifier in identifiers)
                else "work_metadata"
            )
        else:
            operation = "other"
        return "arxiv", operation, channel
    if host in DOI_HOSTS:
        source, prefix = DOI_HOSTS[host]
        if request.method == "GET" and path.startswith(prefix) and DOI_PATH.fullmatch(path[len(prefix):]):
            return source, "metadata", None
        # Formal verification falls back to a bibliographic identity query if
        # the exact DOI misses or the candidate only has bibliographic facts.
        if request.method == "GET" and (
            (source == "crossref" and path == "/works" and "query.bibliographic" in params)
            or (source == "datacite" and path == "/dois" and params.get("query", "").startswith("titles.title:"))
        ):
            return source, "bibliographic_metadata", None
        return source, "discovery_search", None
    if any(host == suffix or host.endswith("." + suffix) for suffix in ("springer.com", "springernature.com")):
        return "springer", "discovery_search" if path == "/meta/v2/json" else "full_text", None
    if host in OTHER_DISCOVERY_HOSTS:
        return OTHER_DISCOVERY_HOSTS[host], "discovery_search", None
    return None


def _read_state(shared_dir: Path) -> dict:
    try:
        return json.loads((shared_dir / STATE_FILE).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {}


class _ArxivGate:
    def __init__(self, shared_dir: Path, web_seconds: float, api_seconds: float):
        shared_dir.mkdir(mode=0o700, parents=True, exist_ok=True)
        self.shared_dir = shared_dir
        self.lock_path = shared_dir / "arxiv-gate.lock"
        self.intervals = {"web": web_seconds, "api": api_seconds}

    def _persist(self, state):
        temporary = self.shared_dir / "arxiv-gate.tmp"
        temporary.write_text(json.dumps(state), encoding="utf-8")
        temporary.replace(self.shared_dir / STATE_FILE)

    def _delay(self, state, channel):
        ready_at = max(
            state.get("last_dispatch", 0) + self.intervals[channel],
            state.get("cooldown_until", 0),
        )
        return ready_at - time.time()

    def _dispatch(self, state):
        state["last_dispatch"] = time.time()
        self._persist(state)
        return state

    @contextmanager
    def enter(self, channel):
        """Keep dispatch and the response-header observation in one critical section."""
        with self.lock_path.open("a") as lock:
            while True:
                fcntl.flock(lock, fcntl.LOCK_EX)
                state = _read_state(self.shared_dir)
                delay = self._delay(state, channel)
                if delay <= 0:
                    yield self._dispatch(state)
                    return
                fcntl.flock(lock, fcntl.LOCK_UN)
                time.sleep(delay)

    @asynccontextmanager
    async def enter_async(self, channel):
        with self.lock_path.open("a") as lock:
            while True:
                try:
                    fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    await asyncio.sleep(0.05)
                    continue
                state = _read_state(self.shared_dir)
                delay = self._delay(state, channel)
                if delay <= 0:
                    yield self._dispatch(state)
                    return
                fcntl.flock(lock, fcntl.LOCK_UN)
                await asyncio.sleep(delay)

    def record(self, state, receipt, response):
        when = time.time()
        status = receipt["status_code"]
        if status in RATE_LIMITED:
            streak = state.get("rate_limit_streak", 0) + 1
            state["rate_limit_streak"] = streak
            delay = max(15.0 * 2 ** min(streak - 1, 2), retry_delay(response, 0, max_delay=0))
            state["cooldown_until"] = max(state.get("cooldown_until", 0), when + delay)
        elif status is not None:
            state["rate_limit_streak"] = 0
        self._persist(state)
        row = {
            "observed_at": when,
            "recorded_at": receipt["recorded_at"],
            "operation": receipt["operation"],
            "channel": receipt["channel"],
            "status_code": status,
            "error_type": receipt["error_type"],
        }
        with (self.shared_dir / STATUS_FILE).open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(row) + "\n")


def arxiv_throttle_snapshot(shared_dir: Path, *, window_seconds: float = 120) -> dict:
    """Read recent responses without waiting for an active network request."""
    now = time.time()
    try:
        content = (shared_dir / STATUS_FILE).read_bytes()
    except FileNotFoundError:
        content = b""
    statuses = [
        row for line in content.splitlines(keepends=True)
        if line.endswith(b"\n") and (row := json.loads(line))["observed_at"] >= now - window_seconds
        and row["status_code"] is not None
    ]
    throttled = [row for row in statuses if row["status_code"] in RATE_LIMITED]
    streak = 0
    for row in reversed(statuses):
        if row["status_code"] not in RATE_LIMITED:
            break
        streak += 1
    state = _read_state(shared_dir)
    return {
        "matched": len(statuses),
        "rate_limited": len(throttled),
        "consecutive_rate_limited": streak,
        "latest_at": statuses[-1]["recorded_at"] if statuses else None,
        "latest_status_code": statuses[-1]["status_code"] if statuses else None,
        "last_rate_limited_at": throttled[-1]["recorded_at"] if throttled else None,
        "cooldown_remaining_seconds": max(0.0, state.get("cooldown_until", 0) - now),
    }


@contextmanager
def observe_provider_http(
    destination: Path, *, shared_dir: Path,
    web_interval_seconds: float = 8.0, api_interval_seconds: float = 4.0,
):
    """Capture HTTP exchanges in one physical workflow process."""
    if min(web_interval_seconds, api_interval_seconds) < 0:
        raise ValueError("arXiv intervals must be non-negative")
    destination.parent.mkdir(parents=True, exist_ok=True)
    gate = _ArxivGate(shared_dir, web_interval_seconds, api_interval_seconds)
    sync_send = httpx.Client._send_single_request
    async_send = httpx.AsyncClient._send_single_request
    write_lock = Lock()

    with destination.open("x", encoding="utf-8") as receipts:
        def record(scope, queued_at, dispatched_at, response=None, error=None, state=None):
            source, operation, channel = scope
            sent = dispatched_at is not None
            row = {
                "source_id": source,
                "operation": operation,
                "channel": channel,
                "workflow_stage": _current_stage.get(),
                "stage_id": _current_stage_id.get(),
                "task_id": provider_task_id.get(),
                "recorded_at": datetime.now(UTC).isoformat(),
                "queue_ms": round((dispatched_at - queued_at) * 1000, 3) if sent else None,
                "elapsed_ms": round((time.monotonic() - dispatched_at) * 1000, 3) if sent else None,
                "status_code": response.status_code if response is not None else None,
                "error_type": type(error).__name__ if error is not None else None,
                "sent": sent,
            }
            if state is not None:
                gate.record(state, row, response)
            with write_lock:
                receipts.write(json.dumps(row) + "\n")
                receipts.flush()

        def check_scope(scope, queued_at):
            source, operation, channel = scope
            if channel or operation == "metadata":
                return
            if operation == "bibliographic_metadata" and _current_stage.get() == "validate_evidence":
                return
            error = ExperimentProviderScopeError(f"Provider operation disabled: {source}/{operation}")
            record(scope, queued_at, None, error=error)
            raise error

        @contextmanager
        def exchange(scope, queued_at, state):
            dispatched_at = time.monotonic()
            outcome = {}
            try:
                yield outcome
            except BaseException as error:
                record(scope, queued_at, dispatched_at, error=error, state=state)
                raise
            record(scope, queued_at, dispatched_at, response=outcome["response"], state=state)

        def sync(client, request):
            scope = classify(request)
            if scope is None:
                return sync_send(client, request)
            queued_at = time.monotonic()
            check_scope(scope, queued_at)
            channel = scope[2]
            with gate.enter(channel) if channel else nullcontext() as state:
                with exchange(scope, queued_at, state) as outcome:
                    outcome["response"] = sync_send(client, request)
                    return outcome["response"]

        async def asynchronous(client, request):
            scope = classify(request)
            if scope is None:
                return await async_send(client, request)
            queued_at = time.monotonic()
            check_scope(scope, queued_at)
            channel = scope[2]
            async with gate.enter_async(channel) if channel else nullcontext() as state:
                with exchange(scope, queued_at, state) as outcome:
                    outcome["response"] = await async_send(client, request)
                    return outcome["response"]

        with (
            patch.object(httpx.Client, "_send_single_request", sync),
            patch.object(httpx.AsyncClient, "_send_single_request", asynchronous),
        ):
            yield


def count_provider_http(receipts: Path, *, stage: str | None = None) -> dict:
    """Aggregate dispatched exchanges; scope blocks are only in individual receipts."""
    counts = {}
    with receipts.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if not row["sent"] or (stage is not None and row["workflow_stage"] != stage):
                continue
            source = counts.setdefault(row["source_id"], {})
            statuses = source.setdefault(row["operation"], Counter())
            status = str(row["status_code"]) if row["status_code"] is not None else row["error_type"]
            statuses[status] += 1
    return counts
