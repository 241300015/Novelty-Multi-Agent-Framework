"""Provider-independent model tool-calling protocol tests."""

from __future__ import annotations

import json

import pytest

from backend.env import (
    ChatMessage,
    ModelCallOptions,
    ModelClientError,
    ModelProfile,
    ModelToolCall,
    OpenAICompatibleChatClient,
    ToolDefinition,
)


def make_client() -> OpenAICompatibleChatClient:
    return OpenAICompatibleChatClient(
        ModelProfile(
            alias="test",
            model="test-model",
            base_url="https://example.test/v1",
            api_key="test-key",
        )
    )


class FakeHTTPResponse:
    def __init__(self, payload: dict) -> None:
        self.payload = payload

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return None

    def read(self) -> bytes:
        return json.dumps(self.payload).encode()


def mock_response(monkeypatch, message: dict) -> None:
    monkeypatch.setattr(
        "backend.env.model_client.urllib.request.urlopen",
        lambda *_args, **_kwargs: FakeHTTPResponse(
            {"choices": [{"message": message}], "usage": {"total_tokens": 3}}
        ),
    )


def tool_call(call_id: str = "call_1", value: str = "hello") -> dict:
    return {
        "id": call_id,
        "type": "function",
        "function": {
            "name": "echo",
            "arguments": json.dumps({"value": value}),
        },
    }


def test_plain_text_response_remains_compatible(monkeypatch) -> None:
    mock_response(monkeypatch, {"role": "assistant", "content": "hello"})

    response = make_client().complete([ChatMessage(role="user", content="hi")])

    assert response.content == "hello"
    assert response.tool_calls == ()


def test_request_serializes_tool_definition_and_choice() -> None:
    definition = ToolDefinition(
        name="echo",
        description="Echo a value.",
        parameters={
            "type": "object",
            "properties": {"value": {"type": "string"}},
            "required": ["value"],
        },
    )

    payload = make_client()._build_payload(
        [ChatMessage(role="user", content="hi")],
        ModelCallOptions(tools=[definition], tool_choice="auto"),
    )

    assert payload["tools"] == [
        {
            "type": "function",
            "function": {
                "name": "echo",
                "description": "Echo a value.",
                "parameters": definition.parameters,
            },
        }
    ]
    assert payload["tool_choice"] == "auto"


@pytest.mark.parametrize(("model", "with_tools"), [
    ("gpt-6-luna", False), ("gpt-6-luna", True), ("other-model", False),
])
def test_completion_budget_and_tool_selection_on_wire(monkeypatch, model, with_tools):
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="role-model", model=model, base_url="https://example.test/v1",
        api_key="test-key", supported_params=frozenset({"reasoning_effort"}),
    ))
    captured = []

    def respond(request, **kwargs):
        captured.append(json.loads(request.data))
        return FakeHTTPResponse({"choices": [{"message": {"content": "ok"}}]})

    monkeypatch.setattr("backend.env.model_client.urllib.request.urlopen", respond)
    client.complete([ChatMessage("user", "input")], options=ModelCallOptions(
        max_tokens=600, temperature=0.2, extra_body={"reasoning_effort": "none"},
        tools=[ToolDefinition("read", "Read", {"type": "object"})] if with_tools else (),
        tool_choice="auto" if with_tools else "none",
    ))
    payload, = captured
    assert payload["temperature"] == 0.2 and payload["reasoning_effort"] == "none"
    if model == "gpt-6-luna":
        assert payload["max_completion_tokens"] == 600 and "max_tokens" not in payload
        if with_tools:
            assert payload["tools"] and payload["tool_choice"] == "auto"
        else:
            assert "tools" not in payload and "tool_choice" not in payload
    else:
        assert payload["max_tokens"] == 600 and "max_completion_tokens" not in payload
        assert payload["tool_choice"] == "none"


