"""Single-writer run journal for offline diagnosis.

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


class Trajectory:
    """One fresh run, one writer. An uncertain commit stops all later writes."""

    def __init__(self, run_dir: Path, *, run_id: str, paper_id: str, retain_payloads: bool = False):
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
        try:
            self.directory.mkdir(parents=True, exist_ok=True)
            if (self.directory / "events.head").exists():
                raise TrajectoryError("run already has a trajectory")
            (self.directory / "events.jsonl").touch(mode=0o600, exist_ok=False)
            _head(self.directory, self._run, 0, None)
        except OSError:
            raise TrajectoryError("cannot create a fresh run trajectory") from None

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
        with self._lock:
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
                event = {
                    "v": 1, **self._run, "seq": seq, "event_id": event_id,
                    "time": datetime.now(timezone.utc).isoformat(),
                    "elapsed_ms": int((time.monotonic() - self._started) * 1000),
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


def replay(run_dir: Path, *, run_id: str, paper_id: str,
           scope: Mapping[str, Any] | None = None, event_id: str | None = None) -> Iterator[dict]:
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
    scopes: dict[str, tuple[str, dict]] = {}
    digest = None
    selected = []
    try:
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
        head = json.loads((directory / "events.head").read_bytes())
        if head != {**run, "seq": len(scopes), "sha256": digest}:
            raise TrajectoryError("incomplete trajectory commit")
        for event in selected:
            if event["replayable"]:
                _object(directory, event["payload_sha256"])
        # Keep only the small index in memory. Recheck each object at delivery.
        for event in selected:
            payload = None
            if event["replayable"]:
                _, body = _object(directory, event["payload_sha256"])
                payload = json.loads(body)
            yield {**event, "payload": payload}
    except (OSError, ValueError, KeyError, TypeError):
        raise TrajectoryError("unreadable trajectory or missing object") from None
