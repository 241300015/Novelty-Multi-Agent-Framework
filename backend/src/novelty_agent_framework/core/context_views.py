"""Stage, verify and commit a visible history against the existing ordered journal."""
from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass, field, replace

from .context_archive import digest
from .context_handoff import render
from .context_projection_standard import apply_edits, closed_groups, public_hash
from .trajectory import replay, TrajectoryError


def _hashes(messages):
    return [public_hash(m) for m in messages]


def _first_change(old, new):
    return next((i for i, pair in enumerate(zip(old, new)) if pair[0] != pair[1]), min(len(old), len(new)))


@dataclass(frozen=True)
class _View:
    head: str | None = None
    original: list[str] = field(default_factory=list)
    visible: list[str] = field(default_factory=list)
    edits: dict[int, str] = field(default_factory=dict)
    covered: frozenset[int] = frozenset()
    handoff: dict | None = None

    def _check_prefix(self, original):
        if original[:len(self.original)] != self.original:
            raise ValueError("history_changed_since_commit")

    def expanded(self, messages):
        """Keep edits and archive coverage indexed by original message position."""
        self._check_prefix(_hashes(messages[:len(self.original)]))
        return apply_edits(messages, self.edits)

    def project(self, messages):
        return render(self.expanded(messages), self.handoff)

    def _projection(self, expanded, original, groups, handoff):
        complete = closed_groups(expanded)
        selected = set(groups)
        if (any(type(g.first) is not int or type(g.end) is not int for g in groups)
                or len(selected) != len(groups) or not selected.issubset(complete)):
            raise ValueError("invalid_coverage")
        covered = set(self.covered) | {g.first for g in groups}
        if handoff is None:
            if self.handoff is not None:
                raise ValueError("handoff_rollback")
            return expanded, covered
        end = handoff.get("end") if isinstance(handoff, dict) else None
        if type(end) is not int or end not in {g.end for g in complete}:
            raise ValueError("invalid_handoff_boundary")
        if self.handoff is not None:
            previous = self.handoff["end"]
            if end < previous or (end == previous and digest(handoff) != digest(self.handoff)):
                raise ValueError("handoff_rollback")
            if any(g.first < previous for g in groups):
                raise ValueError("frozen_handoff_prefix")
        if "source_sha256" in handoff and handoff["source_sha256"] != digest(original[:end]):
            raise ValueError("handoff_source_changed")
        display = render(expanded, handoff)
        # Only the task text and the closed prefix may be rewritten. New calls
        # and every one of their replies must survive at the end in order.
        start = complete[0].first
        if (not start or len(display) < start or display[:start - 1] != expanded[:start - 1]
                or display[start - 1].role != "user" or display[start:] != expanded[end:]
                or len(closed_groups(display)) != sum(g.first >= end for g in complete)):
            raise ValueError("invalid_handoff_display")
        covered.update(g.first for g in complete if g.end <= end)
        return display, covered

    def derive(self, source, edits, groups, handoff, details):
        """Derive the same candidate on admission and on authorized replay."""
        original = _hashes(source)
        self._check_prefix(original)
        if any(type(i) is not int or not isinstance(v, str) for i, v in edits.items()):
            raise ValueError("invalid_projection_edit")
        if self.handoff is not None and any(
            i < self.handoff["end"] and v != self.edits.get(i) for i, v in edits.items()
        ):
            raise ValueError("frozen_handoff_prefix")
        all_edits = {**self.edits, **edits}
        display, covered = self._projection(apply_edits(source, all_edits), original, groups, handoff)
        visible = _hashes(display)
        metadata = {
            "version": 1 if handoff is None else 2, "parent": self.head, "wire_hash": details["wire_hash"],
            "source_hash": digest(original), "view_hash": digest(visible),
            "covered_ranges": [[g.first, g.end] for g in groups], "covered_groups": sorted(covered),
            "first_change": _first_change(self.visible, visible),
            "measurement": details["measurement"], "input_tokens": details["input_tokens"],
            "input_budget": details["input_budget"], "counts": details["counts"], "decisions": details["decisions"],
        }
        if handoff is not None:
            metadata["handoff_end"] = handoff["end"]
        candidate = {**metadata, "original": original, "edits": {str(i): v for i, v in all_edits.items()}}
        if handoff is not None:
            candidate["handoff"] = deepcopy(handoff)
        # Prepare the entire next state before the durable write. The live
        # switch must neither re-hash mutable messages nor install fields piecemeal.
        next_view = _View(digest(candidate), original.copy(), visible, all_edits,
                          frozenset(covered), deepcopy(handoff))
        return next_view, candidate, metadata, display


