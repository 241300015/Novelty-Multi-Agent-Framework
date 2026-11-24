"""Exercise the standard PaperInput workflow with one anonymous development claim."""

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
import subprocess
import sys


BENCHMARK = Path(__file__).resolve().parent
ROOT = BENCHMARK.parents[2]
PROFILE = ROOT / "config/profiles/openai-gpt6-luna.json"


def write_json(path, value):
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", choices=("dev-01", "dev-02"), required=True)
    parser.add_argument("--env-file", type=Path, required=True)
    args = parser.parse_args()

    from dotenv import dotenv_values
    env_path = args.env_file.resolve(strict=True)
    env = {**os.environ, **{k: v for k, v in dotenv_values(env_path).items() if v is not None}}
    cases = json.loads((BENCHMARK / "dev/cases.json").read_text(encoding="utf-8"))
    case = next(c for c in cases if c["case_id"] == args.case)
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    workspace = ROOT / "outputs/planner_benchmark/workflow" / f"{stamp}-{args.case}"
    workspace.mkdir(parents=True, exist_ok=False)
    paper_file = workspace / "input.json"
    write_json(paper_file, {"paper_id": args.case, "title": args.case,
                            "full_text": case["novelty_point"], "references": []})

    profile = json.loads(PROFILE.read_text(encoding="utf-8"))
    profile["search_planner"]["strategy_mode"] = "independent_routes"
    profile["project"].setdefault("workflow", {}).update(
        research_languages=["en"], max_rounds=1, max_concurrency=1,
    )
    profile["project"]["runtime_debug"]["archive_root"] = str(workspace / "runtime-archive")
    database = profile["researcher"].setdefault("tools", {}).setdefault("database_search", {})
    database.update(active_source="arxiv", per_query_limit=8, candidate_limit_per_task=8)
    database.setdefault("providers", {}).setdefault("arxiv", {}).update(
        search_transport="web", web_search_cutoff_utc=case["cutoff_utc"],
    )
    profile_file = workspace / "profile.json"
    write_json(profile_file, profile)
    command = [sys.executable, str(ROOT / "scripts/run_full_workflow_live.py"),
               "--paper-json", str(paper_file), "--profile", str(profile_file),
               "--isolated-config", "--runs-root", str(workspace / "runs")]
    print(workspace.relative_to(ROOT), flush=True)
    with (workspace / "console.log").open("w", encoding="utf-8") as log:
        completed = subprocess.run(command, cwd=ROOT, env=env, stdout=log, stderr=subprocess.STDOUT)
    print(f"{args.case} exit={completed.returncode}", flush=True)
    return completed.returncode


if __name__ == "__main__":
    raise SystemExit(main())
