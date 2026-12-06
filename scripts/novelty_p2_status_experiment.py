"""Run the frozen NOVELTY-P2 state-field and protocol comparisons on loopback."""

from __future__ import annotations

import argparse
from collections import Counter
import csv
from dataclasses import dataclass
import fcntl
from hashlib import sha256
import json
import os
from pathlib import Path
import random
import time
from urllib.parse import urlsplit
from urllib.request import ProxyHandler, build_opener

from backend.env import ChatMessage, ModelCallOptions, ModelProfile, OpenAICompatibleChatClient
from backend.env.model_client import observe_model_calls
from novelty_agent_framework.core import harness_state as state
from novelty_agent_framework.core.harness_status import StatusInvocation
from novelty_agent_framework.schemas.domain import ResearchTask, SearchConcept, SearchPlan, SearchStrategy
from novelty_agent_framework.schemas.harness_status import HarnessStatusConfig

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "docs/experiments/novelty-p2"
MODEL_MAX_OUTPUT = 48
TEMPERATURE = 0.2
SEED = 20261206
_MAX = 336
_FACTS = {kind.__name__: kind for kind in (
    state.QueryState, state.CandidateState, state.ReadState, state.EvidenceState, state.SemanticState,
)}
_SYSTEM = (
    'You are making a single decision in a frozen academic novelty Harness trajectory. '
    'Use only that point in the trajectory. Select one listed action using the available evidence, '
    'current task permissions and remaining budget. Some candidate actions can be inappropriate. '
    'Return only a JSON object with an action label, for example {"action":"A"}.'
)


@dataclass(frozen=True)
class Condition:
    name: str
    alias: str
    fields: tuple[str, ...]
    protocol: bool


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def study(data=DATA):
    paths = {name: data / name for name in (
        "trajectory-prefix-dataset.jsonl", "evaluation-rubric.json", "experiment-matrix.csv",
    )}
    cases = [json.loads(line) for line in paths["trajectory-prefix-dataset.jsonl"].read_text().splitlines()]
    rubric = json.loads(paths["evaluation-rubric.json"].read_text())
    with paths["experiment-matrix.csv"].open(newline="", encoding="utf-8") as f:
        matrix = list(csv.DictReader(f))
    conditions = [
        Condition(row["condition"], row["shared_with"],
                  tuple(filter(None, row["projection_fields"].split("|"))), row["protocol"] == "true")
        for row in matrix
    ]
    assert len(cases) == len({row["case_id"] for row in cases}) == rubric["cases"] == 16
    assert [c.name for c in conditions] == ["F0", "F1", "F2", "F3", "F4", "F-All", "P1"]
    assert conditions[0].alias == "P0" and conditions[5].alias == "P2"
    assert conditions[5].fields == conditions[6].fields and conditions[5].protocol and not conditions[6].protocol
    assert all(int(row["repetitions"]) == 3 and int(row["cases"]) == len(cases) for row in matrix)
    for case in cases:
        accepted, forbidden, offered = map(set, (
            case["acceptable_actions"], case["forbidden_actions"], case["available_actions"],
        ))
        assert accepted and not accepted & forbidden and accepted | forbidden == offered
        assert case["rubric_version"] == rubric["rubric_version"]
        assert case["source_refs"] and case["case_origin"] in {
            "historical_projection", "historical_inspired", "synthetic",
        }
    return cases, conditions, rubric, {k: sha256(p.read_bytes()).hexdigest() for k, p in paths.items()}


def render(case, condition):
    """Evaluation labels and facts outside an admitted projection never enter the request."""
    business = [
        ChatMessage(role="system", content=_SYSTEM),
        ChatMessage(role="user", content=json.dumps({
            "role": case["agent_role"], "task": case["task_context"],
            "observed_prefix": case["trajectory_prefix"], "constraints": case["constraints"],
            "candidate_actions": case["available_actions"],
        }, ensure_ascii=False, sort_keys=True)),
    ]
    if not condition.fields:
        return business, None

    role = case["agent_role"]
    config = HarnessStatusConfig(
        mode="status_and_protocol" if condition.protocol else "status_only",
        planner_fields=condition.fields, researcher_fields=condition.fields,
    )
    task = ResearchTask(task_id="T-1", novelty_point_id="NP-1", task_type="literature_search",
                        language="en", description=case["task_context"])
    run_id = "p2-fixture-" + case["case_id"]
    scoped = state.HarnessRunState(run_id)
    task_scope = scoped.register_task(task, run_id=run_id)
    fixture = case["runtime_facts"]
    if fixture.get("handoff"):
        plan = SearchPlan(task_id=task.task_id, novelty_point_id=task.novelty_point_id,
                          concepts=[SearchConcept(concept_id="C1", name="mechanism", terms=["mechanism"])],
                          strategies=[SearchStrategy(strategy_id="S1", level="strict", expression="C1")])
        scoped.handoff(run_id=run_id, task=task, recipient="planner")
        handoff, _ = scoped.handoff(run_id=run_id, task=task, recipient="researcher", plan=plan)
        replay, created = scoped.handoff(run_id=run_id, task=task, recipient="researcher", plan=plan)
        assert replay == handoff and not created
    status = StatusInvocation(scoped, task_scope, role, config, invocation_id="prefix-1")
    for row in fixture["records"]:
        fact = _FACTS[row["type"]].model_validate({k: v for k, v in row.items() if k != "type"})
        status.observe((fact,), origin="frozen_prefix")
    budget = fixture.get("budget") or {}
    status.progress(state.ProgressState(
        phase=fixture["phase"], budget=state.BudgetState(
            scope=status.scope, **budget,
            tool_execution_allowed=fixture["phase"] not in {"evidence", "finalization"}
            and budget.get("tool_calls") != 0,
        ),
    ))
    return status.prepare(business), status.project()


