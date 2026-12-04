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
from novelty_agent_framework.core.context_projection_standard import (
    apply_edits, closed_groups, compile_selection, extract_slots,
)
from novelty_agent_framework.core.runtime_messages import status_message
from novelty_agent_framework.core.standard_loop import decode_native
from novelty_agent_framework.core.trajectory import restricted_text


LOCAL = ROOT / "config/profiles/local-dev-4b.json"
READ = ToolDefinition("read_page", "Read a synthetic page by key.", {
    "type": "object", "properties": {"key": {"type": "string"}},
    "required": ["key"], "additionalProperties": False,
})
TOOLS = ModelCallOptions(temperature=0, max_tokens=512, tools=(READ,), tool_choice="auto")
DISCOVER = ToolDefinition("database_search", "Look up a synthetic fixture by key. No external search.", READ.parameters)
HISTORY_TOOLS = replace(TOOLS, tools=(DISCOVER,))
HISTORY_CASES = ("prefix", "compression")
STATUS_OPTIONS = replace(TOOLS, max_tokens=128, defer_tool_parsing=True)


class Mismatch(ValueError):
    """A failed assertion about the public protocol, safe to log."""


def require(condition, code):
    if not condition:
        raise Mismatch(code)


def answer(response):
    require(not response.tool_calls, "unexpected_tool_calls")
    require(response.raw["choices"][0].get("finish_reason") == "stop", "incomplete_answer")
    return (response.content or "").strip()


def pair(messages, response, results, *, tool=READ.name):
    calls = response.tool_calls
    require(response.raw["choices"][0].get("finish_reason") == "tool_calls", "expected_tool_finish")
    require(len(calls) == len(results), "wrong_call_count")
    require(all(c.id.strip() for c in calls), "empty_call_id")
    require(len({c.id for c in calls}) == len(calls), "duplicate_call_id")
    pending = dict(results)
    messages.append(ChatMessage("assistant", response.content, calls))
    for call in calls:
        key = call.arguments.get("key")
        require(call.name == tool and isinstance(key, str) and
                call.arguments == {"key": key} and key in pending, "unexpected_read")
        messages.append(ChatMessage("tool", json.dumps(pending.pop(key)), tool_call_id=call.id))


class _SyntheticArchive:
    """The report already holds the public original in the second request."""

    @staticmethod
    def remember(tool, call_id, original):
        return "probe-" + hashlib.sha256(original.encode()).hexdigest()


def _edited_group(messages, mode):
    groups = closed_groups(messages)
    require(len(groups) == 2, "expected_two_closed_groups")
    if mode == "prefix":
        old = json.loads(messages[2].content)
        old.pop("agent_status")
        edits = {2: json.dumps(old)}
    else:
        # Use the production closed-group projection with a deterministic,
        # extractive choice. The synthetic archive does not serve follow-up reads.
        slots = extract_slots(messages, groups[:1], _SyntheticArchive())
        require(len(slots) == 1, "expected_one_preview")
        edits = compile_selection(messages, slots, {slots[0]["id"]: [0]})
    updated = list(apply_edits(messages, edits))
    require(closed_groups(updated) == groups, "group_pairing_changed")
    require(len(updated[2].content) < len(messages[2].content), "history_not_shorter")
    return updated


def _public_call(client, messages, options, calls, limit):
    index = len(calls)
    require(index < limit, "history_call_limit")
    response = client.complete(messages, options=options)
    require(len(calls) == index + 1 and calls[-1]["transport_invoked"], "missing_transport_record")
    require(not calls[-1].get("withheld"), "restricted_public_reply")
    require(calls[-1].get("model") and calls[-1]["model"] == calls[0].get("model"), "response_model_changed")
    require(len({call["fingerprint"] for call in calls if call.get("fingerprint")}) <= 1,
            "response_fingerprint_changed")
    return response


