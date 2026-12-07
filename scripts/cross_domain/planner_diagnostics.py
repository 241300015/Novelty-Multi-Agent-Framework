"""Export extraction, draft validation and route handoff facts from completed physical runs."""

from __future__ import annotations

from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re

from .freeze import DOCS, ROOT


ROUTES = frozenset(("direct_precedent", "similar_mechanism", "similar_effect"))
VALIDATION_ISSUE = re.compile(
    r"(?m)^(routes(?:\.[a-z0-9_]+)*)\n[ ]+[^\n]*\[type=([a-z_]+)(?:,|\])"
)
CODE = re.compile(r"[a-z][a-z0-9_.]{0,100}")
TASK_ID = re.compile(r"T-(?:\d+|R\d+-(?:COUNT|QUERY|SEMANTIC)-\d+)")


def load(path):
    return json.loads(path.read_text(encoding="utf8"))


def status_code(value):
    return value if isinstance(value, str) and CODE.fullmatch(value) else None


def route_level(route):
    level = route.get("level")
    return level if isinstance(level, str) and level in ROUTES else "unrecognized"


def draft_facts(payload):
    routes = payload.get("routes")
    if not isinstance(routes, list):
        return None
    return [
        {
            "level": route_level(route),
            "group_count": len(route["concepts"]) if isinstance(route.get("concepts"), list) else None,
            "has_purpose": isinstance(route.get("purpose"), str) and bool(route["purpose"].strip()),
            "has_read_check": isinstance(route.get("verify_on_read"), str) and bool(route["verify_on_read"].strip()),
        }
        for route in routes
        if isinstance(route, dict)
    ]


def collect(run_root):
    tasks = {}
    for path in sorted(run_root.glob("workflow/*/runtime/*/planner_events/*.json")):
        event = load(path)
        step, attempt = event.get("step"), event.get("attempt")
        if step not in {"prepared_input", "parsed_model_json", "compiled_plan", "planning_terminated"}:
            continue
        task_id = event.get("task_id")
        if not isinstance(task_id, str) or TASK_ID.fullmatch(task_id) is None:
            continue
        task_attempt = event.get("task_attempt")
        point_id = event.get("point_id")
        point_id = point_id if isinstance(point_id, str) and re.fullmatch(r"NP-?\d+", point_id) else None
        task = tasks.setdefault((point_id, task_id, task_attempt), {
            "point_id": point_id, "task_id": task_id, "task_attempt": task_attempt, "prepared": False,
            "drafts": [], "compiled": [], "terminal_errors": [],
        })
        payload = event.get("payload", {})
        if step == "prepared_input":
            task["prepared"] = True
        elif step == "parsed_model_json":
            task["drafts"].append({"attempt": attempt, "routes": draft_facts(payload)})
        elif step == "compiled_plan":
            strategies = payload.get("strategies", [])
            filtered = [strategy for strategy in strategies if isinstance(strategy, dict)]
            task["compiled"].append({
                "attempt": attempt,
                "route_levels": [route_level(strategy) for strategy in filtered],
                "routes_with_purpose": sum(bool(strategy.get("description")) for strategy in filtered),
                "routes_with_read_check": sum(bool(strategy.get("verify_on_read")) for strategy in filtered),
            })
        else:
            error = payload.get("last_error")
            task["terminal_errors"].append({
                "attempt": attempt,
                "code": status_code(payload.get("code")),
                "failure_category": status_code(payload.get("failure_category")),
                "terminal_reason": status_code(payload.get("terminal_reason")),
                "schema_issues": [{"location": field, "type": kind}
                                  for field, kind in VALIDATION_ISSUE.findall(error)] if isinstance(error, str) else [],
            })
    return list(tasks.values())


def collect_extraction(run_root):
    paths = sorted(run_root.glob("workflow/*/runtime/*/diagnostics/point_extraction_trace.json"))
    if not paths:
        return None
    if len(paths) != 1:
        raise ValueError(f"Expected one extraction trace for {run_root.name}")
    trace_bytes = paths[0].read_bytes()
    trace = json.loads(trace_bytes)
    budgets = trace.get("budgets", {})
    return {
        "private_trace_sha256": sha256(trace_bytes).hexdigest(),
        "execution_status": status_code(trace.get("execution_status")),
        "exit_reason": status_code(trace.get("exit_reason")),
        "scope_status": status_code(trace.get("scope_status")),
        "event_codes": [
            {key: status_code(event.get(key)) for key in ("node", "code", "action")}
            for event in trace.get("events", [])
        ],
        "corrections": [
            {key: status_code(correction.get(key)) for key in ("role", "kind", "status", "stop_reason")}
            for correction in trace.get("corrections", [])
        ],
        "approved_count": len(trace.get("approved_points", [])),
        "unresolved_count": len(trace.get("unresolved_points", [])),
        "final_count": trace.get("final_count"),
        "model_calls_used": trace.get("total_model_calls_used"),
        "coverage_complete": trace.get("coverage_complete"),
        "semantic_completeness_verified": trace.get("semantic_completeness_verified"),
        "role_turn_counters": {
            kind: {role: budgets.get(kind, {}).get(role) for role in ("generate", "read", "review")}
            for kind in ("limits", "used")
        },
    }


def write_rows(name, rows):
    output = DOCS / name
    temporary = output.with_suffix(".jsonl.tmp")
    with temporary.open("w", encoding="utf8") as file:
        for row in rows:
            file.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    temporary.replace(output)


def main():
    planner_rows = []
    extractor_rows = []
    indexes = (DOCS / "assignments.jsonl", DOCS / "budget-recovery-assignments.jsonl")
    registered = [json.loads(line) for index in indexes if index.is_file()
                  for line in index.read_text(encoding="utf8").splitlines() if line]
    for assignment in registered:
        run_root = ROOT / assignment["run_private_root"]
        terminal = run_root / "terminal.json"
        if not terminal.is_file():
            continue
        receipt = load(terminal)
        stages = (receipt.get("metrics") or {}).get("stages", {})
        common = {
            **{key: assignment[key] for key in ("run_id", "phase", "sample_id")},
            "status": receipt["status"],
            "max_calls": receipt.get("max_calls"),
            "planner_policy": receipt.get("planner_policy", "A"),
            "recovery_of": receipt.get("recovery_of"),
        }
        planner_rows.append({
            **common,
            "native_planner_stage": stages.get("plan_research_task"),
            "tasks": collect(run_root),
        })
        extractor_rows.append({
            **common,
            "native_extract_stage": stages.get("extract_points"),
            "trace": collect_extraction(run_root),
        })
    write_rows("planner-diagnostics.jsonl", planner_rows)
    write_rows("extractor-diagnostics.jsonl", extractor_rows)
    print(Counter(row["phase"] for row in planner_rows))


if __name__ == "__main__":
    main()
