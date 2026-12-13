"""Exercise Luna's wire contract at the actual chat transport boundary."""
from copy import deepcopy
import json

import pytest

from backend.env import ChatMessage, ModelCallOptions, ModelProfile, OpenAICompatibleChatClient
from novelty_agent_framework.core.extractor_harness import DraftPoint, ExtractorHarness


def client(endpoint="https://api.openai.com/v1", model="gpt-6-luna"):
    return OpenAICompatibleChatClient(ModelProfile(
        alias="luna", model=model, base_url=endpoint, api_key="test-only",
        supported_params=frozenset({"reasoning_effort"}),
        defaults={"max_tokens": 2048},
    ))


def test_real_transport_sends_completion_limit_and_omits_empty_tool_choice(monkeypatch):
    class Response:
        def __enter__(self): return self
        def __exit__(self, *args): pass
        def read(self):
            return json.dumps({"choices": [{"message": {"content": "ok"}}],
                               "usage": {"prompt_tokens": 9, "completion_tokens": 1}}).encode()

    def send(request, **kwargs):
        payload = json.loads(request.data)
        assert "max_tokens" not in payload
        assert payload["max_completion_tokens"] == 4096
        assert "tool_choice" not in payload
        assert payload["reasoning_effort"] == "none"
        return Response()

    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", send)
    response = client().complete([ChatMessage("user", "hello")],
                                options=ModelCallOptions(max_tokens=4096, tools=(), tool_choice="none"))
    assert response.content == "ok" and response.usage["prompt_tokens"] == 9


@pytest.mark.parametrize("endpoint,model", [
    ("http://localhost:8000/v1", "gpt-6-luna"),
    ("https://example.test/v1", "gpt-6-luna"),
    ("https://api.openai.com/v1", "gpt-4o"),
])
def test_other_deployments_keep_their_existing_parameters(endpoint, model):
    payload = client(endpoint, model)._build_payload([], ModelCallOptions(tool_choice="none"))
    assert payload["max_tokens"] == 2048
    assert "max_completion_tokens" not in payload


def test_actual_extractor_generation_schema_requires_all_fields_without_mutation():
    schema = DraftPoint.model_json_schema()
    original = deepcopy(schema)
    fmt = {"type": "json_schema", "json_schema": {"name": "point", "strict": True, "schema": schema}}
    wire = client()._build_payload([], ModelCallOptions(response_format=fmt))["response_format"]["json_schema"]["schema"]
    assert set(wire["required"]) == set(wire["properties"])
    assert "default" not in wire["properties"]["claim_en"]
    assert schema == original


def test_extractor_review_union_retains_reading_constraints_and_unwraps_response(monkeypatch):
    harness = ExtractorHarness(None)
    harness.points = {"NP-1": None}
    harness._sources = lambda: ["S1"]
    schema = harness._response_schema("review", {
        "comparison_options": [], "reader_options": [{"option_id": "R1"}],
    })
    original = deepcopy(schema)
    fmt = {"type": "json_schema", "json_schema": {"name": "review", "strict": True, "schema": schema}}
    answer = {"point_reviews": [], "missing_contributions": [],
              "read_requests": [{"option_id": "R1", "reason": "read"}], "comparisons": []}

    class Response:
        def __enter__(self): return self
        def __exit__(self, *args): pass
        def read(self):
            return json.dumps({"choices": [{"message": {"content": json.dumps({"result": answer})}}],
                               "usage": {"prompt_tokens": 20, "completion_tokens": 30}}).encode()

    def send(request, **kwargs):
        wire = json.loads(request.data)["response_format"]["json_schema"]["schema"]
        assert "anyOf" not in wire
        union = wire["properties"]["result"]
        read = union["anyOf"][1]
        assert read["type"] == "object"
        assert set(read["required"]) == set(union["properties"])
        assert read["properties"]["read_requests"]["type"] == "array"
        assert read["properties"]["read_requests"]["minItems"] == 1
        assert read["properties"]["point_reviews"]["maxItems"] == 0
        assert "$defs" in wire
        return Response()

    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", send)
    response = client().complete([], options=ModelCallOptions(response_format=fmt))
    assert json.loads(response.content) == answer
    assert "result" in json.loads(response.raw["choices"][0]["message"]["content"])
    assert response.usage["completion_tokens"] == 30
    assert schema == original


