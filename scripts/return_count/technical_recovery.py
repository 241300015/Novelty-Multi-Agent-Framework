"""Schedule only transport-interrupted experimental inputs; never erase dispatched attempts."""

import argparse
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_return_count_experiment import ROOT, append, hash_data, locked, now, read, rows, write


def schedule(root):
    policy = read(root / "technical-recovery-policy.json")
    cells = rows(root / "cells.jsonl")
    outcomes = {r["physical_run_id"]: r for r in rows(root / "runs.jsonl")}
    calls = rows(root / "calls.jsonl")
    pending = []
    for cell in cells:
        key = cell["physical_run_id"]
        attempt = cell.get("physical_attempt", 1)
        run = outcomes.get(key)
        if not run or run["status"] != "provider_failure" or run.get("stop_reason") != "model.transport":
            continue
        reason_file = root / run["raw_dir"] / "research-result.json"
        reason = read(reason_file).get("warnings", []) if reason_file.is_file() else []
        cause = " ".join(str(x) for x in reason).lower()
        if not any(signal.lower() in cause for signal in policy["transport_signals"]):
            continue
        if attempt >= policy["max_attempts_per_input"]:
            continue
        ledger = [r for r in calls if r["physical_run_id"] == key]
        if not ledger or not any(r.get("transport_invoked") and r.get("status") == "failed" for r in ledger):
            raise RuntimeError("Missing dispatch evidence for transport recovery")
        planned = cell.get("planned_physical_run_id", key)
        following = f"{planned}-t{attempt + 1}"
        cell.update(planned_physical_run_id=planned, physical_attempt=attempt + 1,
                    physical_run_id=following)
        if not any(entry["failed_physical_run_id"] == key for entry in pending):
            pending.append(dict(failed_physical_run_id=key, next_physical_run_id=following,
                input_fingerprint=cell["input_fingerprint"], physical_attempt=attempt + 1,
                reason="Transient connection loss; no response to final dispatched request",
                failed_attempt_calls=len(ledger), recorded_at=now(), policy_sha256=hash_data(policy)))
    if pending:
        for item in pending:
            append(root / "recovery.jsonl", item)
        write(root / "cells.jsonl", cells, lines=True)
    return pending


if __name__ == "__main__":
    cmd = argparse.ArgumentParser(__doc__)
    cmd.add_argument("--root", type=Path, default=ROOT)
    args = cmd.parse_args()
    with locked():
        print(schedule(args.root))
