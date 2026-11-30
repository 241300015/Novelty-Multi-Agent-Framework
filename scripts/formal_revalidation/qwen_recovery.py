"""Revalidate the frozen P3 subset on the pinned Ollama-compatible schema wire."""

from __future__ import annotations

import argparse
import asyncio
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import json
import os
from pathlib import Path
import sqlite3
from threading import Lock
from unittest.mock import patch
import urllib.request

from novelty_agent_framework.persistence import _atomic_write_json

from . import frozen, ledger
from .frozen_archive import ROOT, digest, fingerprint
from .qwen import MODEL_ALIAS, MODEL_ID

PROTOCOL = "qwen-compatible-v1"
EXP = frozen.EXP / "qwen" / "compatibility-v1"
PRIVATE = frozen.OUT.parent / PROTOCOL
OUT = PRIVATE / "runs"
JOURNAL = PRIVATE / "journal"
LEDGER = PRIVATE / "ledger"
MAX_MODEL_CALLS = 400
_LOCK = Lock()


def _json_lines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def _key(row):
    return row["case_id"], row["strategy"], row["requested_K"], row["downstream_repeat"]


def _original_mapping():
    rows = [row for row in _json_lines(frozen.EXP / "cells.jsonl") if row["phase"] == "P3"]
    by_nominal = {_key(row): row for row in rows}
    if len(rows) != 12 or set(by_nominal) != {variant[2:] for variant in frozen._matrix(("qwen",))}:
        raise ValueError("Baseline P3 nominal cells do not match the pinned subset")
    return by_nominal


def _code_sha():
    from . import qwen_schema_compat

    return fingerprint({
        "protocol": PROTOCOL, "frozen_core_sha256": frozen.executable_hash(),
        "adapter_sha256": digest(Path(__file__).read_bytes()),
        "wire_sha256": digest(Path(qwen_schema_compat.__file__).read_bytes()),
    })


@contextmanager
def _replay_context(originals):
    if not _LOCK.acquire(blocking=False):
        raise RuntimeError("The local revalidation permits only one physical run at a time")
    try:
        sha = _code_sha()
        base_cell = frozen._cell
        cfg = frozen.configuration("qwen")
        if cfg.project.runtime_debug.max_model_calls != MAX_MODEL_CALLS:
            raise ValueError("Recovery scenario changed the P3 call ceiling")

        def cell(phase, model, case, strategy, k, repeat, proof):
            if (phase, model) != ("P3", "qwen"):
                raise ValueError("Compatibility recovery is restricted to the local P3 subset")
            old = originals[(case, strategy, k, repeat)]
            row = base_cell(phase, model, case, strategy, k, repeat, proof)
            if row["selected_ids"] != old["selected_ids"]:
                raise ValueError("Compatibility scenario changed the frozen candidate prefix")
            physical = f"{row['physical_run_id']}-{PROTOCOL}"
            return {**row, "compatibility_protocol": PROTOCOL,
                    "nominal_cell_id": f"{row['nominal_cell_id']}-{PROTOCOL}",
                    "physical_run_id": physical, "raw_dir": str((OUT / physical / "raw").relative_to(ROOT)),
                    "baseline_nominal_cell_id": old["nominal_cell_id"],
                    "baseline_physical_run_id": old["physical_run_id"],
                    "baseline_input_fingerprint": old["input_fingerprint"]}

        with patch.multiple(frozen, EXP=EXP, OUT=OUT, _cell=cell, executable_hash=lambda: sha):
            yield sha, cfg
    finally:
        _LOCK.release()


def _install(path, data):
    if path.exists() and path.read_bytes() != data:
        raise ValueError(f"Existing recovery registration differs at {path.name}")
    if not path.exists():
        temporary = path.with_suffix(".tmp")
        temporary.write_bytes(data)
        temporary.replace(path)


