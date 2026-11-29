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
