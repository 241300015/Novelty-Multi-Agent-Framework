"""A private, append-only checkpoint per standard Researcher invocation.

SQLite commits the binding, semantic input and Builder receipt together. One
sequence belongs to one writer. A stale writer must restore before proceeding.
The hash chain detects accidental mismatches, not malicious database replacement.
"""

from __future__ import annotations

from contextlib import closing
import hashlib
import json
from pathlib import Path
import sqlite3

from ..schemas.failures import FailureCode
from .trajectory import restricted_payload


def canonical(value) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)


def digest(value) -> str:
    return hashlib.sha256(canonical(value).encode()).hexdigest()


class EvidenceLog:
    def __init__(self, path: Path, *, readonly: bool = False):
        self.path = path
        self.readonly = readonly
        self.last_seq = 0
        self._head = ""
        self._receipts = {}
        self.blocked = False
        self.restricted = False

    def _connect(self):
        # Never silently create a replacement database after deletion.
        mode = "ro" if self.readonly else "rw"
        return sqlite3.connect(self.path.resolve().as_uri() + "?mode=" + mode, uri=True)

    def create(self, header: dict):
        if self.readonly:
            raise PermissionError("read-only evidence reconciliation")
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.touch(mode=0o600, exist_ok=False)
        with closing(self._connect()) as db, db:
            db.execute("CREATE TABLE events (seq INTEGER PRIMARY KEY, kind TEXT NOT NULL, "
                       "payload TEXT NOT NULL, digest TEXT NOT NULL)")
            # A valid shortened prefix must not revive a withdrawn receipt.
            db.execute("CREATE TABLE head (seq INTEGER NOT NULL, digest TEXT NOT NULL)")
            db.execute("INSERT INTO head VALUES (0, '')")
        self.append("open", header)

    def load(self, header: dict) -> list[tuple[str, dict]]:
        records = []
        try:
            with closing(self._connect()) as db:
                db.execute("BEGIN")
                for seq, kind, raw, checksum in db.execute(
                    "SELECT seq, kind, payload, digest FROM events ORDER BY seq"
                ):
                    if seq != self.last_seq + 1 or checksum != digest([self._head, seq, kind, raw]):
                        raise ValueError("inconsistent evidence checkpoint sequence")
                    payload = json.loads(raw)
                    if kind == "blocked" or restricted_payload([kind, payload]):
                        raise ValueError("restricted evidence checkpoint cannot be recovered")
                    if kind == "progress":
                        phase, detail = payload.get("phase"), payload.get("detail", {})
                        if (phase == "withheld"
                                or (phase == "tool.paired" and detail.get("history_verification_failed") is True)
                                or (phase == "loop.finish"
                                    and detail.get("reason") == FailureCode.READER_VERIFICATION_FAILED.value)):
                            raise PermissionError("Researcher history failed material verification")
                    records.append((kind, payload))
                    if kind in {"read", "submit"}:
                        self._receipts[seq] = digest([kind, raw, checksum])
                    self.last_seq, self._head = seq, checksum
                self._check(db)
        except PermissionError:
            raise
        except (sqlite3.Error, OSError) as exc:
            raise ValueError("unreadable standard evidence checkpoint") from exc
        if not records or records[0] != ("open", header):
            raise ValueError("checkpoint version, scope or permission changed")
        return records[1:]

    def _check(self, db):
        current = db.execute("SELECT seq, digest FROM events ORDER BY seq DESC LIMIT 1").fetchone()
        expected = (self.last_seq, self._head)
        if (current or (0, "")) != expected or db.execute("SELECT seq, digest FROM head").fetchall() != [expected]:
            raise OSError("stale evidence checkpoint")

    def position(self):
        self.check()
        return {"last_seq": self.last_seq, "digest": self._head}

    def check(self):
        if self.blocked:
            raise OSError("reconcile the evidence checkpoint before continuing")
        try:
            with closing(self._connect()) as db:
                self._check(db)
        except (sqlite3.Error, OSError) as exc:
            self.blocked = True
            raise OSError("evidence checkpoint changed or missing, restore before continuing") from exc

    def check_receipts(self):
        """A matching tail alone cannot detect a deleted or altered earlier receipt."""
        if self.blocked:
            raise OSError("reconcile the evidence checkpoint before continuing")
        try:
            with closing(sqlite3.connect(self.path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
                db.execute("BEGIN")
                self._check(db)
                if not self._receipts:
                    return
                rows = db.execute("SELECT seq, kind, payload, digest FROM events WHERE kind IN ('read', 'submit')")
                actual = {seq: digest([kind, raw, checksum]) for seq, kind, raw, checksum in rows}
        except sqlite3.Error as exc:
            raise ValueError("unreadable evidence receipts") from exc
        if actual != self._receipts:
            raise ValueError("committed evidence receipts changed")

    def append(self, kind: str, payload: dict):
        if self.readonly:
            raise PermissionError("read-only evidence reconciliation")
        if self.blocked:
            raise OSError("reconcile the evidence checkpoint before continuing")
        seq, raw = self.last_seq + 1, canonical(payload)
        # Inspect the exact JSON tree before SQLite sees any text, including
        # rollback pages. Never retain even a partial copy of a restricted row.
        if restricted_payload([kind, json.loads(raw)]):
            self.restricted = True
            kind = "blocked"
            raw = canonical({"reason": "restricted_payload", "recoverable": False})
        checksum = digest([self._head, seq, kind, raw])
        self.blocked = True
        try:
            with closing(self._connect()) as db, db:
                db.execute("BEGIN IMMEDIATE")
                self._check(db)
                db.execute("INSERT INTO events VALUES (?, ?, ?, ?)", (seq, kind, raw, checksum))
                db.execute("UPDATE head SET seq=?, digest=?", (seq, checksum))
        except sqlite3.Error as exc:
            raise OSError("evidence commit uncertain, restore before continuing") from exc
        self.last_seq, self._head = seq, checksum
        if kind in {"read", "submit"}:
            self._receipts[seq] = digest([kind, raw, checksum])
        if self.restricted:
            raise OSError("restricted content rejected, checkpoint cannot be recovered")
        self.blocked = False
