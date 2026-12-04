"""Stage, verify and commit a visible history against the existing ordered journal."""
from __future__ import annotations

from dataclasses import replace

from .context_archive import digest
from .context_projection_standard import apply_edits, closed_groups, public_hash
from .trajectory import replay, TrajectoryError


def _hashes(messages):
    return [public_hash(m) for m in messages]


def _first_change(old, new):
    return next((i for i, pair in enumerate(zip(old, new)) if pair[0] != pair[1]), min(len(old), len(new)))


class Views:
    def __init__(self, record):
        self.record = record
        self.head = None
        self.original = []
        self.visible = []
        self.edits = {}
        self.covered = set()

    def project(self, messages):
        if _hashes(messages[:len(self.original)]) != self.original:
            raise ValueError("history_changed_since_commit")
        return apply_edits(messages, self.edits)

    def commit(self, *, source, prepared, edits, groups, counts, decisions):
        old = self.project(source)
        original, visible = _hashes(source), _hashes(prepared.messages)
        ranges = [[g.first, g.end] for g in groups]
        covered = self.covered | {g.first for g in groups}
        all_edits = {**self.edits, **edits}
        metadata = {
            "version": 1, "parent": self.head, "wire_hash": prepared.wire_hash,
            "source_hash": digest(original), "view_hash": digest(visible),
            "covered_ranges": ranges, "covered_groups": sorted(covered),
            "first_change": _first_change(self.visible, visible),
            "measurement": prepared.admission.get("measurement", "exact"),
            "input_tokens": prepared.admission["input_tokens"],
            "input_budget": prepared.admission["input_budget"],
            "counts": counts, "decisions": decisions,
        }
        candidate = {**metadata, "original": original, "edits": {str(i): v for i, v in all_edits.items()}}
        revision = digest(candidate)
        # The trajectory policy stores only a gap for metadata-only deployments,
        # private continuations and restricted payloads. The source is still live
        # in the loop state. A commit event is the only durable switch.
        if edits:
            self.record("compress.source", {
                "source_hash": digest(original),
                "projections": {str(i): old[i].content for i in edits},
            }, operation_id=revision)
        self.record("compress.staged", candidate, operation_id=revision)
        if (prepared.admission["decision"] != "allow"
                or apply_edits(source, all_edits) != prepared.messages
                or closed_groups(source) != closed_groups(prepared.messages)):
            raise ValueError("invalid_compression_candidate")
        self.record("compress.verified", metadata, operation_id=revision, status="SUCCESS")
        self.record("compress.committed", metadata, operation_id=revision, status="SUCCESS")
        self.head = revision
        self.original, self.visible = original, visible
        self.edits, self.covered = all_edits, covered


def restore_view(run_dir, *, run_id, paper_id, invocation_id, messages):
    """Reconstruct the last committed *display* for authorized offline diagnosis.

    Requires the authoritative source sequence. Does not recreate a native
    continuation, grant archive access, issue receipts or reset any budget.
    """
    staged, verified = {}, set()
    current = None
    for event in replay(run_dir, run_id=run_id, paper_id=paper_id, scope={"invocation_id": invocation_id}):
        kind, revision = event["kind"], event["operation_id"]
        if kind == "compress.staged":
            staged[revision] = event["payload"]
        elif kind == "compress.verified":
            if event["status"] == "SUCCESS" and revision in staged:
                verified.add(revision)
        elif kind == "compress.committed":
            candidate = staged.get(revision)
            if (revision not in verified or event["status"] != "SUCCESS" or not candidate
                    or digest(candidate) != revision or candidate["parent"] != current):
                raise TrajectoryError("committed projection unavailable or inconsistent")
            current = revision
    if current is None:
        raise TrajectoryError("no committed projection")
    view = staged[current]
    source = tuple(messages[:len(view["original"])])
    if _hashes(source) != view["original"] or digest(view["original"]) != view["source_hash"]:
        raise TrajectoryError("projection source changed")
    visible = apply_edits(source, {int(i): v for i, v in view["edits"].items()})
    if digest(_hashes(visible)) != view["view_hash"] or closed_groups(visible) != closed_groups(source):
        raise TrajectoryError("projection verification failed")
    return tuple(replace(m, native_ref=None) for m in visible), view["counts"]
