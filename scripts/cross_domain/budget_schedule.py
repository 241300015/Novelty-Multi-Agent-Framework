"""Continue the registered experiment after the approved move to 420 calls."""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import fcntl
import json
from pathlib import Path
import subprocess
import sys
import urllib.request

from scripts.cross_domain import schedule
from scripts.cross_domain.freeze import DOCS, LAB_ID, LAB_URL, PRIVATE, ROOT

CAP = 420
PRIOR = 210
CONDITION = "raised_420"
CONTROLLER = ROOT / "outputs/cross-domain-controller"
TREATMENT = DOCS / "budget-adjustments.jsonl"
SUPPLEMENTAL = DOCS / "budget-recovery-assignments.jsonl"
SUPPLEMENTAL_RUNS = DOCS / "budget-recovery-runs.jsonl"


def read_rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf8").splitlines() if line]


def write_rows(path, rows, *, immutable=False):
    text = "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows)
    if immutable and path.is_file():
        if path.read_text(encoding="utf8") != text:
            raise ValueError(f"Registered budget protocol changed: {path.name}")
        return
    temp = path.with_suffix(".jsonl.tmp")
    temp.write_text(text, encoding="utf8")
    temp.replace(path)


def approved_cells(original, transition):
    if any(transition.get(k) != v for k, v in {
        "prior_per_run_max_calls": PRIOR, "new_per_run_max_calls": CAP,
    }.items()):
        raise ValueError("Explicit budget change or original frozen level unavailable")
    earlier = sorted(p.stem for p in (PRIVATE / "assignments").glob("*.json"))
    all_original = {row["run_id"] for row in original}
    if not set(earlier) <= all_original or not set(transition["already_registered_at_signal"]) <= set(earlier):
        raise ValueError("Unexpected initial physical assignment inventory")
    raised, recovery = [], []
    for row in original:
        state = schedule.receipt(row)
        run_id = row["run_id"]
        if run_id in earlier and not state:
            raise RuntimeError(f"Drained run missing terminal: {run_id}")
        if state and state.get("max_calls") not in (None, PRIOR):
            raise ValueError(f"Existing terminal outside initial budget regime: {run_id}")
        augment = {**row, "max_calls": CAP, "original_max_calls": PRIOR,
                   "budget_condition": CONDITION, "nominal_cell_id": run_id}
        if state is None:
            raised.append({**augment, "replaces_unstarted": run_id})
        elif state.get("status") == "budget_exhausted" or state.get("stop_reason") == "model_budget_exhausted":
            recovery_id = run_id.removesuffix("-01") + "-budget420"
            recovery.append({**augment, "run_id": recovery_id, "recovery_of": run_id,
                             "run_private_root": str((PRIVATE / recovery_id).relative_to(ROOT))})
    return raised, recovery


def effective_plan(original, transition):
    if TREATMENT.is_file() or SUPPLEMENTAL.is_file():
        if not (TREATMENT.is_file() and SUPPLEMENTAL.is_file()):
            raise ValueError("Budget assignment index incomplete")
        raised, recovery = read_rows(TREATMENT), read_rows(SUPPLEMENTAL)
    else:
        raised, recovery = approved_cells(original, transition)
        write_rows(TREATMENT, raised, immutable=True)
        write_rows(SUPPLEMENTAL, recovery, immutable=True)
    by_id = {row["run_id"]: row for row in raised}
    for group, relation in ((raised, "replaces_unstarted"), (recovery, "recovery_of")):
        identifiers = {row["run_id"] for row in group}
        if len(identifiers) != len(group) or any(row.get("budget_condition") != CONDITION
              or row.get("max_calls") != CAP or row.get("original_max_calls") != PRIOR
              or not row.get(relation) for row in group):
            raise ValueError("Malformed approved budget assignment")
    return [by_id.get(row["run_id"], row) for row in original], recovery


def reconcile_prior_dispositions(original):
    path = PRIVATE / "scheduler-events.jsonl"
    events = read_rows(path)
    known = {event["run_id"] for event in events if event.get("event") == "run_terminal"}
    for row in original:
        value = schedule.receipt(row)
        if value and row["run_id"] not in known:
            schedule.append_event("run_terminal", row["phase"], run_id=row["run_id"],
                                  status=value["status"], reconciled_after_budget_drain=True)


def invoke(assignment, env, worker):
    physical = schedule.run_path(assignment)
    path = PRIVATE / "assignments" / f"{assignment['run_id']}.json"
    log = PRIVATE / "logs" / f"{assignment['run_id']}.log"
    if path.exists() or physical.exists():
        raise RuntimeError(f"Earlier physical launch requires reconciliation: {assignment['run_id']}")
    if assignment.get("budget_condition") != CONDITION:
        raise ValueError("Old-budget run cannot be newly started after the authorized switch")
    schedule.atomic_write(path, assignment)
    log.parent.mkdir(parents=True, exist_ok=True)
    started = schedule.now()
    with log.open("xb") as out:
        result = subprocess.run([sys.executable, "-u", str(worker), "--assignment", str(path)],
                                cwd=ROOT, env=env, stdout=out, stderr=subprocess.STDOUT, check=False)
    terminal = schedule.receipt(assignment)
    if terminal:
        if terminal.get("max_calls") != CAP or terminal.get("budget_condition") != CONDITION:
            raise ValueError(f"Terminal receipt uses an unexpected budget: {assignment['run_id']}")
        return terminal
    value = {key: assignment[key] for key in ("run_id", "phase", "sample_id", "model_family", "repeat", "pdf_sha256",
                                              "max_calls", "original_max_calls", "budget_condition", "nominal_cell_id")}
    for key in ("recovery_of", "replaces_unstarted"):
        if key in assignment:
            value[key] = assignment[key]
    value.update(status="interrupted", stop_reason="worker_exited_without_terminal", started_at=started,
                 ended_at=schedule.now(), worker_exit_code=result.returncode)
    schedule.atomic_write(physical / "terminal.json", value)
    return value


