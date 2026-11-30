"""Register and replay paired P2 reruns under a separate Reviewer-card budget."""

from __future__ import annotations

import argparse
import asyncio
from collections import Counter
from contextlib import contextmanager
import json
from pathlib import Path
from threading import Lock
from unittest.mock import patch
import urllib.request

from novelty_agent_framework.persistence import _atomic_write_json

from . import frozen
from .frozen_archive import ROOT, digest, fingerprint

PROTOCOL = "raised-budget-v1"
EXP = frozen.EXP / PROTOCOL
OUT = frozen.OUT.parent / PROTOCOL
MAX_MODEL_CALLS = 640
BASELINE_MAX_MODEL_CALLS = 400
CARD_BASELINE = {"max_steps": 14, "max_tool_calls": 12, "max_total_read_chars": 96000}
CARD_RERUN = {"max_steps": 28, "max_tool_calls": 24, "max_total_read_chars": 192000}
_LOCK = Lock()


def _read_cells(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line]


def _nominal_key(row):
    return row["case_id"], row["strategy"], row["requested_K"], row["downstream_repeat"]


def baseline_cells():
    rows = [row for row in _read_cells(frozen.EXP / "cells.jsonl") if row["phase"] == "P2"]
    by_nominal = {_nominal_key(row): row for row in rows}
    expected = {item[2:] for item in frozen._matrix(("luna",))}
    if len(rows) != len(by_nominal) or set(by_nominal) != expected:
        raise ValueError("Original P2 table does not match the registered matrix")
    return by_nominal


def _configured_budget(cfg):
    if cfg.project.runtime_debug.max_model_calls != BASELINE_MAX_MODEL_CALLS:
        raise ValueError("Original model-call budget differs from the registered base")
    if {key: getattr(cfg.reviewer, key) for key in CARD_BASELINE} != CARD_BASELINE:
        raise ValueError("Original Reviewer card budgets differ from the registered base")
    debug = cfg.project.runtime_debug.model_copy(update={"max_model_calls": MAX_MODEL_CALLS})
    return cfg.model_copy(update={
        "project": cfg.project.model_copy(update={"runtime_debug": debug}),
        "reviewer": cfg.reviewer.model_copy(update=CARD_RERUN),
    })


@contextmanager
def _replay_context(baseline):
    """Bind the larger budget only in the current, exclusive worker process."""
    if not _LOCK.acquire(blocking=False):
        raise RuntimeError("Raised-budget replays must use independent processes")
    try:
        original_policy = frozen.configuration("luna")
        profile = _configured_budget(original_policy)
        original_cell = frozen._cell
        adapted_sha = fingerprint({
            "protocol": PROTOCOL, "replay_executable": frozen.executable_hash(),
            "rerun_adapter": digest(Path(__file__).read_bytes()),
        })

        def configuration(model):
            if model != "luna":
                raise ValueError("Raised-budget v1 is registered for P2 Luna only")
            return profile

        def cell(phase, model, case, strategy, k, repeat, proof):
            old = baseline[(case, strategy, k, repeat)]
            row = original_cell(phase, model, case, strategy, k, repeat, proof)
            if row["selected_ids"] != old["selected_ids"]:
                raise ValueError("Raised budget changed the registered K prefix")
            physical = f"{row['physical_run_id']}-{PROTOCOL}"
            return {**row, "budget_protocol": PROTOCOL,
                    "nominal_cell_id": f"{row['nominal_cell_id']}-{PROTOCOL}",
                    "physical_run_id": physical, "raw_dir": str((OUT / physical / "raw").relative_to(ROOT)),
                    "baseline_nominal_cell_id": old["nominal_cell_id"],
                    "baseline_physical_run_id": old["physical_run_id"],
                    "baseline_input_fingerprint": old["input_fingerprint"]}

        with patch.multiple(frozen, EXP=EXP, OUT=OUT, MAX_MODEL_CALLS=MAX_MODEL_CALLS,
                            configuration=configuration, executable_hash=lambda: adapted_sha, _cell=cell):
            yield original_policy, profile, adapted_sha
    finally:
        _LOCK.release()


