"""Resume ordered batches, preserving previous transport attempts and budget calibration."""

import argparse
import json
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from run_return_count_experiment import ROOT, REPO, group_cells, locked, rows
from return_count.technical_recovery import schedule


def finish(batch, root):
    script = REPO / "scripts/run_return_count_experiment.py"
    terminal = {"completed", "no_candidates"}
    for _ in range(100):
        with locked():
            added = schedule(root)
            if added:
                print("Additional technical attempts:", json.dumps(added), flush=True)
            groups = group_cells(rows(root / "cells.jsonl"))
            current = {r["physical_run_id"]: r for r in rows(root / "runs.jsonl")}
            selected = {key for key, cells in groups.items() if (cells[0]["batch"] == "pilot") == (batch == "pilot")}
            pending = selected - current.keys()
            stops = [(key, current[key].get("stop_reason")) for key in selected & current.keys()
                     if current[key]["status"] not in terminal]
            if stops:
                raise SystemExit(f"Unresolved physical outcomes in {batch}: {stops}")
            if not pending:
                print(f"{batch}: {len(selected)} final input outcomes", flush=True)
                return
        rc = subprocess.run([sys.executable, "-u", str(script), "run", "--batch", batch, "--resume",
                             "--protocol", str(root / "protocol.json")]).returncode
        if rc not in (0, 2):
            raise SystemExit(rc)
    raise RuntimeError("No convergence within finite scheduled attempts")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(__doc__)
    cli.add_argument("--root", default=ROOT, type=Path)
    cli.add_argument("--batch", choices=["pilot", "remaining", "all"], default="all")
    args = cli.parse_args()
    for b in (("pilot", "remaining") if args.batch == "all" else (args.batch,)):
        finish(b, args.root)
