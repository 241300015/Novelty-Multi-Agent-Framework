"""Durable Researcher accounting and read-only business recovery.

Loop transitions share the evidence journal's commit order. A reservation can
survive without a paired result. Recovery verifies existing receipts and reports
the interruption without replaying a model request or dispatching another tool.
"""

from __future__ import annotations

from dataclasses import asdict

from ..core.evidence_log import digest
from ..core.standard_evidence import EvidenceLedger
from ..schemas import TaskResearchResult, TaskResearchStatus
from ..schemas.failures import FailureCode
from ..schemas.research import CandidateAuditRecord
from .candidate_audit import build_candidate_audit


def _budget(state=None):
    return {
        "turns": state.turns_used if state else 0,
        "tools": dict(state.tool_counts) if state else {},
        "read_chars": state.read_chars if state else 0,
        "reused": state.reused if state else 0,
    }


def _address(read):
    return read.model_dump(mode="json", exclude={"text"})


def _facts(session, state):
    from .standard_research import _trace

    facts = session.facts(state)
    # Store business outputs only. Do not retain the native messages, full
    # Reader text, tool arguments, provider responses or exception payloads.
    return {
        "research_bundles": [b.model_dump(mode="json") for b in facts["research_bundles"]],
        "execution_failures": [f.model_dump(mode="json") for f in facts["execution_failures"]],
        "warnings": list(facts["warnings"]),
        "candidates": [c.model_dump(mode="json") for c in build_candidate_audit(_trace(state), [], [], [])],
    }


def _pair(row):
    return {
        "name": row.call.name, "request_id": row.request_id, "call_id": row.call.id,
        "dispatched": row.dispatched, "status": row.view["status"],
        "read_chars": row.view["cost"]["read_chars"], "view_sha256": digest(row.view),
        "error_code": (row.view.get("error") or {}).get("code"),
        "call_sha256": digest(asdict(row.call)), "arguments_sha256": digest(row.arguments),
        "observation_sha256": digest(row.observation.model_dump(mode="json") if row.observation else None),
        "version": row.version,
    }


def _detail(phase, state, payload):
    if phase == "tool.paired":
        detail = _pair(state.records[-1])
        if payload.get("history_verification_failed") is True:
            detail["history_verification_failed"] = True
        return detail
    if phase == "verify.completion":
        return {"accepted": payload["accepted"], "code": (payload["problem"] or {}).get("code")}
    if phase in {"model.reserved", "tool.reserved", "loop.finish"}:
        return payload
    raise ValueError("unsupported Researcher checkpoint transition")


class ResearchJournal:
    """Persist reservations before calls, then only changed business snapshots."""

    def __init__(self, session, *, resumed=None):
        self.session = session
        self.blocked = False
        self.finished = False
        if resumed is None:
            self._hashes = {}
            self._save("start", None, {"version": session.version, "limits": asdict(session.limits)})
        else:
            state, history = resumed
            self._hashes = {k: digest(v) for k, v in history.saved.items()}
            self._save("resume", state, {"version": session.version})

    def _save(self, phase, state, detail):
        if self.blocked:
            raise OSError("reconcile the Researcher checkpoint before continuing")
        self.blocked = True
        updates = {}
        if phase in {"start", "tool.paired"}:
            snapshot = self.session.reader.snapshot()
            updates = {
                "reader": snapshot,
                "reader_sha256": self.session.reader.snapshot_sha256(snapshot),
                "access_sha256": self.session.access.snapshot_sha256(snapshot["access"]),
                "todo": self.session.todos.checkpoint if self.session.todos else None,
            }
            if state is not None:
                updates.update(_facts(self.session, state))
        changed = {}
        for name, value in updates.items():
            fingerprint = digest(value)
            if self._hashes.get(name) != fingerprint:
                self._hashes[name] = fingerprint
                changed[name] = value
        self.session.ledger.record_progress({
            "phase": phase, "budget": _budget(state), "detail": detail, "changed": changed,
        })
        self.blocked = False

    def checkpoint(self, phase, state, payload):
        self._save(phase, state, _detail(phase, state, payload))
        self.finished = phase == "loop.finish"

    def withhold(self, outcome):
        """Keep local receipts and charges while closing every export and recovery path."""
        from .standard_research import _terminal_failure

        reason = FailureCode.READER_VERIFICATION_FAILED.value
        request = self.session.request
        task = request.research_task
        failure = _terminal_failure(request, reason)
        audit = {
            "kind": "research_close", "paper_id": request.subject_paper_id, "run_id": request.run_id,
            "point_id": task.novelty_point_id, "task_id": task.task_id, "attempt": task.attempt,
            "invocation_id": self.session.invocation_id, "budget": _budget(outcome.state),
            "close_verified": False, "draft": None, "retained_receipts": [], "recoverable": False,
            "interruption": reason, "loop_reason": outcome.reason, "failure_ids": [failure.event_id],
        }
        if not self.blocked and not self.session.ledger.blocked:
            try:
                self._save("withheld", outcome.state, audit)
            except OSError:
                audit["checkpoint_failed"] = True
        return TaskResearchResult(
            task_id=task.task_id, novelty_point_id=task.novelty_point_id, status=TaskResearchStatus.FAILED,
            steps_used=outcome.state.turns_used, execution_failures=[failure], card_generation_audit=[audit],
        )

    def finish(self, outcome, result):
        from .standard_research import _terminal_failure

        result.card_generation_audit[-1]["budget"] = _budget(outcome.state)
        if not self.blocked and self.finished and outcome.reason != "record_failed":
            try:
                self._save("result", outcome.state, {
                    "accepted": outcome.value is not None, "reason": outcome.reason,
                    "read_addresses": [_address(r) for r in result.read_results],
                    "candidate_audit": [c.model_dump(mode="json") for c in result.candidate_audit],
                    "execution_failures": [f.model_dump(mode="json") for f in result.execution_failures],
                    "result_sha256": digest(result.model_dump(mode="json")),
                })
                return result
            except OSError:
                pass
        # A failed durable write cannot establish completion, even if the model
        # already supplied a valid close. Only read-only reconciliation can do so.
        facts = self.session.facts(outcome.state)
        facts["execution_failures"].append(_terminal_failure(self.session.request, "record_failed"))
        return self.session.ledger.interrupted("record_failed", **facts)


