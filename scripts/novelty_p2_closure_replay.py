"""Check the exact Planner–Researcher HTTP messages for both configuration shapes."""
from __future__ import annotations

import argparse
import asyncio
from hashlib import sha256
import json
from pathlib import Path
import platform
import tempfile

from novelty_agent_framework.config.factory import build_workflow
from novelty_agent_framework.config.loader import legacy_shape, load_application_config
from novelty_agent_framework.core.harness_status import STATUS_PREFIX
from novelty_agent_framework.core.tool_call_harness import RUNTIME_STATE_PREFIX
from novelty_p2_replay import replay


DEFAULT = {"mode": "status_and_protocol", "planner_fields": ["progress", "search"],
           "researcher_fields": ["progress", "search", "evidence"]}
ROLES = ("planner", "researcher")
FIXTURE = "tests/fixtures/arxiv_web/search_advanced.html"


def dumps(data):
    return (json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode()


def configured(temporary, config_shape, old_enabled, disabled):
    overrides = {"researcher": {"harness": {"runtime_state_projection": old_enabled,
                                           "reuse_reader_results": old_enabled}}}
    if disabled:
        overrides["project"] = {"workflow": {"harness_status": {"mode": "off"}}}
    typed = load_application_config(environ={}, overrides=overrides)
    config = typed
    if config_shape == "legacy":
        config = legacy_shape(typed)
        if not disabled:
            config["workflow"].pop("harness_status", None)
    built = build_workflow(config, output_root=temporary)
    effective = built.config.harness_status
    assert effective.model_dump(mode="json") == {**DEFAULT, "mode": "off" if disabled else DEFAULT["mode"]}
    assert built.services.search_planner.harness_status == effective
    assert built.services.task_researcher.config.harness_status == effective
    assert built.services.task_researcher.config.runtime_state_projection is old_enabled
    return effective


def request_count(proof, prefix):
    return sum(str(m["content"]).startswith(prefix)
               for kind in ROLES for request in proof[kind + "_model_requests"] for m in request["messages"])


def checked_active(baseline, active):
    exclude = {name + "_model_requests" for name in ROLES} | {"status_trace"}
    assert {k: v for k, v in active.items() if k not in exclude} == {
        k: v for k, v in baseline.items() if k not in exclude
    }
    assert request_count(active, RUNTIME_STATE_PREFIX) == 0
    trace_rows = [entry["payload"] for entry in active["status_trace"] if entry["kind"] == "projection"]
    snapshots = []
    per_role = {}
    decoded = json.JSONDecoder()
    for role in ROLES:
        step_states = []
        for previous, request in zip(baseline[role + "_model_requests"], active[role + "_model_requests"],
                                     strict=True):
            assert {k: v for k, v in request.items() if k != "messages"} == {
                k: v for k, v in previous.items() if k != "messages"
            }
            current_messages = request["messages"]
            assert [m for m in current_messages if m["role"] in ("assistant", "tool")] == [
                m for m in previous["messages"] if m["role"] in ("assistant", "tool")
            ]
            assert sum(str(m["content"]).count(STATUS_PREFIX) for m in current_messages) == 1
            last = current_messages[-1]
            assert last["role"] == "user"
            snapshot, end = decoded.raw_decode(last["content"].split(STATUS_PREFIX, 1)[1])
            assert "Harness status usage" in last["content"].split(STATUS_PREFIX, 1)[1][end:]
            keys = set(snapshot) & {"progress", "search", "evidence", "semantics"}
            assert keys == set(DEFAULT[role + "_fields"])
            assert snapshot["scope"]["run_id"] == "phase2-fixed"
            assert snapshot["scope"]["point_id"] == "NP-1" and snapshot["scope"]["task_id"] == "T-1"
            step_states.append(snapshot["state_version"])
            snapshots.append(snapshot)
        assert step_states == sorted(step_states)
        per_role[role] = step_states
    assert len(snapshots) == len(trace_rows) == 4
    for visible, event in zip(snapshots, trace_rows, strict=True):
        assert visible == event["snapshot"] and event["replacement"] == "request_tail"
        assert event["protocol_version"] == "1"
    return per_role


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--s0", type=Path, required=True, help="serialized fixture generated from B0_raw")
    parser.add_argument("--source-root", type=Path, required=True, help="Git checkout or exact source archive")
    parser.add_argument("--source-commit", required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    raw = args.s0.read_bytes()
    s0 = json.loads(raw)
    raw_digest = sha256(raw).hexdigest()
    fixture = (args.source_root / FIXTURE).read_bytes()
    rows = {}
    with tempfile.TemporaryDirectory(prefix="novelty-p2-status-wire-") as directory:
        root = Path(directory)
        for shape in ("typed", "legacy"):
            for prev_enabled in (False, True):
                old_name = "legacy_projection_on" if prev_enabled else "legacy_projection_off"
                baseline = s0[old_name]
                for disabled in (True, False):
                    name = f"{shape}_{'S1' if disabled else 'S2'}_old_{'on' if prev_enabled else 'off'}"
                    resolved = configured(root / f"resolved-{name}", shape, prev_enabled, disabled)
                    result = asyncio.run(replay(root / name, fixture.decode("utf-8"),
                                                legacy_projection=prev_enabled, new_projection=resolved.enabled,
                                                harness_status=resolved))
                    if disabled:
                        assert result == baseline, name
                        assert request_count(result, STATUS_PREFIX) == 0
                        assert bool(request_count(result, RUNTIME_STATE_PREFIX)) is prev_enabled
                        step_states = None
                    else:
                        step_states = checked_active(baseline, result)
                    rows[name] = {
                        "effective_status": resolved.model_dump(mode="json"),
                        "configured_old_projection": prev_enabled,
                        "old_system_status_count": request_count(result, RUNTIME_STATE_PREFIX),
                        "status_versions": step_states,
                        "provider_requests": result["provider_requests"],
                        "accepted_card_ids": result["validator_accepted"],
                        "model_requests": {name: result[name + "_model_requests"] for name in ROLES},
                        "fixed_business_sha256": sha256(dumps({
                            k: v for k, v in result.items() if not k.endswith("_model_requests") and k != "status_trace"
                        })).hexdigest(),
                    }
    with args.output.open("xb") as out:
        out.write(dumps({"tested_source_commit": args.source_commit, "s0_fixture_sha256": raw_digest,
                         "arxiv_html_sha256": sha256(fixture).hexdigest(), "python_version": platform.python_version(),
                         "credential_source": "fixture-only", "transport": "urllib Mock HTTP / httpx MockTransport",
                         "cells": rows}))
    print(f"{len(rows)} cells, 32 serialized candidate requests; all wire and business assertions passed")


if __name__ == "__main__":
    main()
