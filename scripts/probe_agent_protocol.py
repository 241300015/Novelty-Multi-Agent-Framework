"""Exercise one Chat deployment with synthetic data and no fallback or retry."""

from __future__ import annotations

import argparse
from collections.abc import Mapping
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import secrets
import sys
from urllib.parse import urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend" / "src")]

from backend.env import (
    ChatMessage, ModelCallOptions, ModelClientError, ModelProfile, ModelTransportTimeout,
    OpenAICompatibleChatClient, ToolDefinition, reset_model_call_observer,
    set_model_call_observer,
)
from novelty_agent_framework.config import build_model_registry, load_application_config


LOCAL = ROOT / "config/profiles/local-dev-4b.json"
READ = ToolDefinition("read_page", "Read a synthetic page by key.", {
    "type": "object", "properties": {"key": {"type": "string"}},
    "required": ["key"], "additionalProperties": False,
})
TOOLS = ModelCallOptions(temperature=0, max_tokens=512, tools=(READ,), tool_choice="auto")


class Mismatch(ValueError):
    """A failed assertion about the public protocol, safe to log."""


def require(condition, code):
    if not condition:
        raise Mismatch(code)


def answer(response):
    require(not response.tool_calls, "unexpected_tool_calls")
    require(response.raw["choices"][0].get("finish_reason") == "stop", "incomplete_answer")
    return (response.content or "").strip()


def pair(messages, response, results):
    calls = response.tool_calls
    require(response.raw["choices"][0].get("finish_reason") == "tool_calls", "expected_tool_finish")
    require(len(calls) == len(results), "wrong_call_count")
    require(all(c.id.strip() for c in calls), "empty_call_id")
    require(len({c.id for c in calls}) == len(calls), "duplicate_call_id")
    pending = dict(results)
    messages.append(ChatMessage("assistant", response.content, calls))
    for call in calls:
        key = call.arguments.get("key")
        require(call.name == READ.name and isinstance(key, str) and
                call.arguments == {"key": key} and key in pending, "unexpected_read")
        messages.append(ChatMessage("tool", json.dumps(pending.pop(key)), tool_call_id=call.id))


def chain(client, *, status=False):
    messages = [ChatMessage("user",
        "Use read_page with key start, then read the key in next_key. "
        "After both reads return only the final value, with no punctuation.")]
    key = secrets.token_hex(6)
    first = client.complete(messages, options=TOOLS)
    pair(messages, first, {"start": {"next_key": key}})
    value = secrets.token_hex(6)
    second = client.complete(messages, options=TOOLS)
    observation = {"value": value}
    if status:
        observation["agent_status"] = {"reads": 2}
    pair(messages, second, {key: observation})
    final = client.complete(messages, options=TOOLS)
    require(answer(final) == value, "wrong_final_value")
    if status:
        messages.extend([ChatMessage("assistant", final.content),
                         ChatMessage("user", "What was next_key in the first observation? "
                                    "Return only its exact value without using tools.")])
        require(answer(client.complete(messages, options=TOOLS)) == key, "lost_user_followup")


def multi(client):
    messages = [ChatMessage("user", "Call read_page twice in one response for keys red and blue. "
                            "After seeing both results return the two values in red blue order "
                            "separated by one space, nothing else.")]
    values = {k: {"value": secrets.token_hex(4)} for k in ("red", "blue")}
    pair(messages, client.complete(messages, options=TOOLS), values)
    expected = " ".join(item["value"] for item in values.values())
    require(answer(client.complete(messages, options=TOOLS)) == expected, "wrong_multi_result")


def json_answer(client, *, with_tools=False, schema=False):
    value = secrets.token_hex(4)
    field = "value"
    prompt = f'Return exactly this JSON: {{"value":"{value}"}}'
    response_format = {"type": "json_object"}
    if schema:
        # Only the schema supplies the key. Echoing the prompt cannot satisfy this check.
        field = "value_" + secrets.token_hex(3)
        prompt = f"Return the string {value} in the single required JSON field."
        response_format = {"type": "json_schema", "json_schema": {
            "name": "observation", "strict": True, "schema": {
                "type": "object", "properties": {field: {"type": "string"}},
                "required": [field], "additionalProperties": False,
            },
        }}
    options = replace(TOOLS, tools=(READ,) if with_tools else (), tool_choice="none" if with_tools else None,
                      response_format=response_format)
    response = client.complete([ChatMessage("user", prompt)], options=options)
    try:
        parsed = json.loads(answer(response))
    except json.JSONDecodeError as exc:
        raise Mismatch("invalid_json") from exc
    require(parsed == {field: value}, "wrong_json_value")