def test_luna_text_menus_keep_the_same_wire_schema_and_prefix(monkeypatch):
    import asyncio
    from novelty_agent_framework.core.tool_call_harness import ToolCallHarness, ToolCallHarnessConfig
    from novelty_agent_framework.tools import ResearcherToolRegistry
    from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy
    from test_context_admission import Response, chat_response
    from test_research_reading_policy import Database, Reader, task_scope

    requests = []

    def transport(request, **_):
        wire = json.loads(request.data)
        requests.append(wire)
        menu = json.loads(wire["messages"][-1]["content"].splitlines()[1])
        preferred = next((key for key, label in menu.items() if "Keep as EvidenceCard" in label or "Stop discovery" in label), None)
        # Search the first offered route before stopping at the next boundary.
        key = (preferred if len(requests) > 1 else None) or next(iter(menu))
        raw = chat_response()
        raw["choices"][0]["message"]["content"] = json.dumps({"option_id": key})
        return Response(raw)

    monkeypatch.setattr("urllib.request.urlopen", transport)
    harness = ToolCallHarness(client(), ResearcherToolRegistry([Database(), Reader()]),
        action_policy_factory=lambda registry, scope: ResearchReadingPolicy(registry, scope, full_text_limit=0),
        config=ToolCallHarnessConfig(text_choices=True, defer_final_output=True))
    result = asyncio.run(harness.run(system_prompt="stable system", initial_user_message="stable task",
                                     scope=task_scope()))
    assert len(requests) == result.turns_used == 5 and result.tool_calls_used == 3
    auto, = [event for event in result.trace if event.kind == "automatic_selection"]
    assert auto.message is None
    assert not any(auto.tool_call.arguments["option_id"] in str(req["messages"]) for req in requests)
    for request in requests:
        assert request["prompt_cache_options"] == {"mode": "explicit", "ttl": "30m"}
        assert request["messages"][1]["content"] == [
            {"type": "text", "text": "stable task", "prompt_cache_breakpoint": {"mode": "explicit"}}]
        assert isinstance(request["messages"][-1]["content"], str)
    assert sum(isinstance(message["content"], list) for message in requests[-1]["messages"]) == 2
    assert len({req["messages"][-1]["content"].splitlines()[1] for req in requests}) > 1
    for first, second in zip(requests, requests[1:]):
        prefix = first["messages"][:-1]
        assert prefix == second["messages"][:len(prefix)]
        assert first["response_format"] == second["response_format"]


def test_prompt_cache_breakpoints_are_bounded_and_stable_across_long_history():
    messages = [ChatMessage("system", "fixed system")] + [ChatMessage("user", f"history {i}")
                for i in range(20)]
    options = ModelCallOptions(stable_prefix_messages=20)
    wire = client()._build_payload(messages, options)
    assert sum(isinstance(message["content"], list) for message in wire["messages"]) == 4
    assert wire["messages"][-1]["content"] == "history 19"
    other = client("http://localhost:8000/v1")._build_payload(messages, options)
    assert "prompt_cache_options" not in other and other["messages"][1]["content"] == "history 0"


def test_astra_low_preserves_menu_and_uses_no_explicit_breakpoints():
    fmt = {"type": "json_schema", "json_schema": {
        "strict": True, "name": "harness_decision", "schema": {
            "type": "object", "properties": {"option_id": {"type": "string", "enum": ["a"]}}}}}
    payload = client(model="gpt-6.3-astra")._build_payload(
        [ChatMessage("user", "select")], ModelCallOptions(response_format=fmt, tool_choice="none"))
    assert payload["reasoning_effort"] == "low"
    assert payload["max_completion_tokens"] == 2048
    assert not {"max_tokens", "temperature", "tool_choice", "prompt_cache_options"} & payload.keys()
    assert payload["response_format"]["json_schema"]["schema"]["properties"]["option_id"]["enum"] == ["a"]
    other = client("http://localhost:8000/v1", "gpt-6.3-astra")._build_payload([], ModelCallOptions())
    assert other["max_tokens"] == 2048


def test_luna_profile_enables_planner_schema_without_top_level_report_schema():
    from pathlib import Path
    from novelty_agent_framework.config import load_application_config

    config = load_application_config(profile_path=Path("config/profiles/openai-gpt6-luna.json"), environ={})
    profile = config.models[config.search_planner.model.alias]
    chat = OpenAICompatibleChatClient(ModelProfile(
        alias="luna", model=profile.model, base_url=str(profile.base_url),
        supported_params=frozenset(profile.supported_params)))
    assert chat.supports_structured_response
    report = chat._build_payload([], ModelCallOptions(
        response_format={"type": "json_object"}, extra_body={"json_schema": {"type": "object"}}))
    assert "json_schema" not in report
    assert report["response_format"] == {"type": "json_object"}