async def prepare():
    from .qwen_schema_compat import compatible_wire

    originals = _original_mapping()
    cells, proofs = [], {}
    with _replay_context(originals) as (sha, cfg), compatible_wire(), \
            patch.object(urllib.request, "urlopen", frozen._no_network):
        for phase, model, case, strategy, k, repeat in frozen._matrix(("qwen",)):
            ids = originals[(case, strategy, k, repeat)]["selected_ids"]
            key = case, strategy, tuple(ids)
            if key not in proofs:
                proofs[key] = await frozen.verify(case, strategy, ids, model)
            cells.append(frozen._cell(phase, model, case, strategy, k, repeat, proofs[key]))
    blob = b"".join((json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n").encode() for row in cells)
    manifest = {
        "protocol": PROTOCOL, "phase": "P3", "model": MODEL_ID, "case_strategy_K_repeat_count": len(cells),
        "physical_count": len({row["physical_run_id"] for row in cells}), "max_calls": MAX_MODEL_CALLS,
        "max_parallel_physical_runs": 1, "cells_sha256": digest(blob), "executable_sha256": sha,
        "baseline_matrix_sha256": digest((frozen.EXP / "cells.jsonl").read_bytes()),
        "effective_configuration": frozen._public_config(cfg),
        "boundary_proofs": list(proofs.values()),
        "hypothesis": "Remove the unsupported regex from only the strict local card-selection wire contract.",
        "validation": "Canonical card schema, P0 selection and source-bound evidence remain validated by production.",
        "scope": "Both repeats of the original frozen Qwen subset with fresh identities and ledger.",
    }
    if len(cells) != 12 or any(row["baseline_input_fingerprint"] == row["input_fingerprint"] for row in cells):
        raise ValueError("Recovery did not create distinct input fingerprints for the exact 12 nominals")
    EXP.mkdir(parents=True, exist_ok=True)
    _install(EXP / "cells.jsonl", blob)
    _install(EXP / "manifest.json", (json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode())
    return digest((EXP / "manifest.json").read_bytes())


def _registration(expected):
    raw = (EXP / "manifest.json").read_bytes()
    if digest(raw) != expected:
        raise ValueError("Recovery registration differs from the supplied manifest digest")
    manifest = json.loads(raw)
    if manifest["protocol"] != PROTOCOL or manifest["executable_sha256"] != _code_sha():
        raise ValueError("Recovery implementation changed after preparation")
    if manifest["baseline_matrix_sha256"] != digest((frozen.EXP / "cells.jsonl").read_bytes()):
        raise ValueError("Baseline frozen matrix changed after recovery preparation")
    mapping = EXP / "cells.jsonl"
    if manifest["cells_sha256"] != digest(mapping.read_bytes()):
        raise ValueError("Recovery nominal-cell table differs from the prepared manifest")
    return _json_lines(mapping)


async def run_cell(case, strategy, k, repeat, model, run_id):
    from .qwen_schema_compat import compatible_wire

    originals = _original_mapping()
    with _replay_context(originals), compatible_wire():
        return await frozen.run_cell(case, strategy, k, repeat, model, run_id)


def _now():
    return datetime.now(timezone.utc).isoformat()


def _record_fatal(physical_id, outcome):
    if outcome["status"] in {"execution_error", "technical_block", "budget_accounting_failure"}:
        return outcome["status"], outcome["stop_reason"]
    db = LEDGER / "dispatch.sqlite3"
    with sqlite3.connect(f"{db.as_uri()}?mode=ro", uri=True, timeout=30) as connection:
        receipts = [json.loads(row[0]) for row in connection.execute(
            "SELECT receipt FROM calls WHERE run_id=?", (physical_id,))]
    for code in (401, 403, 429, 500, 502, 503):
        if any(call.get("http_status") == code for call in receipts):
            return "provider_failure", f"http_{code}"
    if outcome["status"] == "provider_failure":
        return outcome["status"], outcome["stop_reason"]
    return None


def _private_directory(path):
    path.mkdir(mode=0o700, parents=True, exist_ok=True)
    path.chmod(0o700)


async def _attempt(group, config, manifest_sha):
    row = group[0]
    key = row["physical_run_id"]
    directory = JOURNAL / key
    _private_directory(directory)
    invocation, done = directory / "invocation.json", directory / "outcome.json"
    nominal = [item["nominal_cell_id"] for item in group]
    if done.exists():
        outcome = json.loads(done.read_bytes())
        if outcome["manifest_sha256"] != manifest_sha or outcome["nominal_cell_ids"] != nominal:
            raise ValueError("Existing recovery receipt belongs to a different frozen registration")
        return outcome
    if invocation.exists():
        raise RuntimeError(f"Unresolved recovery dispatch {key}")
    started = _now()
    _atomic_write_json(invocation, {"physical_run_id": key, "nominal_cell_ids": nominal,
                                    "manifest_sha256": manifest_sha, "started_at": started})
    endpoint = config.models[MODEL_ALIAS].base_url
    try:
        with ledger.run_budget(key, experiment_phase="P3", model=MODEL_ID, max_calls=MAX_MODEL_CALLS,
                               nominal_cells=nominal, expected_endpoint=endpoint, private_root=LEDGER):
            outcome = await run_cell(*_key(row), "qwen", key)
    except Exception as exc:
        _atomic_write_json(directory / "private-error.json", {"error": repr(exc)})
        outcome = {"status": "execution_error", "stop_reason": type(exc).__name__}
    fatal = _record_fatal(key, outcome)
    receipt = {**row, **outcome, "manifest_sha256": manifest_sha, "nominal_cell_ids": nominal,
               "started_at": started, "ended_at": _now(), "fatal_signal": fatal}
    _atomic_write_json(done, receipt)
    return receipt


def publish():
    """Publish only completed journals and the separate minimally disclosed ledger."""
    EXP.mkdir(parents=True, exist_ok=True)
    outcomes = [json.loads(path.read_bytes()) for path in sorted(JOURNAL.glob("*/outcome.json"))]
    path = EXP / "runs.jsonl"
    draft = path.with_suffix(".tmp")
    draft.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in outcomes),
                     encoding="utf-8")
    draft.replace(path)
    if (LEDGER / "dispatch.sqlite3").is_file():
        ledger.publish(private_root=LEDGER, public_dir=EXP)
    return len(outcomes)


async def run(manifest_sha):
    rows = _registration(manifest_sha)
    if not os.environ.get("NOVELTY_QWEN_LOCAL_TOKEN"):
        raise RuntimeError("Pinned local Qwen transport placeholder is unavailable")
    config = frozen.configuration("qwen")
    groups = {}
    for row in rows:
        groups.setdefault(row["physical_run_id"], []).append(row)
    _private_directory(PRIVATE)
    _private_directory(JOURNAL)
    previous = None
    with (JOURNAL / "dispatch.lock").open("a+") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        for group in groups.values():
            value = await _attempt(group, config, manifest_sha)
            fatal = tuple(value["fatal_signal"]) if value["fatal_signal"] else None
            print(value["physical_run_id"], value["status"], flush=True)
            if fatal and fatal == previous:
                publish()
                _atomic_write_json(EXP / "dispatch-status.json",
                                   {"status": "paused_after_repeated_fatal", "fatal_signal": fatal})
                return 2
            previous = fatal
        publish()
        _atomic_write_json(EXP / "dispatch-status.json", {"status": "all_registered_rows_terminal"})
        return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("prepare")
    sub.add_parser("publish")
    command = sub.add_parser("run")
    command.add_argument("--manifest-sha256", required=True)
    args = parser.parse_args()
    if args.command == "prepare":
        print(asyncio.run(prepare()))
    elif args.command == "publish":
        print(publish())
    else:
        raise SystemExit(asyncio.run(run(args.manifest_sha256)))


if __name__ == "__main__":
    main()
