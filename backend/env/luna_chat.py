"""GPT-6 Luna's official Chat Completions wire contract.

Keep provider serialization separate from the application's domain schemas.
Local/third-party deployments retain their own protocols.
"""
from copy import deepcopy
import json
from typing import Any, Mapping


def is_luna_chat(base_url: str, model: str) -> bool:
    return base_url.rstrip("/") == "https://api.openai.com/v1" and model == "gpt-6-luna"


def needs_result_wrapper(response_format: Mapping[str, Any] | None) -> bool:
    if not response_format or response_format.get("type") != "json_schema":
        return False
    contract = response_format.get("json_schema", {})
    return contract.get("strict") is True and "anyOf" in contract.get("schema", {})


def _strict_schema(schema: dict) -> dict:
    """Normalize schema nodes, preserving constraints, references and annotations."""
    node = deepcopy(schema)
    node.pop("default", None)
    if "type" not in node:
        if "properties" in node:
            node["type"] = "object"
        elif isinstance(node.get("const"), str) or (
            node.get("enum") and all(isinstance(value, str) for value in node["enum"])
        ):
            node["type"] = "string"
    if node.get("type") == "object":
        node["required"] = list(node.get("properties", {}))
        node["additionalProperties"] = False
    for keyword in ("properties", "$defs", "definitions"):
        if keyword in node:
            node[keyword] = {name: _strict_schema(child) for name, child in node[keyword].items()}
    if isinstance(node.get("items"), dict):
        node["items"] = _strict_schema(node["items"])
    for keyword in ("anyOf", "oneOf", "allOf", "prefixItems"):
        if keyword not in node:
            continue
        branches = []
        for branch in node[keyword]:
            # Extractor branches refine parent fields (e.g. maxItems) without
            # repeating their types. OpenAI needs complete schemas per branch.
            if node.get("type") == "object" and "properties" in branch:
                complete = {key: deepcopy(value) for key, value in node.items()
                            if key not in ("anyOf", "oneOf", "allOf", "$defs")}
                properties = complete.get("properties", {})
                for name, constraints in branch["properties"].items():
                    properties[name] = {**properties.get(name, {}), **constraints}
                complete.update({key: value for key, value in branch.items() if key != "properties"})
                complete["properties"] = properties
                branch = complete
            branches.append(_strict_schema(branch))
        node[keyword] = branches
    return node


def _mark_stable_prefix(payload, message_count):
    # Retain earlier breakpoints as history grows, up to Chat Completions'
    # four-breakpoint limit. The transient runtime user message stays outside.
    messages = payload["messages"][:message_count]
    user_history = [message for message in messages if message.get("role") == "user"]
    marked = False
    for index in (0, 2, 6, 12):
        if index >= len(user_history):
            break
        message = user_history[index]
        if isinstance(message.get("content"), str) and message["content"]:
            message["content"] = [{"type": "text", "text": message["content"],
                                   "prompt_cache_breakpoint": {"mode": "explicit"}}]
            marked = True
    if marked:
        payload.setdefault("prompt_cache_options", {"mode": "explicit", "ttl": "30m"})


def prepare_luna_payload(payload: dict, *, stable_prefix_messages: int = 0) -> dict:
    """Adapt an already merged request; never mutate caller-owned schemas."""
    if "max_tokens" in payload:
        payload["max_completion_tokens"] = payload.pop("max_tokens")
    payload.setdefault("reasoning_effort", "none")
    if not payload.get("tools"):
        payload.pop("tool_choice", None)
        if stable_prefix_messages:
            _mark_stable_prefix(payload, stable_prefix_messages)
    return prepare_strict_format(payload, stable_menu=True)


def prepare_strict_format(payload: dict, *, stable_menu: bool) -> dict:
    """Normalize Chat Completions strict schemas without changing domain types."""
    fmt = payload.get("response_format")
    if fmt and fmt.get("type") == "json_schema" and fmt.get("json_schema", {}).get("strict") is True:
        contract = deepcopy(fmt["json_schema"])
        schema = _strict_schema(contract["schema"])
        if (stable_menu and contract.get("name") == "harness_decision"
                and set(schema.get("properties", {})) == {"option_id"}):
            selection = schema["properties"]["option_id"]
            if selection.get("type") == "string":
                # Structured output participates in the provider's prefix. The
                # runtime menu and resolver still constrain valid option IDs.
                selection.pop("enum", None)
        if needs_result_wrapper(fmt):
            definitions = schema.pop("$defs", None)
            schema = {"type": "object", "properties": {"result": schema},
                      "required": ["result"], "additionalProperties": False}
            if definitions:
                schema["$defs"] = definitions
        contract["schema"] = schema
        payload["response_format"] = {**fmt, "json_schema": contract}
    return payload


def unwrap_luna_content(content: str | None) -> str | None:
    if content is None:
        return None
    try:
        parsed = json.loads(content)
    except (ValueError, TypeError):
        return content  # Existing domain validation owns malformed responses.
    if isinstance(parsed, dict) and set(parsed) == {"result"}:
        return json.dumps(parsed["result"], ensure_ascii=False)
    return content
