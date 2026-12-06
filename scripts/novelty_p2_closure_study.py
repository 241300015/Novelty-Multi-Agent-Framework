"""Run and audit the bounded Phase 2 default-field follow-up without editing the original study."""
from __future__ import annotations

import argparse
from collections import Counter
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess

from backend.env import ModelProfile, OpenAICompatibleChatClient
from backend.env.model_client import _serialize_message
from novelty_agent_framework.schemas.harness_status import HarnessStatusConfig
from novelty_p2_status_experiment import (
    DATA, ROOT, MODEL_MAX_OUTPUT, SEED, TEMPERATURE, Condition, digest, evaluate,
    grade, jobs, local_model, read_rows, render, study,
)

WORK = DATA / "closure"
DESIGN = WORK / "study-design.json"
OUTPUT = WORK / "results.jsonl"
LEDGER = WORK / "dispatch.jsonl"
MANIFEST = WORK / "run-manifest.json"
LABELS = ("C0", "C1", "C2")


def planned_study():
    spec = json.loads(DESIGN.read_bytes())
    originals, conditions, _, frozen = study()
    anchor = next(row for row in originals if row["case_id"] == "PFX13")
    assert digest(anchor) == spec["pfx13_case_sha256"]
    assert frozen == spec["original_input_sha256"]
    defaults = HarnessStatusConfig()
    full_fields = next(c.fields for c in conditions if c.name == "F-All")
    assert defaults.model_dump(mode="json") == spec["production_configuration"]
    assert list(full_fields) == spec["f_all_fields"]

    cases = [anchor, *spec["new_cases"]]
    ids = [c["case_id"] for c in cases]
    assert 5 <= len(ids) <= 7 and len(ids) == len(set(ids))
    assert not (set(ids[1:]) & {c["case_id"] for c in originals})
    assert all(c["rubric_version"] == spec["rubric_version"] for c in cases[1:])
    for case in cases:
        acceptable = set(case["acceptable_actions"])
        forbidden = set(case["forbidden_actions"])
        assert acceptable and not (acceptable & forbidden)
        assert acceptable | forbidden == set(case["available_actions"])
        assert case["source_refs"] and case["agent_role"] in ("planner", "researcher")
        if case is not anchor:
            assert len(acceptable) >= 2, case["case_id"]

    assert spec["temperature"] == TEMPERATURE and spec["max_tokens"] == MODEL_MAX_OUTPUT
    assert not spec["thinking"] and spec["order_seed"] == SEED and spec["repetitions"] == 3
    frames, resolved = {}, {}
    for case in cases:
        case_id = case["case_id"]
        fields = defaults.planner_fields if case["agent_role"] == "planner" else defaults.researcher_fields
        for name, group, protocol in (("C0", (), False), ("C1", full_fields, True), ("C2", fields, True)):
            condition = Condition(name, "", group, protocol)
            resolved[case_id, name] = condition
            messages, snapshot = render(case, condition)
            wire_messages = [_serialize_message(message) for message in messages]
            frames[case_id, name] = {"messages": wire_messages, "projection": snapshot}
            if name != "C0":
                base = frames[case_id, "C0"]["messages"]
                assert wire_messages[:-1] == base[:-1]
                assert wire_messages[-1]["content"].startswith(base[-1]["content"] + "\n\n")
                assert set(snapshot) & set(full_fields) == set(group)
                assert "Harness status usage" in wire_messages[-1]["content"]
            assert all("acceptable_actions" not in m["content"] for m in wire_messages)
    for line in (DATA / "experiment-results.jsonl").read_text().splitlines():
        old = json.loads(line)
        if old["case_id"] == "PFX13" and old["condition"] in ("F0", "F-All"):
            new = frames["PFX13", {"F0": "C0", "F-All": "C1"}[old["condition"]]]
            assert new["messages"] == old["request_payload"]["messages"]
            assert new["projection"] == old["projection"]

    ordered = []
    for block in ([anchor], cases[1:]):
        for case, name, repeat in jobs(block, LABELS, spec["repetitions"]):
            condition = resolved[case["case_id"], name]
            ordered.append((case, condition, repeat, f"{case['case_id']}/{name}/{repeat}"))
    assert len(ordered) == spec["dispatch_cap"] <= 63
    paths = (
        "scripts/novelty_p2_closure_study.py", "scripts/novelty_p2_status_experiment.py",
        "backend/env/model_client.py",
        "backend/src/novelty_agent_framework/core/harness_state.py",
        "backend/src/novelty_agent_framework/core/harness_status.py",
        "backend/src/novelty_agent_framework/schemas/harness_status.py",
    )
    controls = {
        "design_sha256": sha256(DESIGN.read_bytes()).hexdigest(),
        "source_commit": spec["source_commit"],
        "original_input_sha256": frozen,
        "code_sha256": {p: sha256((ROOT / p).read_bytes()).hexdigest() for p in paths},
        "messages_and_projection_sha256": digest({"/".join(key): value for key, value in frames.items()}),
        "physical_dispatch_cap": len(ordered),
    }
    return spec, ordered, frames, controls