class _History:
    """Independently derive charges and outstanding operations from ordered reservations."""

    def __init__(self, session, events):
        self.session = session
        self.budget = _budget()
        self.saved = {}
        self.pending = None
        self.closed = False
        self.verified = False
        self.finished = None
        self.result = None
        self.seen = set()
        self.pairs = []
        self.repaired = False
        self.phase = None
        for kind, row in events:
            if kind == "progress":
                self._step(row)
            else:
                self._business(kind)
        if not self.phase:
            raise ValueError("missing Researcher checkpoint")

    def _business(self, kind):
        if not self.phase or self.finished or self.closed:
            raise ValueError("business receipt outside active Researcher invocation")
        if kind == "close" and not self.pending:
            self.closed = True
            return
        owner = {"read": "reader", "search": "database_search", "submit": "submit_evidence"}
        if not self.pending or owner.get(kind) != self.pending["name"]:
            raise ValueError("business receipt without the corresponding reservation")

    @staticmethod
    def _identity(detail):
        return detail["request_id"], detail["call_id"], detail["name"]

    def _step(self, row):
        phase, d = row["phase"], row["detail"]
        limits = self.session.limits
        if ((self.phase is None) != (phase == "start") or self.result is not None
                or (self.finished is not None) != (phase == "result")
                or (self.pending and phase != "tool.paired")):
            raise ValueError("invalid Researcher transition order")
        if phase == "start":
            if d != {"version": self.session.version, "limits": asdict(limits)}:
                raise ValueError("changed Researcher configuration")
        elif phase == "resume":
            if self.phase != "tool.paired" or self.closed or self.repaired or d["version"] != self.session.version:
                raise ValueError("invalid Researcher continuation boundary")
        elif phase == "model.reserved":
            self.budget["turns"] += 1
            if self.closed or d["turn"] != self.budget["turns"] or d["turn"] > limits.max_turns:
                raise ValueError("invalid model reservation")
        elif phase == "tool.reserved":
            name, size = d["name"], d["read_chars"]
            counts = self.budget["tools"]
            counts[name] = counts.get(name, 0) + 1
            self.budget["read_chars"] += size
            if (self.closed or not self.budget["turns"] or name not in self.session.registry.names
                    or type(size) is not int or size < 0 or (size and name != "reader")
                    or sum(counts.values()) > limits.max_tool_calls
                    or counts[name] > limits.per_tool_limits.get(name, limits.max_tool_calls)
                    or (limits.max_read_chars is not None and self.budget["read_chars"] > limits.max_read_chars)):
                raise ValueError("invalid tool reservation")
            self.pending = d
        elif phase == "tool.paired":
            identity = self._identity(d)
            if identity in self.seen or (d["dispatched"] and not self.pending):
                raise ValueError("duplicate or unpaired tool receipt")
            self.seen.add(identity)
            self.pairs.append(d)
            if self.pending:
                used = d["read_chars"]
                if (identity != self._identity(self.pending) or type(used) is not int
                        or not 0 <= used <= self.pending["read_chars"]):
                    raise ValueError("tool receipt differs from reservation")
                if not d["dispatched"]:
                    if used or d["error_code"] not in {"cancelled", "deadline_exhausted"}:
                        raise ValueError("only a confirmed cancellation before dispatch may refund a reservation")
                    counts = self.budget["tools"]
                    counts[d["name"]] -= 1
                    if not counts[d["name"]]:
                        del counts[d["name"]]
                self.budget["read_chars"] += used - self.pending["read_chars"]
                self.pending = None
            elif d["read_chars"]:
                raise ValueError("unreserved Reader charge")
            self.budget["reused"] += int(d["status"] == "reused")
        elif phase == "verify.completion":
            if d["accepted"] != self.closed:
                raise ValueError("completion and evidence disposition disagree")
            self.verified = self.closed
            self.repaired = not self.verified
        elif phase == "loop.finish":
            self.finished = d
        elif phase == "result":
            accepted = self.verified and self.finished["reason"] == "accepted"
            if d["accepted"] != accepted or d["reason"] != self.finished["reason"]:
                raise ValueError("result lacks matching loop completion")
            self.result = d
        else:
            raise ValueError("unknown Researcher checkpoint transition")
        if self.budget != row["budget"]:
            raise ValueError("Researcher charges differ from committed reservations")
        self.phase = phase
        self.saved.update(row["changed"])

    def restore_reader(self):
        session = self.session
        snapshot = self.saved["reader"]
        access = snapshot["access"]
        # The scope/version-checked journal authenticates both digests before
        # ReadAccess independently checks current grants and material versions.
        session.access.restore(access, expected_sha256=self.saved["access_sha256"])
        session.reader.restore(snapshot, expected_sha256=self.saved["reader_sha256"])
        todo = self.saved["todo"]
        actual = session.todos.checkpoint if session.todos else None
        if actual != todo:
            # A single reserved TODO may have committed immediately before a crash.
            pending = self.pending
            if not (todo and actual and pending and pending["name"] in {"rewrite_todo_list", "update_todo_status"}
                    and actual["last_seq"] == todo["last_seq"] + 1
                    and session.todos.contains_operation(pending["request_id"], pending["call_id"])):
                raise ValueError("TODO journal differs from the Researcher checkpoint")


