"""Independent USD guard for the serial, two-arm holdout experiment.

Initialize one SQLite file once. Reopen that same file around every arm. Amounts
are integer nanodollars. No paper text, API credentials or response bodies enter
this ledger. It bounds the approved calls at list prices, not the account bill.
"""

from __future__ import annotations

import argparse
import asyncio
from collections.abc import Callable
from contextlib import closing, contextmanager
from contextvars import ContextVar
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import threading
import urllib.request
from uuid import uuid4

from .context_admission import _plain_chat
from .dispatch_limits import check_materials, run_limits
from .model_client import ModelCallBudgetExceeded

# Frozen GPT-6 Luna Standard text rates, 2026-12-04. See
# scripts/estimate_agent_smoke_cost.py and docs/agent-refactor/b-live.md.
_MODEL = "gpt-6-luna"
_ENDPOINT = "https://api.openai.com/v1/chat/completions"
_WINDOW = 1_050_000
_CAP, _KNOWN, _MARGIN = 20_000_000_000, 912_850_040, 1_000_000_000
# Registration uses whole microdollars. Keep the discarded fraction unavailable.
_ROUNDING = (_CAP - _KNOWN - _MARGIN) % 1000
_AVAILABLE = _CAP - _KNOWN - _MARGIN - _ROUNDING
_POLICY = ("holdout-usd-v2", _CAP, _KNOWN, _MARGIN, _ROUNDING)
_SCHEMA = """
CREATE TABLE policy(id TEXT PRIMARY KEY, version TEXT, cap INTEGER, known INTEGER,
                    margin INTEGER, rounding INTEGER);
CREATE TABLE calls(
    call_id TEXT PRIMARY KEY, run_id TEXT NOT NULL, wire_sha256 TEXT NOT NULL,
    started TEXT NOT NULL, finished TEXT, max_output INTEGER NOT NULL,
    reserved INTEGER NOT NULL CHECK(reserved > 0),
    state TEXT NOT NULL CHECK(state IN ('pending','unknown','blocked','not_dispatched','settled')),
    input_tokens INTEGER, output_tokens INTEGER, cache_read INTEGER, cache_write INTEGER,
    usd_30m_nano INTEGER, usd_12h_nano INTEGER, reason TEXT, observed_counts TEXT,
    CHECK(state <> 'settled' OR
        (usd_30m_nano IS NOT NULL AND usd_12h_nano IS NOT NULL AND
         usd_30m_nano > 0 AND usd_30m_nano <= usd_12h_nano AND usd_12h_nano <= reserved))
);
"""


def _now():
    return datetime.now(timezone.utc).isoformat()


def _usd(n):
    sign = "-" if n < 0 else ""
    whole, part = divmod(abs(n), 1_000_000_000)
    return f"{sign}{whole}.{part:09d}"


def _require(ok, reason):
    if not ok:
        raise ModelCallBudgetExceeded("holdout USD guard: " + reason)


def initialize(path):
    """Exclusive creation. A missing or damaged ledger is never reset by a run."""
    path = Path(path).absolute()
    os.close(os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600))
    with closing(sqlite3.connect(path)) as db, db:
        db.executescript(_SCHEMA)
        db.execute("INSERT INTO policy VALUES (?,?,?,?,?,?)", (uuid4().hex, *_POLICY))
    return summary(path)


@contextmanager
def _transaction(path, expected=None, *, write=False):
    try:
        mode = "rw" if write else "ro"
        with closing(sqlite3.connect(path.as_uri() + "?mode=" + mode, uri=True, timeout=30)) as db, db:
            if write:
                db.execute("PRAGMA synchronous=FULL")
            db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            rows = db.execute("SELECT id,version,cap,known,margin,rounding FROM policy").fetchall()
            _require(len(rows) == 1 and rows[0][1:] == _POLICY and rows[0][0]
                     and (expected is None or rows[0][0] == expected), "wrong ledger or policy")
            yield db, rows[0][0]
    except (OSError, sqlite3.Error) as exc:
        raise ModelCallBudgetExceeded("holdout USD ledger unavailable") from exc


