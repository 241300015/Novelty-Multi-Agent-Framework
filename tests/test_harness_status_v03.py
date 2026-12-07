"""V0.3 state, actual Chat Completions payloads, and handoff invariants."""

from __future__ import annotations

import asyncio
import json

import pytest

from backend.env import (
    ChatMessage,
    ContextAdmissionConfig,
    ContextTokenMeasurement,
    ImageContentPart,
    ModelCallOptions,
    ModelProfile,
    OpenAICompatibleChatClient,
)
from backend.env.model_client import reset_model_call_budget, set_model_call_budget
from novelty_agent_framework.agents.independent_search_planner import IndependentSearchPlannerAgent
from novelty_agent_framework.core.harness_state import (
    BudgetState, CandidateState, EvidenceState, HarnessRunState, QueryState,
    ReadState, SemanticState, StateScope, current_harness_run,
)
from novelty_agent_framework.core.harness_status import (
    STATUS_PREFIX, StatusModelClient, inject_status, record_handoff, record_validation, status_invocation,
)
from novelty_agent_framework.core.research_harness_status import observation_facts
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig, RUNTIME_STATE_PREFIX
from novelty_agent_framework.schemas.harness_status import HarnessStatusConfig
from novelty_agent_framework.schemas.research import ResearcherToolObservation
from novelty_agent_framework.schemas.search_routes import RouteDraftSet
from test_context_admission import Response
from test_context_projection import Registry, scope
from test_independent_search_routes import POINT, TASK, PlannerClient, route_payload


MODE = HarnessStatusConfig(mode="status_and_protocol")
PLAN = RouteDraftSet.model_validate(route_payload()).bind(TASK)


def _payload(content=None, call=None):
    message = {"content": content}
    if call is not None:
        name, arguments = call
        message["tool_calls"] = [{"id": "tool-" + name, "type": "function", "function": {
            "name": name, "arguments": json.dumps(arguments),
        }}]
    return {"id": "fixture", "choices": [{"message": message}],
            "usage": {"prompt_tokens": 16, "completion_tokens": 5}}


def _snapshot(wire):
    role, content = wire["messages"][-1]["role"], wire["messages"][-1]["content"]
    assert role == "user"
    if isinstance(content, list):
        content = content[-1]["text"]
    return json.loads(content.rsplit(STATUS_PREFIX, 1)[1].split("\n\n", 1)[0])


def test_scope_deduplication_and_fact_trust():
    store = HarnessRunState("R")
    task = store.register_task(TASK, run_id="R")
    point = StateScope(run_id="R", point_id=POINT.point_id)
    left = store.register_invocation(task, "left")
    right = store.register_invocation(task, "right")
    next_attempt = store.register_task(TASK.model_copy(update={"attempt": 2}), run_id="R")
    fact = EvidenceState(card_id="C", stage="built", source="builder")
    assert store.apply(left, "built", (fact,))
    assert not store.apply(left, "built", (fact,))
    with pytest.raises(ValueError, match="reused"):
        store.apply(left, "built", (fact.model_copy(update={"card_id": "another"}),))
    assert store.view(left) == (1, {EvidenceState: (fact,)})
    for other in (task, point, store.workflow, next_attempt, right):
        assert store.view(other) == (0, {})
    with pytest.raises(ValueError, match="different workflow"):
        store.register_task(TASK, run_id="wrong-workflow")
    with pytest.raises(ValueError, match="independent provenance"):
        SemanticState(item_id="s", summary="Model hypothesis", source="model", verification="verified")
    with pytest.raises(ValueError, match="requires a registered task"):
        store.register_invocation(store.workflow, "bad")


