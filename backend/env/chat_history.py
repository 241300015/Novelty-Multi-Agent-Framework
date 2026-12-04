"""Bind assistant history to the deployment and the exact request that produced it.

The Chat transport accepts only public messages. Protected block codecs are
exercised with synthetic fixtures, entirely in memory, until a deployment and
its retention policy have both been verified.
"""

from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
import hashlib
import json
import time
from uuid import uuid4


class HandoffRequired(RuntimeError):
    """Only fixed reason codes may leave the continuation boundary."""


_active: ContextVar[ChatHistory | None] = ContextVar("chat_history", default=None)


def has_active_history() -> bool:
    return _active.get() is not None


def _bytes(value):
    return json.dumps(value, ensure_ascii=False, allow_nan=False, separators=(",", ":")).encode()


def _digest(value):
    return hashlib.sha256(_bytes(value)).hexdigest()


def _require(ok, code):
    if not ok:
        raise HandoffRequired(code)


def _has_protected(value):
    if isinstance(value, list):
        return any(_has_protected(item) for item in value)
    if isinstance(value, dict):
        protected = {"signature", "thought_signature", "thoughtSignature", "reasoning_details",
                     "encrypted_content", "redacted_thinking"}
        return any((key in protected and item is not None) or _has_protected(item)
                   for key, item in value.items())
    return False


def _public(native):
    """Compare visible fields with the separately decoded action without rewriting arguments."""
    message = {"role": native.get("role", "assistant"), "content": native.get("content")}
    if native.get("tool_calls"):
        message["tool_calls"] = [
            {"id": c["id"], "type": c["type"], "function": {
                "name": c["function"]["name"], "arguments": c["function"]["arguments"],
            }} for c in native["tool_calls"]
        ]
    return message


def _protected(native, rule):
    # Only protocol fields can become history. Preserve their received order
    # and the opaque bytes represented by each string, including signatures.
    if rule == "reasoning_content":
        text = native.get("reasoning_content")
        _require(isinstance(text, str) and text.strip(), "missing_continuation")
    elif rule == "signed":
        blocks = native.get("reasoning_details")
        _require(isinstance(blocks, list) and blocks and all(
            isinstance(b, dict) and set(b) <= {"type", "data", "id", "signature"}
            and isinstance(b.get("data"), str) and b["data"]
            and isinstance(b.get("signature"), str) and b["signature"].strip()
            for b in blocks
        ), "missing_signature")
    fields = {"role", "content", "tool_calls", "reasoning_details" if rule == "signed" else rule}
    message = {k: v for k, v in native.items() if k in fields}
    if message.get("tool_calls"):
        calls = []
        for call in message["tool_calls"]:
            item = {k: v for k, v in call.items() if k in {"id", "index", "type", "function", "signature"}}
            item["function"] = {k: v for k, v in item["function"].items() if k in {"name", "arguments"}}
            calls.append(item)
        message["tool_calls"] = calls
    return _bytes(message)


