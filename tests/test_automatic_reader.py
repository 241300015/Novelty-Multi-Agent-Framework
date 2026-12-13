"""Forced Researcher reads share the regular tool path, without a fake model turn."""
import asyncio
import json
from dataclasses import replace
from types import SimpleNamespace

import pytest

from novelty_agent_framework.core import RuntimeArtifactManager
from novelty_agent_framework.core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig
from novelty_agent_framework.runtime_trace import read_trace
from novelty_agent_framework.tools import ResearcherToolRegistry
from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy
from test_research_reading_policy import Database, MenuModel, Reader, task_scope
from test_runtime_artifacts import _config


class RecordingModel(MenuModel):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.requests = []

    async def acomplete(self, messages, *, options):
        self.requests.append(messages)
        return await super().acomplete(messages, options=options)


def explore(model, reader, **limits):
    harness = ToolCallHarness(
        model, ResearcherToolRegistry([Database(), reader]),
        config=ToolCallHarnessConfig(text_choices=True, defer_final_output=True, **limits),
        action_policy_factory=lambda registry, scope: ResearchReadingPolicy(registry, scope, max_chars=13),
    )
    return asyncio.run(harness.run(system_prompt="test", initial_user_message="task", scope=task_scope()))


@pytest.mark.parametrize("compact", [True, False])
def test_auto_read_has_independent_audit_and_no_assistant_message(tmp_path, compact):
    runtime = RuntimeArtifactManager("paper", config=replace(_config(tmp_path), trace_mode=compact))
    model, reader = RecordingModel(), Reader()
    runtime.activate()
    try:
        result = explore(model, reader)
    finally:
        runtime.deactivate()
    assert result.turns_used == len(model.requests) == 5
    assert result.tool_calls_used == 3
    assert [a.artifact_id for a in reader.calls] == ["abstract_1", "abstract_2"]
    auto, = [e for e in result.trace if e.kind == "automatic_selection"]
    assert auto.message is None
    assert len([e for e in result.trace if e.kind == "assistant_response"]) == 5
    assert "verified text" in model.requests[3][-1].content
    if compact:
        events = list(read_trace(runtime.run_dir / "traces/workflow.jsonl"))
        rows = [e["data"] for e in events if e["type"] == "harness"]
        tools = [e["data"] for e in events if e["type"] == "tool.end"]
    else:
        rows = [json.loads(p.read_text()) for p in (runtime.run_dir / "harness_state").glob("*.json")]
        tools = [json.loads(p.read_text()) for p in (runtime.run_dir / "tools").glob("*.json")]
    selection, = [row["payload"] for row in rows if row["kind"] == "automatic_selection"]
    assert selection["option_id"] == auto.tool_call.arguments["option_id"]
    assert selection["agent_tool_call_id"] == auto.tool_call.id
    tool, = [row for row in tools if row["agent_tool_call_id"] == auto.tool_call.id]
    assert tool["resolved_arguments"]["artifact_id"] == "abstract_2"
    assert tool["agent_arguments"] is None and tool["parent_llm_call_id"] is None
    assert tool["execution_status"] == "SUCCESS"


def test_only_first_body_is_automatic_and_continuation_exposes_original_text():
    model, reader = RecordingModel(acquire=True), Reader()
    result = explore(model, reader)
    automatic = {e.tool_call.id for e in result.trace if e.kind == "automatic_selection"}
    assert [(e.tool_call.arguments["artifact_id"], e.tool_call.arguments["char_start"])
            for e in result.trace if e.kind == "tool_call" and e.tool_call.id in automatic] == [
        ("abstract_2", 0), ("body_1", 0)]
    assert any("Read the next full-text passage" in req[-1].content
               and "verified text" in req[-1].content for req in model.requests)
    assert any("Stop discovery" in req[-1].content for req in model.requests)
    assert any("Skip this paper" in req[-1].content for req in model.requests)


@pytest.mark.parametrize("limits, reason", [
    ({"max_tool_calls": 2}, "total tool-call"),
    ({"per_tool_limits": {"reader": 1}}, "reader tool-call"),
    ({"max_total_read_chars": 13}, "character budget"),
    ({"max_turns": 3}, "turn"),
])
def test_forced_reads_cannot_extend_existing_budgets(limits, reason):
    model, reader = RecordingModel(), Reader()
    result = explore(model, reader, **limits)
    assert reason in result.stop_reason
    assert len(reader.calls) == 1 and result.tool_calls_used == 2
    assert result.turns_used == len(model.requests) == 3


def test_pending_observation_and_recovery_are_not_automatic():
    policy = ResearchReadingPolicy(ResearcherToolRegistry([Database(), Reader()]), task_scope())
    policy.bodies["body"] = "body"
    policy._next_body()
    assert policy.automatic_reader_option() in policy.choices()
    policy.active_read = {"text": "must remain visible"}
    assert policy.automatic_reader_option() is None
    policy.active_read = None
    policy.scope = SimpleNamespace(recovery=object())
    assert policy.automatic_reader_option() is None


def test_candidate_handles_are_bound_by_policy_after_explicit_acquisition(tmp_path):
    from backend.env import ModelResponse
    from novelty_agent_framework.schemas import TaskResearchRequest
    from novelty_agent_framework.tools import ReaderTool, ReferenceArtifactReaderTool
    from novelty_agent_framework.tools.database_search import DatabaseSearchTool
    from test_arxiv_materials import acquisition_tool

    retrieval, request = acquisition_tool(tmp_path)
    store = retrieval.reference_store
    registry = ResearcherToolRegistry([DatabaseSearchTool({"arxiv": retrieval}, store),
                                       ReaderTool(ReferenceArtifactReaderTool(store))])
    scope = TaskResearchRequest(**request.model_dump(exclude={"source_id"}))
    menus = []

    class SelectBody:
        async def acomplete(self, messages, *, options):
            prompt = messages[-1].content
            menu = json.loads(prompt.splitlines()[1])
            menus.append(menu)
            if len(menus) == 2:
                assert "A search abstract." in prompt and "Skip this paper" in prompt
            label = {1: "Run search", 2: "Read this paper's body"}.get(len(menus), "Stop discovery")
            key = next(k for k, v in menu.items() if label in v)
            return ModelResponse(content=json.dumps({"option_id": key}))

    harness = ToolCallHarness(SelectBody(), registry, action_policy_factory=ResearchReadingPolicy,
                              config=ToolCallHarnessConfig(text_choices=True, defer_final_output=True))
    result = asyncio.run(harness.run(system_prompt="test", initial_user_message="task", scope=scope))
    assert not result.stop_reason and all(len(menu) > 1 for menu in menus)
    auto_ids = {e.tool_call.id for e in result.trace if e.kind == "automatic_selection"}
    abstract, body = [e for e in result.trace if e.kind == "tool_result" and e.tool_call.id in auto_ids]
    assert abstract.tool_call.arguments["candidate"]["part"] == "abstract"
    assert body.tool_call.arguments["candidate"]["raw_id"] == body.observation.payload["candidate_page"]["handle"]["raw_id"]
    assert "Method uses a graph." in body.observation.payload["read_result"]["text"]
