"""Offline, per-call trace coverage and compression measurements for one runtime."""
import argparse
import hashlib
import json
import zlib
from pathlib import Path

from novelty_agent_framework.runtime_trace import read_trace


def encode(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).encode() + b"\n"


def profile(directory: Path):
    calls = {}
    streams = {}
    for path in sorted(directory.glob("*.jsonl")):
        compressor = zlib.compressobj()
        compact = expanded = compressed = reused = 0
        with path.open("rb") as raw:
            for line, event in zip(raw, read_trace(path), strict=True):
                compact += len(line)
                compressed += len(compressor.compress(line))
                expanded += len(encode(event))
                data = event["data"]
                key = data.get("llm_call_id")
                if event["type"] == "model.request":
                    if key in calls:
                        raise ValueError(f"Duplicate call {key}")
                    wire = data["request_payload"]
                    record = json.loads(line)
                    refs = list(record["fields"].values()) + record.get("messages", [])
                    reused += len(refs) - len(record["definitions"])
                    digest = hashlib.sha256(json.dumps(
                        wire, sort_keys=True, ensure_ascii=False, separators=(",", ":")
                    ).encode()).hexdigest()
                    messages = wire.get("messages", [])
                    system = [m for m in messages if m["role"] in ("developer", "system")]
                    calls[key] = dict(stream=path.name, seq=event["seq"],
                                      stage=data["stage_name"], scope=data["scope"],
                                      system_sha256=hashlib.sha256(encode(system)).hexdigest(),
                                      model=wire["model"], effort=wire.get("reasoning_effort"),
                                      messages=len(messages), payload_sha256=digest,
                                      transport_match=None, response=False)
                elif event["type"] == "model.progress":
                    step = data["milestone"]
                    if step["phase"] == "TRANSPORT_INVOKED" and step.get("payload_sha256"):
                        calls[key]["transport_match"] = step["payload_sha256"] == calls[key]["payload_sha256"]
                elif event["type"] in ("model.response", "model.late"):
                    calls[key].update(response=True, status=data.get("status"),
                                      ms=data.get("duration_ms"), tokens=data.get("tokens"),
                                      billing=data.get("billing"))
        compressed += len(compressor.flush())
        streams[path.name] = dict(compact=compact, expanded=expanded,
                                  zlib_bytes=compressed, reused_refs=reused)
    if not streams:
        raise ValueError("Expected a runtime traces directory")
    return dict(streams=streams, calls=dict(sorted(calls.items())))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("traces", type=Path)
    print(json.dumps(profile(parser.parse_args().traces), ensure_ascii=False, indent=2))

