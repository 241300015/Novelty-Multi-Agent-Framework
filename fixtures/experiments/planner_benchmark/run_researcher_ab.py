"""Paired Researcher replay over a frozen candidate and full-text pool."""
import argparse
import asyncio
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import secrets
import shutil
import sys
from tempfile import TemporaryDirectory
import time

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from dotenv import load_dotenv
from novelty_agent_framework.config import build_workflow, load_application_config
from novelty_agent_framework.schemas import TaskResearchRequest, TaskResearchResult
from novelty_agent_framework.tools import ResearcherToolRegistry
from novelty_agent_framework.tools.database_search.tool import DatabaseSearchTool
from novelty_agent_framework.workflows.research_reading_policy import ResearchReadingPolicy
from novelty_agent_framework.workflows.research_task import TaskResearcherWorkflow, _project_search_plan
from run_reviewer_ab import CallRecorder, PROFILES, digest, files, now, read, save

WORKFLOW = ROOT / "outputs/planner_benchmark/workflow"
ARCHIVES = {
    "dev-01": WORKFLOW / "20261124T035128490497Z-dev-01/runs/0001/dev-01",
    "dev-02": WORKFLOW / "20261124T035102564616Z-dev-02/runs/0001/dev-02",
}
MATERIALS = ROOT / "outputs/planner_benchmark/researcher-ab/frozen-materials"
ORIGINAL_INSTRUCTION = "Use each route's purpose and verify_on_read criteria to assess the material you read."
CONDITIONAL_INSTRUCTION = ("When a route's purpose and verify_on_read criteria are provided, "
                           "use them to assess the material you read.")


def collect_tasks():
    requests = []
    for paper, source in ARCHIVES.items():
        for path in sorted(source.glob("runtime/*/stages/*_run_research_task/input.json")):
            state = read(path)
            request = TaskResearchRequest(subject_paper_id=paper, run_id=state["run_id"],
                novelty_point=state["current_point"], research_task=state["current_task"],
                search_plan=state["current_search_plan"], target_identity=state["target_identity"],
                recovery=state["current_recovery"])
            requests.append(request)
    assert [(r.subject_paper_id, r.novelty_point.point_id) for r in requests] == [
        ("dev-01", "NP-1"), ("dev-01", "NP-2"), ("dev-01", "NP-3"), ("dev-02", "NP-1")]
    return requests


def without_plan_guidance(plan):
    return {"strategies": [{k: v for k, v in s.items() if k not in {"purpose", "verify_on_read"}}
                           for s in plan["strategies"]]}


class PairedResearcher(TaskResearcherWorkflow):
    def __init__(self, *args, show_routes, **kwargs):
        super().__init__(*args, **kwargs)
        self.show_routes = show_routes

    def _render_prompt(self, request, **kwargs):
        system, user = super()._render_prompt(request, **kwargs)
        if system.count(ORIGINAL_INSTRUCTION) != 1:
            raise RuntimeError("The route instruction changed; verify the experimental projection")
        system = system.replace(ORIGINAL_INSTRUCTION, CONDITIONAL_INSTRUCTION)
        if not self.show_routes:
            plan = _project_search_plan(request.search_plan)
            raw = json.dumps(plan, ensure_ascii=False)
            if user.count(raw) != 1:
                raise RuntimeError("Could not locate the one projected plan")
            user = user.replace(raw, json.dumps(without_plan_guidance(plan), ensure_ascii=False))
        return system, user


class RecordedPolicy(ResearchReadingPolicy):
    def resolve(self, call):
        key = call.arguments.get("option_id")
        action = self.actions.get(key) if isinstance(key, str) else None
        resolved = super().resolve(call)
        if action is not None:
            self.registry.record_choice(key, action)
        return resolved


class NoRouteGuidancePolicy(RecordedPolicy):
    def _route_note(self, artifact_id):
        return ""

    def project_model_context(self, observation, context):
        if observation.tool_name == "database_search":
            return {**context, "results": [
                {key: value for key, value in item.items() if key != "route_hits"}
                for item in context.get("results", [])
            ]}
        return context


