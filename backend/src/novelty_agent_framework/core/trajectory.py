"""Single-writer run journal for diagnosis and explicit checkpoint continuation.

Only opt in to payload storage for approved, already de-identified inputs.
The extra refusal checks below cannot decide source licences or identify all
personal data. No native reasoning state is eligible for persistent replay.
Hashes detect inconsistent local files, not replacement of the entire run.
"""

from __future__ import annotations

from collections.abc import Iterator, Mapping, Sequence
import dataclasses
from datetime import date, datetime, timezone
from enum import Enum
import hashlib
import json
import math
import os
from pathlib import Path
import re
import tempfile
import threading
import time
from typing import Any
from urllib.parse import unquote
import weakref

from pydantic import BaseModel


class TrajectoryError(RuntimeError):
    """History is not safe to use. Reconcile against the owning stores."""


_SCOPE = {"point_id", "task_id", "attempt", "invocation_id", "card_id", "stage_id", "stage_name"}
_PRIVATE_KEY = re.compile(
    r"(apikey|authorization|cookie|password|secret|token|credential|signature|"
    r"reasoningcontent|reasoningdetails|encryptedcontent|nativestate|nativeblocks|"
    r"^thinking|^reasoning|^analysis)$"
)
_PRIVATE_TEXT = re.compile(
    r"""(?ix)
    \bbearer\s+[a-z0-9+/._=-]+ | \bbasic\s+[a-z0-9+/=]{16,} | \bsk-[a-z0-9_-]{12,}
    | https?://[^/@\s]+@ | <(?:think|thinking)\b | \*\*\*REDACTED\*\*\*
    | (?:api[_-]?key|authorization|cookie|password|secret|token|credential|signature
        |reasoning[_-]?(?:content|details)|encrypted[_-]?content)["']?\s*[:=]
    | ["'](?:thinking|reasoning|native[_-]?(?:state|blocks))["']\s*:\s*["'{\[]
    | [?&][^=&#\s]*(?:key|auth)[^=&#\s]*=
    """
)


def restricted_text(value: str) -> bool:
    """Recognize common embedded credential and native continuation formats."""
    return bool(_PRIVATE_TEXT.search(unquote(value).replace('\\"', '"')))


def restricted_field(key: str) -> bool:
    """Catch restricted fields independently of spelling, punctuation or case."""
    return bool(_PRIVATE_KEY.search(re.sub("[^a-z0-9]", "", key.lower())))


def _restricted(value: Any) -> bool:
    if isinstance(value, dict):
        if value.get("type") in ("reasoning", "thinking", "redacted_thinking"):
            return True
        return any(
            (restricted_field(key) and bool(item)) or _restricted(key) or _restricted(item)
            for key, item in value.items()
        )
    if isinstance(value, list):
        return any(_restricted(item) for item in value)
    if isinstance(value, str):
        return restricted_text(value)
    return False


def restricted_payload(value: Any) -> bool:
    """Apply the trajectory retention rule to a JSON-compatible business record."""
    return _restricted(value)


def _default(value: Any) -> Any:
    if isinstance(value, BaseModel):
        return value.model_dump(mode="json")
    if dataclasses.is_dataclass(value):
        return dataclasses.asdict(value)
    if isinstance(value, (date, datetime)):
        return value.isoformat()
    if isinstance(value, Path):
        return str(value)
    if isinstance(value, Enum):
        return value.value
    if isinstance(value, Mapping):
        return dict(value)
    raise TypeError("unsupported trajectory payload")


def _encode(value: Any) -> bytes:
    # Match the Chat transport, including parameter order.
    return json.dumps(value, ensure_ascii=False, allow_nan=False, default=_default).encode()


def _digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _identity(scope: Mapping[str, Any]) -> dict:
    result = {k: v for k, v in scope.items() if k in _SCOPE and v is not None}
    if scope.get("novelty_point_id") is not None:
        if result.setdefault("point_id", scope["novelty_point_id"]) != scope["novelty_point_id"]:
            raise TrajectoryError("conflicting point identifiers")
    if "task_id" in result and "point_id" not in result:
        raise TrajectoryError("task_id requires point_id")
    for key, value in result.items():
        if key == "attempt":
            if type(value) is not int or value < 0:
                raise TrajectoryError("invalid attempt")
        elif not isinstance(value, str) or not value.strip():
            raise TrajectoryError("invalid scope identifier")
    return result


