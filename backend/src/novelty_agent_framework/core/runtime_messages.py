"""Runtime context is public. Its user wire role conveys no user authority."""
from __future__ import annotations

from dataclasses import dataclass
import json
from typing import Literal

from backend.env.model_client import ChatMessage


@dataclass(frozen=True)
class RuntimeFeedbackMessage(ChatMessage):
    """Preserve verifier provenance through projection without trusting lookalike user text."""

    runtime_feedback: Literal[True] = True

    def __post_init__(self):
        if (self.runtime_feedback is not True or self.role != "user" or self.tool_calls
                or self.tool_call_id is not None or self.native_ref is not None
                or not isinstance(self.content, str) or not self.content.strip()):
            raise ValueError("invalid runtime feedback message")


@dataclass(frozen=True)
class RuntimeStatusMessage(ChatMessage):
    # Include provenance in internal hashes. The wire adapter sends only public
    # Chat fields. A user's lookalike JSON must remain an ordinary amendment.
    runtime_status: Literal[True] = True


def _content(snapshot: dict) -> str:
    return json.dumps({
        "source": "agent_status", "origin": "runtime", "user_amendment": False,
        "grants_authority": False, "agent_status": snapshot,
    }, ensure_ascii=False, sort_keys=True, allow_nan=False, separators=(",", ":"))


def status_message(snapshot: dict) -> RuntimeStatusMessage:
    message = RuntimeStatusMessage(role="user", content=_content(snapshot))
    status_snapshot(message)
    return message


def status_snapshot(message: ChatMessage) -> dict | None:
    if not isinstance(message, RuntimeStatusMessage):
        return None
    if (message.runtime_status is not True or message.role != "user" or message.tool_calls
            or message.tool_call_id is not None or message.native_ref is not None
            or not isinstance(message.content, str)):
        raise ValueError("invalid runtime status message")
    data = json.loads(message.content)
    snapshot = data.get("agent_status") if isinstance(data, dict) else None
    if (not isinstance(snapshot, dict) or snapshot.get("origin") != "runtime"
            or type(snapshot.get("seq")) is not int or snapshot["seq"] < 1
            or message.content != _content(snapshot)):
        raise ValueError("invalid runtime status envelope")
    return snapshot