def run(spec, ordered, controls, endpoint):
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    assert head == controls["source_commit"], head
    os.environ["NO_PROXY"] = os.environ["no_proxy"] = "127.0.0.1,::1,localhost"
    model = spec["model"]["id"]
    meta = local_model(endpoint, model)
    assert meta == spec["model"]["reported_model_metadata"], meta
    client = OpenAICompatibleChatClient(ModelProfile(
        alias="phase2-closure-local", base_url=endpoint, model=model, api_key="loopback-only",
        supported_params=("chat_template_kwargs",), defaults={"timeout_seconds": 120},
    ))
    manifest = {**controls, "model": spec["model"], "temperature": TEMPERATURE,
                "max_tokens": MODEL_MAX_OUTPUT, "thinking": False, "order_seed": SEED,
                "repetitions": spec["repetitions"], "endpoint": endpoint}
    fingerprint = digest(manifest)
    manifest["study_fingerprint"] = fingerprint
    with OUTPUT.with_suffix(".lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if MANIFEST.exists():
            assert json.loads(MANIFEST.read_bytes()) == manifest
        else:
            assert not OUTPUT.exists() and not LEDGER.exists()
            with MANIFEST.open("x", encoding="utf-8") as file:
                file.write(json.dumps(manifest, indent=2) + "\n")
                file.flush()
                os.fsync(file.fileno())
        completed = read_rows(OUTPUT, fingerprint)
        reservations = read_rows(LEDGER, fingerprint)
        known = {key for _, _, _, key in ordered}
        assert set(completed) <= known and set(reservations) <= known
        count, consecutive_errors = len(reservations), 0
        assert count <= spec["dispatch_cap"]
        print(f"Frozen: {len(ordered)} decisions, {count} already dispatched", flush=True)
        for case, condition, repeat, key in ordered:
            if key in completed or key in reservations:
                continue
            if count == spec["dispatch_cap"]:
                break
            dispatched, outcome = evaluate(client, case, condition, repeat, fingerprint, OUTPUT, LEDGER, key)
            count += int(dispatched)
            consecutive_errors = consecutive_errors + 1 if outcome == "model_error" else 0
            print(f"{count}/{spec['dispatch_cap']} {key} {outcome}", flush=True)
            if consecutive_errors >= 4:
                raise RuntimeError("four consecutive model errors; inspect receipts before resuming")


def summarize(ordered, frames, controls):
    manifest = json.loads(MANIFEST.read_bytes())
    assert all(manifest[k] == v for k, v in controls.items())
    fingerprint = manifest.pop("study_fingerprint")
    assert digest(manifest) == fingerprint
    rows, ledger = (read_rows(path, fingerprint) for path in (OUTPUT, LEDGER))
    expected = {key for _, _, _, key in ordered}
    assert set(rows) == set(ledger) == expected
    cells = {}
    by_condition, usage, failures = {}, {}, []
    fixed_options = None
    for case, condition, repeat, key in ordered:
        row = rows[key]
        call = ledger[key]
        assert (row["agent_role"], row["case_id"], row["condition"], row["repeat"]) == (
            case["agent_role"], case["case_id"], condition.name, repeat,
        )
        assert row["protocol"] == condition.protocol and row["rubric_version"] == case["rubric_version"]
        assert row["transport_dispatched"] is True and call["transport_started"] is True
        actual = row["request_payload"]
        assert digest(actual) == row["request_sha256"] == call["request_sha256"]
        expected_frame = frames[case["case_id"], condition.name]
        assert actual["messages"] == expected_frame["messages"]
        assert row["projection"] == expected_frame["projection"]
        options = {k: v for k, v in actual.items() if k != "messages"}
        if fixed_options is None:
            fixed_options = options
        assert options == fixed_options
        if row["grade"] != "model_error":
            assert grade(row["response"], case) == (row["grade"], row["selected_action"], row["reason"])
        cell = cells.setdefault(case["case_id"], {}).setdefault(condition.name, [])
        cell.append({"repeat": repeat, "grade": row["grade"], "action": row["selected_action"]})
        by_condition.setdefault(condition.name, Counter())[row["grade"]] += 1
        usage.setdefault(condition.name, []).append(row)
        if row["grade"] != "acceptable":
            failures.append({k: row[k] for k in ("decision_id", "grade", "selected_action", "reason")})

    def pair(left, right, include):
        result = dict(better=0, worse=0, tied=0)
        for case_id in include:
            one = sorted(cells[case_id][left], key=lambda r: r["repeat"])
            two = sorted(cells[case_id][right], key=lambda r: r["repeat"])
            for a, b in zip(one, two, strict=True):
                diff = int(a["grade"] == "acceptable") - int(b["grade"] == "acceptable")
                result["better" if diff > 0 else "worse" if diff < 0 else "tied"] += 1
        return result

    def tokens(key, data):
        observed = [row[key] for row in data if row[key] is not None]
        return {"observed": len(observed), "sum": sum(observed) if observed else None}

    def measured(data):
        return {"decisions": len(data),
                **{k: tokens(k, data) for k in ("prompt_tokens", "completion_tokens", "cached_tokens")},
                "elapsed_seconds_sum": round(sum(row["elapsed_seconds"] for row in data), 3)}

    return {"results": len(rows), "physical_dispatches": len(ledger), "cases": cells,
            "conditions": by_condition, "usage": {name: measured(data) for name, data in usage.items()},
            "usage_total": measured(list(rows.values())), "nonacceptable": failures,
            "paired": {f"{left}-{right}": pair(left, right, cells) for left, right in (
                ("C1", "C0"), ("C2", "C0"), ("C2", "C1"),
            )},
            "new_case_paired_c2_c1": pair("C2", "C1", [k for k in cells if k != "PFX13"]),
            "artifact_sha256": {p.name: sha256(p.read_bytes()).hexdigest()
                                for p in (DESIGN, MANIFEST, OUTPUT, LEDGER)},
            "study_fingerprint": fingerprint}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_mutually_exclusive_group(required=True)
    commands.add_argument("--check", action="store_true", help="freeze and validate inputs and projection shapes")
    commands.add_argument("--run", metavar="LOCAL_ENDPOINT", help="dispatch the frozen budget to loopback")
    commands.add_argument("--summarize", action="store_true", help="verify and summarize completed results")
    args = parser.parse_args()
    spec, ordered, frames, controls = planned_study()
    if args.check:
        print(json.dumps({"cases": len(frames) // len(LABELS), "request_shapes": len(frames), **controls}))
    elif args.summarize:
        print(json.dumps(summarize(ordered, frames, controls), ensure_ascii=False, indent=2))
    else:
        run(spec, ordered, controls, args.run)


if __name__ == "__main__":
    main()
