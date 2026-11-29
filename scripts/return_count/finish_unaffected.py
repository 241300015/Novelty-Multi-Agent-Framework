"""Continue unchanged frozen views after withdrawing four unstarted byline-v1 assignments."""
import asyncio
from datetime import datetime, timezone
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_return_count_experiment import (
    ROOT, credentials, dispatch_state, execution_sources, group_cells, hash_data, locked,
    now, read, read_manifest_hash, record_run, recover_rows, rows, write,
)
from return_count import budget, downstream
from return_count.technical_recovery import schedule


async def finish(root):
    credentials()
    setup = read(root / "amendment/encoding-diagnosis.json")
    corrected = read(root / "amendment/corrected-materials.json")
    if not setup or not corrected:
        raise RuntimeError("Version correction has no material evidence")
    altered = {"1310.8211", "1902.11274", "1905.02793", "2005.12991"}
    if hash_data(execution_sources(root)) != read_manifest_hash(root):
        raise RuntimeError("Original execution version changed")
    if not budget.initialize(root).get("calibration", {}).get("can_continue"):
        raise RuntimeError("Pilot spending gate did not clear")
    material = read(root / "materials/index.json")["works"]
    pools = read(root / "freeze/pools.json")
    while True:
        schedule(root)
        groups = group_cells(rows(root / "cells.jsonl"))
        by_id = recover_rows(root)
        pending = []
        for key, aliases in groups.items():
            c = aliases[0]
            if altered.intersection(c["selected_ids"]):
                continue
            if key not in by_id:
                pending.append((key, aliases))
            elif by_id[key]["status"] == "started":
                raise RuntimeError("A prior attempt remains open; reconcile before advancing")
        if not pending:
            dispatch_state(root, "unchanged_views_finished", "Unchanged views have observed outcomes; corrected views follow the amendment.")
            return
        key, aliases = pending[0]
        c = aliases[0]
        raw = root / "raw" / key
        raw.mkdir(parents=True, exist_ok=False)
        row = dict(c, raw_dir=str(raw.relative_to(root)), nominal_cell_ids=[a["nominal_cell_id"] for a in aliases],
                   started_at=now(), status="started")
        write(raw / "start.json", row)
        record_run(root, row)
        print(f"Starting {key} ({len(pending)} unchanged inputs pending)", flush=True)
        started = time.monotonic()
        with budget.run_budget(root, key, row["nominal_cell_ids"], c["downstream_repeat"]):
            try:
                outcome = await downstream.execute(pools[c["case_id"]][c["strategy"]], c["selected_ids"], material,
                                                   raw, c["summary_input_date"])
            except Exception as exc:
                outcome = dict(status="execution_error", stop_reason=f"{type(exc).__name__}: {str(exc)[:600]}")
        row.update(outcome, ended_at=now(), elapsed_seconds=round(time.monotonic()-started, 3))
        write(raw / "outcome.json", row)
        record_run(root, row)
        print(f"Finished {key}: {row['status']} / {row.get('stop_reason')}", flush=True)
        account = budget.totals(root)
        if account["remaining_cap"] <= 0 or any(r.get("status") == "not_dispatched" and "cost" in
                    (r.get("stop_reason") or "").lower() for r in rows(root / "calls.jsonl") if r["physical_run_id"] == key):
            dispatch_state(root, "budget_stop", "Overall experiment reservation limit blocked dispatch")
            return
        if row["status"] not in {"completed", "budget_truncated", "provider_failure"}:
            dispatch_state(root, "paused_for_technical_audit", row.get("stop_reason", row["status"]))
            raise RuntimeError(f"Unresolved execution failure: {row['status']}")


if __name__ == "__main__":
    with locked():
        asyncio.run(finish(ROOT))
