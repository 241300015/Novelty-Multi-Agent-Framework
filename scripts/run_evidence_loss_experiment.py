"""Run the preregistered evidence-loss replay in an independent WSL checkout."""
from __future__ import annotations

import argparse
import asyncio
from datetime import datetime, timezone
from pathlib import Path
import fcntl
import hashlib
import json
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend" / "src")]
EXP = ROOT / "docs/experiments/evidence-loss-repair"
PRIVATE = ROOT / "outputs/evidence-loss-exact"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.exists() else []


def save(path, value):
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def append(path, row):
    with path.open("a", encoding="utf-8") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
        stream.flush()
        os.fsync(stream.fileno())


def now():
    return datetime.now(timezone.utc).isoformat()


def public_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def use_credentials():
    from dotenv import dotenv_values
    path = os.environ.get("NOVELTY_EVIDENCE_LOSS_ENV_FILE")
    if path and not os.environ.get("OPENAI_API_KEY"):
        key = dotenv_values(path).get("OPENAI_API_KEY")
        if key:
            os.environ["OPENAI_API_KEY"] = key
    if not os.environ.get("OPENAI_API_KEY"):
        raise RuntimeError("Official OpenAI API key is not configured")
    os.environ["OPENAI_BASE_URL"] = "https://api.openai.com/v1"


def prerequisites():
    offline = EXP / "offline-gate.json"
    if not offline.is_file() or read(offline).get("terminal_prerequisites_passed") is not True:
        raise RuntimeError("Complete the specified historical and offline validation before running terminal replays")


def transport_failed(outcome):
    return outcome.get("status") == "transport_failure" or any(
        code.startswith(("model.transport", "model.timeout"))
        for code in outcome.get("terminal_failure_codes", ())
    )


async def terminal(historical):
    from scripts.evidence_loss import budget, snapshots
    from scripts.evidence_loss.terminal import replay_terminal

    prerequisites()
    scenes = snapshots.load_snapshots(historical)
    protocol = read(EXP / "protocol.json")
    paths = [EXP / "protocol.json", EXP / "replay-manifest.json", EXP / "offline-gate.json"]
    hashes = {path.name: public_sha(path) for path in paths}
    fingerprint = PRIVATE / "terminal-launch.json"
    if fingerprint.exists() and read(fingerprint) != hashes:
        raise RuntimeError("Inputs changed after a prior dispatch")
    save(fingerprint, hashes)
    use_credentials()
    budget.initialize(EXP)
    journal = EXP / "runs.jsonl"
    failures = 0
    for scenario, repeat, *arms in protocol["terminal"]["order"]:
        scene = scenes[scenario]
        for arm in arms:
            key = f"{scenario}-{arm.lower()}-r{repeat}"
            result_dir = PRIVATE / key
            started = result_dir / "attempt.json"
            ended = result_dir / "outcome.json"
            prior = {row["replay_id"]: row for row in rows(journal)}
            if ended.is_file():
                if key not in prior:
                    append(journal, read(ended))
                failures = failures + 1 if transport_failed(read(ended)) else 0
                if failures == 2:
                    return 2
                continue
            if started.exists():
                raise RuntimeError(f"Unclosed attempt {key}; reconcile the ledger before proceeding")
            result_dir.mkdir(parents=True, exist_ok=False)
            base = {"replay_id": key, "scenario": scenario, "arm": arm, "repeat": repeat,
                    "stage": "terminal", "started_at": now()}
            save(started, base)
            print(f"Starting {key}", flush=True)
            try:
                with budget.run_budget(EXP, key, [key], repeat, stage="terminal"):
                    result = await replay_terminal(source=historical, historical_run_id=scene.historical_run_id,
                                                   wire_request=scene.payload(arm), result_dir=result_dir)
            except Exception as exc:
                # Runtime and ledger retain detailed exceptions privately.
                result = {"status": "execution_error", "error_type": type(exc).__name__}
                save(result_dir / "controller-error.json", {"type": type(exc).__name__, "message": str(exc)})
            outcome = {**base, **result, "ended_at": now()}
            save(ended, outcome)
            append(journal, outcome)
            print(f"Finished {key}: {outcome['status']}", flush=True)
            if outcome["status"] == "execution_error":
                return 2
            failures = failures + 1 if transport_failed(outcome) else 0
            if failures == 2:
                return 2
    return 0


def main():
    cli = argparse.ArgumentParser(__doc__)
    cli.add_argument("command", choices=("terminal", "task"))
    cli.add_argument("--historical", type=Path, default=ROOT.parent / "retrieval-return-count",
                     help="Path to the original WSL worktree holding the exact private historical records")
    args = cli.parse_args()
    PRIVATE.mkdir(parents=True, exist_ok=True)
    with (PRIVATE / "execution.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        historical = args.historical.resolve()
        if args.command == "terminal":
            return asyncio.run(terminal(historical))
        from scripts.evidence_loss.conditional import execute_tasks
        return asyncio.run(execute_tasks(ROOT, EXP, PRIVATE, historical, append, read, save, rows, use_credentials))


if __name__ == "__main__":
    sys.exit(main())
