"""Run the frozen downstream matrix in fixed batches with durable physical run IDs."""
from __future__ import annotations

import argparse
import asyncio
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
EXP = ROOT / "docs/experiments/formal-workflow-revalidation"
JOURNAL = ROOT / "outputs/formal-revalidation/schedule"
LUNA_ENDPOINT = "https://api.openai.com/v1/chat/completions"
BLOCKING = {"technical_block", "budget_accounting_failure", "provider_failure", "execution_error"}


def now():
    return datetime.now(timezone.utc).isoformat()


def lines(path):
    return [json.loads(s) for s in path.read_text().splitlines() if s] if path.is_file() else []


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    draft = path.with_suffix(".tmp")
    with draft.open("w", encoding="utf8") as file:
        json.dump(value, file, ensure_ascii=False, sort_keys=True, indent=2)
        file.write("\n")
        file.flush()
        os.fsync(file.fileno())
    draft.replace(path)


def append_run(row):
    with (EXP/"runs.jsonl").open("a", encoding="utf8") as file:
        file.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        file.flush()
        os.fsync(file.fileno())


def pending_groups(phase, batch, all_cells):
    groups = {}
    for cell in all_cells:
        if cell["phase"] != phase:
            continue
        case, repeat = cell["case_id"], cell["downstream_repeat"]
        pilot = case == "dev-01" and repeat == 1
        if phase == "P2" and ((batch == "pilot" and not pilot) or (batch != "pilot" and pilot)):
            continue
        if batch == "repeat1" and repeat != 1 or batch == "repeat2" and repeat != 2:
            continue
        groups.setdefault(cell["physical_run_id"], []).append(cell)
    order = {"dev-01": 0, "sketch-dbh": 1, "dsgnn": 2, "dev-02": 3}
    for key, group in groups.items():
        common = ("phase", "case_id", "strategy", "model", "downstream_repeat", "input_fingerprint", "selected_ids")
        if any(any(c[name] != group[0][name] for name in common) for c in group):
            raise ValueError(f"Nonidentical cells share physical identity {key}")
    return sorted(groups.values(), key=lambda group: (group[0]["downstream_repeat"],
                  order[group[0]["case_id"]], group[0]["strategy"], group[0]["requested_K"]))


def credentials():
    from dotenv import dotenv_values
    configured = os.getenv("NOVELTY_FORMAL_ENV_FILE")
    if configured:
        value = dotenv_values(Path(configured).resolve(strict=True)).get("OPENAI_API_KEY")
        if not value or not value.strip():
            raise RuntimeError("Explicit Luna credential configuration has no key")
        os.environ["OPENAI_API_KEY"] = value
    if not os.getenv("OPENAI_API_KEY", "").strip():
        raise RuntimeError("Luna credential unavailable")


async def worker(spec):
    from scripts.formal_revalidation import frozen
    from scripts.formal_revalidation.ledger import run_budget
    cell, ids = spec["cell"], spec["nominals"]
    phase = cell["phase"]
    model = "luna" if phase == "P2" else "qwen"
    key = cell["physical_run_id"]
    row = {**cell, "nominal_cell_ids": ids, "started_at": now()}
    try:
        if model == "luna":
            credentials()
            proved_model, endpoint = "gpt-6-luna", LUNA_ENDPOINT
        else:
            proved_model = os.environ["NOVELTY_FORMAL_QWEN_MODEL"]
            endpoint = os.environ["NOVELTY_FORMAL_QWEN_ENDPOINT"]
        with run_budget(key, experiment_phase=phase, model=proved_model, max_calls=spec["max_calls"],
                        nominal_cells=ids, expected_endpoint=endpoint):
            outcome = await frozen.run_cell(cell["case_id"], cell["strategy"], cell["requested_K"],
                                            cell["downstream_repeat"], model, key)
        if not isinstance(outcome, dict) or not outcome.get("status"):
            raise RuntimeError("Adapter returned no explicit terminal status")
        row.update(outcome)
    except Exception as exc:
        row.update(status="execution_error", stop_reason=type(exc).__name__)
        write(JOURNAL / key / "private-error.json", {"exception": repr(exc)})
    row["ended_at"] = now()
    write(JOURNAL / key / "outcome.json", row)


