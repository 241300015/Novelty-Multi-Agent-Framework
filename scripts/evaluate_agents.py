"""Plan or score a frozen paired agent study. Offline only."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "backend" / "src"))

from novelty_agent_framework.experiments.agent_evaluation import evaluate
from novelty_agent_framework.experiments.agent_study import (
    COMPARISONS, CONTRACTS, VIOLATIONS, ArtifactIndex, Review, Study, Trial,
    blind_packets, digest, inventory, load_json,
)


def _load(path):
    return load_json(path.read_bytes())


def run(args):
    if args.action == "inventory":
        return inventory(args.directory)
    if args.action == "inspect-run":
        from novelty_agent_framework.experiments.agent_archive import inspect_archive

        return inspect_archive(args.directory)
    if args.action == "matrix":
        return {"comparisons": COMPARISONS, "contracts": CONTRACTS, "violations": VIOLATIONS,
                "schemas": {c.__name__: c.model_json_schema() for c in (Study, Trial, Review, ArtifactIndex)}}
    study = Study.model_validate(_load(args.study))
    if args.action == "plan":
        return {"study_sha256": digest(study), "schedule": study.schedule()}
    trial = Trial.model_validate(_load(args.trial))
    if args.action == "blind":
        return blind_packets(study, trial, args.reviewer, forms=args.forms)
    reviews = []
    for path in args.reviews:
        batch = _load(path)
        if not isinstance(batch, list):
            raise ValueError("each review file must contain an array")
        reviews.extend(Review.model_validate(row) for row in batch)
    return evaluate(study, trial, reviews,
                    artifact_index=args.artifact_index.read_bytes() if args.artifact_index else None,
                    index_sha256=args.index_sha256)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="action", required=True)
    for name in ("inventory", "inspect-run", "matrix", "plan", "blind", "score"):
        cmd = actions.add_parser(name)
        cmd.add_argument("--output", type=Path, help="New JSON file. Defaults to stdout.")
        if name == "inventory":
            cmd.add_argument("directory", type=Path, nargs="?", default=ROOT / "examples/paper-samples")
        if name == "inspect-run":
            cmd.add_argument("directory", type=Path, help="Archived runtime/run-* directory for a custodian worksheet")
        if name in {"plan", "blind", "score"}:
            cmd.add_argument("study", type=Path)
        if name in {"blind", "score"}:
            cmd.add_argument("trial", type=Path)
        if name == "blind":
            cmd.add_argument("--reviewer", required=True, help="Local pseudonym for shuffling only")
            cmd.add_argument("--forms", action="store_true", help="Emit unfilled review forms in packet order")
        if name == "score":
            cmd.add_argument("reviews", nargs="*", type=Path, help="Independent review JSON arrays")
            cmd.add_argument("--artifact-index", type=Path, help="Independent inventory from reports and dispatch logs")
            cmd.add_argument("--index-sha256", help="Previously registered SHA-256 of the inventory file bytes")
    args = parser.parse_args(argv)
    try:
        result = run(args)
        output = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            with args.output.open("x", encoding="utf-8") as stream:
                stream.write(output + "\n")
        else:
            print(output)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.action == "score" and result["decision"] != "eligible_for_review":
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
