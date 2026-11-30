"""Dispatch the raised-reviewer-budget replay with a separate run register."""
from __future__ import annotations

import argparse
import asyncio
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

from .ledger import publish, run_budget
from .schedule import EXP, LUNA_ENDPOINT, ROOT, credentials, lines, now, write

PUBLIC = EXP / "raised-budget-v1"
PRIVATE = ROOT / "outputs/formal-revalidation/raised-budget-v1"
JOURNAL = PRIVATE / "schedule"
LEDGER = PRIVATE / "ledger"
MODEL = "gpt-6-luna"
MAX_CALLS = 640
FATAL = {"technical_block", "provider_failure", "execution_error", "budget_accounting_failure"}
AUTH_FAILURES = {"model.request.authentication_failed", "model.request.access_denied"}


def groups(rows):
    grouped = defaultdict(list)
    registered_nominals = set()
    for row in rows:
        nominal = row["nominal_cell_id"]
        if row["phase"] != "P2" or row["model"] != "luna" or nominal in registered_nominals:
            raise ValueError("Unexpected phase, model, or duplicate nominal cell in budget replay")
        registered_nominals.add(nominal)
        grouped[row["physical_run_id"]].append(row)
    for group in grouped.values():
        shared = ("case_id", "strategy", "model", "downstream_repeat", "input_fingerprint",
                  "selected_ids", "budget_protocol", "baseline_physical_run_id")
        if any(any(row[key] != group[0][key] for key in shared) for row in group[1:]):
            raise ValueError("Incompatible registration for a shared physical budget replay")
    return [sorted(group, key=lambda row: row["requested_K"]) for group in grouped.values()]


async def run_registered(cell):
    from unittest.mock import patch

    from . import frozen, raised_budget

    args = (cell["case_id"], cell["strategy"], cell["requested_K"],
            cell["downstream_repeat"], "luna", cell["physical_run_id"])
    original_id = cell.get("retry_of")
    if original_id is None:
        return await raised_budget.run_cell(*args)
    if cell["physical_run_id"] != original_id + "-retry1":
        raise ValueError("Invalid raised-budget retry identity")
    with raised_budget._replay_context(raised_budget.baseline_cells()):
        registered_cell = frozen._cell

        def reroute(*parameters):
            original = registered_cell(*parameters)
            if original["physical_run_id"] != original_id:
                raise ValueError("Retry changed the original physical input")
            raw = Path(original["raw_dir"]).parent.parent / cell["physical_run_id"] / "raw"
            return {**original, "physical_run_id": cell["physical_run_id"],
                    "raw_dir": str(raw), "retry_of": original_id}

        with patch.object(frozen, "_cell", reroute):
            return await frozen.run_cell(*args)


async def worker(invocation):
    record = json.loads(invocation.read_text())
    cell = record["cell"]
    run_id = cell["physical_run_id"]
    row = {**cell, "nominal_cell_ids": record["nominal_cell_ids"], "started_at": now()}
    try:
        credentials()
        with run_budget(run_id, experiment_phase="P2", model=MODEL, max_calls=MAX_CALLS,
                        nominal_cells=row["nominal_cell_ids"], expected_endpoint=LUNA_ENDPOINT,
                        private_root=LEDGER):
            outcome = await run_registered(cell)
        if not isinstance(outcome, dict) or not outcome.get("status"):
            raise RuntimeError("Raised budget adapter returned no terminal status")
        row.update(outcome)
    except Exception as error:
        row.update(status="execution_error", stop_reason=type(error).__name__)
        write(invocation.parent / "private-error.json", {"exception": repr(error)})
    row["ended_at"] = now()
    write(invocation.parent / "outcome.json", row)


def run_group(group):
    cell = group[0]
    run_id = cell["physical_run_id"]
    folder = JOURNAL / run_id
    folder.mkdir(exist_ok=True, mode=0o700)
    invocation = folder / "invocation.json"
    finished = folder / "outcome.json"
    if finished.exists():
        return json.loads(finished.read_text())
    if invocation.exists():
        raise RuntimeError(f"Reconcile unresolved interval for physical run {run_id}")
    write(invocation, {"cell": cell, "nominal_cell_ids": [item["nominal_cell_id"] for item in group]})
    print("starting", run_id, flush=True)
    command = [sys.executable, "-m", "scripts.formal_revalidation.raised_schedule", "worker", str(invocation)]
    code = subprocess.run(command, cwd=ROOT, check=False).returncode
    if not finished.exists():
        raise RuntimeError(f"Raised replay worker {run_id} returned {code} without a receipt")
    result = json.loads(finished.read_text())
    print("finished", run_id, result["status"], flush=True)
    return result


def dispatch():
    gate = json.loads((PUBLIC / "launch-gate.json").read_text())
    if gate.get("approved") is not True or gate.get("max_calls") != MAX_CALLS:
        raise ValueError("Raised-budget register has no valid dispatch gate")
    listed = gate.get("sha256", {})
    for name in ("cells.jsonl", "manifest.json"):
        with (PUBLIC / name).open("rb") as handle:
            digest = hashlib.file_digest(handle, "sha256").hexdigest()
        if digest != listed.get(name):
            raise ValueError(f"Raised-budget registration hash changed for {name}")

    rows = lines(PUBLIC / "cells.jsonl")
    seen = {row["physical_run_id"] for row in lines(PUBLIC / "runs.jsonl")}
    to_launch = [group for group in groups(rows) if group[0]["physical_run_id"] not in seen]
    slots = json.loads((EXP / "protocol.json").read_text())["P2"]["parallel_units"]
    prior_failure = None
    with ThreadPoolExecutor(max_workers=slots) as executor, (PUBLIC / "runs.jsonl").open("a") as record:
        for offset in range(0, len(to_launch), slots):
            batch = [executor.submit(run_group, group) for group in to_launch[offset:offset+slots]]
            stop = False
            for future in batch:
                result = future.result()
                record.write(json.dumps(result, ensure_ascii=False, sort_keys=True) + "\n")
                record.flush()
                os.fsync(record.fileno())
                status, reason = result["status"], result.get("stop_reason")
                failure = (status, reason) if status in FATAL else None
                if reason in AUTH_FAILURES or status in {"technical_block", "budget_accounting_failure"}:
                    stop = True
                if failure and failure == prior_failure:
                    stop = True
                prior_failure = failure
            if stop:
                write(PUBLIC / "dispatch-status.json",
                      {"status": "paused_after_fatal_receipts", "last_failure": prior_failure, "at": now()})
                return 2
    write(PUBLIC / "dispatch-status.json", {"status": "assigned_batch_terminal", "at": now()})
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "publish", "worker"))
    parser.add_argument("invocation", nargs="?", type=Path)
    arguments = parser.parse_args()
    if arguments.action == "publish":
        summary = publish(private_root=LEDGER, public_dir=PUBLIC)
        print(summary["physical_run_count"], "accounted raised-budget physical runs")
        return 0
    if arguments.action == "worker":
        if arguments.invocation is None or not arguments.invocation.resolve().is_relative_to(JOURNAL):
            parser.error("worker requires a registered invocation in the private journal")
        asyncio.run(worker(arguments.invocation))
        return 0
    JOURNAL.mkdir(parents=True, mode=0o700, exist_ok=True)
    with (JOURNAL / "dispatch.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return dispatch()


if __name__ == "__main__":
    sys.exit(main())