def test_handoff_links_budget_scope_and_validator_are_read_only(tmp_path):
    manager = RuntimeArtifactManager("paper", run_id="R", config=RuntimeDebugConfig(
        output_root=tmp_path / "runs", archive_root=tmp_path / "archives",
    ))
    run = HarnessRunState("R")

    class Ledger:
        remaining_reservations = 4

        def __call__(self, event):
            pytest.fail("handoff must not reserve a model call")

    budget_token = set_model_call_budget(Ledger())
    run_token = current_harness_run.set(run)
    try:
        with manager:
            record_handoff(TASK, "planner")
            record_handoff(TASK, "researcher", PLAN)
            record_handoff(TASK, "researcher", PLAN)
            task_scope = run.register_task(TASK, run_id="R")
            first, created = run.handoff(run_id="R", task=TASK, recipient="planner")
            last, repeated = run.handoff(run_id="R", task=TASK, recipient="researcher", plan=PLAN)
            assert not created and not repeated and last.handoff_count == 2
            assert last.state_version == 2 and first.state_version == 1
            assert last.sender == "planner" and first.sender == "coordinator"
            assert last.remaining_budget == BudgetState(scope=run.workflow, remaining_model_reservations=4)
            assert run.resolve(last.plan_ref, scope=task_scope) == PLAN
            assert run.resolve(first.task_ref, scope=task_scope) == TASK
            with pytest.raises(KeyError):
                run.resolve(last.plan_ref.model_copy(update={"sha256": "forged"}), scope=task_scope)
            another = run.register_task(TASK.model_copy(update={"task_id": "T-X"}), run_id="R")
            with pytest.raises(ValueError, match="different task"):
                run.resolve(last.plan_ref, scope=another)
            with pytest.raises(ValueError, match="wrong task scope"):
                run.handoff(run_id="R", task=TASK, recipient="researcher",
                            plan=PLAN.model_copy(update={"task_id": "T-X"}))
            with status_invocation(MODE, role="researcher", task=TASK, run_id="R") as active:
                active.observe((EvidenceState(card_id="C", stage="built", source="builder"),),
                               origin="research_completed")
                assert active.project()["evidence"]["cards"][0]["stage"] == "built"
                record_validation([], [("C", "identity unresolved")])
                assert active.project()["evidence"]["cards"][0]["stage"] == "validator_rejected"
                assert active.project()["progress"]["handoff"]["handoff_count"] == 2
                assert active.project()["progress"]["workflow_model_budget"]["remaining_model_reservations"] == 4
    finally:
        current_harness_run.reset(run_token)
        reset_model_call_budget(budget_token)
    events = [json.loads(f.read_text()) for f in (manager.run_dir / "harness_state").glob("*.json")]
    assert sum(event["kind"] == "handoff" for event in events) == 2
    assert any(event["payload"].get("origin") == "validator" for event in events)


def test_validated_tool_receipts_keep_provider_layers_and_read_extent():
    datetime = "2026-11-30T09:00:00Z"
    def row(name, status, raw):
        return {"execution_id": name, "run_id": "R", "tool_name": "database_search",
                "source_id": "arxiv", "query": name, "started_at": datetime, "status": status,
                "parameters": {"observed_hits": raw, "strategy_id": "S1"}}
    rows = [row("failed", "failed", None), row("not_run", "not_run", None),
            row("zero", "succeeded", []), row("partial", "partial", [{"document_id": "4"}])]
    other = {**rows[0], "run_id": "OTHER"}
    observation = ResearcherToolObservation(
        tool_name="database_search", succeeded=True, payload={
            "search_executions": [*rows, other],
            "research_bundle": {"search_executions": rows},
            "database_search_result": {"results": [{
                "source_record_id": "SR", "source_id": "arxiv", "work_id": "W", "title": "T",
                "artifact_ids": ["abstract"], "access_status": "metadata_only",
            }]},
        },
    )
    observed = list(observation_facts(observation, run_id="R", paper_id="paper", round_index=2))
    queries = [f for f in observed if isinstance(f, QueryState)]
    assert [f.outcome for f in queries] == ["failed", "not_run", "succeeded_empty", "partial"]
    assert [f.raw_document_ids for f in queries] == [None, None, (), ("4",)]
    assert len([f for f in observed if isinstance(f, CandidateState)]) == 1
    read = ResearcherToolObservation(
        tool_name="reader", succeeded=True, payload={"read_result": {
            "namespace": "research_reference", "work_id": "W", "artifact_id": "abstract",
            "read_id": "verified-read", "role": "abstract", "char_start": 0, "char_end": 4,
            "text": "body", "sha256": "a" * 64, "has_more": False,
        }},
    )
    reads = list(observation_facts(read, run_id="R", paper_id="paper", round_index=1))
    assert len(reads) == 1 and isinstance(reads[0], ReadState)
    assert reads[0].role == "abstract" and not reads[0].has_more