def start_worker(group, max_calls):
    cell = group[0]
    key = cell["physical_run_id"]
    attempt_folder = JOURNAL / key
    attempt_folder.mkdir(exist_ok=True)
    finished = attempt_folder / "outcome.json"
    invocation = attempt_folder / "invocation.json"
    if finished.is_file():
        return json.loads(finished.read_text())
    if invocation.exists():
        raise RuntimeError(f"Run {key} has an unresolved interval; reconcile its exact artifacts")
    write(invocation, {"cell": cell, "nominals": [x["nominal_cell_id"] for x in group], "max_calls": max_calls})
    print("starting", key, flush=True)
    return_code = subprocess.run(
        [sys.executable, "-m", "scripts.formal_revalidation.schedule", "worker", str(invocation)],
        cwd=ROOT, check=False,
    ).returncode
    if not finished.is_file():
        raise RuntimeError(f"Worker exited {return_code} before a terminal receipt for {key}")
    result = json.loads(finished.read_text())
    print("finished", key, result.get("status"), flush=True)
    return result


def dispatch(phase, batch):
    gate = json.loads((EXP/"launch-gates.json").read_text())
    if gate.get(phase, {}).get(batch) is not True:
        raise RuntimeError(f"The {phase}/{batch} offline deployment gate is not satisfied")
    for name in ("cells.jsonl", "frozen-manifest.json"):
        with (EXP/name).open("rb") as file:
            actual = hashlib.file_digest(file, "sha256").hexdigest()
        if actual != gate.get("frozen_sha256", {}).get(name):
            raise RuntimeError(f"{name} differs from the locked launch register")
    config = json.loads((EXP/"protocol.json").read_text())[phase]
    max_calls = gate[f"{phase}_max_model_calls"]
    if type(max_calls) is not int or max_calls <= 0:
        raise ValueError("Frozen phase requires a positive bounded call allowance")
    groups = pending_groups(phase, batch, lines(EXP/"cells.jsonl"))
    seen = {r["physical_run_id"] for r in lines(EXP/"runs.jsonl")}
    groups = [g for g in groups if g[0]["physical_run_id"] not in seen]
    parallel = config["parallel_units"]
    if not groups:
        return 0
    prior_fatal = None
    with ThreadPoolExecutor(max_workers=parallel) as executor:
        for position in range(0, len(groups), parallel):
            block = groups[position:position+parallel]
            active = [executor.submit(start_worker, group, max_calls) for group in block]
            hard_stop = False
            for future in active:
                result = future.result()
                append_run(result)
                status = result["status"]
                fatal = (status, result.get("stop_reason")) if status in BLOCKING else None
                unrecoverable = result.get("stop_reason") in {
                    "model.request.authentication_failed", "model.request.access_denied",
                }
                if unrecoverable or status in {"budget_accounting_failure", "technical_block"} or (
                    fatal and fatal == prior_fatal
                ):
                    hard_stop = True
                prior_fatal = fatal
            if hard_stop:
                write(EXP/"dispatch-status.json", {"phase":phase,"batch":batch,
                      "status":"paused_after_fatal_receipts","last_receipt":prior_fatal, "at":now()})
                return 2
    write(EXP/"dispatch-status.json", {"phase":phase,"batch":batch,"status":"assigned_batch_terminal","at":now()})
    return 0


def main():
    JOURNAL.mkdir(parents=True, exist_ok=True)
    if len(sys.argv) == 3 and sys.argv[1] == "worker":
        asyncio.run(worker(json.loads(Path(sys.argv[2]).read_text())))
        return 0
    cli = argparse.ArgumentParser(__doc__)
    cli.add_argument("phase", choices=["P2", "P3"])
    cli.add_argument("batch", choices=["pilot", "repeat1", "repeat2", "subset"])
    args = cli.parse_args()
    if (args.phase == "P3") != (args.batch == "subset"):
        raise ValueError("P3 uses its registered subset; P2 uses pilot/repeat1/repeat2")
    with (JOURNAL/"dispatch.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return dispatch(args.phase, args.batch)


if __name__ == "__main__":
    sys.exit(main())
