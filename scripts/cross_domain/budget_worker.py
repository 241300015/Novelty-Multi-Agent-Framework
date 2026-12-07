"""Execute an explicitly registered 420-call run against the frozen cross-domain workflow."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from unittest.mock import patch

from scripts.cross_domain import run_unit, schedule

ORIGINAL_CAP = 210
RAISED_CAP = 420
CONDITION = "raised_420"
UNCHANGED_FIELDS = (
    "phase", "model_family", "sample_id", "repeat", "pdf_path", "pdf_sha256",
    "profile", "profile_sha256", "shared_provider_dir",
)


def recovery_prior(spec: dict) -> dict:
    reason_keys = [key for key in ("recovery_of", "replaces_unstarted") if spec.get(key)]
    if spec.get("budget_condition") != CONDITION or spec.get("max_calls") != RAISED_CAP or len(reason_keys) != 1:
        raise ValueError("raised run requires the explicit 420-call condition and exactly one registered parent")
    relation = reason_keys[0]
    original_id = spec[relation]
    original = next((row for row in schedule.register() if row["run_id"] == original_id), None)
    if original is None or original.get("max_calls") != ORIGINAL_CAP:
        raise ValueError("parent is not in the original frozen 210-call matrix")
    if any(spec.get(field) != original[field] for field in UNCHANGED_FIELDS):
        raise ValueError("raised run changes an original locked assignment field")
    physical_root = run_unit.resolve_path(spec["run_private_root"])
    if physical_root != (schedule.PRIVATE / spec["run_id"]).resolve():
        raise ValueError("new physical run must stay in the standard private output directory")
    if spec.get("nominal_cell_id", original_id) != original_id:
        raise ValueError("nominal cell must point to the frozen parent")

    parent_dir = schedule.run_path(original)
    terminal = parent_dir / "terminal.json"
    initial = {
        "budget_condition": CONDITION,
        "original_max_calls": ORIGINAL_CAP,
        "max_calls": RAISED_CAP,
        "nominal_cell_id": original_id,
        relation: original_id,
    }
    if relation == "replaces_unstarted":
        if spec["run_id"] != original_id or parent_dir.exists():
            raise ValueError("an unstarted replacement must keep the original ID and use a fresh directory")
        return {**initial, "original_status": "not_started", "original_model_dispatches": 0}

    if spec["run_id"] == original_id or not terminal.is_file():
        raise ValueError("a recovery needs a distinct physical ID and an existing parent receipt")
    prior = run_unit.read_json(terminal)
    if prior.get("run_id") != original_id or prior.get("max_calls") != ORIGINAL_CAP:
        raise ValueError("parent receipt does not match the registered 210-call run")
    if prior.get("status") != "budget_exhausted" and prior.get("stop_reason") != "model_budget_exhausted":
        raise ValueError("prior run did not exhaust its original model-call budget")
    return {
        **initial,
        "original_terminal_sha256": run_unit.sha256_file(terminal),
        "original_status": prior["status"],
        "original_stop_reason": prior["stop_reason"],
        "original_model_dispatches": prior["metrics"]["ledger"]["real_dispatches"],
    }


def execute(assignment: Path) -> dict:
    spec = run_unit.read_json(assignment)
    run_unit.validate_spec(spec)
    prior = recovery_prior(spec)
    physical_root = run_unit.resolve_path(spec["run_private_root"])
    assignment_sha256 = run_unit.sha256_file(assignment)
    check_profile = run_unit.check_profile
    write_json = run_unit.write_json

    def budget_profile(config, baseline, unit):
        checked = check_profile(config, baseline, {**unit, "max_calls": ORIGINAL_CAP})
        if checked != ORIGINAL_CAP:
            raise ValueError("unchanged production model-call budget differs from the registered baseline")
        # The same validated limit is wired to the formal runtime and independent dispatch guard.
        config.project.runtime_debug.max_model_calls = RAISED_CAP
        return RAISED_CAP

    def publish_receipts(path, value):
        if path == physical_root / "terminal.json":
            value.update(prior, assignment_sha256=assignment_sha256)
            write_json(physical_root / "budget-condition.json", {
                "run_id": spec["run_id"], **prior, "assignment_sha256": assignment_sha256,
            })
        write_json(path, value)

    # Invoke in a dedicated process to scope the budget exception to this physical run.
    with patch.object(run_unit, "check_profile", budget_profile), patch.object(run_unit, "write_json", publish_receipts):
        return run_unit.run({**spec, "nominal_cell_id": prior["nominal_cell_id"]})


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assignment", required=True, type=Path)
    args = parser.parse_args()
    os.umask(0o077)
    row = execute(args.assignment)
    print(json.dumps({key: row.get(key) for key in ("run_id", "status", "stop_reason", "budget_condition")}))
    if row["status"] != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
