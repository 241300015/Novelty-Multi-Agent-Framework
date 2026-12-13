"""Measure llama.cpp prompt reuse with synthetic text and no fallback or slot mutation API."""
import argparse
import http.client
import json
from uuid import uuid4


def call(port, path, payload=None):
    conn = http.client.HTTPConnection("127.0.0.1", port, timeout=45)
    try:
        body = json.dumps(payload).encode() if payload is not None else None
        conn.request("POST" if body else "GET", path, body, {"Content-Type": "application/json"})
        result = conn.getresponse()
        if result.status != 200:
            raise RuntimeError(f"{path} HTTP {result.status}")
        return json.loads(result.read())
    finally:
        conn.close()


def cases(tag):
    material = "".join(f"Section {i}. The blue train passes through the valley in the morning.\n"
                       for i in range(100))
    for name, role, question in [
        ("initial", "Reader", "one"),
        ("same_prefix", "Reader", "two"),
        ("changed_role", "Reviewer", "two"),
        ("return_to_reader", "Reader", "three"),
    ]:
        yield name, f"{role}. Output only OK. Trial {tag}.", material + "Round " + question
    for role in ("Reader", "Reviewer"):
        yield "shared_prefix_" + role, f"Output only OK. Trial {tag}.", material + "Role " + role


def probe(port, model):
    props = call(port, "/props")
    if props["model_alias"] != model or props["total_slots"] != 1:
        raise RuntimeError(f"Unexpected server on {port}")
    for case, system, user in cases(uuid4().hex):
        slots = call(port, "/slots")
        if len(slots) != 1 or slots[0]["is_processing"]:
            raise RuntimeError(f"{model} slot unavailable")
        data = call(port, "/v1/chat/completions", {
            "model": model, "temperature": 0, "max_tokens": 3,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        })
        usage = data.get("usage") or {}
        print(json.dumps({
            "model": model, "case": case, "prompt": usage.get("prompt_tokens"),
            "completion": usage.get("completion_tokens"),
            "cached": (usage.get("prompt_tokens_details") or {}).get("cached_tokens"),
            "prefill": (data.get("timings") or {}).get("prompt_n"),
        }), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--live-local", action="store_true", required=True)
    parser.parse_args()
    for port, model in [(8000, "DEV-4B"), (8001, "DEV-9B")]:
        probe(port, model)
