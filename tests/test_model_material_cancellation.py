"""Check the actual HTTP boundary while an owner is being cancelled."""

import asyncio
from dataclasses import replace
import json
import threading

import pytest

from backend.env import (
    ChatMessage, ContextAdmissionConfig, ModelCallOptions, ModelContextAdmissionError, OpenAICompatibleChatClient,
)
from backend.env import reset_model_call_observer, set_model_call_observer
from backend.env.context_admission import ContextRecordingError
from backend.env.dispatch_limits import DispatchStopped, guard_materials
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.standard_loop import Completion, LoopLimits, Permit, Verified, run_standard
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.tools.researcher_registry import ResearcherToolRegistry
from standard_chat_fixture import with_chat
from test_context_admission import Response, exact, profile, saved, schema
from test_standard_loop import Tool, call, reply


TASK = (ChatMessage("user", "Synthetic material"),)


class Pause:
    """Let the owner finish cancellation before releasing the inherited worker."""

    def __init__(self):
        self.entered = threading.Event()
        self.release = threading.Event()
        self.worker = None

    def block(self):
        self.worker = threading.current_thread()
        self.entered.set()
        assert self.release.wait(10)

    async def cancel(self, operation):
        task = asyncio.create_task(operation)
        try:
            assert await asyncio.to_thread(self.entered.wait, 5)
            task.cancel()
            return await task
        finally:
            self.release.set()

    def join(self):
        # asyncio.run drains its executor. The direct Chat client also uses a
        # dedicated thread. Wait for both before inspecting the request list.
        self.worker.join(timeout=5)
        assert not self.worker.is_alive()


def _run(client, reader, *, compression=False, revalidate=None):
    return run_standard(
        client=client, registry=ResearcherToolRegistry([reader]), scope={"point": "A"}, messages=TASK,
        limits=LoopLimits(max_turns=2, max_tool_calls=2), options=ModelCallOptions(max_tokens=20),
        authorize=lambda *a: Permit(), verify_result=lambda *a: Verified(),
        verify_completion=lambda state, draft: Completion(draft), revalidate_history=revalidate,
        standard={"compression": {"enabled": compression, "margin_tokens": 0}},
    )


@pytest.mark.parametrize("owner", ["compressed", "plain", "direct"])
@pytest.mark.parametrize("cancel", [True, False])
def test_owner_controls_later_tokenizer_and_chat_requests(monkeypatch, owner, cancel):
    pause = Pause()
    sent = []

    def transport(request, **kwargs):
        endpoint = request.full_url.rsplit("/", 1)[-1]
        sent.append(endpoint)
        if endpoint == "openapi.json":
            if cancel:
                pause.block()
            return Response(schema())
        if endpoint == "tokenize":
            assert json.loads(request.data)["messages"][0]["content"] == TASK[0].content
            return Response({"count": 20, "max_model_len": 100, "tokens": [1] * 20})
        assert endpoint == "completions"
        return Response({**reply(text='{"answer":1}').raw, "model": json.loads(request.data)["model"]})

    monkeypatch.setattr("urllib.request.urlopen", transport)
    config = ContextAdmissionConfig(mode="enforce", counter="vllm")
    client = OpenAICompatibleChatClient(with_chat(profile(config)))
    if owner == "direct":
        operation = client.acomplete(TASK, options=ModelCallOptions(max_tokens=20))
    else:
        operation = _run(client, Tool(), compression=owner == "compressed")

    if not cancel:
        result = asyncio.run(operation)
        if owner != "direct":
            assert result.status == "completed", result.reason
        assert sent == ["openapi.json", "tokenize"] * (2 if owner == "compressed" else 1) + ["completions"]
        return

    events = []
    token = set_model_call_observer(events.append)
    try:
        if owner == "direct":
            with pytest.raises(asyncio.CancelledError):
                asyncio.run(pause.cancel(operation))
        else:
            result = asyncio.run(pause.cancel(operation))
            assert result.reason == "cancelled"
        pause.join()
    finally:
        reset_model_call_observer(token)
    assert sent == ["openapi.json"]
    # Compression preflight has its own observer, before any model call starts.
    observed = [e.details["kind"] for e in events if e.phase == "CONTEXT_MEASUREMENT_REQUEST"]
    assert observed == ([] if owner == "compressed" else ["schema"])


