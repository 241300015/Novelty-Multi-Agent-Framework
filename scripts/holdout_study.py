"""Register or verify the paired holdout study locally. No model or provider calls."""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "backend/src"), str(ROOT)]

from novelty_agent_framework.experiments.holdout_study import ORIGINAL, REVISED, freeze, local, read_registration


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    create = commands.add_parser("freeze", help="Create a new registration directory")
    create.add_argument("--output", type=Path, required=True)
    create.add_argument("--protocol", type=Path, default=Path("docs/agent-refactor/holdout-protocol.md"))
    create.add_argument("--intake", type=Path, default=Path("outputs/refactor/holdout-intake"))
    create.add_argument("--material", type=Path, default=Path("outputs/refactor/holdout-snapshot/manifest.json"))
    create.add_argument("--revises", type=Path, help="Original registration to retire, retaining its ledger")
    create.add_argument("--previous-sha256", help="Externally recorded SHA-256 of the original registration")
    create.add_argument("--amendment", type=Path, help="Written reason, scope and interpretation of the revision")
    check = commands.add_parser("verify")
    check.add_argument("--registration", type=Path, required=True)
    check.add_argument("--registration-sha256", required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "freeze":
            target = REVISED if args.revises is not None else ORIGINAL
            if local(ROOT, args.output) != ROOT / target:
                parser.error(f"this registration must use {target}")
            print(freeze(args.output, protocol=args.protocol, intake=args.intake, material=args.material,
                         revises=args.revises, previous_sha256=args.previous_sha256, amendment=args.amendment,
                         root=ROOT))
        else:
            obj = read_registration(args.registration, expected_sha256=args.registration_sha256)
            print(obj.study_sha256)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    main()
