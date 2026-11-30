"""Create immutable cross-domain assignments and minimal formal profile overlays."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.tools.metadata_retrieval import DEFAULT_METADATA_SOURCE_IDS

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs/experiments/cross-domain-generalization"
PRIVATE = ROOT / "outputs/cross-domain"
ROLES = ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
PDFS = (
    "01-Land-Use.pdf", "02-Activity-Recognition.pdf", "03-Intrusion-Detection.pdf",
    "04-LightGCN.pdf", "05-N-BEATS.pdf", "06-MobileNetV2.pdf", "07-Attention-UNet.pdf",
    "08-Fake-News-Detection.pdf", "12-DDP-GCN.pdf", "13-Keyword-Spotting.pdf",
    "14-TabNet.pdf", "15-Music-Transformer.pdf", "2024.emnlp-main.456.pdf",
    "jsjyyyj.2022.02.0052.v2.pdf", "sichuan-basin-cropland-remote-sensing.pdf",
    "MF2033k6lC.pdf", "MG19333vrw.pdf",
)
STABILITY = {PDFS[i] for i in (5, 12, 14, 15, 16)}
LUNA_ID = "gpt-6-luna"
LAB_ID = "qwen2.5-7b-instruct"
LAB_ALIAS = "local-qwen2.5-7b"
LAB_URL = "http://127.0.0.1:8000/v1"


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT, text=True).strip()


def sha(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def frozen_write(path, content):
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        if path.read_text() != content:
            raise ValueError(f"Frozen file changed: {path.name}")
        return
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(content, encoding="utf8")
    temp.replace(path)


def freeze_json(path, data):
    frozen_write(path, json.dumps(data, ensure_ascii=False, sort_keys=True, indent=2) + "\n")


def profile(model_family, base, mineru_python):
    alias = LUNA_ID if model_family == "luna" else LAB_ALIAS
    processing = {"llm_model": alias, "parser": "mineru",
                  "mineru_python": str(mineru_python), "mineru_model_source": "local"}
    settings = {
        "project": {"processing": processing},
        "researcher": {"tools": {"database_search": {
            "active_source": "arxiv", "candidate_limit_per_task": 8, "per_query_limit": 8,
            "providers": {key: {"enabled": key == "arxiv"} for key in
                          base["researcher"]["tools"]["database_search"]["providers"]},
        }}},
    }
    for name in ROLES:
        settings.setdefault(name, {})["model"] = {"alias": alias}
        if model_family == "luna":
            settings[name]["model"].update(enable_thinking=None, thinking_budget=None,
                                           reasoning_effort="none")
    if model_family == "luna":
        settings["models"] = {LUNA_ID: {
            "provider": "openai_compatible", "base_url": "https://api.openai.com/v1",
            "model": LUNA_ID, "api_key_env": "OPENAI_API_KEY", "context_window": 1050000,
            "timeout_seconds": 120, "supported_params": ["reasoning_effort"],
            "capabilities": {"tool_calling": True, "json_object": True, "vision": True,
                             "tool_choices": ["auto", "none"]},
        }}
    elif model_family == "lab":
        settings["models"] = {LAB_ALIAS: {"base_url": LAB_URL, "model": LAB_ID}}
    else:
        raise ValueError("Invalid model family")
    cfg = load_application_config(environ={}, overrides=settings).model_dump(mode="json")
    actual = cfg["researcher"]["tools"]["database_search"]
    if (actual["candidate_limit_per_task"], actual["per_query_limit"]) != (8, 8):
        raise ValueError("K or per-query depth differs from the approved protocol")
    if {key for key, value in actual["providers"].items() if value.get("enabled")} != {"arxiv"}:
        raise ValueError("Discovery source allowlist differs from the protocol")
    if cfg["project"]["workflow"] != base["project"]["workflow"]:
        raise ValueError("Workflow policy changed")
    if cfg["project"]["runtime_debug"] != base["project"]["runtime_debug"]:
        raise ValueError("Established physical budget changed")
    for role in ROLES:
        original = base[role]
        updated = cfg[role]
        if any(original.get(key) != updated.get(key) for key in set(original) | set(updated) if key != "model"):
            if role != "researcher" or any(
                original.get(key) != updated.get(key)
                for key in set(original) | set(updated) if key not in {"model", "tools"}
            ):
                raise ValueError(f"{role} settings drifted")
        if any(original["model"].get(key) != updated["model"].get(key)
               for key in ("temperature", "max_tokens", "timeout_seconds", "tool_choice")):
            raise ValueError(f"{role} model limits changed")
    return settings, cfg


def prepare(main, mineru_python):
    if git("rev-parse", "HEAD:backend") != git("rev-parse", f"{main}:backend"):
        raise ValueError("Working production tree is not the merged main baseline")
    if not mineru_python.is_file():
        raise ValueError("Pinned MinerU interpreter unavailable")
    baseline = load_application_config(environ={}).model_dump(mode="json")
    limit = baseline["project"]["runtime_debug"]["max_model_calls"]
    if not isinstance(limit, int) or limit < 1:
        raise ValueError("Formal per-run dispatch limit unavailable")
    profiles = {}
    for family in ("luna", "lab"):
        file = DOCS / f"profile-{family}.json"
        overlay, effective = profile(family, baseline, mineru_python)
        freeze_json(file, overlay)
        alias = LUNA_ID if family == "luna" else LAB_ALIAS
        profiles[family] = {
            "path": str(file.relative_to(ROOT)), "sha256": sha(file), "model": effective["models"][alias],
            "roles": {role: effective[role]["model"] for role in ROLES},
            "processing": effective["project"]["processing"],
        }
    inputs = [{"sample_id": f"S{i:02d}", "pdf_path": str(Path("examples/paper-samples") / name),
               "pdf_sha256": sha(ROOT / "examples/paper-samples" / name)}
              for i, name in enumerate(PDFS, 1)]
    if len({row["pdf_sha256"] for row in inputs}) != len(inputs):
        raise ValueError("Duplicate PDFs need a source mapping before registration")
    phases = [("P1", "luna", 1, inputs),
              *(("P2", "luna", repeat, [row for row in inputs if Path(row["pdf_path"]).name in STABILITY])
                for repeat in (2, 3)),
              ("P3", "lab", 1, inputs)]
    assignments = []
    for phase, family, repeat, subjects in phases:
        for subject in subjects:
            run_id = f"{phase.lower()}-{subject['sample_id'].lower()}-r{repeat}-01"
            assignments.append({
                **subject, "run_id": run_id, "phase": phase, "model_family": family,
                "repeat": repeat, "max_calls": limit, "profile": profiles[family]["path"],
                "profile_sha256": profiles[family]["sha256"],
                "run_private_root": str((PRIVATE / run_id).relative_to(ROOT)),
                "shared_provider_dir": str((PRIVATE / "shared" / "arxiv").relative_to(ROOT)),
            })
    if len(assignments) != 44 or len({row["run_id"] for row in assignments}) != 44:
        raise ValueError("Incomplete work assignment matrix")
    plan = DOCS / "assignments.jsonl"
    frozen_write(plan, "".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n"
                               for row in assignments))
    approval = {
        "main_commit": main, "backend_tree": git("rev-parse", f"{main}:backend"),
        "assignments_sha256": sha(plan), "profiles": profiles,
        "nominal_runs": 44, "maximum_admitted_model_calls_per_run": limit,
        "planned_dispatch_ceiling": 44 * limit, "separate_recovery_allocations": 0,
        "metadata_sources": list(DEFAULT_METADATA_SOURCE_IDS),
        "runtime_limits": baseline["project"]["runtime_debug"],
        "workflow": baseline["project"]["workflow"],
        "candidate_limit_per_task": 8, "per_query_limit": 8,
    }
    if (DOCS / "model-preflight.json").is_file():
        approval["model_preflight_sha256"] = sha(DOCS / "model-preflight.json")
    freeze_json(DOCS / "frozen-experiment.json", approval)
    print(f"Registered {len(assignments)} units, each bounded to {limit} calls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main", required=True)
    parser.add_argument("--mineru-python", type=Path, required=True)
    args = parser.parse_args()
    prepare(args.main, args.mineru_python.resolve(strict=True))


if __name__ == "__main__":
    main()
