"""Manage the frozen candidate-return experiment from its own execution checkout."""

import argparse
import asyncio
from collections import defaultdict
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time


REPO = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(REPO), str(REPO / "backend" / "src")]
ROOT = REPO / "docs/experiments/retrieval-return-count"
CASES = ("dev-01", "sketch-dbh", "dsgnn", "dev-02")
KS = (4, 8, 16)


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text())


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line] if path.exists() else []


def write(path, value, *, lines=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", dir=path.parent, delete=False) as stream:
        if lines:
            for item in value:
                stream.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")
        else:
            json.dump(value, stream, ensure_ascii=False, sort_keys=True, indent=2)
            stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    os.replace(stream.name, path)


def append(path, item):
    with path.open("a", encoding="utf8") as stream:
        stream.write(json.dumps(item, ensure_ascii=False, sort_keys=True) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def record_run(root, item):
    """Preserve lifecycle transitions and publish one row per physical run."""
    append(root / "attempt-events.jsonl", item)
    latest = {r["physical_run_id"]: r for r in rows(root / "runs.jsonl")}
    latest[item["physical_run_id"]] = item
    write(root / "runs.jsonl", latest.values(), lines=True)


def recover_rows(root):
    """Flush committed outcomes after a process interruption, without resubmitting calls."""
    latest = {r["physical_run_id"]: r for r in rows(root / "runs.jsonl")}
    for start in sorted((root / "raw").glob("*/start.json")):
        key = start.parent.name
        final = start.parent / "outcome.json"
        if key in latest and latest[key]["status"] != "started":
            continue
        item = read(final if final.is_file() else start)
        if item.get("physical_run_id") != key:
            raise RuntimeError(f"Attempt identity mismatch in {key}")
        if key not in latest or item != latest[key]:
            record_run(root, item)
            latest[key] = item
    return latest


def hash_data(value):
    encoded = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode()
    return hashlib.sha256(encoded).hexdigest()


def file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def execution_sources(root):
    paths = sorted((REPO / "backend/src/novelty_agent_framework").rglob("*"))
    tracked = [p for p in paths if p.is_file() and p.suffix in {".py", ".json", ".md", ".jinja", ".jinja2", ".yaml", ".yml", ".txt"}
               and "data" not in p.relative_to(REPO / "backend/src/novelty_agent_framework").parts[:1]]
    tracked.extend(p for p in sorted((REPO / "backend/env").glob("*.py")))
    tracked.extend(p for p in sorted((REPO / "config").rglob("*"))
                   if p.is_file() and p.suffix in {".json", ".toml", ".yaml", ".yml", ".md", ".txt"})
    tracked.extend(p for p in sorted((REPO / "scripts/return_count").glob("*.py"))
                   if p.stem in {"downstream", "frozen_retrieval", "materials", "budget", "adjudicate"})
    tracked.append(Path(__file__).resolve())
    selected = [root / n for n in ("protocol.json", "luna-profile.json", "freeze/pools.json", "materials/index.json")]
    if any(not p.is_file() for p in selected):
        raise ValueError("Configuration, pools and verified materials must exist before equivalence checking")
    return {str(p.relative_to(REPO)): file_sha(p) for p in tracked + selected}


@contextmanager
def locked():
    private = REPO / "outputs/return-count"
    private.mkdir(parents=True, exist_ok=True)
    with (private / "orchestrator.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def batch_name(case, repeat):
    if repeat == 2:
        return "remaining2"
    return "pilot" if case == "dev-01" else "remaining1"


async def verify_matrix(root):
    from return_count.downstream import verify
    protocol = read(root / "protocol.json")
    sources = execution_sources(root)
    source_hash = hash_data(sources)
    pools = read(root / "freeze/pools.json")
    material = read(root / "materials/index.json")["works"]
    summary_date = protocol["summary_input_date"]
    checks, unique = {}, {}
    for case in CASES:
        date = summary_date[case] if isinstance(summary_date, dict) else summary_date
        for strategy in ("A", "FB4"):
            pool = pools[case][strategy]
            for k in KS:
                selected = pool["ranked"][:k]
                if any(i not in material for i in selected):
                    raise ValueError(f"{case}/{strategy} contains an unknown material ID")
                observation = await verify(pool, selected, material, date)
                if observation["observed_works"] != selected:
                    raise ValueError(f"Formal discovery prefix mismatch: {case}/{strategy}/{k}")
                fp = hash_data({"case": case, "strategy": strategy, "source": source_hash,
                                "verified_view": observation["fingerprint"], "date": date,
                                "allowed_materials": [(i, material[i]) for i in selected]})
                key = f"{case}:{strategy}:{k}"
                checks[key] = dict(fingerprint=fp, observation=observation, summary_input_date=date)
                unique[key] = (fp, selected)
    cells = []
    for repeat in (1, 2):
        for case in CASES:
            for strategy in ("A", "FB4"):
                for k in KS:
                    key = f"{case}:{strategy}:{k}"
                    fp, ids = unique[key]
                    cells.append(dict(nominal_cell_id=f"{case}-{strategy}-k{k}-r{repeat}",
                                      physical_run_id=f"{case}-{strategy}-{fp[:12]}-r{repeat}",
                                      case_id=case, strategy=strategy, requested_K=k, actual_n=len(ids),
                                      selected_ids=ids, downstream_repeat=repeat, planner_rep=1,
                                      batch=batch_name(case, repeat), input_fingerprint=fp,
                                      summary_input_date=checks[key]["summary_input_date"]))
    if (root / "runs.jsonl").exists() and rows(root / "runs.jsonl") and read_manifest_hash(root) != source_hash:
        raise ValueError("The material, configuration or execution code changed after dispatch")
    if rows(root / "runs.jsonl") and cells != rows(root / "cells.jsonl"):
        raise ValueError("Changed run mapping requires a new protocol")
    write(root / "manifest.json", dict(source_hash=source_hash, files=sources,
        base_git_commit="f02f2ac2f7cf3a0434756f43c8501133aa2264d8",
        verification=checks, protocol_sha256=file_sha(root / "protocol.json"),
        active_import_path="backend/src in execution checkout", physical_count=len({c["physical_run_id"] for c in cells}),
        nominal_count=len(cells), normalization="requested K, orchestration clock and repeat labels do not enter the model-visible view"))
    write(root / "cells.jsonl", cells, lines=True)
    print(f"{len(cells)} nominal cells; {len({c['physical_run_id'] for c in cells})} independently dispatched inputs", flush=True)


def read_manifest_hash(root):
    return read(root / "manifest.json")["source_hash"]


def credentials():
    from dotenv import dotenv_values
    path = os.environ.get("NOVELTY_RETURN_COUNT_ENV_FILE")
    if path and not os.environ.get("OPENAI_API_KEY"):
        value = dotenv_values(path).get("OPENAI_API_KEY")
        if value:
            os.environ["OPENAI_API_KEY"] = value
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("Official OpenAI credential is missing")
    os.environ["OPENAI_BASE_URL"] = "https://api.openai.com/v1"


def group_cells(cells):
    grouped = defaultdict(list)
    for row in cells:
        grouped[row["physical_run_id"]].append(row)
    return grouped


def dispatch_state(root, state, reason):
    write(root / "dispatch-status.json", {"state": state, "reason": reason, "updated_at": now()})


async def run_batch(root, batch, resume):
    from return_count import budget, downstream
    credentials()
    if hash_data(execution_sources(root)) != read_manifest_hash(root):
        raise RuntimeError("Execution fingerprint changed since verification")
    cells = rows(root / "cells.jsonl")
    groups = group_cells(cells)
    by_id = recover_rows(root)
    pools = read(root / "freeze/pools.json")
    materials = read(root / "materials/index.json")["works"]
    budget.initialize(root)
    if any(row.get("status") == "started" for row in by_id.values()):
        raise RuntimeError("An interrupted attempt has an open journal entry; reconcile its calls and raw files before dispatch")
    pilot = [key for key, c in groups.items() if c[0]["batch"] == "pilot"]
    if batch == "remaining":
        if len(pilot) != 6 or any(by_id.get(key, {}).get("status") != "completed" for key in pilot):
            raise RuntimeError("Remaining batch requires six accounted, technically completed pilot runs")
        calibration = budget.calibrate(root, pilot, len(groups)-len(pilot))
        print("Pilot calibration", json.dumps(calibration, default=str), flush=True)
        if isinstance(calibration, dict) and (calibration.get("allowed") is False or calibration.get("can_continue") is False):
            raise RuntimeError("Remaining reservation fails calibration")
    for key, aliases in groups.items():
        c = aliases[0]
        if (batch == "pilot") != (c["batch"] == "pilot"):
            continue
        if key in by_id:
            if resume:
                continue
            raise ValueError("Prior run detected; use --resume")
        raw = root / "raw" / key
        raw.mkdir(parents=True, exist_ok=False)
        row = dict(c, raw_dir=str(raw.relative_to(root)), nominal_cell_ids=[a["nominal_cell_id"] for a in aliases],
                   started_at=now(), status="started")
        write(raw / "start.json", row)
        record_run(root, row)
        print(f"Starting {key}: {c['actual_n']} candidates", flush=True)
        started = time.monotonic()
        try:
            if c["actual_n"]:
                with budget.run_budget(root, key, row["nominal_cell_ids"], c["downstream_repeat"]):
                    result = await downstream.execute(pools[c["case_id"]][c["strategy"]], c["selected_ids"],
                                                      materials, raw, c["summary_input_date"])
            else:
                result = {"status": "no_candidates", "stop_reason": "empty_frozen_pool",
                          "metrics": {"actual_n": 0, "adopted_works": 0}}
            if not isinstance(result, dict) or not result.get("status"):
                raise ValueError("Workflow returned no terminal status")
            row.update(result)
        except Exception as exc:
            row.update(status="execution_error", stop_reason=f"{type(exc).__name__}: {str(exc)[:600]}")
        row.update(ended_at=now(), elapsed_seconds=round(time.monotonic()-started, 3))
        write(raw / "outcome.json", row)
        record_run(root, row)
        print(f"Finished {key}: {row['status']} / {row.get('stop_reason')}", flush=True)
        if row["status"] not in {"completed", "no_candidates"}:
            dispatch_state(root, "paused_for_technical_audit", row.get("stop_reason", row["status"]))
            return 2
    dispatch_state(root, "pilot_completed" if batch == "pilot" else "matrix_completed", "All scheduled physical rows in batch have terminal records")
    return 0


def main():
    cli = argparse.ArgumentParser(__doc__)
    cli.add_argument("command", choices=["freeze", "verify", "run", "report"])
    cli.add_argument("--protocol", type=Path, default=ROOT / "protocol.json")
    cli.add_argument("--batch", choices=["pilot", "remaining"], default="pilot")
    cli.add_argument("--resume", action="store_true")
    args = cli.parse_args()
    root = args.protocol.resolve().parent
    with locked():
        if args.command == "freeze":
            subprocess.run([sys.executable, str(root / "freeze_history.py")], check=True, cwd=REPO)
        elif args.command == "verify":
            asyncio.run(verify_matrix(root))
        elif args.command == "run":
            return asyncio.run(run_batch(root, args.batch, args.resume))
        else:
            subprocess.run([sys.executable, str(REPO / "scripts/return_count/report.py"), "--root", str(root)], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
