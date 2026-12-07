"""Repeat the documented budget switch on an independently prepared replica."""

from __future__ import annotations

import argparse
import fcntl
from pathlib import Path
import subprocess
import sys

from . import budget_schedule, schedule
from .freeze import PRIVATE, ROOT

ARCHIVED = ROOT / "outputs/cross-domain-replica/published-protocol/budget-transition.json"
LOCAL = ROOT / "outputs/cross-domain-controller/budget-transition.json"
STRATEGY_REFERENCE = ARCHIVED.with_name("strategy-transition.json")
STRATEGY_LOCAL = LOCAL.with_name("fb4-transition.json")


def original_subset(registered, reference):
    ids = reference.get("already_registered_at_signal", [])
    available = {row["run_id"]: row for row in registered if row["phase"] == "P1"}
    if not ids or len(ids) != len(set(ids)) or not set(ids) <= available.keys():
        raise ValueError("Archived transition does not specify a unique initial P1 subset")
    return [row for row in registered if row["run_id"] in ids]


def record_old_budget(luna_env):
    reference = schedule.read(ARCHIVED)
    plan = schedule.register()
    initial = original_subset(plan, reference)
    PRIVATE.mkdir(parents=True, exist_ok=True)
    with (PRIVATE / "dispatch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if LOCAL.exists():
            return 0
        publish = schedule.publish
        schedule.publish = lambda _condition: publish(plan)
        try:
            schedule.publish(plan)
            outcome = schedule.dispatch(initial, "P1", luna_env)
        finally:
            schedule.publish = publish
        if outcome:
            return outcome
        if any(schedule.receipt(row) is None for row in initial):
            raise RuntimeError("The replica's initial paper cohort has missing physical receipts")
        initial_ids = [row["run_id"] for row in initial]
        schedule.atomic_write(LOCAL, {
            "authorized_at_utc": schedule.now(),
            "prior_per_run_max_calls": reference["prior_per_run_max_calls"],
            "new_per_run_max_calls": reference["new_per_run_max_calls"],
            "original_orchestrator_phase": "P1",
            "scope": "fresh replica of the archived before/after allocation, with newly observed eligibility",
            "reference_switch_time_utc": reference["authorized_at_utc"],
            "already_registered_at_signal": initial_ids,
            "terminal_before_signal": initial_ids,
        })
    return 0


def record_old_strategy(luna_env, reference):
    with (PRIVATE / "dispatch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if STRATEGY_LOCAL.exists():
            return 0
        nominal, recovery = budget_schedule.effective_plan(schedule.register(), schedule.read(LOCAL))
        p1 = [row for row in nominal if row["phase"] == "P1"]
        original_ids = {row["run_id"] for row in p1}
        referenced = {run_id for run_id in reference["assigned_at_switch"] if not run_id.endswith("-budget420")}
        if original_ids != referenced:
            raise ValueError("Archived A-to-FB4 transition does not follow the first-run Luna cohort")
        original_publish, original_invoke = schedule.publish, schedule.invoke

        def publish(_):
            original_publish(nominal)
            budget_schedule.supplement_output(recovery)

        def invoke(row, env):
            return budget_schedule.invoke(row, env, Path(budget_schedule.__file__).with_name("budget_worker.py"))

        schedule.publish, schedule.invoke = publish, invoke
        try:
            publish(p1)
            result = schedule.dispatch([*recovery, *p1], "P1", luna_env)
        finally:
            schedule.publish, schedule.invoke = original_publish, original_invoke
        if result:
            return result
        if any(schedule.receipt(row) is None for row in [*recovery, *p1]):
            raise RuntimeError("The replica's A cohort has missing physical receipts")
        ids = sorted(row["run_id"] for row in [*recovery, *p1])
        schedule.atomic_write(STRATEGY_LOCAL, {
            "authorized_at_utc": schedule.now(), "change": "A_to_FB4", "snapshot_phase": "P1",
            "reference_switch_time_utc": reference["authorized_at_utc"],
            "assigned_at_switch": ids, "terminal_at_switch": ids,
        })
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--luna-env", type=Path, required=True)
    parser.add_argument("--lab-env", type=Path, required=True)
    args = parser.parse_args()
    if not ARCHIVED.is_file():
        raise SystemExit("An independently prepared replica and its archived transition are required")
    status = record_old_budget(args.luna_env)
    if status:
        return status
    if not STRATEGY_REFERENCE.is_file():
        return subprocess.run([sys.executable, "-u", "-m", "scripts.cross_domain.budget_schedule",
                               "--transition", str(LOCAL), "--luna-env", str(args.luna_env),
                               "--lab-env", str(args.lab_env)], cwd=ROOT, check=False).returncode
    status = record_old_strategy(args.luna_env, schedule.read(STRATEGY_REFERENCE))
    if status:
        return status
    return subprocess.run([sys.executable, "-u", "-m", "scripts.cross_domain.fb4_schedule",
                           "--strategy-transition", str(STRATEGY_LOCAL), "--budget-transition", str(LOCAL),
                           "--luna-env", str(args.luna_env), "--lab-env", str(args.lab_env)],
                          cwd=ROOT, check=False).returncode


if __name__ == "__main__":
    sys.exit(main())
