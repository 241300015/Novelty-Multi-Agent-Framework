"""Replay the formal workflow on the two preregistered tasks when enabled by evidence."""
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import patch

from novelty_agent_framework.workflows import research_task
from scripts.return_count import adjudicate, downstream
from . import budget
from .snapshots import load_snapshots, project_r1
from .identity_frozen import FrozenArxivIdentityMetadata

SCENARIOS = {"sketch": ("sketch-dbh", "FB4", 4), "vit": ("dev-01", "A", 8)}


async def execute_tasks(root, experiment, private, historical, append, read, save, rows, use_credentials):
    gate = experiment / "assessment/gate.json"
    budget.authorize_tasks(experiment, gate)
    use_credentials()
    scenes = load_snapshots(historical)
    manifest = read(historical / "docs/experiments/retrieval-return-count/freeze/pools.json")
    materials = read(historical / "docs/experiments/retrieval-return-count/materials/index.json")["works"]
    journal = experiment / "runs.jsonl"
    for repetition in (1, 2):
        for position, (scenario, (case, strategy, k)) in enumerate(SCENARIOS.items()):
            pool = manifest[case][strategy]
            selected = pool["ranked"][:k]
            if scenes[scenario].task_request["search_plan"] != pool["plan"]:
                raise ValueError("Conditional task plan differs from the validated historical scene")
            arms = ("R0", "R1") if (position + repetition) % 2 else ("R1", "R0")
            for arm in arms:
                key = f"task-{scenario}-{arm.lower()}-r{repetition}"
                result_dir = private / key
                ended = result_dir / "outcome.json"
                if ended.is_file():
                    if key not in {r["replay_id"] for r in rows(journal)}:
                        append(journal, read(ended))
                    continue
                if result_dir.exists():
                    raise RuntimeError(f"Conditional task has an unresolved prior attempt: {key}")
                result_dir.mkdir()
                row = {"replay_id": key, "scenario": scenario, "case_id": case, "strategy": strategy,
                       "arm": arm, "repeat": repetition, "K": k, "selected_ids": selected,
                       "stage": "task", "started_at": datetime.now(timezone.utc).isoformat()}
                save(result_dir / "attempt.json", row)
                print(f"Starting {key}", flush=True)
                projection = project_r1 if arm == "R1" else research_task._project_search_plan
                try:
                    with budget.run_budget(experiment, key, [key], repetition, stage="task"), \
                         patch.object(research_task, "_project_search_plan", projection), \
                         patch.object(adjudicate, "FrozenVersionMetadata", FrozenArxivIdentityMetadata):
                        result = await downstream.execute(pool, selected, materials, result_dir,
                                                          pool["summary_input_date"])
                    row.update(result)
                except Exception as exc:
                    save(result_dir / "controller-error.json", {"type": type(exc).__name__, "message": str(exc)})
                    row.update(status="execution_error", error_type=type(exc).__name__)
                row["ended_at"] = datetime.now(timezone.utc).isoformat()
                save(ended, row)
                append(journal, row)
                print(f"Finished {key}: {row['status']}", flush=True)
                if row["status"] == "execution_error":
                    return 2
    return 0
