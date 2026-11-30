"""P3-only adaptation for Ollama 0.24.0's anchored-pattern requirement."""

from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy

from backend.env.model_client import OpenAICompatibleChatClient
from novelty_agent_framework.core.research_card_harness import selection_schema

from .qwen import MODEL_ALIAS, MODEL_ID, resolve_qwen_overlay


def _selection_without_pattern(payload):
    response_format = payload.get("response_format") or {}
    request = response_format.get("json_schema") or {}
    if (
        response_format.get("type") != "json_schema"
        or request.get("name") != "research_card_selection"
        or request.get("strict") is not True
    ):
        return payload

    schema = request.get("schema")
    try:
        options = schema["$defs"]["ResearchQuoteSelection"]["properties"]["option_id"]["enum"]
        reason = schema["properties"]["no_evidence_reason"]["anyOf"][0]
    except (KeyError, TypeError, IndexError):
        return payload
    if (
        not isinstance(options, list)
        or reason != {"type": "string", "minLength": 1, "pattern": r"\S"}
        or schema != selection_schema(options)
    ):
        return payload

    adapted = deepcopy(payload)
    schema = adapted["response_format"]["json_schema"]["schema"]
    del schema["properties"]["no_evidence_reason"]["anyOf"][0]["pattern"]
    return adapted


@contextmanager
def compatible_wire():
    """Activate the fallback-free Qwen P3 wire adaptation in this run's context."""
    local_endpoint = resolve_qwen_overlay()["models"][MODEL_ALIAS]["base_url"]
    client_class = OpenAICompatibleChatClient
    original_builder = client_class._build_payload
    active = ContextVar("p3_qwen_wire_compatibility", default=False)

    def build_payload(client, messages, options):
        payload = original_builder(client, messages, options)
        profile = client.profile
        if (
            active.get()
            and profile.alias == MODEL_ALIAS
            and profile.model == MODEL_ID
            and profile.base_url.rstrip("/") == local_endpoint
        ):
            return _selection_without_pattern(payload)
        return payload

    token = active.set(True)
    client_class._build_payload = build_payload
    try:
        yield
    finally:
        client_class._build_payload = original_builder
        active.reset(token)
