"""Verify the full run index and selected objects offline. Print matching events as JSON Lines."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "backend" / "src"))

from novelty_agent_framework.core.trajectory import TrajectoryError, dispose_continuations, replay
from novelty_agent_framework.core.request_prefix import summarize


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
    parser.add_argument("--prefix-summary", action="store_true",
                        help="Compare actual public Chat requests and report cache usage coverage. No message text.")
    parser.add_argument("--revoke-and-delete-continuations", metavar="EXPECTED_HEAD",
                        help="Permanently revoke this run's public continuation objects. Requires a trusted head. "
                             "Keeps diagnostic events and independent business records.")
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
        if args.revoke_and_delete_continuations is not None:
            if scope or args.event_id or args.include_payload or args.prefix_summary:
                parser.error("disposal is run-wide and cannot be combined with replay selectors")
            count = dispose_continuations(args.run_dir, run_id=args.run_id, paper_id=args.paper_id,
                                          expected_head=args.revoke_and_delete_continuations)
            print(json.dumps({"continuation_objects_disposed": count}))
            return 0
        if args.prefix_summary:
            if args.event_id or args.include_payload:
                parser.error("prefix summary requires whole request groups")
            rows = replay(args.run_dir, run_id=args.run_id, paper_id=args.paper_id, scope=scope)
            print(json.dumps(summarize(rows), ensure_ascii=False))
            return 0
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
