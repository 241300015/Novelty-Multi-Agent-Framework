"""Run one bounded recovery episode after a documented TLS outage has cleared."""
import asyncio
from datetime import datetime
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_return_count_experiment import (
    ROOT, append, credentials, dispatch_state, file_sha, hash_data, locked,
    now, read, record_run, recover_rows, rows, write,
)
from return_count import budget, downstream
from return_count.byline_v2 import (
    CONTROLLED_KEYS, TERMINAL, budget_check, prepare, retryable, verify_final,
)


def record_binding(root, directory, cell, previous, outcome):
    key = cell["nominal_cell_id"]
    current = rows(root / "cells.jsonl")
    amended = rows(root / "amendment/bindings.jsonl")
    target = outcome["physical_run_id"]
    row = next(c for c in current if c["nominal_cell_id"] == key)
    binding = next(b for b in amended if b["nominal_cell_id"] == key)
    if row["physical_run_id"] not in (previous["physical_run_id"], target):
        raise RuntimeError("Competing recovery mapping")
    if row["input_fingerprint"] != outcome["input_fingerprint"]:
        raise RuntimeError("Recovery changed a frozen model-visible input")
    row.update(physical_run_id=target, restored_from=previous["physical_run_id"])
    binding.update(corrected_physical_run_id=target, corrected_terminal_status=outcome["status"],
                   restored_from=previous["physical_run_id"], reason="Same corrected input after verified TLS recovery")
    write(root / "cells.jsonl", current, lines=True)
    write(root / "amendment/bindings.jsonl", amended, lines=True)
    path = directory / "bindings.jsonl"
    if not any(b["nominal_cell_id"] == key for b in rows(path)):
        append(path, binding)


async def recover(root):
    directory = root / "amendment/restored1"
    probes = rows(directory / "probes.jsonl")
    valid = [p for p in probes if p["method"] == "GET" and
             p["url"] == "https://api.openai.com/v1/models/gpt-6-luna" and
             p["http_status"] == 200 and p["returned_id"] == "gpt-6-luna"
             and p["client"] == "urllib.request"]
    times = sorted(datetime.fromisoformat(p["ended_at"]) for p in valid)
    if len(times) < 2 or (times[-1]-times[0]).total_seconds() < 30:
        raise RuntimeError("Two successful normal-route probes with a 30-second interval are required")
    proposed, materials = await prepare(root)
    pools = read(root / "freeze/pools.json")
    runs = recover_rows(root)
    if any(run["status"] == "started" for run in runs.values()):
        raise RuntimeError("A physical run still needs terminal reconciliation")
    archive = directory / "outage-cells.jsonl"
    if not archive.exists():
        write(archive, rows(root / "cells.jsonl"), lines=True)
        write(directory / "outage-bindings.jsonl", rows(root / "amendment/bindings.jsonl"), lines=True)
    originals = {c["nominal_cell_id"]: c for c in rows(archive)}
    if len(proposed) != 6 or not all(retryable(root, runs[originals[cell["nominal_cell_id"]]["physical_run_id"]])
                                    for cell in proposed):
        raise RuntimeError("Recovery covers only the six verified failed byline inputs")
    policy_path = directory / "protocol.json"
    if not policy_path.exists():
        write(policy_path, dict(episode="restored1", model="gpt-6-luna", max_additional_runs=6,
             failure_behavior="stop on renewed endpoint failure; no network retries in this episode",
             prior_cells_sha256=file_sha(archive), probes_sha256=file_sha(directory / "probes.jsonl"),
             execution_profile_sha256=file_sha(root / "luna-profile.json"),
             controller_sha256=file_sha(Path(__file__)), applies_to=[c["nominal_cell_id"] for c in proposed]))
    credentials()
    for pos, cell in enumerate(proposed):
        key = cell["planned_physical_run_id"] + "-restored1"
        previous = originals[cell["nominal_cell_id"]]
        if any(previous[k] != cell[k] for k in (*CONTROLLED_KEYS, "input_fingerprint")):
            raise RuntimeError("Recovery view differs from failed view")
        outcome = runs.get(key)
        if outcome is None:
            decision = budget_check(root, len(proposed)-pos)
            append(directory / "reserve-checks.jsonl", decision)
            if not decision["allowed"]:
                dispatch_state(root, "budget_stop", "累计预留额度不足，恢复批次暂停")
                return 2
            raw = root / "raw" / key
            raw.mkdir(parents=True, exist_ok=False)
            outcome = {**cell, "physical_run_id":key, "physical_attempt":previous["physical_attempt"]+1,
                       "restored_from":previous["physical_run_id"], "raw_dir":str(raw.relative_to(root)),
                       "nominal_cell_ids":[cell["nominal_cell_id"]], "started_at":now(), "status":"started"}
            write(raw / "start.json", outcome)
            record_run(root, outcome)
            print("starting", key, flush=True)
            started = time.monotonic()
            try:
                with budget.run_budget(root, key, outcome["nominal_cell_ids"], cell["downstream_repeat"]):
                    execution = await downstream.execute(pools[cell["case_id"]][cell["strategy"]], cell["selected_ids"],
                                                         materials, raw, cell["summary_input_date"])
                if execution.get("status") not in TERMINAL:
                    raise RuntimeError("Missing formal terminal status")
                outcome.update(execution)
            except Exception as exc:
                outcome.update(status="execution_error", stop_reason=f"{type(exc).__name__}: {str(exc)[:400]}")
            outcome.update(ended_at=now(), elapsed_seconds=round(time.monotonic()-started, 3))
            write(raw / "outcome.json", outcome)
            record_run(root, outcome)
            print("finished", key, outcome["status"], flush=True)
        record_binding(root, directory, cell, previous, outcome)
        if outcome["status"] in {"provider_failure", "execution_error"}:
            dispatch_state(root, "restoration_stopped", f"恢复批次遇到 {outcome['status']}，停止后续派发")
            return 2
    verify_final(root)
    dispatch_state(root, "matrix_all_terminal", "全部 48 个名义单元已有正式终态，含独立记录的技术截断")
    return 0


if __name__ == "__main__":
    with locked():
        sys.exit(asyncio.run(recover(ROOT)))
