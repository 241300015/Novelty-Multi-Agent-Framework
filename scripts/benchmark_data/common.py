"""Filesystem conventions for the standalone WSL data-preparation scripts."""

import json
import os
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]


def data_root():
    configured = os.environ.get("NOVELTY_DATA_ROOT")
    if not configured or not Path(configured).expanduser().is_absolute():
        raise ValueError("Set NOVELTY_DATA_ROOT to the absolute external data directory")
    root = Path(configured).expanduser().resolve()
    if root == REPO or root.is_relative_to(REPO) or REPO.is_relative_to(root):
        raise ValueError("The data root and checkout must be separate")
    if any((folder / ".git").exists() for folder in (root, *root.parents)):
        raise ValueError("The data root must be outside Git worktrees")
    return root


def write_json(path, data):
    with tempfile.NamedTemporaryFile(
        dir=path.parent, prefix=f".{path.name}.", mode="w",
        encoding="utf-8", delete=False,
    ) as handle:
        temporary = Path(handle.name)
        try:
            json.dump(data, handle, ensure_ascii=False, indent=2)
            handle.write("\n")
            handle.close()
            temporary.replace(path)
        finally:
            temporary.unlink(missing_ok=True)
    return path