@pytest.mark.parametrize(("stage", "strict"), [
    ("routes", True), ("extractor_generate", False),
])
def test_luna_preserves_response_schema_and_caller_options(stage, strict):
    from novelty_agent_framework.core.extractor_harness import DraftPoint
    from novelty_agent_framework.schemas.planner_v1 import RouteDraftSet

    schemas = {
        "routes": RouteDraftSet.model_json_schema(),
        "extractor_generate": {
            "type": "object", "additionalProperties": False, "required": ["points"],
            "properties": {"points": {"type": "array", "items": DraftPoint.model_json_schema()}},
        },
    }
    definition = {"name": stage, "schema": schemas[stage], "strict": True}
    options = ModelCallOptions(response_format={"type": "json_schema", "json_schema": definition})
    client = OpenAICompatibleChatClient(ModelProfile(alias="agent", model="gpt-6-luna"))
    payload = client._build_payload([ChatMessage("user", "Return JSON")], options)
    assert payload["response_format"]["json_schema"] == {**definition, "strict": strict}
    assert definition["strict"] is True


@pytest.mark.parametrize("strict", [True, False])
def test_luna_root_union_keeps_dynamic_constraints_in_json_prompt(strict):
    from novelty_agent_framework.core.extractor_harness import ReviewDraft

    schema = ReviewDraft.model_json_schema()
    schema["anyOf"] = [{"properties": {"point_reviews": {"minItems": 2}}},
                       {"properties": {"read_requests": {"minItems": 1}}}]
    schema["$defs"]["ReadRequest"]["properties"]["option_id"] = {"enum": ["read-a"]}
    options = ModelCallOptions(response_format={
        "type": "json_schema", "json_schema": {"name": "review", "strict": strict, "schema": schema},
    })
    client = OpenAICompatibleChatClient(ModelProfile(alias="extractor", model="gpt-6-luna"))
    messages = [ChatMessage("user", "Review the supplied point")]
    payload = client._build_payload(messages, options)
    assert payload["response_format"] == {"type": "json_object"}
    assert json.loads(payload["messages"][-1]["content"].split("\n", 1)[1]) == schema
    assert len(payload["messages"]) == 2 and len(messages) == 1
    assert options.response_format["type"] == "json_schema"


def test_parses_one_and_multiple_tool_calls(monkeypatch) -> None:
    mock_response(
        monkeypatch,
        {
            "role": "assistant",
            "content": None,
            "tool_calls": [tool_call(), tool_call("call_2", "again")],
        },
    )

    response = make_client().complete([ChatMessage(role="user", content="echo")])

    assert response.content is None
    assert response.tool_calls == (
        ModelToolCall(id="call_1", name="echo", arguments={"value": "hello"}),
        ModelToolCall(id="call_2", name="echo", arguments={"value": "again"}),
    )


def test_serializes_assistant_tool_call_message() -> None:
    payload = make_client()._build_payload(
        [
            ChatMessage(
                role="assistant",
                content=None,
                tool_calls=(
                    ModelToolCall(
                        id="call_1", name="echo", arguments={"value": "你好"}
                    ),
                ),
            )
        ],
        ModelCallOptions(),
    )

    assert payload["messages"] == [
        {
            "role": "assistant",
            "content": None,
            "tool_calls": [
                {
                    "id": "call_1",
                    "type": "function",
                    "function": {
                        "name": "echo",
                        "arguments": '{"value": "你好"}',
                    },
                }
            ],
        }
    ]


def test_serializes_tool_result_message() -> None:
    payload = make_client()._build_payload(
        [ChatMessage(role="tool", content="ok", tool_call_id="call_1")],
        ModelCallOptions(),
    )

    assert payload["messages"] == [
        {"role": "tool", "tool_call_id": "call_1", "content": "ok"}
    ]


@pytest.mark.parametrize("arguments", ["{not valid json", "[1, 2, 3]"])
def test_malformed_or_non_object_arguments_fail(monkeypatch, arguments: str) -> None:
    malformed = tool_call()
    malformed["function"]["arguments"] = arguments
    mock_response(
        monkeypatch,
        {"role": "assistant", "content": None, "tool_calls": [malformed]},
    )

    with pytest.raises(ModelClientError, match="arguments"):
        make_client().complete([ChatMessage(role="user", content="echo")])
