"""Schedule the frozen physical runs without reuse or automatic retries."""

from __future__ import annotations

import argparse
from collections import Counter
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import urllib.request

from dotenv import dotenv_values

from .freeze import DOCS, LAB_URL, PRIVATE, ROOT, git, sha
from .providers import arxiv_throttle_snapshot

PHASES = ("P1", "P2", "P3")
LOCAL_LIMIT = 3
LUNA_LIMIT = 4


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text(encoding="utf8"))


def atomic_write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    with temp.open("w", encoding="utf8") as file:
        json.dump(value, file, ensure_ascii=False, indent=2, sort_keys=True)
        file.write("\n")
        file.flush()
        os.fsync(file.fileno())
    temp.replace(path)


def durable_append(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf8") as file:
        file.write(json.dumps(value, ensure_ascii=False, sort_keys=True) + "\n")
        file.flush()
        os.fsync(file.fileno())


def register():
    plan = DOCS / "assignments.jsonl"
    frozen = read(DOCS / "frozen-experiment.json")
    if sha(plan) != frozen["assignments_sha256"] or git("rev-parse", "HEAD:backend") != frozen["backend_tree"]:
        raise ValueError("Recorded assignment or production tree changed")
    if "model_preflight_sha256" in frozen:
        if sha(DOCS / "model-preflight.json") != frozen["model_preflight_sha256"]:
            raise ValueError("Model preflight changed after freeze")
    for profile in frozen["profiles"].values():
        if sha(ROOT / profile["path"]) != profile["sha256"]:
            raise ValueError("Frozen profile changed")
    values = [json.loads(line) for line in plan.read_text().splitlines() if line]
    if Counter(row["phase"] for row in values) != {"P1": 17, "P2": 10, "P3": 17}:
        raise ValueError("Unexpected study size")
    return values


def run_path(row):
    return ROOT / row["run_private_root"]


def receipt(row):
    path = run_path(row) / "terminal.json"
    if path.is_file():
        value = read(path)
        if value.get("run_id") != row["run_id"]:
            raise ValueError("Terminal receipt belongs to a different run")
        return value
    return None


def publish(values):
    path = DOCS / "runs.jsonl"
    temp = path.with_suffix(".jsonl.tmp")
    blocked = PRIVATE / "blocked.json"
    dispositions = read(blocked) if blocked.is_file() else {}
    with temp.open("w", encoding="utf8") as file:
        for row in values:
            state = receipt(row) or dispositions.get(row["run_id"]) or {}
            public = {key: row[key] for key in ("run_id", "phase", "sample_id", "model_family", "repeat", "pdf_sha256")}
            public.update(status="not_started")
            public.update(state)
            file.write(json.dumps(public, ensure_ascii=False, sort_keys=True) + "\n")
        file.flush()
        os.fsync(file.fileno())
    temp.replace(path)
    return path


def environment(phase, envfile):
    key_name = "LOCAL_VLLM_API_KEY" if phase == "P3" else "OPENAI_API_KEY"
    key = dotenv_values(envfile.resolve(strict=True)).get(key_name)
    if not key:
        raise RuntimeError(f"Configured {key_name} is unavailable")
    child = dict(os.environ)
    for name in ("OPENAI_API_KEY", "LOCAL_VLLM_API_KEY"):
        child.pop(name, None)
    child.update({key_name: key, "PYTHONPATH": f"{ROOT}:{ROOT / 'backend/src'}",
                  "MINERU_MODEL_SOURCE": "local", "HF_HUB_OFFLINE": "1",
                  "TRANSFORMERS_OFFLINE": "1"})
    return child


def invoke(row, environ):
    home = run_path(row)
    spec = PRIVATE / "assignments" / f"{row['run_id']}.json"
    log = PRIVATE / "logs" / f"{row['run_id']}.log"
    if spec.exists() or home.exists():
        raise RuntimeError(f"Unresolved earlier launch needs reconciliation: {row['run_id']}")
    atomic_write(spec, row)
    log.parent.mkdir(parents=True, exist_ok=True)
    started = now()
    with log.open("xb") as file:
        result = subprocess.run([sys.executable, "-u", "-m", "scripts.cross_domain.run_unit",
                                 "--assignment", str(spec)],
                                cwd=ROOT, env=environ, stdout=file, stderr=subprocess.STDOUT, check=False)
    return receipt(row) or record_stop(row, started, result.returncode)


def record_stop(row, started, exit_code):
    value = {**{key: row[key] for key in ("run_id", "phase", "sample_id", "model_family", "repeat", "pdf_sha256")},
             "status": "interrupted", "stop_reason": "worker_exited_without_terminal",
             "started_at": started, "ended_at": now(), "worker_exit_code": exit_code}
    atomic_write(run_path(row) / "terminal.json", value)
    return value


def lab_metrics(environ):
    wanted = {"vllm:num_requests_running", "vllm:num_requests_waiting",
              "vllm:num_requests_swapped", "vllm:gpu_cache_usage_perc"}
    output = {}
    try:
        request = urllib.request.Request(LAB_URL.removesuffix("/v1") + "/metrics",
            headers={"Authorization": "Bearer " + environ["LOCAL_VLLM_API_KEY"]})
        opener = urllib.request.build_opener(urllib.request.ProxyHandler({}))
        with opener.open(request, timeout=5) as response:
            for line in response.read(1_000_000).decode(errors="replace").splitlines():
                if not line or line.startswith("#"):
                    continue
                name, value = line.rsplit(None, 1)
                name = name.split("{", 1)[0]
                if name in wanted:
                    output[name] = output.get(name, 0.0) + float(value)
    except Exception as error:
        return {"sampled_at": now(), "error": type(error).__name__}
    return {"sampled_at": now(), "metrics": output}


def healthy_lab(snapshot):
    fields = snapshot.get("metrics", {})
    return (fields.get("vllm:num_requests_waiting", 1) == 0
            and fields.get("vllm:num_requests_swapped", 0) == 0
            and fields.get("vllm:gpu_cache_usage_perc", 1) < 0.8)


def model_failure(value):
    if value.get("stop_reason") == "ledger_boundary_or_integrity" or value.get("receipt_error_type"):
        return "receipt_integrity"
    health = value.get("health") or {}
    status = health.get("model_http_statuses", {})
    status = status if isinstance(status, dict) else {}
    if any(status.get(str(x)) for x in (401, 403)):
        return "model_authentication"
    if any(status.get(str(x)) for x in (429, 500, 502, 503, 504)):
        if value.get("status") in {"technical_failed", "failed", "interrupted"}:
            return "model_service"
    reasons = health.get("model_failure_reasons", {})
    if value.get("status") == "interrupted":
        return "worker_interruption"
    if value.get("status") in {"technical_failed", "failed"} and any(
        word in str(reasons).lower() for word in ("transport", "urlerror", "connecttimeout", "connectionerror")
    ):
        return "model_transport"
    return None


def append_event(kind, phase, **fields):
    durable_append(PRIVATE / "scheduler-events.jsonl", {"event": kind, "phase": phase, "at": now(), **fields})


def dispatch(values, phase, envfile):
    selected = [row for row in values if row["phase"] == phase]
    phase_index = PHASES.index(phase)
    if any(not receipt(row) for row in values if PHASES.index(row["phase"]) < phase_index):
        raise RuntimeError("Run prior experimental phases through terminal before launching this phase")
    preflight = read(DOCS / "model-preflight.json")
    family = "lab" if phase == "P3" else "luna"
    if not preflight[family].get("available"):
        block = PRIVATE / "blocked.json"
        dispositions = read(block) if block.exists() else {}
        dispositions.update({row["run_id"]: {"status":"blocked_model", "stop_reason":"failed_read_only_preflight"}
                             for row in selected if not receipt(row)})
        atomic_write(block, dispositions)
        publish(values)
        append_event("blocked_model", phase, reason="failed_read_only_preflight")
        return 2
    todo = [row for row in selected if not receipt(row)]
    if not todo:
        publish(values)
        return 0
    environ = environment(phase, envfile)
    shared_dir = ROOT / selected[0]["shared_provider_dir"]
    cap, maximum = ((2, LOCAL_LIMIT) if phase == "P3" else (3, LUNA_LIMIT))
    upgraded = False
    reduced = False
    snapshot_at = 0.0
    finished = 0
    seen_failures = Counter()
    paused = False
    first = cap
    pool = ThreadPoolExecutor(max_workers=maximum)
    active = {}
    try:
        append_event("phase_started", phase, outer_cap=cap, pending=len(todo))
        while active or (todo and not paused):
            throttling = arxiv_throttle_snapshot(shared_dir)
            if phase != "P3" and not reduced and throttling["consecutive_rate_limited"] >= 2:
                cap = 2
                reduced = True
                append_event("provider_backoff", phase, outer_cap=2, arxiv=throttling)
            snapshot = None
            if phase == "P3" and time.monotonic() - snapshot_at >= 20:
                snapshot = lab_metrics(environ)
                append_event("lab_queue", phase, **snapshot)
                snapshot_at = time.monotonic()
            if finished >= first and not upgraded:
                if phase == "P3":
                    snapshot = snapshot or lab_metrics(environ)
                    if not seen_failures and healthy_lab(snapshot):
                        cap = maximum
                elif not reduced and not seen_failures:
                    cap = maximum
                upgraded = True
                append_event("initial_batch_reviewed", phase, outer_cap=cap, failures=dict(seen_failures),
                             lab=snapshot, arxiv=throttling)
            while (todo and not paused and len(active) < cap
                   and (upgraded or finished + len(active) < first)):
                row = todo.pop(0)
                launched = pool.submit(invoke, row, environ)
                active[launched] = row
                append_event("run_queued", phase, run_id=row["run_id"], outer_cap=cap)
            if not active:
                continue
            finished_set, _ = wait(active, timeout=3, return_when=FIRST_COMPLETED)
            for future in finished_set:
                row = active.pop(future)
                try:
                    value = future.result()
                except Exception as error:
                    append_event("unresolved_launch", phase, run_id=row["run_id"], error_class=type(error).__name__)
                    paused = True
                    continue
                finished += 1
                failure = model_failure(value)
                if failure:
                    seen_failures[failure] += 1
                if failure == "receipt_integrity" or (failure and seen_failures[failure] >= 2):
                    paused = True
                    append_event("phase_paused", phase, reason=failure)
                print(phase, row["run_id"], value["status"], flush=True)
                append_event("run_terminal", phase, run_id=row["run_id"], status=value["status"])
                publish(values)
    finally:
        pool.shutdown(wait=True)
        publish(values)
    append_event("phase_ended", phase, paused=paused, completed_this_invocation=finished)
    return 2 if paused else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("run", "publish", "status"))
    parser.add_argument("--phase", choices=PHASES)
    parser.add_argument("--env-file", type=Path)
    args = parser.parse_args()
    data = register()
    PRIVATE.mkdir(parents=True, exist_ok=True)
    with (PRIVATE / "dispatch.lock").open("a") as lock:
        if args.action == "run":
            if not args.phase or not args.env_file:
                parser.error("run requires --phase and --env-file")
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            return dispatch(data, args.phase, args.env_file)
        if args.action == "publish":
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
            publish(data)
        print(Counter((row["phase"], (receipt(row) or {}).get("status", "not_started")) for row in data))
    return 0


if __name__ == "__main__":
    sys.exit(main())
