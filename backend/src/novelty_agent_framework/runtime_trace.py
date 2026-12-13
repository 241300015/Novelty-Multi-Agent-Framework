"""Append-only, stage-local model traces. Inputs must already be redacted."""
from __future__ import annotations

import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path


class RunTrace:
    """Serialized by the owning RuntimeArtifactManager lock."""

    def __init__(self, directory: Path, run_id: str):
        directory.mkdir()
        self.directory = directory
        self.run_id = run_id
        self.sequence = 0
        self.parts = {}

    def append(self, stage_id, kind, data):
        # Only internally allocated stage IDs may determine a filename.
        stream = stage_id or "workflow"
        if stream != "workflow" and not (
            stream.startswith("stage_") and stream[6:].isdigit()
        ):
            raise ValueError("invalid stage id")
        self.sequence += 1
        event = dict(seq=self.sequence, run_id=self.run_id, stage_id=stage_id,
                     at=datetime.now(timezone.utc).isoformat(), type=kind, data=data)
        pending = {}
        if kind == "model.request" and isinstance(data.get("request_payload"), dict):
            # Keep the exact ordering even after pruning, prefix changes or retries.
            known = self.parts.setdefault(stream, {})
            definitions = {}

            def intern(value):
                encoded = json.dumps(value, ensure_ascii=False, separators=(",", ":"))
                digest = hashlib.sha256(encoded.encode()).digest()
                if digest not in known and digest not in pending:
                    index = len(known) + len(pending)
                    pending[digest] = index
                    definitions[str(index)] = value
                return known.get(digest, pending.get(digest))

            payload = data["request_payload"]
            fields = {k: intern(v) for k, v in payload.items()
                      if k != "messages" or not isinstance(v, list)}
            event["data"] = {k: v for k, v in data.items() if k != "request_payload"}
            event["fields"] = fields
            if isinstance(payload.get("messages"), list):
                event["messages"] = [intern(m) for m in payload["messages"]]
            event["definitions"] = definitions
        line = json.dumps(event, ensure_ascii=False, separators=(",", ":")) + "\n"
        with (self.directory / f"{stream}.jsonl").open("ab") as out:
            out.write(line.encode())
            out.flush()
            if kind in {"model.request", "tool.start", "error", "run.end"}:
                os.fsync(out.fileno())
        if pending:
            known.update(pending)


def read_trace(path: Path, *, restore_requests=True):
    """Read committed events only. A torn final write has no newline."""
    definitions = {}
    with path.open("rb") as source:
        for line in source:
            if not line.endswith(b"\n"):
                return
            event = json.loads(line)
            if restore_requests and "definitions" in event:
                definitions.update(event.pop("definitions"))
                payload = {k: definitions[str(v)] for k, v in event.pop("fields").items()}
                if "messages" in event:
                    payload["messages"] = [definitions[str(i)] for i in event.pop("messages")]
                event["data"]["request_payload"] = payload
            yield event
