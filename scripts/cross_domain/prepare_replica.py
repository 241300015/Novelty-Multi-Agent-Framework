"""Prepare a fresh, offline replica of the published cross-domain experiment."""

from __future__ import annotations

import argparse
from importlib.metadata import version
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys


MAIN = "625100e9824de16f8d30e14767e8a62fe84196b4"
DOCS = Path("docs/experiments/cross-domain-generalization")
PRIVATE = Path("outputs/cross-domain")
ARCHIVE = Path("outputs/cross-domain-replica/published-protocol")
FROZEN_FILES = ("assignments.jsonl", "frozen-experiment.json", "profile-luna.json", "profile-lab.json")
BUDGET_HISTORY_FILES = (
    "budget-adjustments.jsonl",
    "budget-recovery-assignments.jsonl",
    "budget-recovery-runs.jsonl",
    "budget-transition.json",
    "strategy-adjustments.jsonl",
    "strategy-transition.json",
)


def git(root: Path, *args: str) -> str:
    return subprocess.check_output(
        ["git", "-C", str(root), *args], text=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_TERMINAL_PROMPT": "0"},
    ).strip()


def verify_interpreter(interpreter: Path, parser: dict) -> None:
    if not interpreter.is_absolute() or not interpreter.is_file() or not os.access(interpreter, os.X_OK):
        raise ValueError("--mineru-python must be an absolute path to an executable")
    try:
        actual = subprocess.run([
            str(interpreter), "-I", "-c",
            "from importlib.metadata import version; print(version('mineru'))",
        ], check=True, capture_output=True, text=True, timeout=15).stdout.strip()
    except subprocess.SubprocessError as exc:
        raise ValueError("The supplied interpreter could not report an installed MinerU version") from exc
    if actual != parser["parser_version"]:
        raise ValueError(f"Expected MinerU {parser['parser_version']}, found {actual}")
    pymupdf = version("pymupdf")
    if pymupdf != parser["text_layer_fallback_version"]:
        raise ValueError(f"Expected PyMuPDF {parser['text_layer_fallback_version']}, found {pymupdf}")


def read_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def freeze_semantics(value: dict) -> dict:
    """Remove the fields the local interpreter path must change."""
    value.pop("assignments_sha256")
    for profile in value["profiles"].values():
        profile.pop("sha256")
        profile["processing"].pop("mineru_python")
    return value


def assignment_semantics(path: Path) -> list[dict]:
    values = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    for row in values:
        row.pop("profile_sha256")
    return values


def prepare(source: Path, source_ref: str, target: Path, interpreter: Path) -> None:
    if not target.is_absolute() or not target.parent.is_dir() or target.exists() or target.is_symlink():
        raise ValueError("--worktree must be a new absolute path with an existing parent directory")
    target = target.parent.resolve() / target.name
    revision = git(source, "rev-parse", "--verify", "--end-of-options", f"{source_ref}^{{commit}}")
    archived = json.loads(git(source, "show", f"{revision}:{DOCS / 'frozen-experiment.json'}"))
    if archived["main_commit"] != MAIN:
        raise ValueError(f"The published protocol must use the accepted main baseline {MAIN}")
    git(source, "merge-base", "--is-ancestor", MAIN, revision)
    git(source, "diff", "--exit-code", MAIN, revision, "--",
        "backend", "config", "examples/paper-samples", "scripts/mineru_worker.py")
    parser = json.loads(git(source, "show", f"{revision}:{DOCS / 'mineru-default-probe-evidence.json'}"))
    verify_interpreter(interpreter, parser)
    interpreter = interpreter.resolve(strict=True)

    subprocess.run(
        ["git", "-C", str(source), "-c", "core.hooksPath=/dev/null", "worktree", "add",
         "--detach", str(target), revision], check=True,
        env={**os.environ, "GIT_LFS_SKIP_SMUDGE": "1", "GIT_NO_LAZY_FETCH": "1",
             "GIT_TERMINAL_PROMPT": "0"},
    )
    if git(target, "rev-parse", "--show-toplevel") != str(target) or git(target, "status", "--porcelain"):
        raise ValueError("The new worktree is not a clean standalone checkout")
    if (target / PRIVATE).exists() or (target / ARCHIVE).exists():
        raise ValueError("Replica output roots must start empty")

    docs = target / DOCS
    archive = target / ARCHIVE
    budget_history = tuple(
        name for name in BUDGET_HISTORY_FILES if (docs / name).exists() or (docs / name).is_symlink()
    )
    archived_files = FROZEN_FILES + budget_history
    if any(not (docs / name).is_file() or (docs / name).resolve() != docs / name for name in archived_files):
        raise ValueError("Published protocol files must be ordinary files inside the new worktree")
    git(target, "check-ignore", "--quiet", str(ARCHIVE / "frozen-experiment.json"))
    archive.mkdir(parents=True)
    moved = []
    try:
        for name in archived_files:
            (docs / name).replace(archive / name)
            moved.append(name)
        env = {
            **os.environ, "PYTHONPATH": f"{target}:{target / 'backend/src'}",
            "MINERU_MODEL_SOURCE": "local", "HF_HUB_OFFLINE": "1", "TRANSFORMERS_OFFLINE": "1",
        }
        subprocess.run([
            sys.executable, "-m", "scripts.cross_domain.freeze",
            "--main", MAIN, "--mineru-python", str(interpreter),
        ], cwd=target, env=env, check=True)
        if freeze_semantics(read_json(docs / "frozen-experiment.json")) != freeze_semantics(archived):
            raise ValueError("Replica freeze differs from the archived configuration beyond interpreter and digests")
        if assignment_semantics(docs / "assignments.jsonl") != assignment_semantics(archive / "assignments.jsonl"):
            raise ValueError("Replica assignments differ from the published matrix beyond profile digests")
        subprocess.run(
            [sys.executable, "-m", "scripts.cross_domain.schedule", "status"],
            cwd=target, env=env, check=True,
        )
    except Exception:
        for name in moved:
            shutil.copyfile(archive / name, docs / name)
        raise
    print(f"Prepared offline replica at {target} from {revision}")
    print(f"Archived {len(archived_files)} published protocol files under {archive}")


def main() -> None:
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--source", default="HEAD", help="Published experiment commit or ref")
    cli.add_argument("--worktree", required=True, type=Path, help="New absolute worktree path")
    cli.add_argument("--mineru-python", required=True, type=Path, help="Absolute MinerU Python executable")
    args = cli.parse_args()
    try:
        source = Path(git(Path.cwd(), "rev-parse", "--show-toplevel"))
        prepare(source, args.source, args.worktree, args.mineru_python)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        cli.exit(1, f"Replica preparation failed: {exc}\n")


if __name__ == "__main__":
    main()