class ActionLog(ResearcherToolRegistry):
    def __init__(self, tools, folder):
        super().__init__(tools)
        self.folder, self.actions = folder, []
        self.choices = []

    def record_choice(self, key, action):
        self.choices.append({"option_id": key, "tool": action.name, "arguments": action.arguments})
        save(self.folder / "choices.json", self.choices)

    async def execute_validated(self, tool_name, arguments, *, scope, started=None):
        observation = await super().execute_validated(tool_name, arguments, scope=scope, started=started)
        payload = observation.payload
        reads = payload.get("read_results", [])
        if not reads and payload.get("read_result"):
            reads = [payload["read_result"]]
        row = {"tool": tool_name, "arguments": arguments.model_dump(mode="json"), "succeeded": observation.succeeded,
               "scope": {"point": scope.novelty_point.point_id, "task": scope.research_task.task_id,
                         "selected_strategies": scope.selected_strategy_ids},
               "artifact_ids": [a["artifact_id"] for a in payload.get("research_bundle", {}).get("artifacts", [])],
               "read_ranges": [{k: r.get(k) for k in ("artifact_id", "work_id", "char_start", "char_end", "has_more")}
                               for r in reads], "error": observation.error}
        self.actions.append(row)
        save(self.folder / "actions.json", self.actions)
        return observation


def build_trial(request, model, show_routes, folder):
    from researcher_frozen import FrozenRetrieval

    case = request.subject_paper_id
    archive = ARCHIVES[case]
    point = request.novelty_point.point_id
    stage_root = folder / case / point
    profile = ROOT / "config/profiles" / (PROFILES[model] + ".json")
    config = load_application_config(profile_path=profile)
    historical = read(archive.parent / "effective-config.json")["researcher"]
    assert config.researcher.harness.model_dump(mode="json") == historical["harness"]
    assert config.researcher.tools.reader.model_dump(mode="json") == historical["tools"]["reader"]
    standard = build_workflow(config, output_root=stage_root).services.task_researcher
    assert standard.config.text_choices and not standard.config.enable_evidence_checkpoint
    store = standard.evidence_builder.reference_store
    adapter = FrozenRetrieval(archive, request, store)
    db = DatabaseSearchTool({"arxiv": adapter}, store)
    registry = ActionLog([db, standard.tools.get("reader")], stage_root)
    recorder = CallRecorder(standard.model_client, stage_root)
    agent = PairedResearcher(recorder, registry, standard.evidence_builder, prompts=standard.prompts,
        config=standard.config, show_routes=show_routes)
    policy = RecordedPolicy if show_routes else NoRouteGuidancePolicy
    agent.harness.action_policy_factory = lambda registry, scope: policy(
        registry, scope, max_chars=min(standard.config.max_chars_per_read, 16000))
    return agent, recorder, stage_root


def initialize_store(stage_root, paper, materials, manifest):
    target = stage_root / paper / "references"
    shutil.copytree(materials / paper / "references", target)
    if files(target) != manifest:
        raise RuntimeError(f"Material copy differs for {paper}")


def menu_signature(policy):
    return {key: (action.name, action.arguments) for key, action in policy.actions.items()}