class ChatHistory:
    """One invocation's memory-only bindings. Messages carry random references."""

    def __init__(self, rule="public", *, prefix_bound=False, until_user=False, expires_at=None,
                 status_mode="off"):
        if rule not in {"public", "reasoning_content", "signed"}:
            raise ValueError("unknown history rule")
        self.rule = rule
        self.prefix_bound = prefix_bound or rule == "signed"
        self.until_user = until_user
        self.expires_at = expires_at
        self.status_mode = status_mode
        # A projection can remove the preceding assistant. Retain the protocol
        # requirement without treating runtime feedback as a task amendment.
        self.user_followup_required = False
        self._identity = self._pending = self._revision = None
        self._bindings = {}
        self._required = []
        self._revoked = False
        self._wire = False
        self._expected_model = None
        self._multi_call = None
        self._restored = False

    def __getstate__(self):
        raise TypeError("continuation state is memory-only")

    def revoke(self):
        self._bindings.clear()
        self._required.clear()
        self._revoked = True

    def public_binding(self):
        """Return non-reversible compatibility checks for a closed public group."""
        _require(self.rule == "public" and not self.prefix_bound and self._pending is None,
                 "history_not_portable")
        return (self._identity, self._revision) if self._wire else None

    def restore_public(self, messages, binding):
        """Give verified public messages fresh local IDs. Never reconstruct private blocks."""
        from dataclasses import replace
        from .model_client import _serialize_message

        _require(self.rule == "public" and not self._bindings, "history_not_portable")
        self._restored = True
        if binding is not None:
            self._identity, self._revision = binding
        restored = []
        # A portable public checkpoint can be replayed byte-for-byte even if
        # changing its prefix was never tested. Keep the last complete prefix.
        prefix = []
        last = max((i for i, m in enumerate(messages) if m.role == "assistant"), default=-1)
        for i, message in enumerate(messages):
            visible = _serialize_message(message)
            if message.role == "assistant":
                ref = uuid4().hex
                self._bindings[ref] = (_digest(visible), _digest(prefix) if i == last else None, None)
                message = replace(message, native_ref=ref)
            prefix.append(visible)
            restored.append(message)
        return tuple(restored)

    def _check(self):
        if self.expires_at is not None and time.time() >= self.expires_at:
            self.revoke()
            raise HandoffRequired("history_expired")
        _require(not self._revoked, "history_revoked")

    @contextmanager
    def activate(self):
        # Protected fixtures never enter observers, budget snapshots or the wire.
        _require(self.rule == "public", "unverified_history_rule")
        token = _active.set(self)
        try:
            yield
        finally:
            _active.reset(token)

    def encode(self, deployment, payload, refs, *, preview=False, append_only=False):
        """Validate the final projected sequence and bind the next response to it."""
        self._check()
        options = {k: v for k, v in payload.items() if k != "messages"}
        identity = _digest([deployment, options])
        _require(self._identity in (None, identity), "deployment_or_options_changed")
        messages = payload["messages"]
        _require(len(refs) == len(messages), "invalid_history_refs")
        _require(not any(m["role"] == "system" for m in messages[1:]), "late_system_unsupported")
        boundary = max((i for i, m in enumerate(messages) if m["role"] == "user"), default=-1)
        ordered = [r for r in refs if r is not None]
        _require(len(ordered) == len(set(ordered)), "duplicate_history_ref")
        _require([r for r in ordered if r in self._required] == self._required, "protected_history_removed")
        if append_only:
            # The most recent assistant was bound to all preceding wire messages.
            # Requiring every reference also prevents removing that anchor.
            _require(ordered == list(self._bindings), "protected_history_removed")
        kept = set(ordered)
        _require([r for r in self._bindings if r in kept] == ordered, "history_order_changed")
        result, release = [], []
        for i, (message, ref) in enumerate(zip(messages, refs)):
            if message["role"] != "assistant":
                _require(ref is None, "misplaced_history_ref")
                result.append(message)
                continue
            _require(ref in self._bindings, "missing_history_ref")
            public, prefix, body = self._bindings[ref]
            _require(_digest(message) == public, "assistant_changed")
            if append_only and ref == ordered[-1]:
                _require(_digest(result) == prefix, "bound_prefix_changed")
            if self.until_user and i < boundary:
                release.append(ref)
                body = None
            elif self.prefix_bound:
                _require(_digest(result) == prefix, "bound_prefix_changed")
            result.append(json.loads(body) if body is not None else message)
        if preview:
            return {**payload, "messages": result}
        for ref in release:
            public, prefix, _ = self._bindings[ref]
            self._bindings[ref] = (public, prefix, None)
        self._required = [ref for ref in self._required if ref not in release]
        self._identity = identity
        self._pending = _digest(result)
        return {**payload, "messages": result}

    def bind(self, native, visible, *, revision=None):
        """Store an immutable protocol snapshot, returning only its reference."""
        self._check()
        _require(self._pending is not None, "missing_request_binding")
        revision = _digest(revision)
        if self._bindings:
            _require(self._revision == revision, "response_revision_changed")
        try:
            _require(_public(native) == visible, "assistant_changed")
            if self.rule == "public":
                _require(not _has_protected(native), "unsupported_protected_state")
                body = None
            else:
                body = _protected(native, self.rule)
        except (KeyError, TypeError, ValueError):
            raise HandoffRequired("invalid_native_state") from None
        ref = uuid4().hex
        self._bindings[ref] = (_digest(visible), self._pending, body)
        if self.prefix_bound or body is not None:
            self._required.append(ref)
        self._revision, self._pending = revision, None
        return ref

    def bind_response(self, response, assistant):
        if not self._wire:
            _require(not self._restored or self._identity is None, "detached_history")
            return assistant  # A scripted ModelClient has no wire deployment.
        from dataclasses import replace
        from .model_client import _serialize_message

        model = response.raw.get("model")
        _require(model == self._expected_model, "response_model_changed")
        if len(assistant.tool_calls) > 1:
            _require(self._multi_call is True, "multi_call_unverified")
        revision = (model, response.raw.get("system_fingerprint"))
        ref = self.bind(response.native_message, _serialize_message(assistant), revision=revision)
        return replace(assistant, native_ref=ref)