def _totals(db, run_id=None):
    sql = """SELECT state,count(*),sum(reserved),sum(usd_30m_nano),sum(usd_12h_nano)
             FROM calls"""
    params = ()
    if run_id is not None:
        sql += " WHERE run_id=?"
        params = (run_id,)
    counts = dict(pending=0, unknown=0, settled=0, not_dispatched=0, blocked=0)
    held = low = high = 0
    for state, count, reserved, short, long in db.execute(sql + " GROUP BY state", params):
        _require(state in counts, "invalid state")
        counts[state] = count
        if state == "settled":
            low, high = short, long
        elif state != "not_dispatched":
            held += reserved
    return counts, held, low, high


def _report(totals):
    counts, held, low, high = totals
    return {**counts, "blocked": bool(counts["blocked"]), "held_usd": _usd(held),
            "measured_30m_usd": _usd(low), "charged_usd": _usd(high)}


def summary(path, *, run_id=None):
    """Totals for the whole budget, plus optional per-run amounts under 'run'."""
    with _transaction(Path(path).resolve()) as (db, identity):
        totals = _totals(db)
        counts, held, _, charged = totals
        available = _AVAILABLE - held - charged
        result = {"ledger_id": identity, "cap_usd": _usd(_CAP), "opening_known_usd": _usd(_KNOWN),
                  "opening_margin_usd": _usd(_MARGIN), **_report(totals),
                  "microdollar_rounding_usd": _usd(_ROUNDING),
                  "committed_usd": _usd(_CAP - available),
                  "available_usd": _usd(0 if counts["blocked"] else available)}
        if run_id is not None:
            result["run"] = {"run_id": run_id, **_report(_totals(db, run_id))}
        return result


@dataclass(frozen=True)
class _Scope:
    path: Path
    identity: str
    run_id: str


# The runner dedicates its process to one arm at a time. The process binding
# covers plain worker threads, while copied contexts detect late async work.
_lock = threading.RLock()
_owner = None
_local = ContextVar("holdout_scope", default=None)
_sending = ContextVar("holdout_dispatch", default=None)


def _current():
    with _lock:
        inherited = _local.get()
        _require(inherited is None or inherited is _owner, "expired run")
        return _owner


@contextmanager
def guard_holdout_budget(path, *, run_id, ledger_id=None):
    global _owner
    _require(isinstance(run_id, str) and run_id.strip(), "run id required")
    path = Path(path).resolve()
    with _lock:
        _require(_current() is None, "another run is active")
        status = summary(path)
        _require(ledger_id is None or status["ledger_id"] == ledger_id, "wrong registered ledger")
        _require(not status["blocked"], "ledger blocked")
        _owner = _Scope(path, status["ledger_id"], run_id)
        token = _local.set(_owner)
    try:
        yield
    finally:
        with _lock:
            _local.reset(token)
            _owner = None


def _check_profile(profile):
    _require(profile.provider == "openai_compatible" and profile.model == _MODEL
             and profile.context_window == _WINDOW
             and profile.base_url.rstrip("/") + "/chat/completions" == _ENDPOINT,
             "unapproved deployment")


def capture(profile, fallbacks):
    scope = _current()
    if scope is not None:
        _check_profile(profile)
        _require(not fallbacks, "fallback models are disabled")
    return scope


def configure(profile, payload):
    if _current() is not None:
        _check_profile(profile)
        _require(payload.get("service_tier", "default") == "default", "unsupported service tier")
        payload["service_tier"] = "default"
    return payload


def _reservation(output):
    _require(type(output) is int and 0 < output <= _WINDOW, "invalid output limit")
    # Long-input writes cost at most 500 and output at most 750 nanodollars.
    # Use the whole context, independent of any estimated prompt count.
    return (_WINDOW - output) * 500 + output * 750


def minimum_reservation_usd(max_output=1):
    """Funds required before claiming a slot. None means no explicit output ceiling."""
    return _usd(_reservation(_WINDOW if max_output is None else max_output))


