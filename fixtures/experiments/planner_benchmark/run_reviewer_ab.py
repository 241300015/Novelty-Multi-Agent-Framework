"""Replay the four validated ViT cards through the production single-card Reviewer."""
import argparse
import asyncio
from contextvars import ContextVar
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import random
import secrets
import shutil
import sys
import time
from types import SimpleNamespace
from unittest.mock import patch
import uuid

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]
SOURCE = ROOT / "outputs/planner_benchmark/workflow/20261124T035128490497Z-dev-01/runs/0001/dev-01"
PROFILES = {"luna": "openai-gpt6-luna", "qwen": "local-workflow"}
HANDLE_RNG = ContextVar("reviewer_replay_handles")


def now():
    return datetime.now(timezone.utc).isoformat()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def save(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


def digest(data):
    return hashlib.sha256(json.dumps(data, ensure_ascii=False, separators=(",", ":"),
                                     sort_keys=True).encode()).hexdigest()


def files(root):
    return {p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(root.rglob("*")) if p.is_file()}


def prepare(source):
    from novelty_agent_framework.schemas import EvidenceCard, NoveltyPointReviewRequest
    from novelty_agent_framework.schemas.research import TaskResearchRequest, TaskResearchResult
    from novelty_agent_framework.workflows.route_review import card_route_origins, reading_questions_for_cards

    stage, = source.glob("runtime/*/stages/*_review_evidence/input.json")
    state = read(stage)
    run = state["run_id"]
    tasks = {(t["novelty_point_id"], t["task_id"]): t for t in state["all_research_tasks"]}
    points = {p["point_id"]: p for p in state["novelty_points"]}
    accepted = [EvidenceCard.model_validate(card) for card in state["validator_accepted_cards"]]
    results = []
    origins = {}
    for snapshot in sorted((source / "planner-snapshots").glob("*.json")):
        data = read(snapshot)
        bound_run, point_id, task_id, attempt = data["binding"]
        assert bound_run == run and tasks[point_id, task_id]["attempt"] == attempt
        task_request = TaskResearchRequest(
            subject_paper_id=source.name, run_id=run, novelty_point=points[point_id],
            research_task=tasks[point_id, task_id], search_plan=data["plan"],
        )
        task_file = source / "research-runs" / point_id / task_id / f"attempt-{attempt}.json"
        result = TaskResearchResult.model_validate(read(task_file))
        bound = card_route_origins(task_request, result)
        results.append(result.model_copy(update={"run_id": run, "attempt": attempt, "card_route_origins": bound}))
        origins.update({key: [o.model_dump(mode="json") for o in value] for key, value in bound.items()})
    guidance = reading_questions_for_cards(accepted, results, run_id=run)
    base = {}
    for card in accepted:
        card_id = card.card_id
        req = NoveltyPointReviewRequest(
            subject_paper_id=source.name, novelty_point=points[card.novelty_point_id],
            tasks=[task for (point_id, _), task in tasks.items() if point_id == card.novelty_point_id],
            cards=[card], evidence=[e for e in state["raw_evidence"] if e["evidence_id"] in card.evidence_ids],
        )
        base[card_id] = req.model_dump(mode="json")
        assert guidance[card_id] == list(dict.fromkeys(o["reading_question"] for o in origins[card_id]))
        assert not req.planner_reading_questions
    assert len(base) == 4 and set(guidance) == set(base)
    return {"source_run": run, "stage_sha256": hashlib.sha256(stage.read_bytes()).hexdigest(),
            "requests": base, "guidance": guidance, "origins": {cid: origins[cid] for cid in base},
            "reference_files_sha256": files(source / "references")}


class CallRecorder:
    def __init__(self, client, folder):
        self.client = client
        self.folder = folder
        self.calls = []

    def __getattr__(self, name):
        return getattr(self.client, name)

    async def acomplete(self, messages, *, options=None):
        payload = self.client._build_payload(messages, options)
        n = len(self.calls) + 1
        save(self.folder / "calls" / f"{n:02d}.request.json", payload)
        row = {"index": n, "started_utc": now(), "payload_sha256": digest(payload), "model": payload["model"]}
        self.calls.append(row)
        start = time.monotonic()
        try:
            response = await self.client.acomplete(messages, options=options)
            row["returned_model"] = response.raw.get("model")
            row["usage"] = response.usage
            row["response_sha256"] = digest(response.content)
            return response
        except BaseException as error:
            row["error"] = type(error).__name__
            raise
        finally:
            row["elapsed_seconds"] = round(time.monotonic() - start, 3)
            save(self.folder / "calls.json", self.calls)


async def replay_model(label, arms, frozen, source, out):
    from novelty_agent_framework.config.loader import load_application_config
    from novelty_agent_framework.config.factory import build_workflow, PROMPTS_ROOT
    from novelty_agent_framework.schemas.research import NoveltyPointReviewRequest

    profile = ROOT / "config/profiles" / (PROFILES[label] + ".json")
    # In this paired experiment the question's presence in each card request
    # controls the treatment independently of the deployment profile.
    config = load_application_config(profile_path=profile, overrides={"reviewer": {"planner_reading_guidance": True}})
    alias = config.reviewer.model.alias
    model = config.models[alias].model
    results = []
    for guidance_enabled in arms:
        arm = f"{label}-{'questions' if guidance_enabled else 'control'}"
        folder = out / "private" / arm
        references = folder / source.name / "references"
        shutil.copytree(source / "references", references)
        assert files(references) == frozen["reference_files_sha256"]
        reviewer = build_workflow(config, output_root=folder).services.reviewer
        assert reviewer.config.controlled_reading
        inner = reviewer._client()
        snapshot = {"arm": arm, "model": model, "model_config": config.models[alias].model_dump(mode="json"),
                    "reviewer_config": asdict(reviewer.config), "model_options": asdict(reviewer.model_options),
                    "profile_sha256": hashlib.sha256(profile.read_bytes()).hexdigest(),
                    "reviewer_prompts_sha256": files(PROMPTS_ROOT / "reviewer"),
                    "started_utc": now(), "card_order": list(frozen["requests"])}
        save(folder / "configuration.json", snapshot)
        for index, (cid, base) in enumerate(frozen["requests"].items(), 1):
            card_dir = folder / f"card-{index:02d}"
            request = NoveltyPointReviewRequest.model_validate(base)
            if guidance_enabled:
                request.planner_reading_questions[cid] = frozen["guidance"][cid]
            normalized = request.model_dump(mode="json", exclude={"planner_reading_questions"})
            assert normalized == {k: v for k, v in base.items() if k != "planner_reading_questions"}
            catalog = reviewer.tools.get("reader").material_catalog(request)
            if not catalog:
                raise ValueError(f"No archived materials for {cid}")
            save(card_dir / "catalog.json", catalog)
            save(card_dir / "request.json", request.model_dump(mode="json"))
            recorder = CallRecorder(inner, card_dir)
            reviewer.model_client = recorder
            row = {"arm": arm, "model": model, "index": index, "card_id": cid,
                   "base_sha256": digest(normalized), "catalog_sha256": digest(catalog),
                   "started_utc": now()}
            HANDLE_RNG.set(random.Random(cid))
            start = time.monotonic()
            try:
                review = await reviewer.review_card(request)
                row["review"] = review.model_dump(mode="json")
                row["execution_issues"] = row["review"].get("execution_issues", [])
                row["read_history"] = row["review"].get("harness_state", {}).get("read_history", [])
            except Exception as error:
                row["error"] = type(error).__name__
                row["review"] = None
            row["seconds"] = round(time.monotonic() - start, 3)
            row["model_calls"] = len(recorder.calls)
            save(card_dir / "result.json", row)
            results.append(row)
            print(label, "completed card", index, "calls", row["model_calls"], flush=True)
        assert files(references) == frozen["reference_files_sha256"]
    return results


def audit_inputs(rows, frozen, out):
    audit = {"frozen_inputs_sha256": digest(frozen), "models": {}, "cards": {}}
    for model in PROFILES:
        paired_configs = []
        for suffix in ("control", "questions"):
            config = read(out / "private" / f"{model}-{suffix}" / "configuration.json")
            paired_configs.append({k: v for k, v in config.items() if k not in {"arm", "started_utc"}})
        assert paired_configs[0] == paired_configs[1]
        audit["models"][model] = {"paired_configuration_sha256": digest(paired_configs[0])}
    for cid in frozen["requests"]:
        same = [r for r in rows if r["card_id"] == cid]
        assert len(same) == 4 and len({r["catalog_sha256"] for r in same}) == 1
        assert len({r["base_sha256"] for r in same}) == 1
        audit["cards"][cid] = {"catalog_sha256": same[0]["catalog_sha256"],
                              "base_request_sha256": same[0]["base_sha256"], "paired_wire_sha256": {}}
        for model in PROFILES:
            paired = []
            for arm in (f"{model}-control", f"{model}-questions"):
                row, = [r for r in same if r["arm"] == arm]
                card_dir = out / "private" / arm / f"card-{row['index']:02d}"
                payload = read(card_dir / "calls/01.request.json")
                msg = payload["messages"][1]
                body = json.loads(msg["content"])
                guidance = body.pop("planner_reading_guidance", None)
                if arm.endswith("-questions"):
                    assert guidance["items_to_check"] == frozen["guidance"][cid]
                else:
                    assert guidance is None
                msg["content"] = body
                paired.append(payload)
            assert paired[0] == paired[1], f"First wire requests differ beyond the treatment: {model}/{cid}"
            audit["cards"][cid]["paired_wire_sha256"][model] = digest(paired[0])
    save(out / "private/input-audit.json", audit)


async def run(args):
    from dotenv import load_dotenv
    from novelty_agent_framework.core import reviewer_choices
    from novelty_agent_framework.workflows import reviewer_reading_policy

    source = args.source.resolve(strict=True)
    frozen = prepare(source)
    if args.prepare_only:
        print("Offline archive:", frozen["source_run"], "reference files:", len(frozen["reference_files_sha256"]))
        for cid in frozen["requests"]:
            print(cid, "origins:", [(o["strategy_id"], o["rank"]) for o in frozen["origins"][cid]])
        return
    env = args.env_file.resolve(strict=True)
    load_dotenv(env, override=True)
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    save(out / "private/frozen.json", frozen)
    first = bool(secrets.randbits(1))
    orders = {"luna": [first, not first], "qwen": [not first, first]}
    save(out / "private/orders.json", orders)
    # Stable opaque menu handles keep the paired first wire requests comparable.
    token = SimpleNamespace(token_hex=lambda n: HANDLE_RNG.get().randbytes(n).hex())
    ids = SimpleNamespace(uuid4=lambda: uuid.UUID(int=HANDLE_RNG.get().getrandbits(128)))
    with patch.object(reviewer_choices, "secrets", token), patch.object(reviewer_reading_policy, "uuid", ids):
        by_model = await asyncio.gather(*(replay_model(m, a, frozen, source, out) for m, a in orders.items()))
    rows = [row for group in by_model for row in group]
    save(out / "private/results.json", rows)
    audit_inputs(rows, frozen, out)
    from reviewer_blind import write_blind_packets
    write_blind_packets(out, rows, frozen["requests"], source)
    print("Blind packets:", out / "blind", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()
    if not args.prepare_only and not (args.env_file and args.output):
        parser.error("--env-file and a fresh --output directory are required for live calls")
    asyncio.run(run(args))