def check_request(profile, messages, payload):
    """Called after native option translation and before reservation or network I/O."""
    _check_request(profile, messages, payload, preview=False)


def preview_request(profile, messages, payload):
    """Apply identical checks before remote counting, without binding an unsent view."""
    _check_request(profile, messages, payload, preview=True)


def _deployment_evidence(profile):
    # Direct ModelProfile constructors can bypass configuration preflight.
    # Apply the same schema here, only for the standard Chat transport.
    from novelty_agent_framework.config.schemas import ChatEvidence

    try:
        chat = ChatEvidence.model_validate(profile.chat)
    except ValueError:
        raise HandoffRequired("chat_evidence_unknown") from None
    _require((chat.provider, chat.endpoint.rstrip("/"), chat.model)
             == (profile.provider, profile.base_url.rstrip("/"), profile.model), "deployment_changed")
    return chat


def permits_prefix_rewrite(profile):
    """Check the specific deployment before sending old material to a summarizer."""
    try:
        return _deployment_evidence(profile).allows_prefix_rewrite
    except HandoffRequired:
        return False


def _check_request(profile, messages, payload, *, preview):
    history = _active.get()
    refs = [getattr(m, "native_ref", None) for m in messages]
    if history is None:
        _require(not any(refs), "detached_history")
        return
    _require(not history._restored or history._identity is not None, "unbound_restored_history")
    chat = _deployment_evidence(profile)
    _require(payload.get("model") == profile.model, "deployment_changed")
    template = payload.get("chat_template_kwargs", {})
    _require(payload.get("reasoning_effort") in (None, "none")
             and payload.get("enable_thinking", False) is False
             and isinstance(template, dict) and template.get("enable_thinking", False) is False
             and payload.get("thinking") in (None, {"type": "disabled"})
             and all(options.get(key) is None for options in (payload, template)
                     for key in ("thinking_budget", "reasoning_budget_tokens")),
             "unverified_thinking_options")
    if history.status_mode != "off":
        _require(chat.allows_status(history.status_mode), "status_placement_unverified")
    if chat.user_followup is not True:
        roles = [m["role"] for m in payload["messages"] if m["role"] != "system"]
        _require(not history.user_followup_required and "user" not in roles[1:],
                 "user_boundary_unverified")
    identity = [profile.provider, profile.base_url, profile.model, chat.model_dump()]
    history.encode(identity, payload, refs, preview=preview, append_only=not chat.allows_prefix_rewrite)
    if preview:
        return
    # Known prefix-bound deployments cannot be exported. Unknown deployments
    # permit only unchanged public continuation, enforced above on every request.
    history.prefix_bound = chat.prefix_bound is True
    history._wire = True
    history._expected_model = chat.revision or profile.model
    history._multi_call = chat.multi_call


def check_switch():
    if _active.get() is not None:
        raise HandoffRequired("deployment_changed")
