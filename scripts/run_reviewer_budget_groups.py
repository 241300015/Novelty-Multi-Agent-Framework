"""Repeat the Reviewer and Gate A stages on a frozen validated Luna workspace."""
import argparse
import asyncio
import hashlib
import json
import shutil
import time
from decimal import Decimal
from pathlib import Path

from dotenv import load_dotenv
from backend.env.model_client import set_model_call_budget, reset_model_call_budget, ModelCallBudgetExceeded
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.config.factory import build_standard_full_workflow
from novelty_agent_framework.core.harness_state import current_harness_run, HarnessRunState
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager
from novelty_agent_framework.persistence import persist_workflow_input
from novelty_agent_framework.schemas import Evidence, EvidenceCard, NoveltyPoint, PaperInput, ResearchTask
from novelty_agent_framework.services.model_budget import RunModelBudget


def load(path):
    return json.loads(path.read_text())


def frozen(source):
    paper_path = source / "paper-input.json"
    digest = hashlib.sha256(paper_path.read_bytes()).hexdigest()
    if digest != "89fcc578efcc840daa9c4e0698943314f794e096e176c067dbbd6e603d42ea66":
        raise ValueError("PaperInput changed")
    paper = PaperInput.model_validate(load(paper_path))
    folder = source / paper.paper_id
    points = [NoveltyPoint.model_validate(p) for p in load(folder / "novelty-points.json")["novelty_points"]]
    tasks = [ResearchTask.model_validate(t) for p in load(folder / "retrieval-plans.json")["novelty_point_plans"]
             for t in p["research_tasks"]]
    cards = [EvidenceCard.model_validate(c) for c in load(folder / "evidence-cards.json")["validator_accepted_cards"]]
    evidence = [Evidence.model_validate(e) for f in sorted(folder.glob("research-runs/**/attempt-*.json"))
                for e in load(f)["evidence"]]
    ids = {(e.novelty_point_id, e.evidence_id) for e in evidence}
    if len(points) != 4 or len(cards) != 9 or not all(
            (c.novelty_point_id, eid) in ids for c in cards for eid in c.evidence_ids):
        raise ValueError("incomplete Reviewer inputs")
    return dict(paper=paper, novelty_points=points, all_research_tasks=tasks,
                validator_accepted_cards=cards, evidence_cards=cards, raw_evidence=evidence, rounds=1)


def input_hash(state):
    frozen_bytes = json.dumps(state, default=lambda x: x.model_dump(mode="json"),
                              ensure_ascii=False, sort_keys=True).encode()
    return hashlib.sha256(frozen_bytes).hexdigest()


async def group(args, name, budget):
    state = frozen(args.source)
    paper_id = state["paper"].paper_id
    out = args.output / name
    out.mkdir(parents=True, exist_ok=False)
    for directory in ("references", "subject_references"):
        shutil.copytree(args.source / paper_id / directory, out / paper_id / directory)
    profiles = Path("config/profiles")
    overlay = load(profiles / "reviewer-study.json")
    variant = load(profiles / f"reviewer-{name}.json")
    overlay["reviewer"].update(variant["reviewer"])
    if args.live and name in {"e", "f"}:
        prior = args.output / "a" / paper_id / "reviewer" / "card-reviews.json"
        if load(args.output / "a" / "conditions.json")["input_sha256"] != input_hash(state):
            raise ValueError("frozen input differs from A")
        rows = load(prior)["card_reviews"]
        if len(rows) != 9 or any(r["status"] != "completed" or r["review"]["incomplete_reason"]
                                 for r in rows):
            raise ValueError("need all nine completed card reviews from A")
        state["review_card_results"] = rows
    overlay["project"]["runtime_debug"].update(variant.get("project", {}).get("runtime_debug", {}))
    overlay["project"]["runtime_debug"].update(output_root=str(out), archive_root=str(out / "archive"))
    cfg = load_application_config(profile_path=profiles / "openai-gpt6-luna.json",
                                  environ={}, overrides=overlay)
    manifest = {"input_sha256": input_hash(state),
                "profile": "openai-gpt6-luna", "overlay": overlay, "live": args.live}
    (out / "conditions.json").write_text(json.dumps(manifest, indent=2))
    wf = build_standard_full_workflow(cfg, output_root=out)
    print(name, len(state["raw_evidence"]), wf.config.max_concurrency, cfg.reviewer.read_window_chars,
          cfg.reviewer.summary_budget_mode, wf.config.runtime_debug.output_root, flush=True)
    if not args.live:
        return
    stages = [("review_evidence", wf._review_evidence), ("validate_synthesis_input", wf._validate_synthesis_input)]
    manager = RuntimeArtifactManager(paper_id, config=wf.config.runtime_debug,
                                     stage_names=[key for key, _ in stages])
    manager.reserve_synthesis_calls(len(state["novelty_points"]))
    state["run_id"] = manager.run_id
    persist_workflow_input(state["paper"], output_root=out, run_id=manager.run_id)
    harness = current_harness_run.set(HarnessRunState(manager.run_id))
    token = set_model_call_budget(budget)
    with manager:
        try:
            for key, func in stages:
                started = time.monotonic()
                state.update(await wf._record_stage(key, func)(state))
                print(name, key, round(time.monotonic() - started, 2), flush=True)
        except BaseException as exc:
            manager.finish_run("FAILED", error=exc)
            raise
        else:
            manager.finish_run("SUCCESS")
        finally:
            reset_model_call_budget(token)
            current_harness_run.reset(harness)


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("groups", nargs="+", choices=["a", "b", "c", "d", "e", "f", "g"])
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    load_dotenv("backend/.env")
    ledger = args.output / "ledger.json"
    if args.live:
        account = RunModelBudget(ledger, cap_rmb=Decimal("140"), max_attempts=428, resume=ledger.exists())

    def budget(event):
        if event.model != "gpt-6-luna" or event.alias != "gpt-6-luna":
            raise ModelCallBudgetExceeded("only Luna authorized for this comparison")
        account(event)

    for name in args.groups:
        await group(args, name, budget)


if __name__ == "__main__":
    asyncio.run(main())