def supplement_output(plan):
    result = []
    for row in plan:
        recorded = schedule.receipt(row)
        result.append(recorded or {**row, "status": "not_started"})
    write_rows(SUPPLEMENTAL_RUNS, result)


def lab_preflight(path):
    environment = schedule.environment("P3", path)
    request = urllib.request.Request(LAB_URL + "/models",
        headers={"Authorization": "Bearer " + environment["LOCAL_VLLM_API_KEY"]})
    try:
        with urllib.request.build_opener(urllib.request.ProxyHandler({})).open(request, timeout=12) as response:
            models = json.load(response).get("data", [])
            matched = next((model for model in models if model.get("id") == LAB_ID), None)
            return {"available": matched is not None, "status_code": response.status,
                    "model": LAB_ID, "advertised_context": (matched or {}).get("max_model_len")}
    except Exception as exc:
        return {"available": False, "error_class": type(exc).__name__, "model": LAB_ID}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--transition", type=Path, default=CONTROLLER / "budget-transition.json")
    parser.add_argument("--worker", type=Path, default=Path(__file__).with_name("budget_worker.py"))
    parser.add_argument("--luna-env", type=Path, required=True)
    parser.add_argument("--lab-env", type=Path, required=True)
    parser.add_argument("--initial-supplements-only", action="store_true",
                        help="Complete old 210-call budget recoveries before releasing further conditions.")
    args = parser.parse_args()
    worker = args.worker.resolve(strict=True)
    original = schedule.register()
    transition = schedule.read(args.transition.resolve(strict=True))
    native_publish, native_invoke = schedule.publish, schedule.invoke
    with (PRIVATE / "dispatch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        nominal, recovery = effective_plan(original, transition)
        reconcile_prior_dispositions(recovery + nominal)
        restart_at = datetime.now(timezone.utc).isoformat()
        proof = DOCS / "budget-transition.json"
        if not proof.exists():
            schedule.atomic_write(proof, {
                **{k: v for k, v in transition.items() if not k.endswith("_local_only")},
                "old_workers_drained_before_new_dispatch": True,
                "restart_at_utc": restart_at,
                "amended_nominal_conditions": sum(row.get("budget_condition") == CONDITION for row in nominal),
                "supplemental_conditions": len(recovery),
                "budget_worker_sha256": run_digest(worker),
            })
        schedule.append_event("budget_drain_reconciled", transition["original_orchestrator_phase"],
                              nominal_raised=sum(row.get("budget_condition") == CONDITION for row in nominal),
                              supplements=len(recovery), old_budget=PRIOR, raised_budget=CAP)
        order = recovery + nominal
        selected = recovery if args.initial_supplements_only else order
        selected_phases = ("P1",) if args.initial_supplements_only else schedule.PHASES

        def publish(_):
            result = native_publish(nominal)
            supplement_output(recovery)
            return result

        schedule.publish = publish
        schedule.invoke = lambda row, env: invoke(row, env, worker)
        try:
            publish(order)
            for current_phase in selected_phases:
                if not any(row["phase"] == current_phase and schedule.receipt(row) is None for row in selected):
                    continue
                if current_phase == "P3":
                    snapshot = lab_preflight(args.lab_env)
                    schedule.atomic_write(DOCS / "lab-preflight-at-dispatch.json", snapshot)
                    if not snapshot["available"]:
                        blocked = {row["run_id"]: {"status": "blocked_model", "stop_reason": "lab_model_refresh_unavailable",
                                                   "max_calls": CAP, "budget_condition": CONDITION}
                                   for row in nominal if row["phase"] == "P3" and schedule.receipt(row) is None}
                        schedule.atomic_write(PRIVATE / "blocked.json", blocked)
                        publish(order)
                        schedule.append_event("blocked_model", "P3", reason="lab_model_refresh_unavailable")
                        return 2
                env_file = args.lab_env if current_phase == "P3" else args.luna_env
                outcome = schedule.dispatch(selected, current_phase, env_file)
                if outcome:
                    return outcome
            if args.initial_supplements_only:
                if any(schedule.receipt(row) is None for row in recovery):
                    raise RuntimeError("Initial supplemental archive is incomplete")
                schedule.append_event("initial_supplements_checkpoint", "P1", recovery_count=len(recovery))
        finally:
            schedule.publish, schedule.invoke = native_publish, native_invoke
    return 0


def run_digest(path):
    import hashlib
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


if __name__ == "__main__":
    sys.exit(main())
