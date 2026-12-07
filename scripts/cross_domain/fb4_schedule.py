"""Continue the recorded cross-domain matrix under FB4 after in-flight A runs drain."""
from __future__ import annotations

import argparse
import fcntl
from pathlib import Path

from scripts.cross_domain import schedule

if __package__:
    from . import budget_schedule as budget
    from . import fb4_worker
else:
    import budget_schedule as budget
    import fb4_worker

PROOF = schedule.DOCS / "strategy-transition.json"


def register(nominal, recovery, transition, control):
    a_ids = set(transition["assigned_at_switch"])
    physical = {row["run_id"]: row for row in nominal + recovery}
    assigned = {path.stem: path for path in (schedule.PRIVATE / "assignments").glob("*.json")}
    if transition["change"] != "A_to_FB4" or not a_ids <= assigned.keys() <= physical.keys():
        raise ValueError("Invalid strategy drain inventory")
    if any(schedule.receipt(physical[run_id]) is None for run_id in a_ids):
        raise RuntimeError("The A scheduler released its lock without draining all assigned runs")
    if not {row["run_id"] for row in recovery} <= a_ids:
        raise ValueError("An original-budget recovery was not assigned before the switch")

    amendments = [
        {**row, **control} for row in nominal if row["run_id"] not in a_ids
    ]
    if any(row.get("budget_condition") != budget.CONDITION or row["max_calls"] != budget.CAP
           or row.get("replaces_unstarted") != row["run_id"] for row in amendments):
        raise ValueError("FB4 can only cover the remaining 420-call nominal assignments")
    by_id = {row["run_id"]: row for row in amendments}
    for run_id, path in assigned.items():
        if run_id in a_ids:
            if schedule.read(path).get("planner_policy", "A") != "A":
                raise ValueError(f"Old assignment policy has changed: {run_id}")
        elif schedule.read(path) != by_id[run_id]:
            raise ValueError(f"Unrecognized dispatch after strategy switch: {run_id}")
        if schedule.receipt(physical[run_id]) is None:
            raise ValueError(f"Earlier launch has no terminal receipt: {run_id}")

    budget.write_rows(fb4_worker.REGISTRY, amendments, immutable=True)
    if not PROOF.is_file():
        schedule.atomic_write(PROOF, {
            **{k: v for k, v in transition.items() if not k.endswith("_local_only")},
            **control,
            "old_policy": "A",
            "old_workers_drained_before_new_dispatch": True,
            "released_at_utc": schedule.now(),
            "new_conditions": len(amendments),
            "amendments_sha256": budget.run_digest(fb4_worker.REGISTRY),
        })
        schedule.append_event("planner_policy_switched", transition["snapshot_phase"],
                              old_policy="A", next_policy=fb4_worker.POLICY,
                              drained=len(a_ids), new_conditions=len(amendments))
    else:
        proof = schedule.read(PROOF)
        if any(proof.get(key) != value for key, value in control.items()):
            raise ValueError("FB4 executable or prompt changed after the first dispatch")

    return [by_id.get(row["run_id"], row) for row in nominal]


def invoke(row, env, worker):
    control = {key: value for key, value in row.items() if key.startswith("planner_policy")}
    result = budget.invoke(row, env, worker)
    if result.get("stop_reason") == "worker_exited_without_terminal" and "planner_policy" not in result:
        result.update(control)
        schedule.atomic_write(schedule.run_path(row) / "terminal.json", result)
    if not control or any(result.get(key) != value for key, value in control.items()):
        raise ValueError(f"Worker's recorded policy does not match assignment: {row['run_id']}")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strategy-transition", type=Path, required=True)
    parser.add_argument("--budget-transition", type=Path, required=True)
    parser.add_argument("--luna-env", type=Path, required=True)
    parser.add_argument("--lab-env", type=Path, required=True)
    args = parser.parse_args()
    control = fb4_worker.binding()
    worker = Path(fb4_worker.__file__).resolve()
    original = schedule.register()
    previous = schedule.read(args.budget_transition)
    transition = schedule.read(args.strategy_transition)

    with (schedule.PRIVATE / "dispatch.lock").open("a") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        nominal, recovery = budget.effective_plan(original, previous)
        budget.reconcile_prior_dispositions(recovery + nominal)
        nominal = register(nominal, recovery, transition, control)
        native_publish, native_invoke = schedule.publish, schedule.invoke

        def publish(_):
            result = native_publish(nominal)
            budget.supplement_output(recovery)
            return result

        def dispatch_run(row, env):
            if row.get("planner_policy") != fb4_worker.POLICY:
                raise ValueError(f"Cannot start an A-strategy run after the switch: {row['run_id']}")
            return invoke(row, env, worker)

        schedule.publish, schedule.invoke = publish, dispatch_run
        try:
            publish(nominal)
            for phase in schedule.PHASES:
                remaining = [row for row in nominal if row["phase"] == phase and schedule.receipt(row) is None]
                if not remaining:
                    continue
                if phase == "P3":
                    snapshot = budget.lab_preflight(args.lab_env)
                    schedule.atomic_write(schedule.DOCS / "lab-preflight-at-dispatch.json", snapshot)
                    if not snapshot["available"]:
                        blocked = {
                            row["run_id"]: {
                                "status": "blocked_model", "stop_reason": "lab_model_refresh_unavailable",
                                "max_calls": budget.CAP, "budget_condition": budget.CONDITION, **control,
                            }
                            for row in remaining
                        }
                        schedule.atomic_write(schedule.PRIVATE / "blocked.json", blocked)
                        publish(nominal)
                        schedule.append_event("blocked_model", phase, reason="lab_model_refresh_unavailable")
                        return 2
                code = schedule.dispatch(nominal, phase, args.lab_env if phase == "P3" else args.luna_env)
                if code:
                    return code
        finally:
            schedule.publish, schedule.invoke = native_publish, native_invoke
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