def thinking(client, enabled):
    options = ModelCallOptions(temperature=0, max_tokens=256, extra_body={
        "chat_template_kwargs": {"enable_thinking": enabled}, "reasoning_budget_tokens": 64,
    })
    response = client.complete([ChatMessage("user", "What is 13+8? Return the number only.")],
                               options=options)
    require(answer(response) == "21", "wrong_arithmetic")
    visible = response.raw["choices"][0]["message"].get("reasoning_content")
    require(visible is None or isinstance(visible, str), "malformed_reasoning_field")
    require(bool(visible and visible.strip()) == enabled, "thinking_field_mismatch")


def llama_metadata(profile):
    base = profile.base_url.rstrip("/")
    require(base.endswith("/v1"), "llama_requires_v1")

    def get(url):
        request = Request(url, headers={"Authorization": f"Bearer {profile.api_key}"})
        with urlopen(request, timeout=10) as response:
            return json.load(response)

    models = get(base + "/models")["data"]
    selected = [m for m in models if m["id"] == profile.model]
    require(len(selected) == 1, "expected_model_not_listed")
    window = selected[0]["meta"]["n_ctx"]
    props = get(base[:-3] + "/props")
    return {"n_ctx": window, "build": props.get("build_info"),
            "template_sha256": hashlib.sha256(props["chat_template"].encode()).hexdigest(),
            "declares_preserve_reasoning": props.get("chat_template_caps", {}).get("supports_preserve_reasoning")}


def token_counts(usage):
    """Retain numeric Chat usage, including reported zeroes, without provider extensions."""
    counts = {}
    for key, value in (usage or {}).items():
        if key.endswith("_tokens") and type(value) is int and value >= 0:
            counts[key] = value
        elif key.endswith("_tokens_details") and isinstance(value, Mapping):
            details = token_counts(value)
            if details:
                counts[key] = details
    return counts or None


def record(calls, event):
    """Keep synthetic requests, public replies and usage. Never persist raw reasoning or HTTP errors."""
    if event.phase == "START":
        calls.append({"call_id": event.call_id, "operation_id": event.operation_id,
                      "attempt_number": event.attempt_number, "request": event.request_payload,
                      "transport_invoked": False, "usage": None})
    elif event.phase == "TRANSPORT_INVOKED":
        calls[-1].update(transport_invoked=True, request_body_sha256=event.details["request_body_sha256"])
    elif event.phase == "RESPONSE_HEADERS":
        calls[-1].update(http_status=event.details.get("http_status"),
                         provider_request_id=event.details.get("provider_request_id"))
    elif event.phase == "RESPONSE_PARSED":
        # The client has already removed private fields, before validating tool arguments.
        details = event.details
        calls[-1].update(public_message=event.wire_message, usage=token_counts(event.provider_usage),
                         model=details.get("response_model"), response_id=details.get("response_id"),
                         fingerprint=details.get("system_fingerprint"), finish_reason=details.get("finish_reason"),
                         reasoning_present=details.get("reasoning_present"))
    elif event.phase == "COMPLETE":
        row = calls[-1]
        row["duration_ms"] = event.duration_ms
        if event.response:
            field = event.response.raw["choices"][0]["message"].get("reasoning_content")
            row["reasoning_content_nonempty"] = isinstance(field, str) and bool(field.strip())


