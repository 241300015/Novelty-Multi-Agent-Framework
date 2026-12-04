"""Budget the next request after dynamic status projection."""
from __future__ import annotations

import asyncio
from collections.abc import Mapping
from dataclasses import asdict, replace
import json

from backend.env import ChatMessage, ModelCallBudgetExceeded, ModelClientError, ModelContextAdmissionError
from backend.env.chat_history import ChatHistory, permits_prefix_rewrite
from ..schemas.failures import FailureCode as C
from .context_archive import ArchiveReader, digest, scope_hash
from . import context_handoff
from .context_projection_standard import (
    apply_edits, closed_groups, compile_selection, extract_slots, ingress, public_hash, summary_input,
)
from .context_views import Views
from .runtime_artifacts import current_runtime_artifacts
from .runtime_messages import RuntimeFeedbackMessage, RuntimeStatusMessage
from .standard_loop import ContextBlocked
from .standard_single import bind_response
from .trajectory import restricted_text


def _options(standard):
    from ..config.context_options import CompressionOptions

    value = standard.get("compression", {}) if isinstance(standard, Mapping) else getattr(standard, "compression", {})
    return CompressionOptions.model_validate(value)


def smaller_after_refusal(prepared, refusal):
    """Check both the measured candidate and the last count before dispatch."""
    ceiling = refusal.input_tokens
    previous = prepared.on_admitted

    def check(admission):
        used = admission.get("input_tokens")
        if type(ceiling) is not int or type(used) is not int or used >= ceiling:
            raise ModelContextAdmissionError({"code": "CONTEXT_LIMIT_EXCEEDED", "reason": "no_measured_reduction"})

    def commit(admission):
        check(admission)
        if previous is not None:
            previous(admission)

    if prepared.wire_hash == refusal.wire_hash or prepared.body_bytes >= refusal.body_bytes:
        raise ModelContextAdmissionError({"code": "CONTEXT_LIMIT_EXCEEDED", "reason": "no_wire_reduction"})
    check(prepared.admission)
    return replace(prepared, on_admitted=commit)


def _measure(client, messages, options, config, record, purpose):
    def observe(phase, details):
        # The tokenizer is a separate physical request, never a generation.
        record("compress.measure", {"phase": phase, **details})

    prepared = client.prepare_request(
        messages, options=options, observe=observe, margin_tokens=config.margin_tokens,
        input_limit=config.input_limit, output_limit=config.output_limit,
    )
    fields = ("measurement", "exact", "input_upper_bound", "input_tokens", "input_budget",
              "output_tokens_reserved", "effective_context_window", "decision", "code", "reason")
    record("compress.measured", {
        "purpose": purpose, "wire_hash": prepared.wire_hash,
        **{key: prepared.admission.get(key) for key in fields},
    })
    return prepared


def prepare_report(client, messages, options, standard, *, required=False, purpose="report"):
    """Check a complete point before allowing any part of a split report to be sent."""
    config = _options(standard)
    if not config.enabled:
        if not required:
            return None
        # Match mandatory standard admission, even with history compression off.
        config = _options(None).model_copy(update={"margin_tokens": 0})
    if not callable(getattr(client, "prepare_request", None)):
        raise ModelContextAdmissionError({"code": "CONTEXT_MEASUREMENT_UNAVAILABLE"})
    runtime = current_runtime_artifacts()
    record = runtime.record_event if runtime else lambda *a, **kw: None
    prepared = _measure(client, messages, options, config, record, purpose)
    if prepared.admission.get("decision") != "allow":
        raise ModelContextAdmissionError(prepared.admission)
    return prepared


def complete_report(client, messages, options, standard, *, prepared=None):
    """Recheck each actual send, including any correction with its longer history."""
    if prepared is None:
        prepared = prepare_report(client, messages, options, standard)
    if prepared is None:
        return client.complete(messages, options=options)
    with prepared.activate():
        return client.complete(prepared.messages, options=options)


def build_archive(standard, *, invocation_id, scope):
    return ArchiveReader(invocation_id, scope) if _options(standard).enabled else None


def build_compressor(standard, *, registry, scope, remaining=None):
    config = _options(standard)
    if not config.enabled:
        return None
    return Compressor(config, registry=registry, scope=scope, remaining=remaining)


def _unique(pairs):
    value = dict(pairs)
    if len(value) != len(pairs):
        raise ValueError("duplicate summary key")
    return value


