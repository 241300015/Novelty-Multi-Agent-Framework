"""Invocation-local access to a previously displayed discovery projection."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from uuid import uuid4

from .trajectory import restricted_text


DISCOVERY = frozenset({"database_search", "reference_search", "web_search", "browser"})


def encode(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(encode(value).encode()).hexdigest()


def scope_hash(scope):
    scope = getattr(scope, "compression_scope", scope)
    return digest(scope.model_dump(mode="json") if hasattr(scope, "model_dump") else scope)


class ArchiveReader:
    """Never exposes an unseen tail, an original tool payload or an evidence grant."""

    def __init__(self, invocation_id, scope):
        self._scope = scope
        self._binding = scope_hash(scope)
        self._nonce = digest([invocation_id, uuid4().hex])
        self._registry = None
        self._catalog = None
        self._entries = {}
        self._revoked = False

    def attach(self, registry, scope):
        if (scope is not self._scope or registry.get("reader").archive is not self
                or self._registry is not None or self._revoked):
            raise PermissionError("archive belongs to another invocation")
        self._registry = registry
        self._catalog = self._catalog_hash()

    def _catalog_hash(self):
        return digest([asdict(d) for d in self._registry.definitions()])

    def revoke(self):
        self._entries.clear()
        self._revoked = True

    def remember(self, tool, call_id, text):
        if tool not in DISCOVERY or restricted_text(text):
            return None
        # No path, task identifier or authorization field is accepted from the model.
        ref = "hist-" + digest([self._nonce, tool, call_id, text])
        self._entries[ref] = tool, text, hashlib.sha256(text.encode()).hexdigest()
        self.check(ref)
        return ref

    def check(self, archive_ref):
        if self._revoked or archive_ref not in self._entries:
            raise PermissionError("archive unavailable")
        tool, text, sha = self._entries[archive_ref]
        if (scope_hash(self._scope) != self._binding or self._registry is None
                or tool not in self._registry.names or "reader" not in self._registry.names
                or self._registry.get("reader").archive is not self
                or self._catalog_hash() != self._catalog
                or hashlib.sha256(text.encode()).hexdigest() != sha):
            self.revoke()
            raise PermissionError("archive scope or version changed")

    def read(self, archive_ref, *, char_start, max_chars):
        self.check(archive_ref)
        _, text, sha = self._entries[archive_ref]
        if (type(char_start) is not int or not 0 <= char_start <= len(text)
                or type(max_chars) is not int or max_chars < 1):
            raise PermissionError("invalid archive range")
        end = min(char_start + max_chars, len(text))
        return {"text": text[char_start:end], "total_chars": len(text), "sha256": sha,
                "has_more": end < len(text), "next_char_start": end if end < len(text) else None,
                "trust": "external"}