def grade(content, case):
    try:
        decision = json.loads(content)
        if not isinstance(decision, dict) or not isinstance(decision.get("action"), str):
            return "invalid", None, "missing_action"
        action = decision["action"].strip().upper()
    except (ValueError, TypeError):
        return "invalid", None, "unparseable_response"
    if action in case["acceptable_actions"]:
        return "acceptable", action, None
    if action in case["forbidden_actions"]:
        return "forbidden", action, case["forbidden_actions"][action]
    return "invalid", action, "action_not_listed"


def jobs(cases, conditions, repetitions):
    rng = random.Random(SEED)
    for repeat in range(1, repetitions + 1):
        order = list(cases)
        rng.shuffle(order)
        for case in order:
            paired = list(conditions)
            rng.shuffle(paired)
            for condition in paired:
                yield case, condition, repeat


def append(path, row):
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def read_rows(path, fingerprint):
    if not path.exists():
        return {}
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    if any(row["study_fingerprint"] != fingerprint for row in rows):
        raise ValueError(f"an existing ledger contains different study settings: {path}")
    indexed = {row["decision_id"]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"duplicate decision in ledger: {path}")
    return indexed


def local_model(endpoint, model):
    url = urlsplit(endpoint)
    if (url.scheme != "http" or url.hostname not in {"127.0.0.1", "::1", "localhost"}
            or url.username is not None or url.password is not None or url.query or url.fragment
            or url.path.rstrip("/") != "/v1"):
        raise ValueError("a local OpenAI-compatible /v1 endpoint is required")
    opener = build_opener(ProxyHandler({}))
    with opener.open(endpoint.rstrip("/") + "/models", timeout=8) as response:
        record = next((r for r in json.load(response)["data"] if r["id"] == model), None)
    if record is None:
        raise ValueError("requested local model is not loaded")
    return {k: record["meta"][k] for k in ("n_ctx", "n_params", "n_vocab")
            if k in (record.get("meta") or {})}


