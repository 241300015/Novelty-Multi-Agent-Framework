"""Real serialization/guard plus deterministic sessions; no network or fake quality claims."""
import asyncio
import dataclasses
import json
from pathlib import Path

import pytest

from backend.env import ChatMessage, ModelCallOptions, ModelProfile, ModelResponse, ModelToolCall, ToolDefinition
from backend.env.context_admission import ContextAdmissionConfig, ContextTokenMeasurement
from backend.env.model_client import OpenAICompatibleChatClient, ModelContextAdmissionError
from novelty_agent_framework.agents.context_compressor import ContextCompressorAgent
from novelty_agent_framework.core.context_session import (
    ContextFrame, ContextSession, ContextSource, ContextStopped, constrained, digest,
    jsonable, validate_transactions,
)
from novelty_agent_framework.schemas.context_memory import ContextCompressionPolicy
from novelty_agent_framework.schemas.context_memory import ContinuationMemory


class Client(OpenAICompatibleChatClient):
    """Fixture counter exercises the production serializer, not real tokenization."""
    def __init__(self, responses=(), window=100000):
        super().__init__(ModelProfile(alias="fixture", model="fixture", context_window=window,
            context_admission=ContextAdmissionConfig(mode="enforce")),
            token_counter=lambda payload: ContextTokenMeasurement(
                len(json.dumps(payload, ensure_ascii=False)) // 4, "test_fixture", server_context_window=window))
        self.responses = list(responses)
        self.sent = []

    def _complete(self, messages, *, options=None):
        self.sent.append((messages, options))
        value = self.responses.pop(0)
        if isinstance(value, Exception):
            raise value
        if callable(value):
            value = value(messages)
        response = value if isinstance(value, ModelResponse) else ModelResponse(content=value)
        return dataclasses.replace(response, usage={
            "prompt_tokens": self.measure_request(messages, options=options)["input_tokens"],
            "completion_tokens": 10})

    async def acomplete(self, messages, *, options=None):
        # Production serializer + final constraint, without starting a test thread.
        return self.complete(messages, options=options)

    async def ameasure_request(self, messages, *, options=None):
        return self.measure_request(messages, options=options)


def memory(ref="r0", quote="original fact", **updates):
    return {"source_notes": {ref: {"kind": "fact", "text": "原文支持的事实", "citations": [
        {"source_ref": ref, "quote": quote}]}}, "findings": [{"kind": "fact", "text": "有来源支持的事实", "citations": [
        {"source_ref": ref, "quote": quote}]}], "unresolved": [
        {"kind": "unknown", "text": "实验细节未确认", "citations": []}],
        "contradictions": [], "unprocessed": ["最新正文尚待主 Agent 处理"],
        "next_information": ["检查未读范围"], **updates}


def pair(key, text):
    return (ChatMessage(role="assistant", tool_calls=(ModelToolCall(key, "reader", {}),)),
            ChatMessage(role="tool", tool_call_id=key, content=text))


def frame(extra=False, task="T1"):
    history = pair("c0", "original fact")
    sources = {"r0": ContextSource({"read_id": "read0", "work_id": task,
        "artifact_id": "art0", "char_start": 0, "char_end": 13, "has_more": True}, "original fact", 2)}
    if extra:
        history += pair("c1", "UNPROCESSED BODY")
        sources["r1"] = ContextSource({"read_id": "read1", "work_id": task,
            "artifact_id": "art0", "char_start": 13, "char_end": 29, "has_more": True}, "UNPROCESSED BODY", 4)
    return ContextFrame((ChatMessage(role="system", content="fixed rules"),
        ChatMessage(role="user", content=task)), history,
        (ChatMessage(role="user", content="CURRENT MENU"),), {"task": task, "remaining_reads": 3},
        sources, {"original_trace": jsonable(history)})


def session(tmp_path, payload=None, **policy):
    compressor = ContextCompressorAgent(Client([json.dumps(payload or memory())]),
        options=ModelCallOptions(max_tokens=4096))
    return ContextSession(scope={"task": "T1", "invocation": "i1"}, directory=tmp_path / "session",
        policy=ContextCompressionPolicy(mode="manual", manual_turns=[2], target_memory_tokens=6000,
                                        **policy), compressor=compressor)


def test_processed_boundary_preserves_latest_body_and_original_trace(tmp_path):
    async def run():
        s = session(tmp_path)
        c = Client(["first", "second"])
        f = frame(True)
        original = digest(f)
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=4096), turn=1)
        await s.complete(c, f, options=ModelCallOptions(max_tokens=4096), turn=2)
        assert digest(f) == original
        assert s.compactions == 1 and s.cutoff == 2 and s.processed_end == 4
        compressor_input = s.compressor.model_client.sent[0][0][1].content
        assert "UNPROCESSED BODY" not in compressor_input
        main_input = c.sent[-1][0]
        assert any(m.content == "UNPROCESSED BODY" for m in main_input)
        assert main_input[-1].content == "CURRENT MENU"
        validate_transactions(main_input)
        assert s.anchors[0]["text"] == "original fact"
        assert s.frame.state == f.state
        assert s.metrics["main"]["calls"] == 2 and s.metrics["compressor"]["calls"] == 1
        versions = list(s.directory.glob("*-*.json"))
        assert any(p.name.endswith("before-compression.json") for p in versions)
        restored = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        assert restored.view(f) == s.view(f)
        assert restored.metrics == s.metrics and restored.attempts == 1
        assert restored.frame.raw_trace == f.raw_trace
    asyncio.run(run())