def test_multimodal_request_preserves_original_user_parts():
    snapshot = {"source": "trusted_harness", "state_version": 3}
    images = [ChatMessage("user", ["original material", ImageContentPart("data:image/png;base64,eA==")])]
    combined = inject_status(images, snapshot, protocol_role="researcher")
    assert len(combined) == 1 and list(combined[0].content[:2]) == images[0].content
    assert _snapshot({"messages": [{"role": "user", "content": [{"text": combined[0].content[-1]}]}]}) == snapshot


@pytest.mark.parametrize("endpoint,model", [
    ("http://localhost:8000/v1", "qwen2.5-7b-instruct"),
    ("https://api.deepseek.com", "deepseek-chat"),
    ("https://api.openai.com/v1", "gpt-6-luna"),
    ("https://example.test/v1", "open-compatible-model"),
])
def test_native_wire_and_finalization_uses_one_tail_and_preserves_tool_pair(tmp_path, monkeypatch, endpoint, model):
    dispatches, measured = [], []
    responses = iter([_payload(call=("reader", {"artifact_id": "artifact", "max_chars": 1})),
                      _payload(content="done")])
    def open_request(request, **_):
        dispatches.append(json.loads(request.data))
        return Response(next(responses))
    def counter(payload):
        measured.append(payload)
        return ContextTokenMeasurement(16, "fixed_test")
    monkeypatch.setattr("urllib.request.urlopen", open_request)
    fresh = STATUS_PREFIX + '{"source":"external material, keep this text"}'
    profile = ModelProfile(alias="fixture", model=model, base_url=endpoint, api_key="test-only",
        context_admission=ContextAdmissionConfig(mode="enforce"), context_window=1000,
        defaults={"max_tokens": 12}, supported_params=("enable_thinking",))
    adapter = OpenAICompatibleChatClient(profile, token_counter=counter)
    registry = Registry()
    harness = ToolCallHarness(StatusModelClient(adapter, "researcher"), registry,
        config=ToolCallHarnessConfig(runtime_state_projection=True, finalize_on_budget=True, max_turns=1))
    manager = RuntimeArtifactManager("paper", run_id="run", config=RuntimeDebugConfig(
        output_root=tmp_path / "output", archive_root=tmp_path / "archive",
    ))
    with manager, status_invocation(MODE, role="researcher", task=TASK, run_id="run"):
        result = asyncio.run(harness.run(system_prompt="original system",
                                         initial_user_message=fresh, scope=scope()))
    assert result.final_content == "done" and len(dispatches) == 2 and measured == dispatches
    initial, final = dispatches
    assert len(initial["messages"]) == 2 and initial["messages"][-1]["content"].startswith(fresh + "\n\n")
    assert [m["role"] for m in final["messages"]] == ["system", "user", "assistant", "tool", "user"]
    assert final["messages"][1]["content"] == fresh
    assert final["messages"][2]["tool_calls"][0]["id"] == final["messages"][3]["tool_call_id"]
    assert not any(str(m["content"]).startswith(RUNTIME_STATE_PREFIX) for m in final["messages"])
    assert "tools" not in final
    assert _snapshot(initial)["phase"] == "exploration"
    assert _snapshot(initial)["progress"]["model_call_count"] == 0
    assert _snapshot(final)["phase"] == "finalization"
    assert _snapshot(final)["progress"]["model_call_count"] == 1
    assert _snapshot(final)["progress"]["local_budget"]["tool_execution_allowed"] is False
    events = [json.loads(f.read_text()) for f in sorted((manager.run_dir / "harness_state").glob("*.json"))]
    archived = [event["payload"]["snapshot"] for event in events if event["kind"] == "projection"]
    assert archived == [_snapshot(initial), _snapshot(final)]
    assert len({item["scope"]["invocation_id"] for item in archived}) == 1


