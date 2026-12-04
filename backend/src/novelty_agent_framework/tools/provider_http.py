"""Physical HTTP accounting at the retrieval transport boundary.

Only reserve_provider_request owns quota. Completion observations report one
hop's elapsed time and status without retaining its URL, headers or body. The
older provider diagnostics continue to describe their own business operations.
"""

from __future__ import annotations

from contextlib import ExitStack, contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
import threading
import time

import httpx

from ..core.runtime_artifacts import current_runtime_artifacts


_required = ContextVar("require_provider_budget", default=False)


@contextmanager
def require_request_budget(required: bool):
    """Allow local fixtures and cache hits while guarding actual standard I/O."""
    token = _required.set(required or _required.get())
    try:
        yield
    finally:
        _required.reset(token)


def provider_runtime():
    runtime = current_runtime_artifacts()
    if runtime is None and _required.get():
        raise RuntimeError("standard retrieval requires an active request budget")
    return runtime


@dataclass
class HttpOutcome:
    status_code: int | None = None


@contextmanager
def physical_request(provider: str, operation: str, *, transport: str | None = None):
    runtime = provider_runtime()
    outcome = HttpOutcome()
    if runtime is None:
        yield outcome
        return
    index = runtime.reserve_provider_request(provider=provider, operation=operation)
    started = time.monotonic()
    error = None
    try:
        yield outcome
    except BaseException as exc:
        error = type(exc).__name__
        raise
    finally:
        status = outcome.status_code
        result = "error" if error or status is None or status >= 400 else ("redirect" if status >= 300 else "ok")
        runtime.record_event(
            "provider.http_finished", {"operation": operation, "dispatch_index": index, "transport": transport},
            actor=provider, status=result, code=error,
            metrics={"dispatch_index": index, "http_status": status,
                     "elapsed_ms": int((time.monotonic() - started) * 1000)},
        )


_hook_lock = threading.Lock()
_active = ContextVar("provider_http_dispatch", default=None)


def _before(request: httpx.Request) -> None:
    if hooks := _active.get():
        hooks[0](request.method)


def _after(response: httpx.Response) -> None:
    if hooks := _active.get():
        hooks[1](response.status_code)


@contextmanager
def meter_http(client: httpx.Client, provider: str, operation: str | None = None, *, transport=None):
    """Charge every HTTPX send, including redirects, without changing requests.

    A client can serve several providers and threads. Its hooks are stateless.
    Close the preceding hop before admitting the next, after HTTPX has read the
    redirect body. Failed or cancelled sends keep their reservations.
    """
    if provider_runtime() is None:
        yield
        return
    with _hook_lock:
        for name, hook in (("request", _before), ("response", _after)):
            if hook not in client.event_hooks[name]:
                client.event_hooks[name].append(hook)
    with ExitStack() as hop:
        outcome = None

        def start(method):
            nonlocal outcome
            hop.close()
            outcome = hop.enter_context(physical_request(provider, operation or method, transport=transport))

        def received(status):
            outcome.status_code = status

        token = _active.set((start, received))
        try:
            yield
        finally:
            _active.reset(token)