class Compressor:
    """One invocation, one view chain. Original loop state always remains authoritative."""

    def __init__(self, config, *, registry, scope, record=None, remaining=None):
        self.config = config
        self.binding = scope_hash(scope)
        self.runtime = current_runtime_artifacts()
        self._record = record or (self.runtime.record_event if self.runtime else lambda *a, **kw: None)
        self.views = Views(self._record)
        reader = registry.get("reader") if "reader" in registry.names else None
        self.archive = getattr(reader, "archive", None)
        if self.archive is not None:
            self.archive.attach(registry, scope)
        self.calls = 0
        self.deferred = None
        self.refused_hash = None
        self._remaining = remaining

    def close(self):
        if self.archive is not None:
            self.archive.revoke()

    def _budgets(self):
        return self.runtime.budget_snapshot() if self.runtime else {}

    def _describe(self, state, source, counts):
        snapshot = {**counts, "seconds_left_at_boundary": self._remaining() if self._remaining else None}
        return context_handoff.describe(state, source, binding=self.binding, counts=snapshot,
                                        refused_hash=self.refused_hash)

    async def _prepare(self, client, messages, options, purpose):
        if not callable(getattr(client, "prepare_request", None)):
            raise ContextBlocked(C.MODEL_CONTEXT_UNAVAILABLE.value)

        return await asyncio.to_thread(
            _measure, client, messages, options, self.config, self._record, purpose,
        )

    async def _summarize(self, client, messages, options, groups):
        """Fit a whole contiguous batch. A rejected selection gets at most one correction."""
        cfg = self.config
        output = min(cfg.summary_tokens, cfg.output_limit or cfg.summary_tokens)
        summary_options = replace(options, tools=(), tool_choice=None, defer_tool_parsing=False,
                                  response_format={"type": "json_object"}, max_tokens=output,
                                  stop=None, extra_body={}, standard_admission=True)
        while groups:
            slots = extract_slots(messages, groups, self.archive)
            if not slots:
                break
            prompt = summary_input(messages, groups, slots)
            if restricted_text(prompt[1].content):
                return {}, [], "restricted_summary_input"
            for attempt in range(2):
                remaining = self._budgets().get("model_calls", {}).get("remaining")
                if self.calls >= cfg.max_summary_calls or (remaining is not None and remaining <= 1):
                    return {}, [], "summary_budget"
                history = ChatHistory()
                with history.activate():
                    prepared = await self._prepare(client, prompt, summary_options, "summary")
                admission = prepared.admission
                if (prepared.has_tools or admission["status"] == "measurement_unavailable"
                        or admission["output_tokens_reserved"] != output):
                    return {}, [], "summary_not_admitted"
                if admission["decision"] != "allow":
                    break
                self.calls += 1
                self._record("compress.summary_started", {"wire_hash": prepared.wire_hash,
                                                           "attempt": attempt + 1, "calls": self.calls})
                try:
                    # Same model observer, price book and global reservation as the owning role.
                    # No recursive projection or tool dispatch is possible on this branch.
                    with history.activate(), prepared.activate():
                        response = await client.acomplete(prepared.messages, options=summary_options)
                except ModelCallBudgetExceeded:
                    raise
                except (ModelClientError, TimeoutError):
                    return {}, [], "summary_call_failed"
                usage = response.usage or {}
                self._record("compress.summary_finished", {
                    "wire_hash": prepared.wire_hash,
                    "usage": {k: usage.get(k) for k in ("prompt_tokens", "completion_tokens", "total_tokens")},
                    "budgets": self._budgets(),
                }, request_id=response.client_call_id or None)
                try:
                    bind_response(history, response)
                except ValueError:
                    return {}, [], "invalid_summary_envelope"
                try:
                    selection = json.loads(response.content, object_pairs_hook=_unique)
                    edits = compile_selection(messages, slots, selection)
                    return edits, groups, "summarized"
                except (AttributeError, TypeError, ValueError):
                    self._record("compress.summary_rejected", {"attempt": attempt + 1})
                    prompt = (*prompt, ChatMessage("user", "上一候选未通过。逐项核对来源、必留条件及下标。"))
            else:
                return {}, [], "summary_invalid"
            groups = groups[:len(groups) // 2]
        return {}, [], "no_admissible_group"

    def _batch(self, messages, groups, admission):
        # Estimate only for selection. Every changed candidate is measured again.
        size = sum(len(m.content) for m in messages if isinstance(m.content, str))
        tokens = admission["input_tokens"]
        needed = size * (tokens - self.config.target * admission["input_budget"]) / max(1, tokens)
        chosen, chars = [], 0
        for group in groups:
            if chosen and chosen[-1].end != group.first:
                break
            chosen.append(group)
            chars += sum(len(messages[i].content) for i in group.positions())
            if chars >= needed:
                break
        return chosen

    async def __call__(self, state, messages, options, client):
        counts = {"turns_used": state.turns_used, "tool_counts": dict(state.tool_counts),
                  "read_chars": state.read_chars}
        try:
            if scope_hash(state.scope) != self.binding:
                raise ContextBlocked("handoff_required")
            if any(r.dispatched and r.observation is None for r in state.records):
                raise ContextBlocked("reconciliation_required")
            return await self._project(state, messages, options, client, counts)
        except (ValueError, TypeError, PermissionError) as exc:
            reason = str(exc) if str(exc) in {
                "protected_projection_exceeds_limit", "protected_batch_exceeds_limit",
                "history_changed_since_commit", "invalid_compression_candidate",
            } else "projection_verification_failed"
            self._record("compress.blocked", {"reason": reason, "parent": self.views.head})
            self._handoff(state, counts, "handoff_required")
        except ContextBlocked as exc:
            self._handoff(state, counts, str(exc))

    def _handoff(self, state, counts, reason):
        # The source loop retains the originals. Point to its authorized task,
        # amendments, observations and receipts without copying private text.
        protected = [
            {"index": i, "role": m.role, "sha256": public_hash(m),
             **({"origin": "runtime_feedback", "user_amendment": False}
                if isinstance(m, RuntimeFeedbackMessage) else {})}
            for i, m in enumerate(state.messages)
            if m.role in {"system", "user"} and not isinstance(m, RuntimeStatusMessage)
        ]
        records = [
            {"record_index": i, "request_id": r.request_id, "call_id_sha256": digest(r.call.id),
             "tool": r.call.name if r.call.name in state.tool_counts else "not_dispatched",
             "status": r.view["status"], "dispatched": r.dispatched,
             "unreconciled": r.dispatched and r.observation is None,
             "projection_sha256": digest(r.view)}
            for i, r in enumerate(state.records)
        ]
        self._record("compress.handoff", {
            "parent": self.views.head, "binding": self.binding, "counts": counts,
            "summary_calls": self.calls, "budgets": self._budgets(), "reason": reason,
            "limits": asdict(state.limits), "task_and_feedback": protected, "observations": records,
            "requires_revalidation": True, "resume_automatically": False,
        }, status="partial")
        raise ContextBlocked(reason)

    async def _project(self, state, source, options, client, counts):
        cfg = self.config
        handoff = self.views.handoff
        messages = self.views.expanded(source)
        groups = closed_groups(messages)
        edits = {}
        for group in groups:
            if group.first >= len(self.views.original):
                edits.update(ingress(messages, group, item_chars=cfg.item_chars, batch_chars=cfg.batch_chars))
        messages = apply_edits(messages, edits)
        if handoff is not None:
            context_handoff.check_live(state, messages, handoff, self.archive)
        current = await self._prepare(client, context_handoff.render(messages, handoff), options, "decision")
        admission = current.admission
        if admission["status"] not in {"admitted", "context_limit"}:
            raise ContextBlocked(C.MODEL_CONTEXT_UNAVAILABLE.value)
        budget = admission["input_budget"]
        if budget <= 0 or (cfg.output_limit and admission["output_tokens_reserved"] > cfg.output_limit):
            raise ContextBlocked(C.MODEL_CONTEXT_LIMIT.value)
        used = admission["input_tokens"]
        decisions = {"ingress": sorted(edits), "before": used, "service_edit": "disabled"}
        archived = []
        if used >= cfg.high_water * budget:
            eligible = [g for g in groups[:-cfg.keep_recent]
                        if g.end <= len(self.views.original) and g.first not in self.views.covered]
            fingerprint = digest([[g.first for g in eligible], used // max(1, budget // 10)])
            if not permits_prefix_rewrite(client.profile):
                decisions["action"] = "preserve_sent_prefix"
            elif not eligible or not self.archive:
                decisions["action"] = "no_authorized_group"
            elif fingerprint == self.deferred:
                decisions["action"] = "defer_unchanged"
            else:
                while eligible:
                    batch = self._batch(messages, eligible, current.admission)
                    proposal, covered, action = await self._summarize(client, messages, options, batch)
                    decisions["action"] = action
                    if not proposal:
                        if action == "no_admissible_group":
                            eligible = eligible[len(batch):]
                            continue
                        break
                    changed = apply_edits(messages, proposal)
                    candidate = await self._prepare(
                        client, context_handoff.render(changed, handoff), options, "candidate",
                    )
                    after = candidate.admission
                    eligible = eligible[len(covered):]
                    if (after["status"] not in {"admitted", "context_limit"}
                            or after["input_tokens"] >= current.admission["input_tokens"]):
                        decisions["action"] = "no_gain"
                        continue
                    # Keep tentative batches together until the complete view passes.
                    current, messages = candidate, changed
                    archived.extend(covered)
                    edits.update(proposal)
                    if after["decision"] == "allow" and after["input_tokens"] <= cfg.target * after["input_budget"]:
                        break
                if not archived:
                    self.deferred = fingerprint
        counts.update(summary_calls=self.calls, budgets=self._budgets())
        # Start a new public Chat input only after local projection fails the
        # hard size check. Keep all authoritative loop state and deployment
        # bindings. Never send an oversized request to obtain a handoff.
        check = current.admission
        if (check["status"] == "context_limit" and check["decision"] == "reject"
                and check["input_tokens"] > check["input_budget"] > 0
                and (not cfg.output_limit or check["output_tokens_reserved"] <= cfg.output_limit)
                and permits_prefix_rewrite(client.profile)):
            next_handoff = self._describe(state, source, counts)
            if next_handoff is not None and (handoff is None or next_handoff["end"] > handoff["end"]):
                context_handoff.check_live(state, messages, next_handoff, self.archive)
                candidate = await self._prepare(
                    client, context_handoff.render(messages, next_handoff), options, "handoff",
                )
                if candidate.admission.get("status") not in {"admitted", "context_limit"}:
                    raise ContextBlocked(C.MODEL_CONTEXT_UNAVAILABLE.value)
                decisions["handoff"] = {"end": next_handoff["end"], "before": check["input_tokens"],
                                        "after": candidate.admission.get("input_tokens")}
                if candidate.admission["decision"] == "allow":
                    current, handoff = candidate, next_handoff
        if current.admission["decision"] != "allow":
            self._record("compress.blocked", decisions)
            raise ContextBlocked(C.MODEL_CONTEXT_LIMIT.value)
        return self._pending(state, source, client, messages, current, handoff, counts, decisions, edits, archived)

    async def rebuild_refused(self, state, client, options, previous, refusal):
        """A confirmed refusal consumed a turn. Never retry an ambiguous failure."""
        source = state.messages
        counts = {"turns_used": state.turns_used, "tool_counts": dict(state.tool_counts),
                  "read_chars": state.read_chars, "summary_calls": self.calls, "budgets": self._budgets()}
        reason = C.MODEL_CONTEXT_LIMIT.value
        try:
            if (self.refused_hash is not None or not permits_prefix_rewrite(client.profile)
                    or scope_hash(state.scope) != self.binding or not self.views.head
                    or previous.wire_hash != refusal.wire_hash or previous.messages != self.views.project(source)):
                raise ContextBlocked(reason)
            self.refused_hash = refusal.wire_hash
            messages = self.views.expanded(source)
            handoff = self._describe(state, source, counts)
            if handoff is None or (self.views.handoff and handoff["end"] <= self.views.handoff["end"]):
                raise ContextBlocked(reason)
            context_handoff.check_live(state, messages, handoff, self.archive)
            fresh = await self._prepare(client, context_handoff.render(messages, handoff), options, "provider_handoff")
            if fresh.admission.get("status") not in {"admitted", "context_limit"}:
                raise ContextBlocked(C.MODEL_CONTEXT_UNAVAILABLE.value)
            if fresh.admission.get("decision") != "allow":
                raise ContextBlocked(reason)
            decisions = {"action": "provider_handoff", "refused_sha256": refusal.wire_hash,
                         "before": refusal.input_tokens, "http_status": refusal.status}
            pending = self._pending(state, source, client, messages, fresh, handoff, counts, decisions, {}, [])
            return smaller_after_refusal(pending, refusal)
        except ContextBlocked as exc:
            self._handoff(state, counts, str(exc))
        except PermissionError:
            self._handoff(state, counts, C.READER_VERIFICATION_FAILED.value)
        except ModelContextAdmissionError:
            self._handoff(state, counts, reason)
        except (ValueError, TypeError):
            self._handoff(state, counts, "handoff_required")

    def _pending(self, state, source, client, messages, current, handoff, counts, decisions, edits, archived):
        parent = self.views.head

        def commit(admission):
            # A changed window, continuation refusal, cancelled turn or run-level
            # budget rejection before final admission must leave the prior view live.
            if self.views.head != parent:
                raise ContextBlocked("projection_parent_changed")
            if handoff is not None:
                if not permits_prefix_rewrite(client.profile) or scope_hash(state.scope) != self.binding:
                    raise ContextBlocked("handoff_required")
                context_handoff.check_live(state, messages, handoff, self.archive)
            final = replace(current, admission=admission)
            decisions["target_met"] = admission["input_tokens"] <= self.config.target * admission["input_budget"]
            self.views.commit(source=source, prepared=final, edits=edits, groups=archived,
                              counts=counts, decisions=decisions, handoff=handoff)

        return replace(current, on_admitted=commit)
