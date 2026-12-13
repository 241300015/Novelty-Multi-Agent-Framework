"""Wire contract shared by the Phase 2 Harness and main's DEV deployments."""
from __future__ import annotations

import asyncio
import json
from pathlib import Path

import pytest

from novelty_agent_framework.config import build_workflow, load_application_config
from novelty_agent_framework.core.harness_status import STATUS_PREFIX, status_invocation
from novelty_agent_framework.core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig
from novelty_agent_framework.schemas import ReportNarrativeDraft
from test_context_admission import Response
from test_context_projection import Registry, scope
from test_coordinator_json_robustness import _brief, _paper, _report_json, _review
from test_harness_status_v03 import _payload, _snapshot
from test_independent_search_routes import POINT, TASK, route_payload


def capture_dev_wire(profile, output_root, monkeypatch):
    """Run the configured roles against the same fixed Chat Completions transport."""
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "fixture-only")
    config = load_application_config(
        profile_path=Path("config/profiles") / f"{profile}.json", environ={}
    )
    assert config.models[config.search_planner.model.alias].context_window == 65536
    workflow = build_workflow(config, output_root=output_root)
    requests = []
    replies = iter([
        _payload(content=json.dumps({r.pop("level"): r for r in route_payload()["routes"]})),
        _payload(call=("reader", {"artifact_id": "artifact", "max_chars": 1})),
        _payload(content="done"),
        _payload(content=_report_json()),
    ])

    def respond(request, **_):
        requests.append(json.loads(request.data))
        return Response(next(replies))

    monkeypatch.setattr("urllib.request.urlopen", respond)
    services = workflow.services
    assert services.search_planner.plan(POINT, TASK).task_id == TASK.task_id
    harness = ToolCallHarness(
        services.task_researcher.model_client, Registry(),
        config=ToolCallHarnessConfig(max_turns=1, finalize_on_budget=True),
    )
    with status_invocation(workflow.config.harness_status, role="researcher", task=TASK, run_id="p3-fixture"):
        researched = asyncio.run(harness.run(
            system_prompt="fixed researcher tool fixture", initial_user_message="inspect the material",
            scope=scope(),
        ))
        assert researched.final_content == "done"
        draft = services.coordinator.synthesize_draft(
            _paper(), brief=_brief(), evidence=[], novelty_reviews=[_review()],
            rejected_evidence=[], insufficient_final_evidence_points=[],
        )
    assert [item.novelty_point_id for item in draft.conclusions] == ["NP-1"]
    return requests


@pytest.mark.parametrize(("profile", "model"), [("local-dev-4b", "DEV-4B"), ("local-dev-9b", "DEV-9B")])
def test_dev_profile_preserves_status_tool_pairing_and_report_schema(profile, model, tmp_path, monkeypatch):
    planner, first, finish, report = capture_dev_wire(profile, tmp_path, monkeypatch)
    assert {request["model"] for request in (planner, first, finish, report)} == {model}
    assert planner["response_format"]["type"] == "json_schema"
    draft = planner["response_format"]["json_schema"]
    assert draft["strict"] and draft["name"] == "FB4RouteDraftSet"
    assert draft["schema"]["required"] == ["direct_precedent", "similar_mechanism", "similar_effect"]
    status_keys = {"progress", "search", "evidence", "semantics"}
    assert set(_snapshot(planner)) & status_keys == {"progress", "search"}
    assert set(_snapshot(first)) & status_keys == {"progress", "search", "evidence"}
    assert _snapshot(first)["state_version"] < _snapshot(finish)["state_version"]
    for payload in (planner, first, finish):
        assert sum(str(message["content"]).count(STATUS_PREFIX) for message in payload["messages"]) == 1
    assistant, tool, tail = finish["messages"][-3:]
    assert (assistant["role"], tool["role"], tail["role"]) == ("assistant", "tool", "user")
    assert assistant["tool_calls"][0]["id"] == tool["tool_call_id"]
    assert "tools" in first and "tools" not in finish
    assert report["response_format"] == {"type": "json_object"}
    assert report["json_schema"] == ReportNarrativeDraft.model_json_schema()
    assert all(STATUS_PREFIX not in str(message["content"]) for message in report["messages"])