def _bound(profile, request):
    body = json.loads(request.data)
    _check_profile(profile)
    _require(request.full_url == _ENDPOINT
             and body.get("model") == _MODEL and body.get("service_tier") == "default",
             "unapproved deployment")
    try:
        plain = _plain_chat(body)
    except (AttributeError, KeyError, TypeError):
        plain = False
    _require(plain and isinstance(body.get("messages"), list) and "max_tokens" not in body,
             "unsupported request")
    output = body.get("max_completion_tokens", _WINDOW)
    return output, _reservation(output)


def reserve(profile, request, operation):
    scope = _current()
    _require(operation is None or operation.holdout_scope is scope, "run changed before dispatch")
    if scope is None:
        return None
    call_id = operation.current.call_id if operation and operation.current else None
    _require(call_id, "missing call identity")
    output, amount = _bound(profile, request)
    wire = hashlib.sha256(request.data).hexdigest()
    opener = urllib.request.urlopen
    with _transaction(scope.path, scope.identity, write=True) as (db, _):
        counts, held, _, charged = _totals(db)
        _require(not counts["blocked"], "ledger blocked")
        _require(held + charged + amount <= _AVAILABLE, "insufficient remaining budget")
        db.execute("""INSERT INTO calls(call_id,run_id,wire_sha256,started,max_output,reserved,state)
                      VALUES (?,?,?,?,?,?,'pending')""",
                   (call_id, scope.run_id, wire, _now(), output, amount))
    return _Ticket(scope, call_id, output, amount, wire, opener)


def require_reserved(request, *, validate=None):
    """Run the caller's pure checks, then permit one call to its no-redirect opener."""
    pair = _sending.get()
    _require(pair is not None and pair[1] is request, "unreserved transport")
    ticket, _, operation, owner_thread = pair
    try:
        _require(_current() is ticket.scope, "expired run")
        _require(threading.get_ident() == owner_thread, "wrong dispatch thread")
        _require(not ticket.used and not ticket.done, "transport already consumed")
        if validate is not None:
            validate(request)
        _require(request.full_url == _ENDPOINT and request.get_method() == "POST"
                 and hashlib.sha256(request.data).hexdigest() == ticket.wire, "transport changed")
        ticket.before_send()
        # Keep waits outside the run lock so cancellation can close the owner.
        # Recheck its lifetime, grants and deadline before permitting I/O.
        check_materials()
        with _lock:
            _require(_current() is ticket.scope, "expired run")
            _require(not ticket.used and not ticket.done, "transport already consumed")
            run_limits.get().remaining()
            if operation.cancelled.is_set():
                raise asyncio.CancelledError("model call cancelled before chat dispatch")
            ticket.used = True
    except BaseException as exc:
        if threading.get_ident() == owner_thread:
            ticket.refusal = exc
        raise


def _unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate response fields")
    return obj


def _count(n):
    return type(n) is int and n >= 0


def _observed_counts(response):
    """Keep auditable measurements apart from accepted usage, even on a blocked response."""
    usage = response.get("usage") if isinstance(response, dict) else None
    if not isinstance(usage, dict):
        return None
    totals = ("prompt_tokens", "completion_tokens", "total_tokens")
    details = ("cached_tokens", "cache_write_tokens", "reasoning_tokens", "audio_tokens", "image_tokens",
               "text_tokens", "accepted_prediction_tokens", "rejected_prediction_tokens")
    result = {k: usage[k] for k in totals if _count(usage.get(k))}
    for key in ("prompt_tokens_details", "completion_tokens_details"):
        values = usage.get(key)
        if isinstance(values, dict):
            result[key] = {k: values[k] for k in details if _count(values.get(k))}
    return json.dumps(result, sort_keys=True) if result else None


def _observed(count, details, exclusive):
    """Lower bound from any reported count, even when another field is missing."""
    values = [count]
    if isinstance(details, dict):
        values.extend(v for k, v in details.items() if k.endswith("_tokens"))
        values.append(sum(details[k] for k in exclusive if _count(details.get(k))))
    return max((n for n in values if _count(n)), default=0)