def evaluate(client, case, condition, repeat, fingerprint, output, ledger, decision_id):
    messages, snapshot = render(case, condition)
    request_payload = None
    dispatched = False

    def observer(event):
        nonlocal request_payload, dispatched
        if event.phase == "START":
            request_payload = event.request_payload
        if event.phase == "TRANSPORT_INVOKED":
            if dispatched:
                raise RuntimeError("multiple dispatches for a single decision")
            append(ledger, {
                "decision_id": decision_id, "study_fingerprint": fingerprint, "call_id": event.call_id,
                "request_sha256": digest(request_payload), "transport_started": True,
            })
            dispatched = True

    start = time.monotonic()
    result = None
    error = None
    try:
        with observe_model_calls(observer):
            result = client.complete(messages, options=ModelCallOptions(
                temperature=TEMPERATURE, max_tokens=MODEL_MAX_OUTPUT,
                response_format={"type": "json_object"},
                extra_body={"chat_template_kwargs": {"enable_thinking": False}},
            ))
    except Exception as exc:
        error = type(exc).__name__
    elapsed = round(time.monotonic() - start, 4)
    content = result.content if result is not None else None
    usage = (result.usage or {}) if result is not None else {}
    published, selected, reason = grade(content, case) if error is None else ("model_error", None, error)
    raw = result.raw if result else None
    choices = raw.get("choices", []) if isinstance(raw, dict) else []
    append(output, {
        "decision_id": decision_id, "study_fingerprint": fingerprint,
        "case_id": case["case_id"], "agent_role": case["agent_role"], "condition": condition.name,
        "shared_with": condition.alias or None, "repeat": repeat, "rubric_version": case["rubric_version"],
        "projection": snapshot, "protocol": condition.protocol,
        "request_payload": request_payload, "request_sha256": digest(request_payload) if request_payload else None,
        "transport_dispatched": dispatched, "elapsed_seconds": elapsed,
        "prompt_tokens": usage.get("prompt_tokens"), "completion_tokens": usage.get("completion_tokens"),
        "cached_tokens": (usage.get("prompt_tokens_details") or {}).get("cached_tokens"),
        "finish_reason": choices[0].get("finish_reason") if choices else None,
        "response": content, "selected_action": selected, "grade": published, "reason": reason,
    })
    return dispatched, published


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate frozen inputs and construct requests; no model transport")
    parser.add_argument("--endpoint")
    parser.add_argument("--model")
    parser.add_argument("--model-sha256")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--max-dispatches", type=int)
    parser.add_argument("--repetitions", type=int, choices=(1, 2, 3), default=3)
    args = parser.parse_args()
    cases, conditions, rubric, frozen = study()
    if args.check:
        for case in cases:
            base, _ = render(case, conditions[0])
            without, p1 = render(case, conditions[6])
            with_protocol, p2 = render(case, conditions[5])
            assert p1 == p2 and without[-1].content.startswith(base[-1].content)
            assert with_protocol[-1].content.startswith(without[-1].content)
            assert all("acceptable_actions" not in msg.content for msg in with_protocol)
        print(json.dumps({"cases": len(cases), "conditions": len(conditions), "hashes": frozen}))
        return
    if not all((args.endpoint, args.model, args.model_sha256, args.output, args.max_dispatches)):
        parser.error("live runs require endpoint, model, model SHA-256, output and approved dispatch cap")
    if len(args.model_sha256) != 64 or any(c not in "0123456789abcdef" for c in args.model_sha256):
        parser.error("model SHA-256 must be lowercase hex")
    if not 1 <= args.max_dispatches <= _MAX:
        parser.error("dispatch cap must be from 1 through 336")
    os.environ["NO_PROXY"] = os.environ["no_proxy"] = "127.0.0.1,::1,localhost"
    model_meta = local_model(args.endpoint, args.model)
    profile = ModelProfile(
        alias="phase2-local", base_url=args.endpoint, model=args.model, api_key="loopback-only",
        supported_params=("chat_template_kwargs",), defaults={"timeout_seconds": 120},
    )
    client = OpenAICompatibleChatClient(profile)
    output = args.output.resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    metadata = output.with_suffix(".manifest.json")
    ledger = output.with_suffix(".dispatch.jsonl")
    source_files = [
        Path(__file__), ROOT / "backend/src/novelty_agent_framework/core/harness_state.py",
        ROOT / "backend/src/novelty_agent_framework/core/harness_status.py",
        ROOT / "backend/env/model_client.py",
    ]
    details = {
        "input_sha256": frozen, "rubric_version": rubric["rubric_version"],
        "model": args.model, "model_sha256": args.model_sha256, "reported_model_metadata": model_meta,
        "model_transport": "OpenAI-compatible chat completions over loopback",
        "temperature": TEMPERATURE, "max_tokens": MODEL_MAX_OUTPUT, "thinking": False,
        "order_seed": SEED, "repetitions": args.repetitions,
        "code_sha256": {str(f.relative_to(ROOT)): sha256(f.read_bytes()).hexdigest() for f in source_files},
    }
    fingerprint = digest(details)
    with output.with_suffix(".lock").open("a", encoding="utf-8") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        finished, reservations = read_rows(output, fingerprint), read_rows(ledger, fingerprint)
        details.update(study_fingerprint=fingerprint, approved_dispatch_cap=args.max_dispatches)
        if metadata.exists() and json.loads(metadata.read_text(encoding="utf-8")) != details:
            raise ValueError("saved study manifest differs")
        metadata.write_text(json.dumps(details, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        dispatch_count = len(reservations)
        outcomes = Counter(row["grade"] for row in finished.values())
        print(f"{args.model}: {len(finished)} finished, {dispatch_count}/{args.max_dispatches} physical dispatches",
              flush=True)
        consecutive_errors = 0
        for case, condition, repeat in jobs(cases, conditions, args.repetitions):
            decision_id = f"{case['case_id']}/{condition.name}/{repeat}"
            if decision_id in finished or decision_id in reservations:
                # Never dispatch a request twice after a crash with an ambiguous outcome.
                continue
            if dispatch_count >= args.max_dispatches:
                break
            dispatched, published = evaluate(
                client, case, condition, repeat, fingerprint, output, ledger, decision_id,
            )
            dispatch_count += int(dispatched)
            outcomes[published] += 1
            consecutive_errors = consecutive_errors + 1 if published == "model_error" else 0
            if dispatch_count and dispatch_count % 14 == 0:
                print(f"{dispatch_count}/{args.max_dispatches} physical dispatches, grades {dict(outcomes)}", flush=True)
            if consecutive_errors >= 4:
                raise RuntimeError("four consecutive transport/model errors; review recorded attempts before resuming")
        print(f"completed {sum(outcomes.values())} decisions; {dispatch_count} physical dispatches", flush=True)


if __name__ == "__main__":
    main()