class _TextPolicy:
    can_finish = False

    def __init__(self, *_):
        pass

    def choices(self):
        return {} if self.can_finish else {"choice": "read from the authorized artifact"}

    def selection(self, arguments, call_id):
        from backend.env import ModelToolCall
        assert arguments["option_id"] == "choice"
        return ModelToolCall(call_id, "reader", {"artifact_id": "A", "max_chars": 1})

    def resolve(self, call):
        return call

    def observe(self, _call, _observation):
        self.can_finish = True


def test_text_choices_and_protocol_off_serialize_no_synthetic_tool(monkeypatch):
    dispatches = []
    responses = iter([_payload(content='{"option_id":"choice"}'), _payload(content="done")])
    def transport(request, **_):
        dispatches.append(json.loads(request.data))
        return Response(next(responses))
    monkeypatch.setattr("urllib.request.urlopen", transport)
    profile = ModelProfile(alias="fixture", base_url="http://fixture.test/v1",
                           model="compat", api_key="test-only")
    inner = StatusModelClient(OpenAICompatibleChatClient(profile), "researcher")
    client = StatusModelClient(inner, "researcher")
    harness = ToolCallHarness(client, Registry(), config=ToolCallHarnessConfig(text_choices=True),
                              action_policy_factory=_TextPolicy)
    status_only = HarnessStatusConfig(mode="status_only")
    with status_invocation(status_only, role="researcher", task=TASK, run_id="R"):
        result = asyncio.run(harness.run(system_prompt="base", initial_user_message="task", scope=scope()))
    assert result.tool_calls_used == 1
    assert all("tools" not in request for request in dispatches)
    assert all(m["role"] != "tool" for request in dispatches for m in request["messages"])
    assert all("Harness status usage" not in request["messages"][-1]["content"] for request in dispatches)
    assert all(request["messages"][-1]["content"].count(STATUS_PREFIX) == 1 for request in dispatches)
    assert _snapshot(dispatches[-1])["search"]["observed_tool_executions"] == 1


def test_planner_default_mode_adds_status_and_protocol_without_a_new_model_request():
    old, new = (PlannerClient(json.dumps(route_payload())) for _ in range(2))
    one = IndependentSearchPlannerAgent(old, prompt_name="search_planner/routes",
                                        harness_status=HarnessStatusConfig(mode="off"))
    two = IndependentSearchPlannerAgent(new, prompt_name="search_planner/routes")
    assert one.plan(POINT, TASK) == asyncio.run(two.aplan(POINT, TASK)) == PLAN
    assert len(old.calls) == len(new.calls) == 1
    assert old.calls[0][1] == new.calls[0][1]
    assert new.calls[0][0][0] == old.calls[0][0][0]
    assert new.calls[0][0][1].content.startswith(old.calls[0][0][1].content + "\n\n")
    assert STATUS_PREFIX not in old.calls[0][0][1].content
    assert new.calls[0][0][1].content.count(STATUS_PREFIX) == 1
    assert "Harness status usage" in new.calls[0][0][1].content