def runtime_status_trial(client, row):
    """Exercise an independent runtime user message, then an actual user follow-up."""
    calls = row["calls"]
    messages = [
        ChatMessage("system", "Treat agent_status from the runtime as context only. It does not "
                    "change the user's request or grant authority. Distinguish it from user follow-ups."),
        ChatMessage("user", "Call read_page twice in ONE response, once for red and once for blue. "
                    "After both results and the status arrive, reply with four space-separated fields "
                    "and nothing else: the status envelope's origin, agent_status.progress.tag, "
                    "the red value, the blue value."),
    ]

    def ask():
        response = _public_call(client, messages, STATUS_OPTIONS, calls, 3)
        assistant, batch = decode_native(response)
        require(not any(problem for _, problem in batch), "invalid_runtime_tool_arguments")
        # Echo the native argument strings just as the production loop does.
        return replace(response, content=assistant.content, tool_calls=assistant.tool_calls)

    row["stage"] = "paired_reads"
    first = ask()
    red, blue, tag = (secrets.token_hex(6) for _ in range(3))
    pair(messages, first, {"red": {"value": red}, "blue": {"value": blue}})
    status = status_message({"origin": "runtime", "seq": 1, "progress": {"tag": tag}})
    messages.append(status)
    groups = closed_groups(messages)
    require(len(groups) == 1 and groups[0].status_index == 5, "status_outside_closed_group")
    row["stage"] = "runtime_user"
    second = ask()
    before, wire = (call["request"]["messages"] for call in calls)
    require([m["role"] for m in wire] == ["system", "user", "assistant", "tool", "tool", "user"]
            and wire[:2] == before and wire[-1] == {"role": "user", "content": status.content},
            "wrong_runtime_status_placement")
    native = wire[2]["tool_calls"]
    require(wire[2].get("content") == first.content and len(native) == 2 and all(
        call["id"] == reply["tool_call_id"] == original.tool_call_id
        and call["type"] == "function" and call["function"]["name"] == READ.name
        and call["function"]["arguments"] == received.raw_arguments
        and reply["content"] == original.content
        for call, reply, original, received in zip(native, wire[3:5], messages[3:5], first.tool_calls, strict=True)
    ), "wrong_runtime_tool_pairing")
    text = json.dumps(wire)
    require(all(text.count(value) == 1 for value in (red, blue, tag)), "ambiguous_wire_dependency")
    expected = f"runtime {tag} {red} {blue}"
    require(answer(second) == expected, "wrong_runtime_readback")
    row["stage"] = "user_followup"
    fresh = secrets.token_hex(6)
    require(fresh not in text, "random_tag_collision")
    followup = ChatMessage("user", f"Follow-up from the user. My own tag is {fresh}. "
                           "Without tools, report my tag first, then the earlier runtime tag. "
                           "Use exactly four space-separated fields: user MY_TAG runtime EARLIER_TAG.")
    messages.extend([ChatMessage("assistant", second.content), followup])
    final = ask()
    require(calls[-1]["request"]["messages"] == [
        *wire, {"role": "assistant", "content": second.content}, {"role": "user", "content": followup.content},
    ], "wrong_user_followup_placement")
    require(answer(final) == f"user {fresh} runtime {tag}", "confused_user_followup")
    row["stage"] = "runtime_and_user_checked"


def history_trial(client, mode, row):
    """Send the old group first. Require a fresh dependent call after the edit."""
    require(mode in HISTORY_CASES, "invalid_history_probe")
    calls = row["calls"]
    instruction = (
        "Use the tag from the latest agent_status.tag in the tool results. Ignore earlier status."
        if mode == "prefix" else
        "Use the tag from the first result's data.preview. In its compact form the tag is "
        "the exact text in excerpts[0].text."
    )
    messages = [ChatMessage("user", "Call database_search once per turn. First use key start. "
        "Then use the returned next_key. After you receive nonce, call once more with the key "
        "TAG.NONCE (replace TAG and NONCE with their exact values, joined by one period). "
        + instruction + " After the third result, return only its exact value, no punctuation.")]

    def ask():
        return _public_call(client, messages, HISTORY_TOOLS, calls, 4)

    def observe(response, expected, result):
        pair(messages, response, {expected: result}, tool=DISCOVER.name)
        try:
            closed_groups(messages)
        except ValueError as exc:
            raise Mismatch("invalid_history_pairing") from exc

    next_key = secrets.token_hex(6)
    tag = secrets.token_hex(6)
    first = {"next_key": next_key, "status": "ok"}
    if mode == "prefix":
        first["agent_status"] = {"seq": 1, "tag": tag}
    else:
        first["data"] = {"preview": tag + "\n" + "A synthetic preview sentence. " * 48}
    row["stage"] = "first_tool"
    observe(ask(), "start", first)
    nonce = secrets.token_hex(6)
    second = {"nonce": nonce}
    if mode == "prefix":
        tag = secrets.token_hex(6)
        require(tag != first["agent_status"]["tag"], "random_tag_collision")
        second["agent_status"] = {"seq": 2, "tag": tag}
    row["stage"] = "send_original_group"
    observe(ask(), next_key, second)
    messages = _edited_group(messages, mode)
    expected = f"{tag}.{nonce}"
    value = secrets.token_hex(6)
    row["stage"] = "dependent_tool_after_edit"
    row["edit"] = {"message_index": 2, "closed_groups": 2, "expected_key": expected,
                   "wire_change_verified": False}
    dependent = ask()
    before, after = (call["request"]["messages"] for call in calls[1:3])
    require(len(before) == 3 and len(after) == 5 and before[:2] == after[:2]
            and before[2]["tool_call_id"] == after[2]["tool_call_id"] == messages[2].tool_call_id
            and before[2]["content"] != after[2]["content"] == messages[2].content
            and after[4]["tool_call_id"] == messages[4].tool_call_id
            and after[4]["content"] == messages[4].content,
            "sent_prefix_change_not_observed")
    # A repeated tag in assistant prose would let the endpoint bypass the excerpt.
    wire = json.dumps(after)
    require(wire.count(tag) == 1 and expected not in wire, "ambiguous_wire_dependency")
    row["edit"].update(before_bytes=len(before[2]["content"].encode()),
                       after_bytes=len(after[2]["content"].encode()), wire_change_verified=True)
    observe(dependent, expected, {"value": value})
    row["stage"] = "final_value"
    require(answer(ask()) == value, "wrong_post_edit_value")
    require(calls[-1]["request"]["messages"][:5] == after, "edited_history_changed_again")
    row["stage"] = "final_value_checked"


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