def _blocks(values):
    rows = []
    for value in values:
        case, separator, repeat = value.partition(":")
        if not separator or case not in frozen.CASES or repeat not in {"1", "2"}:
            raise ValueError(f"Invalid block {value}; use CASE:REPEAT")
        rows.append((case, int(repeat)))
    if not rows or len(set(rows)) != len(rows):
        raise ValueError("Name each affected case/repeat exactly once")
    return set(rows)


def _write_registration(rows, manifest):
    path = EXP / "cells.jsonl"
    manifest_path = EXP / "manifest.json"
    if path.exists() or manifest_path.exists():
        if not path.exists() or not manifest_path.exists():
            raise ValueError("Incomplete raised-budget registration")
        old_rows = {row["nominal_cell_id"]: row for row in _read_cells(path)}
        current_rows = {row["nominal_cell_id"]: row for row in rows}
        if any(current_rows.get(key) != row for key, row in old_rows.items()):
            raise ValueError("Prepared rows differ from the existing raised-budget registration")
        old = json.loads(manifest_path.read_text(encoding="utf-8"))
        if old["protocol"] != manifest["protocol"] or old["executable_sha256"] != manifest["executable_sha256"]:
            raise ValueError("Existing raised-budget registration belongs to another revision")
    EXP.mkdir(parents=True, exist_ok=True)
    draft = path.with_suffix(".tmp")
    draft.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
                     encoding="utf-8")
    draft.replace(path)
    _atomic_write_json(manifest_path, manifest)


async def prepare(block_arguments):
    blocks = _blocks(block_arguments)
    originals = baseline_cells()
    cells, proofs = [], {}
    with _replay_context(originals) as (original, raised, executable), \
            patch.object(urllib.request, "urlopen", frozen._no_network):
        for phase, model, case, strategy, k, repeat in frozen._matrix(("luna",)):
            if (case, repeat) not in blocks:
                continue
            ids = originals[(case, strategy, k, repeat)]["selected_ids"]
            key = case, strategy, tuple(ids)
            if key not in proofs:
                proofs[key] = await frozen.verify(case, strategy, ids, model)
            cells.append(frozen._cell(phase, model, case, strategy, k, repeat, proofs[key]))
        smoke = await frozen.offline_smoke()
        by_block = Counter((row["case_id"], row["downstream_repeat"]) for row in cells)
        if by_block != Counter({block: len(frozen.STRATEGIES) * len(frozen.LIMITS) for block in blocks}):
            raise ValueError("Raised-budget scope omitted a nominal counterpart")
        manifest = {
            "protocol": PROTOCOL, "phase": "P2", "model": "gpt-6-luna", "executable_sha256": executable,
            "blocks": [f"{case}:{repeat}" for case, repeat in sorted(blocks)],
            "nominal_runs": len(cells), "physical_runs": len({row["physical_run_id"] for row in cells}),
            "budget_changes": {
                "physical_model_attempts": {"baseline": BASELINE_MAX_MODEL_CALLS, "raised": MAX_MODEL_CALLS},
                "reviewer_per_card": {"baseline": CARD_BASELINE, "raised": CARD_RERUN},
            },
            "effective_configuration": frozen._public_config(raised),
            "original_configuration_sha256": fingerprint(frozen._local_view_config(original)),
            "boundary_proofs": list(proofs.values()), "offline_smoke": smoke,
            "comparison": (
                "All A/FB4 and K pairs in each chosen case/repeat use the same raised budget. "
                "Compare the two budgets separately and use baseline links for sensitivity checks."
            ),
        }
    _write_registration(cells, manifest)
    return manifest


async def run_cell(case, strategy, k, repeat, model, run_id):
    """Use the existing formal replay under the caller's separate 640-call ledger."""
    originals = baseline_cells()
    with _replay_context(originals):
        result = await frozen.run_cell(case, strategy, k, repeat, model, run_id)
    return {**result, "budget_protocol": PROTOCOL}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare",))
    parser.add_argument("--block", required=True, action="append", metavar="CASE:REPEAT")
    args = parser.parse_args()
    result = asyncio.run(prepare(args.block))
    print(json.dumps({key: result[key] for key in ("protocol", "blocks", "nominal_runs", "physical_runs")}))


if __name__ == "__main__":
    main()