@pytest.mark.parametrize("outcome", ["revoked", "cancelled", "observer_failed", "transport_failed", "legacy"])
def test_measurement_accounting_matches_the_transport_boundary(monkeypatch, tmp_path, outcome):
    config = RuntimeDebugConfig(output_root=tmp_path / "runs", archive_root=tmp_path / "archive",
                                trajectory="approved")
    manager = RuntimeArtifactManager("paper", config=config)
    record = manager.record_model_call
    pause = Pause()
    revoked = threading.Event()
    sent = []

    def observe(event):
        if outcome == "legacy":
            event = replace(event, details={k: v for k, v in event.details.items() if k != "measurement_id"})
        record(event)
        if event.phase == "CONTEXT_MEASUREMENT_REQUEST" and event.details["kind"] == "tokenize":
            if outcome == "revoked":
                revoked.set()
            elif outcome == "cancelled":
                pause.block()
            elif outcome == "observer_failed":
                raise OSError("observer stopped after recording intent")

    def live():
        if revoked.is_set():
            raise DispatchStopped("withdrawn")

    def transport(request, **kwargs):
        sent.append(request.full_url.rsplit("/", 1)[-1])
        if sent[-1] == "openapi.json":
            return Response(schema())
        raise TimeoutError("tokenizer unavailable")

    monkeypatch.setattr("urllib.request.urlopen", transport)
    monkeypatch.setattr(manager, "record_model_call", observe)
    client = OpenAICompatibleChatClient(profile(ContextAdmissionConfig(mode="enforce", counter="vllm")))

    async def finish_before_worker_returns():
        try:
            await client.acomplete(TASK)
        finally:
            # The caller cannot tell whether the second request left the worker.
            # Its late non-dispatch marker must reconcile even a finished summary.
            manager.finish_run("FAILED")

    with manager, guard_materials(live):
        if outcome == "cancelled":
            with pytest.raises(asyncio.CancelledError):
                asyncio.run(pause.cancel(finish_before_worker_returns()))
            pause.join()
        else:
            error = {"revoked": DispatchStopped, "observer_failed": ContextRecordingError}.get(
                outcome, ModelContextAdmissionError)
            with pytest.raises(error):
                client.complete(TASK)
            manager.finish_run("FAILED")
    dispatched = outcome in {"transport_failed", "legacy"}
    assert sent == (["openapi.json", "tokenize"] if dispatched else ["openapi.json"])
    call_record = saved(manager)
    assert call_record["context_measurement_requests"] == len(sent)
    assert call_record["chat_transport_invoked"] is False
    summary = json.loads((manager.run_dir / "summary.json").read_text())
    assert summary["llm_usage"]["totals"]["context_measurement_requests"] == len(sent)
    events = replay(manager.run_dir, run_id=manager.run_id, paper_id="paper")
    unsent = [e["payload"] for e in events if e["kind"] == "model.context_measurement_not_dispatched"]
    if dispatched:
        assert not unsent
    else:
        intent, = [item for item in call_record["timeline"]
                   if item["phase"] == "CONTEXT_MEASUREMENT_REQUEST" and item["kind"] == "tokenize"]
        assert [item["measurement_id"] for item in unsent] == [intent["measurement_id"]]


def test_cancel_during_post_response_check_closes_every_known_call(monkeypatch):
    pause = Pause()
    returned = threading.Event()
    reader = Tool()

    def transport(request, **kwargs):
        returned.set()
        return Response({**reply(call("a"), call("b")).raw, "model": json.loads(request.data)["model"]})

    def revalidate(state):
        if returned.is_set():
            pause.block()

    monkeypatch.setattr("urllib.request.urlopen", transport)
    client = OpenAICompatibleChatClient(with_chat(profile()), token_counter=exact(20))
    events = []
    token = set_model_call_observer(events.append)
    try:
        result = asyncio.run(pause.cancel(_run(client, reader, revalidate=revalidate)))
    finally:
        reset_model_call_observer(token)
    pause.join()
    request_id, = [event.call_id for event in events if event.phase == "COMPLETE"]
    assert result.reason == "cancelled" and result.state.turns_used == 1
    assert not reader.seen and result.state.tool_calls_used == 0
    assert [row.call.id for row in result.state.records] == ["a", "b"]
    for row in result.state.records:
        assert row.request_id == request_id and not row.dispatched
        assert row.view["status"] == "denied" and row.view["error"]["code"] == "cancelled"
    assert [m.tool_call_id for m in result.state.messages if m.role == "tool"] == ["a", "b"]