def _meter(response, limit):
    if not isinstance(response, dict) or response.get("model") != _MODEL:
        return "blocked", "unexpected_model", ()
    if response.get("service_tier") != "default":
        return "blocked", "unexpected_service_tier", ()
    usage = response.get("usage")
    if not isinstance(usage, dict):
        return "unknown", "missing_usage", ()
    i, o = usage.get("prompt_tokens"), usage.get("completion_tokens")
    total = usage.get("total_tokens")
    details = usage.get("prompt_tokens_details")
    output_details = usage.get("completion_tokens_details", {})
    minimum_input = _observed(i, details, ("cached_tokens", "cache_write_tokens"))
    minimum_output = _observed(o, output_details, ("accepted_prediction_tokens", "rejected_prediction_tokens"))
    # Check hard violations before classifying any other missing field. A known
    # breach invalidates the bound on subsequent calls, even with partial usage.
    if (minimum_output > limit or minimum_input + minimum_output > _WINDOW
            or (_count(total) and (total > _WINDOW or (_count(i) and total - i > limit)))):
        return "blocked", "usage_exceeds_bound", ()
    if any(d.get(k) for d in (details, output_details) if isinstance(d, dict)
           for k in ("audio_tokens", "image_tokens")):
        return "blocked", "unexpected_modality", ()
    if not isinstance(details, dict) or not isinstance(output_details, dict):
        return "unknown", "invalid_usage", ()
    read, write = details.get("cached_tokens"), details.get("cache_write_tokens")
    if (not all(map(_count, (i, o, total, read, write))) or not i or total != i + o
            or minimum_input > i or minimum_output > o
            or any(not _count(v) for d in (details, output_details) for k, v in d.items()
                   if k.endswith("_tokens"))):
        return "unknown", "invalid_usage", ()
    factor = 2 if i > 272_000 else 1
    ordinary = (i - read - write) * 100 + read * 10
    completion = o * (750 if factor == 2 else 500)
    prices = tuple((ordinary + write * rate) * factor + completion for rate in (125, 250))
    return "settled", None, (i, o, read, write, *prices)


@dataclass
class _Ticket:
    scope: _Scope
    call_id: str
    limit: int
    amount: int
    wire: str
    opener: Callable
    used: bool = False
    done: bool = False
    refusal: BaseException | None = None

    def before_send(self):
        _require(_current() is self.scope, "expired run")
        with _transaction(self.scope.path, self.scope.identity) as (db, _):
            _require(not db.execute("SELECT 1 FROM calls WHERE state='blocked' LIMIT 1").fetchone(),
                     "ledger blocked")
            row = db.execute("""SELECT state,run_id,wire_sha256,max_output,reserved
                                FROM calls WHERE call_id=?""", (self.call_id,)).fetchone()
            _require(row == ("pending", self.scope.run_id, self.wire, self.limit, self.amount),
                     "missing reservation")

    def open(self, request, *, timeout, operation):
        token = _sending.set((self, request, operation, threading.get_ident()))
        try:
            return self.opener(request, timeout=timeout)
        except BaseException as exc:
            # All other transport errors remain ambiguous, including a refusal
            # copied from another request or raised after the gate was consumed.
            if exc is self.refusal and not self.used:
                operation.dispatched = False
            raise
        finally:
            self.refusal = None
            _sending.reset(token)

    def _finish(self, state, reason, amounts=(), *, observed=None):
        columns = "state=?,reason=?,finished=?,observed_counts=?"
        if amounts:
            columns += ",input_tokens=?,output_tokens=?,cache_read=?,cache_write=?,usd_30m_nano=?,usd_12h_nano=?"
        with _transaction(self.scope.path, self.scope.identity, write=True) as (db, _):
            result = db.execute(f"UPDATE calls SET {columns} WHERE call_id=? AND state='pending'",
                                (state, reason, _now(), observed, *amounts, self.call_id))
            _require(result.rowcount == 1, "unmatched reservation")
        self.done = True
        _require(state != "blocked", reason)

    def parse(self, body):
        response = json.loads(body.decode("utf-8"), object_pairs_hook=_unique)
        self._finish(*_meter(response, self.limit), observed=_observed_counts(response))
        return response

    def close(self, sent):
        if not self.done:
            self._finish("unknown" if sent else "not_dispatched",
                         "transport_outcome_unknown" if sent else "confirmed_unsent")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("init", "summary"))
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    print(json.dumps((initialize if args.action == "init" else summary)(args.path), indent=2))