class Views:
    def __init__(self, record):
        self.record = record
        self._current = _View()

    @property
    def head(self):
        return self._current.head

    @property
    def original(self):
        return self._current.original.copy()

    @property
    def visible(self):
        return self._current.visible.copy()

    @property
    def edits(self):
        return self._current.edits.copy()

    @property
    def covered(self):
        return self._current.covered

    @property
    def handoff(self):
        return deepcopy(self._current.handoff)

    def expanded(self, messages):
        return self._current.expanded(messages)

    def project(self, messages):
        return self._current.project(messages)

    def commit(self, *, source, prepared, edits, groups, counts, decisions, handoff=None):
        current = self._current
        next_view, candidate, metadata, display = current.derive(source, edits, tuple(groups), handoff, {
            "wire_hash": prepared.wire_hash, "measurement": prepared.admission.get("measurement", "exact"),
            "input_tokens": prepared.admission["input_tokens"], "input_budget": prepared.admission["input_budget"],
            "counts": counts, "decisions": decisions,
        })
        revision = next_view.head
        # The trajectory policy stores only a gap for metadata-only deployments,
        # private continuations and restricted payloads. The source is still live
        # in the loop state. A commit event is the only durable switch.
        if edits:
            old = apply_edits(source, current.edits)
            self.record("compress.source", {
                "source_hash": metadata["source_hash"],
                "projections": {str(i): old[i].content for i in edits},
            }, operation_id=revision)
        self.record("compress.staged", candidate, operation_id=revision)
        if prepared.admission["decision"] != "allow" or display != prepared.messages:
            raise ValueError("invalid_compression_candidate")
        self.record("compress.verified", metadata, operation_id=revision, status="SUCCESS")
        self.record("compress.committed", metadata, operation_id=revision, status="SUCCESS")
        self._current = next_view


def restore_view(run_dir, *, run_id, paper_id, invocation_id, messages):
    """Reconstruct the last committed *display* for authorized offline diagnosis.

    Requires the authoritative source sequence. Does not recreate a native
    continuation, grant archive access, issue receipts or reset any budget.
    """
    staged, verified = {}, {}
    current = _View()
    for event in replay(run_dir, run_id=run_id, paper_id=paper_id, scope={"invocation_id": invocation_id}):
        kind, revision = event["kind"], event["operation_id"]
        if kind == "compress.staged":
            staged[revision] = event["payload"]
            verified.pop(revision, None)
        elif kind == "compress.verified":
            # A retry must stage again. Never let a later verification silently
            # replace a contradictory one for the same staged candidate.
            valid = revision in staged and revision not in verified and event["status"] == "SUCCESS"
            verified[revision] = event["payload"] if valid else None
        elif kind == "compress.committed":
            try:
                saved = staged.pop(revision)
                if event["status"] != "SUCCESS" or digest(saved) != revision:
                    raise ValueError("invalid staged projection")
                source = tuple(messages[:len(saved["original"])])
                edits = {int(i): v for i, v in saved["edits"].items()}
                # The journal stores ranges. Derive any runtime status position
                # from the same trusted source required for replay.
                complete = {(g.first, g.end): g for g in closed_groups(source)}
                groups = [complete[tuple(pair)] for pair in saved["covered_ranges"]]
                next_view, _, metadata, display = current.derive(source, edits, groups, saved.get("handoff"), saved)
                expected = digest(metadata)
                if (next_view.head != revision or digest(verified.pop(revision)) != expected
                        or digest(event["payload"]) != expected):
                    raise ValueError("inconsistent projection metadata")
                current = next_view
            except (AttributeError, IndexError, KeyError, TypeError, ValueError) as exc:
                raise TrajectoryError("committed projection unavailable or inconsistent") from exc
    if current.head is None:
        raise TrajectoryError("no committed projection")
    return tuple(replace(m, native_ref=None) for m in display), metadata["counts"]
