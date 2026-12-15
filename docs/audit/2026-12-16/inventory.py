"""Trace direct call sites and inspect historical changes, using committed sources only."""
import ast
import collections
import subprocess
from pathlib import Path

BASE = "eb8a6006eb34cd96b1dfb92bf1a7548a33516571"
PREFIX = "backend/src/novelty_agent_framework/"


def git(*args):
    return subprocess.check_output(["git", *args], encoding="utf-8").splitlines()


def calls():
    names = {"current_runtime_artifacts", "ToolCallHarness", "RuntimeArtifactManager",
             "build_workflow", "reserve_provider_request", "plan_recovery"}
    files = git("ls-tree", "-r", "--name-only", BASE, "--", "backend", "tests")
    # Reading from disk is faster on WSL. Require the audited subtree to be identical.
    subprocess.run(["git", "diff", "--exit-code", "--quiet", BASE, "--", "backend", "tests"], check=True)
    total = collections.Counter()
    sites = collections.defaultdict(list)
    for name in files:
        if not name.endswith(".py"):
            continue
        tree = ast.parse(Path(name).read_text(encoding="utf-8-sig"), filename=name)
        total[name.split("/")[0]] += 1
        if name.startswith(("tests/", PREFIX + "experiments/")):
            continue
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                func = ast.unparse(node.func).split(".")[-1]
                if func in names:
                    sites[func].append(f"{name.removeprefix(PREFIX)}:{node.lineno}")
    print("parsed", dict(total))
    for func, positions in sorted(sites.items()):
        print(func, len(positions), " ".join(sorted(positions)))


def history():
    # Intentionally sampled transitions, compared to each commit's first parent.
    for short in ("32fa17209", "e78517e58", "331587135", "b74ad400d", "f313f82ce",
                  "d432b35f3", "48723c1cf", "3543c4a1d", "2333e89b7", "86b96bf1b"):
        subprocess.run(["git", "merge-base", "--is-ancestor", short, BASE], check=True)
        changed = git("diff", "--name-only", short + "^1", short, "--", "backend", "tests", "config")
        print(short, dict(collections.Counter(p.split("/")[0] for p in changed)),
              " ".join(p.removeprefix(PREFIX) for p in changed if p.startswith("backend/")))


if __name__ == "__main__":
    calls()
    history()