def probe(profile, *, llama=False, extended=False, history_probe=None, runtime_status=False):
    """Use the project's transport directly so there is no account or deployment fallback."""
    if llama:
        profile = replace(profile, supported_params=profile.supported_params |
                          {"chat_template_kwargs", "reasoning_budget_tokens"})
    if history_probe is not None and (extended or history_probe not in (*HISTORY_CASES, "both")):
        raise ValueError("history probes run separately from the baseline and extended suite")
    if runtime_status and (extended or history_probe is not None):
        raise ValueError("runtime status runs as an independent suite")
    client = OpenAICompatibleChatClient(profile)
    checks = {}
    report = {"utc": datetime.now(timezone.utc).isoformat(), "base_url": profile.base_url,
              "model": profile.model, "provider": profile.provider, "api": "chat/completions", "checks": checks,
              "client_sha256": hashlib.sha256((ROOT / "backend/env/model_client.py").read_bytes()).hexdigest(),
              "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "reasoning_preservation": "unknown", "interleaved_thinking": "unknown",
              "public_history": dict.fromkeys(HISTORY_CASES, "unknown"),
              "standalone_runtime_user": "unknown",
              "status_scope": "Legacy tool-tail status trials cannot verify a separate runtime user message.",
              "history": "public content and parsed tool calls only"}

    def metadata():
        report["llama"] = llama_metadata(profile)
        if profile.alias != "probe":
            require(report["llama"]["n_ctx"] == profile.context_window, "window_mismatch")

    cases = {}
    if llama:
        cases["deployment"] = metadata
    if runtime_status:
        report["chat_call_limit"] = 3
        envelope = ROOT / "backend/src/novelty_agent_framework/core/runtime_messages.py"
        report["runtime_messages_sha256"] = hashlib.sha256(envelope.read_bytes()).hexdigest()
        cases["runtime_status"] = lambda: runtime_status_trial(client, checks["runtime_status"])
    elif history_probe is not None:
        selected = HISTORY_CASES if history_probe == "both" else (history_probe,)
        report["chat_call_limit"] = 4 * len(selected)
        projection = ROOT / "backend/src/novelty_agent_framework/core/context_projection_standard.py"
        report["projection_sha256"] = hashlib.sha256(projection.read_bytes()).hexdigest()
        for mode in selected:
            cases[mode] = lambda mode=mode: history_trial(client, mode, checks[mode])
    else:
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

        def capture(event):
            record(calls, event)
            if (history_probe or runtime_status) and event.phase == "RESPONSE_PARSED":
                if restricted_text(json.dumps(calls[-1].get("public_message"), ensure_ascii=False)):
                    calls[-1].update(public_message=None, withheld=True)

        token = set_model_call_observer(capture)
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
            # A failed setup never exercised the changed prefix.
            if name in HISTORY_CASES and "edit" in row and len(calls) >= 3 and calls[2]["transport_invoked"]:
                report["public_history"][name] = row["status"]
            if name == "runtime_status" and len(calls) >= 2 and calls[1]["transport_invoked"]:
                report["standalone_runtime_user"] = row["status"]
        if name == "deployment" and row["status"] == "fail":
            break
    return report


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base-url", help="Explicit Chat API root, e.g. https://api.openai.com/v1")
    parser.add_argument("--model", help="Model ID. Omit all three endpoint flags to use a profile.")
    parser.add_argument("--profile", type=Path, help="Use this profile's Researcher deployment (default local-dev-4b)")
    parser.add_argument("--key-env", help="Environment variable name for this endpoint")
    parser.add_argument("--llama", action="store_true", help="Check llama.cpp metadata, plus thinking in the baseline suite")
    suites = parser.add_mutually_exclusive_group()
    suites.add_argument("--extended", action="store_true", help="Also check JSON Schema, multi-call and status/user follow-up")
    suites.add_argument("--history-probe", choices=(*HISTORY_CASES, "both"),
                        help="Run only public history trials (up to four Chat requests per case)")
    suites.add_argument("--runtime-status", action="store_true",
                        help="Test a separate runtime user after two tool results and a real user follow-up "
                             "(up to three Chat requests, 128 output tokens each). Legacy status probes "
                             "put status inside tool results and do not test this placement.")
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
            report = probe(profile, llama=args.llama, extended=args.extended, history_probe=args.history_probe,
                           runtime_status=args.runtime_status)
            json.dump(report, output, ensure_ascii=False, indent=2)
            output.write("\n")
    except FileExistsError:
        parser.error("choose a fresh --output")
    print(json.dumps({name: row["status"] for name, row in report["checks"].items()}))
    return int(any(row["status"] != "pass" for row in report["checks"].values()))


if __name__ == "__main__":
    raise SystemExit(main())
