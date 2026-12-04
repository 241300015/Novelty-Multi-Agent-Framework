"""Counterfactual third call on the synthetic DEV-4B history. Dry run unless --send."""
import argparse
from dataclasses import replace
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path

from backend.env import ChatMessage, OpenAICompatibleChatClient
from backend.env.model_client import ModelToolCall
from novelty_agent_framework.config import build_model_registry, load_application_config
from scripts.probe_agent_protocol import HISTORY_TOOLS

ROOT = Path("outputs/refactor/probes")
OPTIONS = replace(HISTORY_TOOLS, timeout_seconds=180.0)
CAPTURES = {
    "history": "988cc46edaee7b5cf7ea71482b034fc541812dcbaf23fbfb87aad9717b19be4d",
}


def message(row):
    calls = []
    for item in row.get("tool_calls", []):
        fn = item["function"]
        args = fn["arguments"]
        calls.append(ModelToolCall(item["id"], fn["name"], json.loads(args), raw_arguments=args))
    return ChatMessage(row["role"], row.get("content"), tuple(calls), row.get("tool_call_id"))


def prepare(client, name):
    raw = (ROOT / f"dev4-restored-{name}.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != CAPTURES[name]:
        raise ValueError("expected the original synthetic fixture")
    check = json.loads(raw)["checks"]["compression"]
    second, third = check["calls"][1:3]
    compact = third["request"]["messages"]
    original = [*compact[:2], second["request"]["messages"][2], *compact[3:]]
    expected = check["edit"]["expected_key"]
    batches = []
    for label, rows in (("original", original), ("compact", compact)):
        messages = [message(row) for row in rows]
        body = client._snapshot_payload(messages, OPTIONS)
        if body != {**third["request"], "messages": rows}:
            raise ValueError("changed more than the first public tool result")
        wire = json.dumps(body, ensure_ascii=False, allow_nan=False).encode()
        fingerprint = hashlib.sha256(wire).hexdigest()
        if label == "compact" and fingerprint != third["request_body_sha256"]:
            raise ValueError("compact request differs from captured transport")
        batches.append((messages, expected, {"case": name, "view": label, "sha256": fingerprint}))
    return batches


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--send", type=Path, help="Run on the configured local DEV-4B and create this JSONL log")
    args = parser.parse_args()
    config = load_application_config(profile_path=Path("config/profiles/local-dev-4b.json"), environ={})
    profile = build_model_registry(config).client_for(config.researcher.model.alias).profile
    if (profile.base_url, profile.model, profile.context_window) != ("http://127.0.0.1:8000/v1", "DEV-4B", 65536):
        raise ValueError("expected the local DEV-4B deployment")
    client = OpenAICompatibleChatClient(profile)
    batches = []
    for index, name in enumerate(CAPTURES):
        pair = prepare(client, name)
        batches.extend(reversed(pair) if index % 2 else pair)
    if not args.send:
        print(json.dumps([row for _, _, row in batches], indent=2))
        return
    with args.send.open("x", encoding="utf-8") as out:
        for messages, expected, row in batches:
            row["utc"] = datetime.now(timezone.utc).isoformat()
            print(json.dumps({**row, "event": "attempt"}), file=out, flush=True)
            reply = client.complete(messages, options=OPTIONS)
            if reply.raw["model"] != profile.model:
                raise ValueError("different responding model")
            tools = [(t.name, dict(t.arguments)) for t in reply.tool_calls]
            finish = reply.raw["choices"][0]["finish_reason"]
            matched = finish == "tool_calls" and tools == [("database_search", {"key": expected})]
            # Do not execute the returned tool, store arbitrary output or copy reasoning.
            placeholder = tools == [("database_search", {"key": "TAG.NONCE"})]
            print(json.dumps({**row, "event": "response", "matched": matched, "placeholder": placeholder,
                              "finish": finish, "usage": reply.usage}), file=out, flush=True)


if __name__ == "__main__":
    main()