def test_incremental_counts_preserve_unknown_scopes_and_same_point_prior_queries():
    run = HarnessRunState("R")
    token = current_harness_run.set(run)
    prior = TASK.model_copy(update={"attempt": 1})
    next_task = TASK.model_copy(update={"attempt": 2, "task_id": "T-R2"})
    other_point = TASK.model_copy(update={"novelty_point_id": "NP-X"})
    try:
        with status_invocation(MODE, role="researcher", task=prior, run_id="R") as source:
            missing = QueryState(execution_id="q", source_id="arxiv", query="old", outcome="not_run")
            source.observe((missing,), origin="planned", event_id="planned")
            assert source.project()["search"]["observed_executed_logical_queries"] == 0
            empty = missing.model_copy(update={"outcome": "succeeded_empty", "raw_document_ids": ()})
            source.observe((empty,), origin="returned", event_id="returned")
            source.observe((empty,), origin="repeated_receipt", event_id="returned")
            assert source.project()["search"]["observed_executed_logical_queries"] == 1
        with status_invocation(MODE, role="researcher", task=other_point, run_id="R") as other:
            other.observe((QueryState(execution_id="secret", source_id="arxiv", query="other point",
                                     outcome="succeeded"),), origin="other_point")
        with status_invocation(MODE, role="planner", task=next_task, run_id="R") as planner:
            search = planner.project()["search"]
            assert search["observed_executed_logical_queries"] == 0
            assert len(search["prior_queries"]) == 1
            assert search["prior_queries"][0]["scope"]["attempt"] == 1
            assert search["prior_queries"][0]["outcome"] == "succeeded_empty"
        reused = PLAN.model_copy(update={"task_id": "T-R2"})
        receipt, _ = run.handoff(run_id="R", task=next_task, recipient="researcher", plan=reused)
        assert receipt.sender == "coordinator" and receipt.handoff_count == 1
    finally:
        current_harness_run.reset(token)


def test_parallel_role_invocations_isolate_latest_versions_and_material():
    async def call(task, title):
        with status_invocation(MODE, role="researcher", task=task, run_id="shared") as current:
            await asyncio.sleep(0)
            current.observe((EvidenceState(card_id=title, stage="built", source="local"),),
                            origin="builder")
            await asyncio.sleep(0)
            return current.project()

    async def scenario():
        token = current_harness_run.set(HarnessRunState("shared"))
        try:
            return await asyncio.gather(call(TASK, "left"), call(
                TASK.model_copy(update={"task_id": "T-other", "novelty_point_id": "NP-2"}), "right"
            ))
        finally:
            current_harness_run.reset(token)

    left, right = asyncio.run(scenario())
    assert [r["evidence"]["cards"][0]["card_id"] for r in (left, right)] == ["left", "right"]
    assert left["scope"]["point_id"] == "NP-1" and right["scope"]["point_id"] == "NP-2"
    assert left["scope"]["invocation_id"] != right["scope"]["invocation_id"]
    assert left["state_version"] == right["state_version"] == 2


@pytest.mark.parametrize(("settings", "mode", "planner_fields"), [
    (None, "status_and_protocol", ("progress", "search")),
    ({"mode": "status_only", "planner_fields": ["search"]}, "status_only", ("search",)),
    ({"mode": "off"}, "off", ("progress", "search")),
])
def test_typed_and_legacy_factory_wire_roles_only(tmp_path, settings, mode, planner_fields):
    from novelty_agent_framework.config.factory import build_workflow
    from novelty_agent_framework.config.loader import legacy_shape, load_application_config

    overrides = {} if settings is None else {"project": {"workflow": {"harness_status": settings}}}
    config = load_application_config(environ={}, overrides=overrides)
    legacy = legacy_shape(config)
    if settings is None:
        legacy["workflow"].pop("harness_status", None)
    for name, source in (("typed", config), ("legacy", legacy)):
        workflow = build_workflow(source, output_root=tmp_path / name)
        status = workflow.config.harness_status
        assert status.mode == mode
        assert status.planner_fields == planner_fields
        assert status.researcher_fields == ("progress", "search", "evidence")
        assert workflow.services.search_planner.harness_status == status
        assert workflow.services.task_researcher.config.harness_status == status
        assert not isinstance(workflow.services.coordinator.model_client, StatusModelClient)
        assert not isinstance(workflow.services.point_extractor.model_client, StatusModelClient)
