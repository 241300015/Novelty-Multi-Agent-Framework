"""Privacy-safe physical HTTP notes for the independent P1 process."""
from __future__ import annotations

import json
import re
import threading
import time
from collections import Counter
from contextlib import contextmanager
from datetime import UTC, datetime
from unittest.mock import patch

import httpx

from novelty_agent_framework.core.runtime_artifacts import _current_stage

HOSTS = {
    "api.springernature.com": "springer",
    "arxiv.org": "arxiv",
    "www.arxiv.org": "arxiv",
    "export.arxiv.org": "arxiv",
    "doi.org": "doi_org",
    "dx.doi.org": "doi_org",
    "api.crossref.org": "crossref",
    "api.datacite.org": "datacite",
}
VERSIONED_ID = re.compile(r"v[1-9][0-9]*$", re.IGNORECASE)


def classify(request):
    source = HOSTS.get(request.url.host)
    if source is None:
        return None
    path, params = request.url.path, request.url.params
    if source == "springer":
        operation = "discovery_search" if path == "/meta/v2/json" else "full_text"
    elif source == "arxiv":
        if path.startswith("/abs/"):
            operation = "exact_edition_request" if VERSIONED_ID.search(path) else "work_metadata"
        elif path.startswith(("/html/", "/pdf/", "/src/")):
            operation = "full_text"
        elif path.startswith("/search") or params.get("search_query"):
            operation = "discovery_search"
        elif params.get("id_list"):
            operation = (
                "exact_edition_request"
                if any(VERSIONED_ID.search(identifier) for identifier in params["id_list"].split(","))
                else "work_metadata"
            )
        else:
            operation = "other"
    else:
        operation = "metadata"
    return source, operation


@contextmanager
def observe_provider_http(destination):
    """Record each allowlisted HTTP exchange without changing any Provider request."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    sync_send = httpx.Client._send_single_request
    async_send = httpx.AsyncClient._send_single_request
    lock = threading.Lock()
    with destination.open("x", encoding="utf-8") as receipts:
        def record(scope, started, response=None, error=None):
            source, operation = scope
            row = {
                "source_id": source,
                "operation": operation,
                "workflow_stage": _current_stage.get(),
                "recorded_at": datetime.now(UTC).isoformat(),
                "elapsed_ms": round((time.monotonic() - started) * 1000, 3),
                "status_code": response.status_code if response is not None else None,
                "error_type": type(error).__name__ if error is not None else None,
            }
            with lock:
                receipts.write(json.dumps(row) + "\n")
                receipts.flush()

        def sync(client, request):
            scope = classify(request)
            if scope is None:
                return sync_send(client, request)
            started = time.monotonic()
            try:
                response = sync_send(client, request)
            except BaseException as error:
                record(scope, started, error=error)
                raise
            record(scope, started, response=response)
            return response

        async def asynchronous(client, request):
            scope = classify(request)
            if scope is None:
                return await async_send(client, request)
            started = time.monotonic()
            try:
                response = await async_send(client, request)
            except BaseException as error:
                record(scope, started, error=error)
                raise
            record(scope, started, response=response)
            return response

        # One wrapper per HTTP exchange also observes redirects and provider retries.
        with (
            patch.object(httpx.Client, "_send_single_request", sync),
            patch.object(httpx.AsyncClient, "_send_single_request", asynchronous),
        ):
            yield


def count_provider_http(receipts, *, stage=None):
    counts = {}
    with receipts.open(encoding="utf-8") as stream:
        for line in stream:
            row = json.loads(line)
            if stage is not None and row.get("workflow_stage") != stage:
                continue
            source = counts.setdefault(row["source_id"], {})
            statuses = source.setdefault(row["operation"], Counter())
            status = str(row["status_code"]) if row["status_code"] is not None else row["error_type"]
            statuses[status] += 1
    return counts