def _partial_audit(saved, result):
    """Merge discovery-only candidates with the verified reads and retained receipts."""
    candidates = [CandidateAuditRecord.model_validate(row) for row in saved]
    observed = build_candidate_audit([], result.read_results, result.evidence, result.evidence_cards,
                                     interrupted=True)
    by_work = {(row.namespace, row.work_id): row for row in observed}
    for index, row in enumerate(candidates):
        if row.status == "excluded":
            continue
        current = by_work.pop((row.namespace, row.work_id), None)
        if current is not None:
            candidates[index] = row.model_copy(update={
                "artifact_ids": list(dict.fromkeys([*row.artifact_ids, *current.artifact_ids])),
                "read_ids": current.read_ids, "card_ids": current.card_ids,
                "status": current.status, "reason": current.reason,
            })
    return [*candidates, *by_work.values()]


def recover(workflow, request, invocation_id):
    from .standard_research import ResearchSession, _terminal_failure

    session = ResearchSession(workflow, request, invocation_id, readonly=True)
    builder = workflow.evidence_builder
    binding = dict(invocation_id=invocation_id, permission_version=session.version,
                   publication_cutoff_year=session.publication_cutoff_year)
    position, events = EvidenceLedger.read_progress(builder, request, **binding)
    history = _History(session, events)
    history.restore_reader()
    final = history.result
    reason = final["reason"] if final else "reconciliation_required"
    failures = list(history.saved.get("execution_failures", []))
    if final:
        failures = final["execution_failures"]
    else:
        failures.append(_terminal_failure(request, reason))
    result = EvidenceLedger.reconcile(
        builder, request, **binding, expected_checkpoint=position, revalidate=session.reader.revalidate,
        reopen=session.reader.reopen, interrupted=not (final and final["accepted"]), reason=reason,
        steps_used=history.budget["turns"], research_bundles=history.saved.get("research_bundles", []),
        execution_failures=failures, warnings=history.saved.get("warnings", []),
    )
    audit = result.card_generation_audit[-1]
    audit["budget"] = history.budget
    reads = {digest(_address(r)): r for r in [*result.read_results, *session.reader.trusted_reads]}
    if final:
        result.read_results = [reads[digest(address)] for address in final["read_addresses"]]
        result.candidate_audit = [CandidateAuditRecord.model_validate(row) for row in final["candidate_audit"]]
        if digest(result.model_dump(mode="json")) != final["result_sha256"]:
            raise ValueError("verified Researcher output differs from the committed result")
    else:
        # No verified workflow result. Preserve coverage gaps and outstanding
        # reservations for a human or a separately authorized new invocation.
        result.read_results = list(reads.values())
        result.candidate_audit = _partial_audit(history.saved.get("candidates", []), result)
        audit["recovery"] = {"phase": history.phase, "pending": history.pending,
                             "position": position, "resume_allowed": False}
    return result