@pytest.mark.parametrize("bad", [
    memory(quote="invented quote"), memory(ref="other-task"),
    memory(source_notes={}), {**memory(), "remaining_reads": 999},
    {**memory(), "findings": [{"kind": "fact", "text": "unsupported", "citations": []}]},
])
def test_invalid_compression_never_commits_or_retries(tmp_path, bad):
    async def run():
        s = session(tmp_path, bad)
        c = Client(["first", "must not send"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        with pytest.raises(ContextStopped):
            await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert s.memory is None and s.cutoff == 0 and s.compactions == 0
        assert len(c.sent) == 1 and s.attempts == 1
        restored = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        with pytest.raises(ContextStopped):
            await restored.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert len(s.compressor.model_client.sent) == 1
    asyncio.run(run())


def test_timeout_and_oversize_keep_recovery_point(tmp_path):
    async def run():
        s = session(tmp_path, timeout_seconds=0.01)
        c = Client(["first"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        async def hang(*args, **kwargs):
            await asyncio.sleep(1)
        s.compressor.model_client.acomplete = hang
        with pytest.raises(ContextStopped, match="TimeoutError"):
            await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert s.cutoff == 0 and s.attempts == 1
        other = session(tmp_path / "oversize")
        await other.complete(c := Client(["first"]), frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        other.compressor.model_client = Client(window=100)
        with pytest.raises(ContextStopped, match="compressor_input_not_safe"):
            await other.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert other.attempts == 0 and not other.compressor.model_client.sent
    asyncio.run(run())


def test_oversize_memory_is_rejected_atomically(tmp_path):
    async def run():
        s = session(tmp_path, memory(next_information=["large" * 30000]))
        c = Client(["first"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        with pytest.raises(ContextStopped, match="compressed_view_exceeds_budget"):
            await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert s.cutoff == 0 and s.memory is None and len(c.sent) == 1
    asyncio.run(run())


def test_off_and_short_input_leave_wire_unchanged(tmp_path):
    async def run():
        for policy in (ContextCompressionPolicy(), ContextCompressionPolicy(mode="auto")):
            s = ContextSession(scope="T", directory=tmp_path / policy.mode, policy=policy, compressor=None)
            c = Client(["ok"])
            f = frame()
            await s.complete(c, f, options=ModelCallOptions(max_tokens=100), turn=1)
            assert c.sent[0][0] == [*f.prefix, *f.history, *f.suffix]
            assert s.compactions == 0
    asyncio.run(run())


@pytest.mark.parametrize("messages", [
    pair("c", "data")[:1], pair("c", "data")[1:],
    (*pair("c", "data"), pair("c", "data")[1]),
    (pair("c", "data")[0], ChatMessage(role="user", content="break pair")),
])
def test_incomplete_tool_transactions_are_not_eligible(messages):
    with pytest.raises(ValueError):
        validate_transactions(messages)


def test_checkpoint_scope_and_integrity_checked(tmp_path):
    s = session(tmp_path)
    s._save("empty")
    with pytest.raises(ValueError, match="scope"):
        ContextSession.restore(s.directory, scope="another", compressor=s.compressor)
    pointer = json.loads((s.directory / "active.json").read_text())
    path = s.directory / pointer["file"]
    record = json.loads(path.read_text())
    record["data"]["processed_end"] = 999
    path.write_text(json.dumps(record))
    with pytest.raises(ValueError, match="hash"):
        ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)


def test_concurrent_tasks_and_coordinator_adapter(tmp_path):
    class InterleavedClient(Client):
        async def acomplete(self, messages, *, options=None):
            await asyncio.sleep(0)
            return await super().acomplete(messages, options=options)

        async def ameasure_request(self, messages, *, options=None):
            await asyncio.sleep(0)
            return await super().ameasure_request(messages, options=options)

    shared_compressor = ContextCompressorAgent(InterleavedClient([json.dumps(memory()), json.dumps(memory())]))
    async def run_one(task):
        s = session(tmp_path / task)
        # Same public frame interface, independent of a business tool loop.
        s.scope = {"role": "coordinator", "task": task}
        s.compressor = shared_compressor
        c = InterleavedClient(["first", "second"])
        await s.complete(c, frame(task=task), options=ModelCallOptions(max_tokens=100), turn=1)
        await s.complete(c, frame(True, task), options=ModelCallOptions(max_tokens=100), turn=2)
        return s
    async def run():
        a, b = await asyncio.gather(run_one("A"), run_one("B"))
        assert a.directory != b.directory
        assert a.frame.sources["r0"].binding["work_id"] == "A"
        assert b.frame.sources["r0"].binding["work_id"] == "B"
        assert a.metrics is not b.metrics
        assert a.compressor is b.compressor and len(shared_compressor.model_client.sent) == 2
    asyncio.run(run())


def test_final_payload_guard_catches_changed_tools_and_reservation():
    c = Client(["never"])
    messages = [ChatMessage(role="user", content="short")]
    options = ModelCallOptions(max_tokens=100, tools=(ToolDefinition("read", "read", {"type": "object"}),))
    measurement = c.measure_request(messages, options=options)
    checked = constrained(options, measurement, 10)
    with pytest.raises(ModelContextAdmissionError):
        c.complete(messages, options=dataclasses.replace(checked, max_tokens=101))
    with pytest.raises(ModelContextAdmissionError):
        c.complete(messages, options=dataclasses.replace(checked, tools=()))
    assert not c.sent


def test_real_coordinator_uses_fixed_request_adapter_without_enabling_compression(tmp_path):
    from novelty_agent_framework.agents import NoveltyCoordinatorAgent
    from test_coordinator_json_robustness import _paper, _brief, _review, _report_json

    s = ContextSession(scope={"role": "coordinator", "task": "paper-1"}, directory=tmp_path,
                       policy=ContextCompressionPolicy(), compressor=None)
    c = Client([_report_json()])
    agent = NoveltyCoordinatorAgent(model_client=s.fixed_client(c),
                                   model_options=ModelCallOptions(max_tokens=4096))
    report = agent.synthesize(_paper(), brief=_brief(), evidence=[], novelty_reviews=[_review()],
                             rejected_evidence=[], insufficient_final_evidence_points=[])
    assert report.paper_id == "paper-1"
    assert report.conclusions[0].verdict == _review().verdict
    assert s.compactions == 0 and s.metrics["compressor"]["calls"] == 0
    assert s.metrics["main"]["calls"] == 1


def test_restore_before_and_after_compression_keeps_budget_and_can_continue(tmp_path):
    async def run():
        s = session(tmp_path)
        c = Client(["first", "second", "third"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        before = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        assert before.frame.state == frame().state
        assert before.processed_end == 2 and before.memory is None
        await before.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        after = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        assert after.frame.state["remaining_reads"] == 3
        await after.complete(c, after.frame, options=ModelCallOptions(max_tokens=100), turn=3)
        assert after.compactions == 1 and after.metrics["main"]["calls"] == 3
    asyncio.run(run())


def test_commit_storage_failure_retains_old_view(tmp_path, monkeypatch):
    async def run():
        s = session(tmp_path)
        c = Client(["first"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        save = s._save
        def fail_commit(phase, **updates):
            if phase == "committed":
                raise OSError("injected storage failure")
            return save(phase, **updates)
        monkeypatch.setattr(s, "_save", fail_commit)
        with pytest.raises(ContextStopped, match="OSError"):
            await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=100), turn=2)
        assert s.memory is None and s.cutoff == 0 and len(c.sent) == 1
        restored = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        assert restored.memory is None and restored.cutoff == 0
    asyncio.run(run())


@pytest.mark.parametrize("valid", [True, False])
def test_formal_researcher_retains_return_contract_and_trusted_reads(tmp_path, valid):
    from types import SimpleNamespace
    from test_task_researcher_workflow import FakeReader, FakeBuilder, scope
    from novelty_agent_framework.schemas import TaskResearchResult
    from novelty_agent_framework.tools import ResearcherToolRegistry
    from novelty_agent_framework.workflows.research_task import TaskResearcherWorkflow, TaskResearcherConfig

    c = Client([ModelResponse(content=None, tool_calls=[ModelToolCall("c1", "reader", {"max_chars": 5})]),
                ModelResponse(content=None, tool_calls=[ModelToolCall("c2", "reader", {"max_chars": 5})]),
                '{"cards":[],"no_evidence_reason":"no comparison supported"}'])
    compressor = ContextCompressorAgent(Client([json.dumps(memory(quote="quote" if valid else "forged"))]))
    builder = FakeBuilder()
    builder.reference_store = SimpleNamespace(output_root=tmp_path)
    workflow = TaskResearcherWorkflow(c, ResearcherToolRegistry([FakeReader()]), builder,
        context_compressor=compressor, config=TaskResearcherConfig(max_steps=5, max_tool_calls=4,
            model_options=ModelCallOptions(max_tokens=4096),
            compression=ContextCompressionPolicy(mode="manual", manual_turns=[3])))
    result = asyncio.run(workflow.ainvoke(scope()))
    TaskResearchResult.model_validate_json(result.model_dump_json())
    assert result.read_results and all(read.text == "quote" for read in result.read_results)
    assert isinstance(result.harness_diagnostics, list)
    if valid:
        assert result.status.value == "completed" and result.steps_used == 3
        assert builder.calls
    else:
        assert result.status.value == "partial" and result.steps_used == 2
        assert not builder.calls
        assert result.execution_failures[0].code.value == "model.context.compression_stopped"
        assert len(c.sent) == 2
    checkpoint = next(tmp_path.glob("context-sessions/*/active.json"))
    pointer = json.loads(checkpoint.read_text())
    data = json.loads((checkpoint.parent / pointer["file"]).read_text())["data"]
    assert data["result"] == result.model_dump(mode="json")
    assert data["metrics"]["compressor"]["calls"] == 1


def test_auto_trigger_uses_measured_full_request_and_respects_attempt_limit(tmp_path):
    async def run():
        s = session(tmp_path)
        s.policy = ContextCompressionPolicy(mode="auto", trigger_total_tokens=1, max_compactions=1)
        # A restored processed boundary is valid even when its original request
        # is now over budget; the new unprocessed transaction must remain raw.
        s.processed_end = 2
        c = Client(["continued"])
        await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=4096), turn=2)
        assert s.compactions == 1
        with pytest.raises(ContextStopped, match="attempt_budget"):
            await s.complete(c, frame(True), options=ModelCallOptions(max_tokens=4096), turn=3)
        assert len(c.sent) == 1 and s.attempts == 1
    asyncio.run(run())


def test_counter_unavailable_stops_without_generation(tmp_path):
    async def run():
        s = session(tmp_path)
        c = Client(["never"])
        c._token_counter = lambda _: (_ for _ in ()).throw(ValueError("counter unavailable"))
        with pytest.raises(ContextStopped, match="main_input_not_safe"):
            await s.complete(c, frame(), options=ModelCallOptions(max_tokens=4096), turn=1)
        assert not c.sent and s.memory is None
    asyncio.run(run())


def test_repeated_exact_text_preserves_every_location_without_model_authored_offsets(tmp_path):
    s = session(tmp_path)
    source = ContextSource({"read_id": "r", "char_start": 10}, "original fact / original fact", 2)
    anchors = s._validate_memory(ContinuationMemory.model_validate(memory()), {"r0": source})
    assert anchors[0]["matching_ranges"] == [
        {"char_start": 10, "char_end": 23}, {"char_start": 26, "char_end": 39}]
    assert anchors[0]["multiple_occurrences_in_read"] is True
    assert "char_start" not in anchors[0]


def test_constrained_transport_failure_does_not_switch_model(monkeypatch):
    from backend.env.model_client import ModelClientError
    c = Client([ModelClientError("transport failed", failure_reason="model.transport")])
    c._fallback_profiles = (ModelProfile(alias="other", model="other"),)
    monkeypatch.setattr(c._switch_session, "switch", lambda *a, **kw: pytest.fail("model switched"))
    messages = [ChatMessage(role="user", content="task")]
    options = ModelCallOptions(max_tokens=100)
    checked = constrained(options, c.measure_request(messages, options=options), 10)
    with pytest.raises(ModelClientError, match="transport failed"):
        c.complete(messages, options=checked)
    assert len(c.sent) == 1


@pytest.mark.parametrize("legacy", [False, True])
def test_peer_configuration_builds_only_when_enabled_and_freezes_prompt(tmp_path, legacy):
    from novelty_agent_framework.config import build_workflow, load_application_config
    from novelty_agent_framework.config.loader import legacy_shape
    from novelty_agent_framework.config.experiment import freeze_config, preflight_config
    config = load_application_config(environ={}, overrides={"researcher": {"harness": {
        "compression": {"mode": "manual", "manual_turns": [20]}}}})
    source = legacy_shape(config) if legacy else config
    workflow = build_workflow(source, output_root=tmp_path / "enabled")
    researcher = workflow.services.task_researcher
    assert isinstance(researcher.context_compressor, ContextCompressorAgent)
    assert researcher.config.compression.manual_turns == [20]
    assert researcher.context_compressor.prompt_name == config.context_compressor.prompt
    assert researcher.context_compressor.options.max_tokens == 4096
    frozen = freeze_config(config)
    assert frozen["prompt_sha256"]["context_compressor/continue.md"]
    config.context_compressor.model.alias = "glm4.7"
    errors = preflight_config(config, environ={"LOCAL_VLLM_API_KEY": "local"},
                              active_roles=("researcher",), require_reviewer=False)
    assert any(i["code"] == "model_credential_missing" and "glm4.7" in i["path"] for i in errors)
    assert any(i["code"] == "compression_counter_required" for i in errors)
    config.researcher.harness.compression = ContextCompressionPolicy()
    source = legacy_shape(config) if legacy else config
    assert build_workflow(source, output_root=tmp_path / "off").services.task_researcher.context_compressor is None


def test_immutable_source_and_task_reject_cross_scope_reuse(tmp_path):
    async def run():
        s = session(tmp_path)
        c = Client(["first"])
        await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        with pytest.raises(ContextStopped, match="task_or_source_binding_changed"):
            await s.complete(c, frame(task="another task"), options=ModelCallOptions(max_tokens=100), turn=2)
        assert len(c.sent) == 1 and s.frame == frame()
        assert ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor).frame == frame()
    asyncio.run(run())


def test_explicit_run_abort_is_persisted_and_propagates(tmp_path):
    from backend.env.model_switch import ModelSwitchAborted
    async def run():
        s = session(tmp_path)
        c = Client()
        async def abort(*args, **kwargs):
            raise ModelSwitchAborted("run stopped by user")
        c.acomplete = abort
        with pytest.raises(ModelSwitchAborted, match="stopped by user"):
            await s.complete(c, frame(), options=ModelCallOptions(max_tokens=100), turn=1)
        restored = ContextSession.restore(s.directory, scope=s.scope, compressor=s.compressor)
        assert restored.stopped == "ModelSwitchAborted" and restored.memory is None
    asyncio.run(run())
