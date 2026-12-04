"""Prepare private worksheets, freeze the independent inventory or score one review panel offline."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "backend/src"), str(ROOT)]

from novelty_agent_framework.experiments.holdout_study import load_json, local, save
from novelty_agent_framework.experiments.holdout_study_close import collect, draft_mapping, lock, score


def read(path):
    return load_json(local(ROOT, path).read_bytes())


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    actions = parser.add_subparsers(dest="command", required=True)
    for action in ("collect", "lock", "score"):
        sub = actions.add_parser(action)
        sub.add_argument("--output", type=Path, required=True, help="Fresh directory under the worktree")
        if action != "score":
            sub.add_argument("--registration", type=Path, required=True)
            sub.add_argument("--registration-sha256", required=True)
        if action == "collect":
            sub.add_argument("--carry", type=Path, help="Preserve earlier mappings when their sources match")
        elif action == "lock":
            sub.add_argument("--mapping", type=Path, required=True)
        else:
            sub.add_argument("--lock", type=Path, required=True)
            sub.add_argument("--lock-sha256", required=True)
            sub.add_argument("--panel", choices=("ai", "human"), required=True)
            sub.add_argument("--checks", type=Path, required=True)
            sub.add_argument("--ballots", type=Path, nargs="*", default=[])
    args = parser.parse_args(argv)
    try:
        output = local(ROOT, args.output)
        if args.command == "score":
            result = score(local(ROOT, args.lock), args.lock_sha256, read(args.checks),
                           [read(path) for path in args.ballots], args.panel, output)
            print(result["decision"])
            return
        reg, observed = collect(args.registration, args.registration_sha256)
        if args.command == "collect":
            mapping = draft_mapping(observed, read(args.carry) if args.carry else None)
            output.mkdir(parents=True, exist_ok=False)
            save(output / "private.json", observed)
            save(output / "mapping.json", mapping)
            print(f"{len(mapping)} closed, {len(observed['pending'])} pending, {len(observed['unstarted'])} unstarted")
        else:
            print(lock(reg, observed, read(args.mapping), output))
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
