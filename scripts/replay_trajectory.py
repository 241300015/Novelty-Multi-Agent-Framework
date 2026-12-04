"""Verify the full run index and selected objects offline. Print matching events as JSON Lines."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend" / "src"))

from novelty_agent_framework.core.trajectory import TrajectoryError, replay


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path)
    parser.add_argument("--run-id", required=True)
    parser.add_argument("--paper-id", required=True)
    parser.add_argument("--point-id")
    parser.add_argument("--task-id", help="Requires --point-id.")
    parser.add_argument("--attempt", type=int)
    parser.add_argument("--invocation-id")
    parser.add_argument("--card-id")
    parser.add_argument("--event-id")
    parser.add_argument("--include-payload", action="store_true",
                        help="Show a single approved object. A retention gap returns exit code 3.")
    args = parser.parse_args(argv)
    if args.include_payload and not args.event_id:
        parser.error("--include-payload requires --event-id")
    scope = {key: value for key, value in vars(args).items()
             if key in {"point_id", "task_id", "attempt", "invocation_id", "card_id"}
             and value is not None}
    found = False
    try:
        for event in replay(args.run_dir, run_id=args.run_id, paper_id=args.paper_id,
                            scope=scope, event_id=args.event_id):
            found = True
            if not args.include_payload:
                event.pop("payload")
            print(json.dumps(event, ensure_ascii=False))
            if args.include_payload and not event["replayable"]:
                return 3
    except TrajectoryError as exc:
        parser.error(str(exc))
    if not found:
        parser.error("no event matched the requested scope")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