def probe(profile, *, llama=False, extended=False):
    """Use the project's transport directly so there is no account or deployment fallback."""
    if llama:
        profile = replace(profile, supported_params=profile.supported_params |
                          {"chat_template_kwargs", "reasoning_budget_tokens"})
    client = OpenAICompatibleChatClient(profile)
    checks = {}
    report = {"utc": datetime.now(timezone.utc).isoformat(), "base_url": profile.base_url,
              "model": profile.model, "api": "chat/completions", "checks": checks,
              "client_sha256": hashlib.sha256((ROOT / "backend/env/model_client.py").read_bytes()).hexdigest(),
              "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "reasoning_preservation": "unknown", "interleaved_thinking": "unknown",
              "history": "public content and parsed tool calls only"}

    def metadata():
        report["llama"] = llama_metadata(profile)
        if profile.alias != "probe":
            require(report["llama"]["n_ctx"] == profile.context_window, "window_mismatch")

    cases = {}
    if llama:
        cases["deployment"] = metadata
    cases.update(two_reads=lambda: chain(client), json_object=lambda: json_answer(client),
                 json_with_tools_none=lambda: json_answer(client, with_tools=True))
    if extended:
        cases.update(json_schema=lambda: json_answer(client, schema=True),
                     multi_call=lambda: multi(client), status_and_followup=lambda: chain(client, status=True))
    if llama:
        cases.update(thinking_off=lambda: thinking(client, False), thinking_on=lambda: thinking(client, True))
    checks.update({name: {"status": "not_run", "calls": []} for name in cases})
    for name, check in cases.items():
        row = checks[name]
        calls = row["calls"]
        token = set_model_call_observer(lambda event: record(calls, event))
        try:
            check()
            require(name == "deployment" or calls, "missing_transport_record")
            require(all(call.get("model") for call in calls), "missing_response_model")
            if llama:
                require(all(call["model"] == profile.model for call in calls), "wrong_response_model")
            row["status"] = "pass"
        except Mismatch as exc:
            row.update(status="fail", reason=str(exc))
        except (ModelClientError, OSError, ValueError, TypeError, KeyError) as exc:
            code = getattr(exc.__cause__, "code", None) or getattr(exc, "code", None)
            row.update(status="fail", reason=getattr(exc, "failure_reason", None) or type(exc).__name__,
                       cause=type(exc.__cause__).__name__ if exc.__cause__ else None, http_status=code)
            if (code in (401, 402, 403, 429) or isinstance(exc, (OSError, ModelTransportTimeout))
                    or row["reason"] == "model.transport"):
                break
        finally:
            reset_model_call_observer(token)
        if name == "deployment" and row["status"] == "fail":
            break
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", help="Explicit Chat API root, e.g. https://api.openai.com/v1")
    parser.add_argument("--model", help="Model ID. Omit all three endpoint flags to use a profile.")
    parser.add_argument("--profile", type=Path, help="Use this profile's Researcher deployment (default local-dev-4b)")
    parser.add_argument("--key-env", help="Environment variable name for this endpoint")
    parser.add_argument("--llama", action="store_true", help="Also check llama.cpp metadata and thinking toggle")
    parser.add_argument("--extended", action="store_true", help="Also check JSON Schema, multi-call and status/user follow-up")
    parser.add_argument("--output", type=Path, required=True, help="New JSON file. Existing captures are preserved.")
    args = parser.parse_args(argv)
    if any((args.base_url, args.model, args.key_env)):
        if args.profile or not all((args.base_url, args.model, args.key_env)):
            parser.error("supply --base-url, --model and --key-env together")
        profile = ModelProfile(alias="probe", model=args.model, base_url=args.base_url,
                               api_key=os.getenv(args.key_env))
    else:
        config = load_application_config(profile_path=args.profile or LOCAL, environ={})
        profile = build_model_registry(config).client_for(config.researcher.model.alias).profile
    parts = urlsplit(profile.base_url)
    if (not parts.hostname or parts.username is not None or parts.query or parts.fragment or
            not (parts.scheme == "https" or
                 (parts.scheme == "http" and parts.hostname in {"localhost", "127.0.0.1", "::1"}))):
        parser.error("use HTTPS (or loopback HTTP), without credentials, query or fragment")
    if not profile.api_key:
        parser.error("missing deployment credential")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.output.open("x", encoding="utf-8") as output:
            report = probe(profile, llama=args.llama, extended=args.extended)
            json.dump(report, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except FileExistsError:
        parser.error("choose a fresh --output")
    print(json.dumps({name: row["status"] for name, row in report["checks"].items()}))
    return int(any(row["status"] != "pass" for row in report["checks"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
