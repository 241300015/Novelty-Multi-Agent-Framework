"""Audit a live workflow run without opening a model client or writing its files."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from backend.env.context_admission import payload_fingerprint
from novelty_agent_framework.runtime_trace import read_trace


def audit(root: Path) -> dict:
    files = [p for p in root.rglob("*") if p.is_file()]
    sizes = Counter()
    hashes = Counter()
    total = duplicate = expanded = 0
    events = Counter()
    tools = Counter()
    errors = []
    requests = {}
    responses = {}
    fingerprints = {}
    stages = {}
    stage_ms = Counter()
    seq = []
    by_stream = defaultdict(Counter)
    for path in sorted(files):
        rel = path.relative_to(root)
        size = path.stat().st_size
        total += size
        sizes["/".join(rel.parts[:min(2, len(rel.parts)-1)]) or "."] += size
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        if hashes[digest]:
            duplicate += size
        hashes[digest] += 1
        if path.parent.name != "traces" or path.suffix != ".jsonl":
            continue
        for event in read_trace(path):
            kind = event["type"]
            data = event["data"]
            seq.append(event["seq"])
            events[kind] += 1
            expanded += len(json.dumps(event, ensure_ascii=False, separators=(",", ":")).encode()) + 1
            call = data.get("llm_call_id")
            if kind == "model.request":
                payload = data["request_payload"]
                requests[call] = dict(stream=path.name, stage=data["stage_name"],
                                      model=payload["model"], messages=len(payload["messages"]),
                                      sha256=payload_fingerprint(payload))
                by_stream[path.name][str(data["stage_name"])] += 1
            elif kind in ("model.response", "model.late"):
                responses[call] = data
            elif kind == "model.progress":
                milestone = data["milestone"]
                if milestone["phase"] in ("CONTEXT_ADMISSION", "TRANSPORT_INVOKED") and milestone.get("payload_sha256"):
                    fingerprints[call] = milestone["payload_sha256"]
            elif kind == "stage.end":
                stages[path.name] = [data["stage_name"], data["status"], data["duration_ms"]]
                stage_ms[data["stage_name"]] += data["duration_ms"] or 0
            elif kind == "error":
                errors.append({k: data.get(k) for k in ("error_id", "code", "failure_code",
                                                        "failure_reason", "recovery_action")}
                              | {"stack": bool(data.get("traceback")), "stream": path.name})
            elif kind == "tool.end":
                tools[data["tool_name"] + "/" + str(data["execution_status"])] += 1
    calls = {}
    totals = Counter()
    for call, req in sorted(requests.items()):
        r = responses.get(call, {})
        tokens = r.get("tokens", {})
        billing = r.get("billing") or {}
        cost = billing.get("amount") if billing.get("currency") == "RMB" else billing.get("amount_rmb")
        calls[call] = req | dict(verified=req["sha256"] == fingerprints[call]
                                 if call in fingerprints else None, status=r.get("status"),
                                 ms=r.get("duration_ms"), tokens=tokens, rmb=cost)
        totals.update({k: v for k, v in tokens.items() if type(v) is int})
        if cost is not None:
            totals["rmb"] += cost
    trace = sum(p.stat().st_size for p in files if p.parent.name == "traces")
    return dict(files=len(files), bytes=total, directories=sizes, identical_extra_bytes=duplicate,
                trace_bytes=trace, expanded_bytes=expanded, events=events, tools=tools,
                contiguous=sorted(seq) == list(range(1, len(seq)+1)), stages=stages,
                summed_stage_ms=stage_ms, streams=by_stream, errors=errors, totals=totals,
                unmatched=sorted(requests.keys() ^ responses.keys()), calls=calls)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    print(json.dumps(audit(parser.parse_args().root), ensure_ascii=False, indent=2))