def configuration_receipt(tasks):
    setup = {}
    for model, profile in PROFILES.items():
        config = load_application_config(profile_path=ROOT / "config/profiles" / (profile + ".json"))
        alias = config.researcher.model.alias
        setup[model] = {"model": config.models[alias].model,
                        "model_profile_sha256": digest(config.models[alias].model_dump(mode="json")),
                        "researcher_sha256": digest(config.researcher.model_dump(mode="json"))}
    from novelty_agent_framework.core import tool_call_harness
    from novelty_agent_framework.workflows import research_reading_policy, research_task
    import researcher_frozen
    code = [Path(p) for p in (researcher_frozen.__file__, tool_call_harness.__file__,
                              research_reading_policy.__file__, research_task.__file__, __file__)]
    code.append(ROOT / "backend/src/novelty_agent_framework/prompts/research/choice_only.md")
    return {"models": setup, "requests_sha256": digest([r.model_dump(mode="json") for r in tasks]),
            "code_sha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in code}}


async def check_projection(request, models, materials, manifests, preflight):
    """Compare actual prompts and replay the same discovery and abstract in both policies."""
    case, point = request.subject_paper_id, request.novelty_point.point_id
    summaries = {}
    for model in models:
        arms = []
        for enabled in (False, True):
            root = preflight / model / str(enabled)
            stage = root / case / point
            initialize_store(stage, case, materials, manifests[case])
            agent, _, _ = build_trial(request, model, enabled, root)
            policy = agent.harness.action_policy_factory(agent.tools, request)
            system, user = agent._render_prompt(request)
            plan = _project_search_plan(request.search_plan)
            if enabled:
                user = user.replace(json.dumps(plan, ensure_ascii=False),
                                    json.dumps(without_plan_guidance(plan), ensure_ascii=False))
            pair = {"system_sha256": digest(system), "normalized_user_sha256": digest(user),
                    "budget_sha256": digest(asdict(agent.config)), "menus": [], "steps": []}
            for phase in ("discovery", "abstract"):
                pair["menus"].append(digest(menu_signature(policy)))
                key = next(iter(policy.actions))
                call = policy.resolve(policy.selection({"option_id": key}, "offline"))
                expected = "database_search" if phase == "discovery" else "reader"
                assert call.name == expected
                observation = await agent.tools.execute(call.name, call.arguments, scope=policy.execution_scope(call))
                assert observation.succeeded, observation.error
                projected = agent.tools.project_model_context(call.name, observation)
                policy.observe(call, observation)
                visible = policy.project_model_context(observation, projected)
                if phase == "discovery":
                    rows = visible["results"]
                    assert bool(rows) and any(bool(row.get("route_hits")) for row in rows) == enabled
                    visible = {**visible, "results": [{k:v for k,v in row.items() if k != "route_hits"} for row in rows]}
                else:
                    assert bool(visible.pop("reading_guidance", None)) == enabled
                pair["steps"].append(digest(visible))
            pair["menus"].append(digest(menu_signature(policy)))
            arms.append(pair)
        if arms[0] != arms[1]:
            raise AssertionError(f"Projection changed inputs outside treatment: {case}/{point}/{model}: {arms}")
        summaries[model] = arms[0]
    return summaries


async def run_task(request, model, enabled, materials, manifests, output):
    case, point = request.subject_paper_id, request.novelty_point.point_id
    arm = model + ("-routes" if enabled else "-control")
    folder = output / "private" / arm
    stage = folder / case / point
    if (stage / "result.json").is_file() and "outcome" in read(stage / "metrics.json"):
        previous = read(stage / "metrics.json")
        if previous["source_manifest_sha256"] != digest(manifests[case]):
            raise RuntimeError(f"Completed trial used different sources: {arm}/{case}/{point}")
        return
    if stage.exists():
        # Preserve the uncompleted attempt and its call receipts on explicit resume.
        interrupted = output / "interrupted" / arm / case / point / str(time.time_ns())
        interrupted.parent.mkdir(parents=True, exist_ok=True)
        stage.rename(interrupted)
    initialize_store(stage, case, materials, manifests[case])
    agent, recorder, _ = build_trial(request, model, enabled, folder)
    save(stage / "request.json", request.model_dump(mode="json"))
    save(stage / "actions.json", [])
    save(stage / "choices.json", [])
    metrics = {"arm": arm, "model": recorder.client.profile.model, "point": point, "case": case,
               "started_utc": now(), "configuration": asdict(agent.config),
               "source_manifest_sha256": digest(manifests[case])}
    save(stage / "metrics.json", metrics)
    print(arm, case, point, "started", flush=True)
    start = time.monotonic()
    try:
        result = await agent.ainvoke(request)
    except Exception as exc:
        metrics["unhandled_error"] = type(exc).__name__
        save(stage / "error.json", {"type": type(exc).__name__, "detail": str(exc)[:500]})
        result = TaskResearchResult(task_id=request.research_task.task_id, novelty_point_id=point,
            status="failed", steps_used=len(recorder.calls),
            warnings=[f"Researcher replay raised {type(exc).__name__}; no scientific conclusion."])
    save(stage / "result.json", result.model_dump(mode="json"))
    metrics.update(seconds=round(time.monotonic() - start, 3), calls=len(recorder.calls),
                   outcome=result.status.value, returned_cards=len(result.evidence_cards))
    save(stage / "metrics.json", metrics)
    updated = files(stage / case / "references")
    for filename, original in manifests[case].items():
        if updated.get(filename) != original:
            raise RuntimeError(f"Frozen input changed during replay: {case}/{filename}")
    print(arm, case, point, metrics["outcome"], "calls", metrics["calls"], "cards", metrics["returned_cards"], flush=True)


def audit_live_pair(request, model, output):
    paper, point = request.subject_paper_id, request.novelty_point.point_id
    plan = _project_search_plan(request.search_plan)
    raw = json.dumps(plan, ensure_ascii=False)
    minimal = json.dumps(without_plan_guidance(plan), ensure_ascii=False)
    payloads = []
    for suffix in ("control", "routes"):
        stage = output / "private" / f"{model}-{suffix}" / paper / point
        if not (stage / "calls/01.request.json").exists():
            return {"status": "unavailable", "reason": f"{suffix} produced no model request"}
        payload = read(stage / "calls/01.request.json")
        user = payload["messages"][1]["content"]
        if suffix == "routes":
            assert user.count(raw) == 1
            payload["messages"][1]["content"] = user.replace(raw, minimal)
        else:
            assert user.count(minimal) == 1
            criteria = [s[field] for s in plan["strategies"] for field in ("purpose", "verify_on_read")]
            for path in (stage / "calls").glob("*.request.json"):
                messages = read(path)["messages"]
                # Check model inputs, including repair turns. Tool artifacts and
                # unprojected domain requests still retain their real bindings.
                text = "\n".join(m.get("content") or "" for m in messages)
                assert not any(item in text for item in criteria), path
                assert '"route_hits":' not in text and '"reading_guidance":' not in text, path
        payloads.append(payload)
    assert payloads[0] == payloads[1], f"First wire request differs outside treatment: {model}/{paper}/{point}"
    return {"status": "matched", "normalized_first_wire_sha256": digest(payloads[0])}


async def main(args):
    load_dotenv(args.env_file.resolve(strict=True), override=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=args.resume)
    tasks = collect_tasks()
    models = list(PROFILES)
    receipt = configuration_receipt(tasks)
    receipt_path = output / "private/replay-config.json"
    if receipt_path.exists() and read(receipt_path) != receipt:
        raise RuntimeError("Resume rejected: requests, model configuration, prompts or replay code changed")
    save(receipt_path, receipt)
    manifests = {case: files(args.materials / case / "references") for case in ARCHIVES}
    if any(not refs for refs in manifests.values()):
        raise RuntimeError("Frozen source store missing")
    manifest_path = output / "private/source-file-hashes.json"
    if manifest_path.is_file() and read(manifest_path) != manifests:
        raise RuntimeError("Resume rejected: frozen source bytes changed")
    save(manifest_path, manifests)
    audit_path = output / "private/input-audit.json"
    if not audit_path.exists():
        checks = {}
        with TemporaryDirectory(prefix="preflight-", dir=output) as temporary:
            for request in tasks:
                key = f"{request.subject_paper_id}/{request.novelty_point.point_id}"
                checks[key] = await check_projection(request, models, args.materials, manifests, Path(temporary))
        save(audit_path, checks)
    print("Offline pair checks complete", flush=True)
    if args.preflight_only:
        return
    orders_path = output / "private/orders.json"
    if orders_path.exists():
        orders = read(orders_path)
    else:
        orders = {model: [] for model in models}
        first = bool(secrets.randbits(1))
        for model in models:
            for i in range(len(tasks)):
                routes_first = first if i % 2 == 0 else not first
                orders[model].append([routes_first, not routes_first])
            first = not first
        save(orders_path, orders)

    async def run_model(model):
        wires = {}
        for request, order in zip(tasks, orders[model]):
            for enabled in order:
                await run_task(request, model, enabled, args.materials, manifests, output)
            key = f"{request.subject_paper_id}/{request.novelty_point.point_id}"
            wires[key] = audit_live_pair(request, model, output)
            save(output / "private" / f"{model}-wire-audit.json", wires)

    await asyncio.gather(*(run_model(model) for model in models))
    print("All 16 task reviews saved", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--env-file", required=True, type=Path)
    parser.add_argument("--materials", type=Path, default=MATERIALS)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--resume", action="store_true", help="resume an interrupted run with identical materials")
    asyncio.run(main(parser.parse_args()))