def _check_labels(labels: dict) -> None:
    if any(not isinstance(v, (int, str)) or _restricted(v)
           for v in labels.values() if v is not None):
        raise TrajectoryError("invalid or restricted index label")


def _checked_metrics(metrics: Mapping[str, int | float | None] | None) -> dict:
    values = dict(metrics or {})
    for key, value in values.items():
        if not isinstance(key, str) or not re.fullmatch("[a-z0-9_]+", key):
            raise TrajectoryError("invalid metric name")
        if value is not None and type(value) is not int and not (
            type(value) is float and math.isfinite(value)
        ):
            raise TrajectoryError("metrics require finite numbers or null")
    return values


def _check_parents(scopes: dict[str, tuple[str, dict]], parents: Sequence[str],
                   kind: str, scope: dict) -> None:
    """Stage boundaries can dispatch/join child invocations within their scope."""
    for parent in parents:
        if not isinstance(parent, str) or parent not in scopes:
            raise TrajectoryError("missing or unrelated parent event")
        parent_kind, ancestor = scopes[parent]
        shared = ancestor.keys() & scope.keys()
        if any(ancestor[k] != scope[k] for k in shared & {"point_id", "task_id", "attempt", "card_id"}):
            raise TrajectoryError("missing or unrelated parent event")
        nested = parent_kind == kind and kind in {"stage.started", "stage.finished"}
        boundary = parent_kind == "stage.started" or kind == "stage.finished"
        if not nested:
            if "stage_id" in shared and ancestor["stage_id"] != scope["stage_id"]:
                raise TrajectoryError("unrelated stage")
            if ("invocation_id" in shared and ancestor["invocation_id"] != scope["invocation_id"]
                    and not boundary):
                raise TrajectoryError("unrelated invocation")


def _sync_directory(directory: Path) -> None:
    if os.name == "posix":
        fd = os.open(directory, os.O_RDONLY)
        try:
            os.fsync(fd)
        finally:
            os.close(fd)


def _head(directory: Path, identity: dict, seq: int, digest: str | None) -> None:
    """Publish a small commit marker only after the index row is durable."""
    with tempfile.NamedTemporaryFile(dir=directory, delete=False) as temp:
        temp.write(_encode({**identity, "seq": seq, "sha256": digest}))
        temp.flush()
        os.fsync(temp.fileno())
    os.replace(temp.name, directory / "events.head")
    _sync_directory(directory)


def _object(directory: Path, digest: str, body: bytes | None = None) -> tuple[str, bytes]:
    if not re.fullmatch("[0-9a-f]{64}", digest):
        raise TrajectoryError("invalid object fingerprint")
    relative = f"objects/{digest}.json"
    path = directory / relative
    if path.parent.is_symlink() or path.is_symlink():
        raise TrajectoryError("indirect object reference")
    if body is not None and not path.exists():
        path.parent.mkdir(mode=0o700, exist_ok=True)
        with open(path, "xb", opener=lambda p, f: os.open(p, f, 0o600)) as out:
            out.write(body)
            out.flush()
            os.fsync(out.fileno())
        _sync_directory(path.parent)
    data = path.read_bytes()
    if _digest(data) != digest:
        raise TrajectoryError("trajectory object digest mismatch")
    return relative, data


_leases = weakref.WeakSet()


def _drop_inherited_leases():
    # A forked worker cannot keep a dead parent's lock alive or use its writer.
    for lease in list(_leases):
        lease.close()


if hasattr(os, "register_at_fork"):
    os.register_at_fork(after_in_child=_drop_inherited_leases)


