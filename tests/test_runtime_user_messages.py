"""Keep runtime provenance distinct even though both forms use the Chat user role."""
from dataclasses import replace

import pytest

from backend.env import ChatMessage
from novelty_agent_framework.core.context_projection_standard import public_hash
from novelty_agent_framework.core.runtime_messages import (
    RuntimeFeedbackMessage, RuntimeStatusMessage, status_message, status_snapshot,
)
from novelty_agent_framework.core.standard_compression import Compressor
from novelty_agent_framework.core.standard_loop import ContextBlocked
from novelty_agent_framework.core.standard_status import StatusBar
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from test_standard_loop import Client, DONE, Tool, call, reply, run


TASK = (ChatMessage("system", "fixed"), ChatMessage("user", "<task_context>U</task_context>"))
STATUS = status_message({"origin": "runtime", "seq": 1})


def test_identical_user_text_is_an_amendment_and_hashes_separately():
    human = ChatMessage("user", STATUS.content)
    assert status_snapshot(human) is None
    assert status_snapshot(STATUS) == {"origin": "runtime", "seq": 1}
    assert public_hash(human) != public_hash(STATUS)
    client = Client(DONE)
    assert run(client, Tool(), messages=TASK, user_followup=lambda _: human).status == "completed"
    assert client.sent[0][0][-1] == human


@pytest.mark.parametrize("bad", [
    replace(STATUS, role="system"), replace(STATUS, runtime_status=False),
    replace(STATUS, tool_call_id="a"), replace(STATUS, content="[]"),
    replace(STATUS, content=STATUS.content.replace('"seq":1', '"seq":true')),
    replace(STATUS, content=STATUS.content.replace('"seq":1', '"seq":0')),
    replace(STATUS, content=STATUS.content.replace('"grants_authority":false', '"grants_authority":true')),
    replace(STATUS, content=STATUS.content.replace('"seq":1', '"seq":1,"seq":1')),
])
def test_only_canonical_runtime_status_is_accepted(bad):
    with pytest.raises(ValueError):
        status_snapshot(bad)


@pytest.mark.parametrize("message,reason", [
    (STATUS, "invalid_runtime_status"), (RuntimeFeedbackMessage("user", "{}"), "invalid_runtime_feedback"),
])
def test_neither_task_nor_amendment_can_inject_typed_runtime_messages(message, reason):
    client = Client()
    assert run(client, Tool(), messages=(*TASK, message)).reason == reason
    assert run(client, Tool(), messages=TASK, user_followup=lambda _: message).reason == "invalid_user_followup"
    assert not client.sent


@pytest.mark.parametrize("stage", ["next", "send"])
@pytest.mark.parametrize("change,reason", [
    ("system", "late_system_unsupported"), ("inside", "unpaired_history"),
    ("invent", "invalid_runtime_status"),
])
def test_custom_projection_cannot_relabel_or_split_a_native_batch(stage, change, reason):
    def modify(messages):
        if len(messages) == len(TASK):
            return messages
        if change == "system":
            return (*messages, TASK[0])
        if change == "inside":
            return (*messages[:-1], STATUS, messages[-1])
        return (*messages, STATUS)

    async def project(state, messages, options, client):
        return modify(messages)

    hook = {"prepare_next": lambda s: modify(s.messages)} if stage == "next" else {"prepare_request": project}
    client = Client(reply(call("a"), call("b")))
    result = run(client, Tool(), messages=TASK, **hook)
    assert result.reason == reason
    assert len(client.sent) == result.state.turns_used == 1


@pytest.mark.parametrize("stage", ["next", "send"])
@pytest.mark.parametrize("drop", [False, True])
def test_projection_cannot_replace_or_detach_the_status_of_a_retained_earlier_tool(stage, drop):
    def modify(state, messages):
        if state.turns_used < 2:
            return messages
        i = next(i for i, m in enumerate(messages) if isinstance(m, RuntimeStatusMessage))
        return (*messages[:i], *(() if drop else (STATUS,)), *messages[i + 1:])

    async def project(state, messages, options, client):
        return modify(state, messages)

    hook = {"prepare_next": lambda s: modify(s, s.messages)} if stage == "next" else {"prepare_request": project}
    client = Client(reply(call("a")), reply(call("b")))
    status = StatusBar("append", objective_ref="U", invocation_id="i")
    result = run(client, Tool(), messages=TASK, status=status, **hook)
    assert result.reason == "invalid_runtime_status"
    assert len(client.sent) == result.state.turns_used == 2


def test_manual_handoff_separates_correction_from_human_lookalike_and_omits_status():
    client = Client(reply(call("a")), reply(text="bad"), DONE)
    result = run(client, Tool(), messages=TASK, status=StatusBar("append", objective_ref="U", invocation_id="i"))
    assert result.status == "completed"
    state = result.state
    feedback, = [m for m in state.messages if isinstance(m, RuntimeFeedbackMessage)]
    human = ChatMessage("user", feedback.content)
    state = replace(state, messages=(*state.messages, human))
    events = []
    compressor = Compressor(None, registry=ResearcherToolRegistry([]), scope=state.scope,
                            record=lambda name, data, **kw: events.append((name, data)))
    with pytest.raises(ContextBlocked):
        compressor._handoff(state, {}, "handoff_required")
    name, event = events[-1]
    assert name == "compress.handoff"
    protected = event["task_and_feedback"]
    assert [p["sha256"] for p in protected] == [
        public_hash(m) for m in state.messages
        if m.role in {"system", "user"} and not isinstance(m, RuntimeStatusMessage)
    ]
    assert protected[-2]["origin"] == "runtime_feedback" and not protected[-2]["user_amendment"]
    assert "origin" not in protected[-1] and protected[-1]["sha256"] != protected[-2]["sha256"]