def _writer(directory: Path, *, fresh: bool):
    """Keep a stable lock inode. Closing the descriptor or process releases it."""
    path = directory / "events.lock"
    if path.is_symlink():
        raise TrajectoryError("indirect trajectory lock")
    # Never recreate a missing lock during recovery. A live writer could still
    # hold the original descriptor, and two lock inodes would not exclude it.
    lease = open(path, "x+b" if fresh else "r+b", buffering=0,
                 opener=lambda p, f: os.open(p, f | getattr(os, "O_NOFOLLOW", 0), 0o600))
    try:
        _leases.add(lease)
        if os.name == "nt":
            import msvcrt
            lease.seek(0)
            msvcrt.locking(lease.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(lease, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return lease
    except BaseException:
        lease.close()
        raise


class Trajectory:
    """One active writer per run. An uncertain commit stops all later writes."""

    def _prepare(self, run_dir, run_id, paper_id, retain_payloads, *, fresh):
        self.directory = Path(run_dir)
        self._run = {"run_id": run_id, "paper_id": paper_id}
        _check_labels(self._run)
        if type(retain_payloads) is not bool:
            raise TrajectoryError("retention requires an explicit boolean")
        self._retain = retain_payloads
        self._lock = threading.Lock()
        self._scopes: dict[str, tuple[str, dict]] = {}
        self._digest: str | None = None
        self._size = 0
        self._failed = False
        self._started = time.monotonic()
        self._elapsed_base = 0
        try:
            if fresh:
                self.directory.mkdir(parents=True, exist_ok=True)
                if any((self.directory / name).exists() for name in ("events.head", "events.jsonl")):
                    raise TrajectoryError("run already has a trajectory")
            self._lease = _writer(self.directory, fresh=fresh)
            self._release = weakref.finalize(self, self._lease.close)
        except OSError:
            raise TrajectoryError("trajectory writer busy or unavailable") from None

    def __init__(self, run_dir: Path, *, run_id: str, paper_id: str, retain_payloads: bool = False):
        self._prepare(run_dir, run_id, paper_id, retain_payloads, fresh=True)
        try:
            (self.directory / "events.jsonl").touch(mode=0o600, exist_ok=False)
            _head(self.directory, self._run, 0, None)
        except OSError:
            self.close()
            raise TrajectoryError("cannot create a fresh run trajectory") from None
        except BaseException:
            self.close()
            raise

    @classmethod
    def reopen(cls, run_dir: Path, *, run_id: str, paper_id: str, expected_head: str,
               retain_payloads: bool = True, continuation_binding: str | None = None) -> Trajectory:
        """Reattach an exclusive writer to an independently approved checkpoint.

        The caller must verify task authority and reconcile outstanding operations
        and budgets. Append the resume decision before any external side effect.
        """
        self = cls.__new__(cls)
        self._prepare(run_dir, run_id, paper_id, retain_payloads, fresh=False)
        try:
            events, scopes, digest, size = _index(self.directory, self._run, {}, None)
            if (not events or digest != expected_head or events[-1]["kind"] != "research.continuation"
                    or not events[-1]["replayable"]):
                raise TrajectoryError("expected approved continuation at the trajectory head")
            # Check the committed authorization and expiry before opening even
            # the first object. A changed deployment cannot inspect old state.
            for event in events:
                if not _can_read(event, continuation_binding):
                    raise TrajectoryError("continuation expired or authorization changed")
            elapsed = 0
            for event in events:
                if type(event["elapsed_ms"]) is not int or event["elapsed_ms"] < elapsed:
                    raise TrajectoryError("invalid checkpoint time")
                elapsed = event["elapsed_ms"]
                _checked_metrics(event["metrics"])
                if event["replayable"]:
                    if not _can_read(event, continuation_binding):
                        raise TrajectoryError("continuation expired or authorization changed")
                    _, body = _object(self.directory, event["payload_sha256"])
                    payload = json.loads(body)
                    if _encode(payload) != body or _restricted(payload):
                        raise TrajectoryError("ineligible trajectory payload")
                    if event is events[-1] and payload is None:
                        raise TrajectoryError("missing continuation payload")
            if any(not _can_read(e, continuation_binding) for e in events):
                raise TrajectoryError("continuation expired or authorization changed")
            self._scopes, self._digest, self._size, self._elapsed_base = scopes, digest, size, elapsed
            return self
        except (OSError, ValueError, KeyError, TypeError):
            self.close()
            raise TrajectoryError("unreadable trajectory or missing checkpoint object") from None
        except BaseException:
            self.close()
            raise

    def close(self) -> None:
        """Finish any active append and permanently release this writer."""
        if self._lease.closed:
            return
        with self._lock:
            self._release()

    @property
    def head_sha256(self) -> str | None:
        """Digest of the last committed index row, including its newline."""
        with self._lock:
            return self._digest

    @property
    def last_seq(self) -> int:
        return len(self._scopes)

    def _snapshot(self, payload: Any) -> dict:
        ref = digest = None
        gap = None
        try:
            body = _encode(payload)
            digest = _digest(body)
        except (TypeError, ValueError, RecursionError):
            gap = "unsupported_payload"
        else:
            if not self._retain:
                gap = "retention_disabled"
            else:
                value = json.loads(body)
                # Mixed Python key types may map to the same JSON key. Never
                # retain bytes that the projection lost before checking policy.
                if _encode(value) != body:
                    gap = "ambiguous_payload"
                elif _restricted(value):
                    gap = "restricted_payload"
                else:
                    ref, _ = _object(self.directory, digest, body)
        return {"payload_ref": ref, "payload_sha256": digest, "replayable": gap is None,
                "gap_reason": gap, "policy": "approved" if ref else "metadata_only"}

    def append(self, kind: str, *, scope: Mapping[str, Any], payload: Any,
               parents: Sequence[str] = (), actor: str | None = None, status: str | None = None,
               code: str | None = None, request_id: str | None = None, call_id: str | None = None,
               operation_id: str | None = None, attempt_number: int | None = None,
               metrics: Mapping[str, int | float | None] | None = None) -> dict:
        # A forked worker may inherit a thread lock held by a vanished thread.
        if self._lease.closed:
            raise TrajectoryError("trajectory writer is closed")
        with self._lock:
            if self._lease.closed:
                raise TrajectoryError("trajectory writer is closed")
            if self._failed:
                raise TrajectoryError("trajectory stopped after uncertain commit")
            if any(scope.get(k, v) != v for k, v in self._run.items()):
                raise TrajectoryError("event outside this run")
            identity = _identity(scope)
            labels = {**identity, "kind": kind, "actor": actor, "status": status, "code": code,
                      "request_id": request_id, "call_id": call_id, "operation_id": operation_id,
                      "try": attempt_number}
            _check_labels(labels)
            counts = _checked_metrics(metrics)
            links = list(parents)
            _check_parents(self._scopes, links, kind, identity)
            seq = self.last_seq + 1
            event_id = f"E{seq}"
            self._failed = True
            try:
                lock = self.directory / "events.lock"
                # Windows denies unlink while this descriptor remains open.
                if lock.is_symlink() or (os.name == "posix" and not os.path.samestat(
                        lock.stat(), os.fstat(self._lease.fileno()))):
                    raise TrajectoryError("trajectory lock replaced")
                event = {
                    "v": 1, **self._run, "seq": seq, "event_id": event_id,
                    "time": datetime.now(timezone.utc).isoformat(),
                    "elapsed_ms": self._elapsed_base + int((time.monotonic() - self._started) * 1000),
                    "parents": links, "previous_sha256": self._digest,
                    "metrics": counts,
                    **labels, **self._snapshot(payload),
                }
                line = _encode(event) + b"\n"
                digest = _digest(line)
                with (self.directory / "events.jsonl").open("r+b") as index:
                    if index.seek(0, os.SEEK_END) != self._size:
                        raise TrajectoryError("trajectory index length changed")
                    index.write(line)
                    index.flush()
                    os.fsync(index.fileno())
                _head(self.directory, self._run, seq, digest)
            except (OSError, TypeError, ValueError):
                raise TrajectoryError("trajectory commit failed, reconcile before continuing") from None
            self._scopes[event_id] = kind, identity
            self._digest = digest
            self._size += len(line)
            self._failed = False
            return event


def dispose_continuations(run_dir: Path, *, run_id: str, paper_id: str, expected_head: str) -> int:
    """Revoke an inactive run's public continuations, then remove only their exclusive objects.

    This never opens payloads. A crash after revocation is safe to retry with the
    new committed head. Ordinary diagnostic and business records have independent lifetimes.
    """
    writer = Trajectory.__new__(Trajectory)
    writer._prepare(run_dir, run_id, paper_id, False, fresh=False)
    try:
        rows, scopes, digest, size = _index(writer.directory, writer._run, {}, None, raw_index=True)
        if not rows or not expected_head or digest != expected_head:
            raise TrajectoryError("disposal requires the expected committed trajectory head")
        exclusive = {r["payload_ref"] for r in rows if r["kind"] == "research.continuation" and r["payload_ref"]}
        shared = {r["payload_ref"] for r in rows if r["kind"] != "research.continuation"}
        if exclusive & shared:
            raise TrajectoryError("continuation also retained for another purpose")
        if not exclusive or rows[-1]["kind"] == "continuations.disposed":
            return 0
        writer._scopes, writer._digest, writer._size = scopes, digest, size
        writer._elapsed_base = rows[-1]["elapsed_ms"]
        if rows[-1]["kind"] != "continuations.revoked":
            writer.append("continuations.revoked", scope={}, parents=[rows[-1]["event_id"]],
                          payload=None, metrics={"objects": len(exclusive)})
        directory = writer.directory / "objects"
        if directory.is_symlink() or directory.resolve().parent != writer.directory.resolve():
            raise TrajectoryError("indirect object directory")
        for ref in sorted(exclusive):
            # _index validated the exact objects/<sha256>.json path before revocation.
            path = writer.directory / ref
            if path.is_symlink():
                raise TrajectoryError("indirect continuation object")
            path.unlink(missing_ok=True)
        _sync_directory(directory)
        writer.append("continuations.disposed", scope={}, parents=[f"E{writer.last_seq}"],
                      payload=None, metrics={"objects": len(exclusive)})
        return len(exclusive)
    except OSError:
        raise TrajectoryError("disposal incomplete; check the new head and retry") from None
    finally:
        writer.close()


def _can_read(event, binding):
    if event["kind"] != "research.continuation":
        return True
    metrics = event["metrics"]
    if binding is None and "expires_at" not in metrics:
        return True  # Earlier public replay-only format, never accepted by runtime resume.
    return (binding is not None and binding == event.get("operation_id")
            and metrics.get("authorized_at", float("inf")) <= time.time() < metrics.get("expires_at", 0))


def payload_fingerprint(value: Any) -> str:
    """Match an independent stage result against the journal's original serialization."""
    return _digest(_encode(value))


def _failed_before_transport(events: list[dict]) -> bool:
    """A failed local completion can follow admission without any chat dispatch.

    Require the whole committed chain. The absence of usage alone proves nothing.
    This classification says nothing about the reason for the local failure.
    """
    if [e["kind"] for e in events] != [
        "model.options", "model.request", "model.context_admission", "model.response",
    ]:
        return False
    options, request, admission, response = events
    if (request["status"] != "RUNNING" or admission["status"] != "RUNNING"
            or response["status"] != "FAILED" or not request.get("operation_id")
            or type(request.get("try")) is not int or request["try"] <= 0
            or request["parents"] != [options["event_id"]]
            or admission["parents"] != [request["event_id"]] or response["parents"] != [admission["event_id"]]):
        return False
    if any(e.get("code") is not None or e["metrics"].get("http_status") is not None for e in events):
        return False
    if not {"input_tokens", "output_tokens", "cost"}.issubset(response["metrics"]):
        return False
    if any(len({e.get(k) for e in events[1:]}) != 1 for k in ("actor", "operation_id", "try", "stage_id")):
        return False
    return all(value is None or key in {"reserved", "limit", "duration_ms"}
               for e in events for key, value in e["metrics"].items())


def model_metering(run_dir: Path, *, run_id: str, paper_id: str) -> list[dict]:
    """Project dispatch and accounting metadata from an authorized index, even after failure."""
    rows, _, _, _ = _index(Path(run_dir), {"run_id": run_id, "paper_id": paper_id}, {}, None)
    by_request = {}
    for row in rows:
        if row["kind"].startswith("model."):
            by_request.setdefault(row.get("request_id"), []).append(row)
    result = []
    for row in rows:
        if row["kind"] not in {"model.transport_invoked", "model.not_dispatched", "model.response"}:
            continue
        entry = {key: row.get(key) for key in ("kind", "request_id", "actor", "metrics")}
        if row["kind"] == "model.response" and _failed_before_transport(by_request[row.get("request_id")]):
            entry["failed_before_transport"] = True
        result.append(entry)
    return result


def dispatch_history(run_dir: Path, *, run_id: str, paper_id: str) -> dict:
    """Read verified run and stage boundaries without opening conversation objects.

    Requires diagnostic access to the archive. The digest covers the committed
    event index only. Never expose payload locations or continuation bindings.
    """
    rows, _, head, _ = _index(Path(run_dir), {"run_id": run_id, "paper_id": paper_id}, {}, None)
    fields = ("seq", "kind", "status", "stage_id", "stage_name", "point_id", "task_id", "attempt")
    end = next((row for row in reversed(rows) if row["kind"] == "run.finished"), None)
    return {
        "last_seq": len(rows),
        "head_sha256": head,
        "startup_sha256": rows[0].get("payload_sha256") if rows and rows[0]["kind"] == "run.started" else None,
        "unresolved": end.get("metrics", {}).get("unresolved") if end else None,
        "after_finish": [row["kind"] for row in rows[end["seq"] :]] if end else [],
        "boundaries": [
            {**{key: row.get(key) for key in fields},
             "result_sha256": row.get("payload_sha256") if row["kind"] == "stage.finished" else None}
            for row in rows if row["kind"] in {
                "run.started", "run.finished", "stage.started", "stage.finished",
            }
        ],
    }


def replay(run_dir: Path, *, run_id: str, paper_id: str,
           scope: Mapping[str, Any] | None = None, event_id: str | None = None,
           continuation_binding: str | None = None) -> Iterator[dict]:
    """Verify the entire quiescent index and only the selected payload objects.

    The caller must already have diagnostic access to the run. A scope narrows
    the result and cannot grant access. An invalid index suffix always fails.
    Objects outside the selection are neither read nor certified.
    """
    directory = Path(run_dir)
    run = {"run_id": run_id, "paper_id": paper_id}
    selector = scope or {}
    wanted = _identity(selector)
    if set(selector) - (_SCOPE | {"novelty_point_id"}) or any(v is None for v in selector.values()):
        raise TrajectoryError("ambiguous or unknown scope filter")
    selected, scopes, digest, _ = _index(directory, run, wanted, event_id)

    def readable(event):
        if not event["replayable"]:
            return False
        if event["kind"] != "research.continuation":
            return True
        # A consumer can pause between yields, including while the owner
        # revokes a grant. Never use the initial check as a continuing lease.
        head = directory / "events.head"
        if (not head.is_symlink() and json.loads(head.read_bytes()) == {
                **run, "seq": len(scopes), "sha256": digest
        } and _can_read(event, continuation_binding)):
            return True
        event.update(replayable=False, payload_ref=None, gap_reason="continuation_access_required")
        return False

    try:
        for event in selected:
            if readable(event):
                _object(directory, event["payload_sha256"])
        # Keep only the small index in memory. Recheck each object at delivery.
        for event in selected:
            payload = None
            if readable(event):
                _, body = _object(directory, event["payload_sha256"])
                payload = json.loads(body)
                if not readable(event):
                    payload = None
            yield {**event, "payload": payload}
    except (OSError, ValueError, KeyError, TypeError):
        raise TrajectoryError("unreadable trajectory or missing object") from None


def _index(directory, run, wanted, event_id, *, raw_index=False):
    scopes: dict[str, tuple[str, dict]] = {}
    digest = None
    selected = []
    try:
        if any((directory / name).is_symlink() for name in ("events.jsonl", "events.head")):
            raise TrajectoryError("indirect trajectory index")
        with (directory / "events.jsonl").open("rb") as index:
            for seq, line in enumerate(index, 1):
                event = json.loads(line)
                eid = f"E{seq}"
                if (not line.endswith(b"\n") or event["v"] != 1 or event["seq"] != seq
                        or event["event_id"] != eid or event["previous_sha256"] != digest
                        or any(event[k] != v for k, v in run.items())):
                    raise TrajectoryError("inconsistent trajectory sequence or scope")
                digest = _digest(line)
                identity = _identity(event)
                _check_parents(scopes, event["parents"], event["kind"], identity)
                scopes[eid] = event["kind"], identity
                fingerprint = event["payload_sha256"]
                if fingerprint is not None and not re.fullmatch("[0-9a-f]{64}", fingerprint):
                    raise TrajectoryError("invalid object fingerprint")
                if event["replayable"] is True:
                    if (event["policy"] != "approved" or event["gap_reason"] is not None
                            or not fingerprint or event["payload_ref"] != f"objects/{fingerprint}.json"):
                        raise TrajectoryError("invalid object reference")
                elif (event["replayable"] is not False or event["policy"] != "metadata_only"
                      or event["payload_ref"] is not None or not event["gap_reason"]):
                    raise TrajectoryError("invalid replay gap")
                if ((event_id is None or eid == event_id)
                        and all(identity.get(k) == v for k, v in wanted.items())):
                    selected.append(event)
            size = index.tell()
        head = json.loads((directory / "events.head").read_bytes())
        if head != {**run, "seq": len(scopes), "sha256": digest}:
            raise TrajectoryError("incomplete trajectory commit")
        if not raw_index and any(kind == "continuations.revoked" for kind, _ in scopes.values()):
            for row in selected:
                if row["kind"] == "research.continuation":
                    row.update(replayable=False, payload_ref=None, gap_reason="continuation_revoked")
        return selected, scopes, digest, size
    except (OSError, ValueError, KeyError, TypeError):
        raise TrajectoryError("unreadable trajectory or missing object") from None
