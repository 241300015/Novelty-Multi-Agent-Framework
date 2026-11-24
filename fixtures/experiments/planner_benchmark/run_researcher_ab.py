"""Paired Researcher replay over a frozen candidate and full-text pool."""
import argparse
import asyncio
from dataclasses import asdict, dataclass, replace
import hashlib
import json
from pathlib import Path
import re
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


@dataclass(frozen=True)
class RouteFields:
    purpose: bool = True
    verify: bool = True
    candidate_routes: bool = True
    rank: bool = True

    def plan(self, plan):
        return {"strategies": [
            {k: v for k, v in row.items() if (k != "purpose" or self.purpose)
             and (k != "verify_on_read" or self.verify)} for row in plan["strategies"]]}

    def hits(self, row):
        projected = dict(row)
        hits = projected.pop("route_hits", None)
        if self.candidate_routes and hits is not None:
            projected["route_hits"] = [
                {k: v for k, v in h.items() if (k != "verify_on_read" or self.verify)
                 and (k != "rank" or self.rank)} for h in hits]
        return projected


ALL = RouteFields()
NONE = RouteFields(False, False, False, False)
CONDITIONS = {
    "control": NONE, "routes": ALL, "no-purpose": replace(ALL, purpose=False),
    "no-verify": replace(ALL, verify=False), "no-rank": replace(ALL, rank=False),
    "plan-only": replace(ALL, candidate_routes=False, rank=False),
    "control-repeat": NONE, "routes-repeat": ALL,
}


def conditions_for(request, field_ablation):
    base = ["control", "routes"]
    if field_ablation and request.subject_paper_id == "dev-01":
        if request.novelty_point.point_id == "NP-1":
            return base + ["no-rank", "plan-only"]
        if request.novelty_point.point_id == "NP-2":
            return base + ["no-purpose", "no-verify", "control-repeat", "routes-repeat"]
    return base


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


class PairedResearcher(TaskResearcherWorkflow):
    def __init__(self, *args, fields, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields = fields

    def _render_prompt(self, request, **kwargs):
        system, user = super()._render_prompt(request, **kwargs)
        if system.count(ORIGINAL_INSTRUCTION) != 1:
            raise RuntimeError("The route instruction changed; verify the experimental projection")
        system = system.replace(ORIGINAL_INSTRUCTION, CONDITIONAL_INSTRUCTION)
        plan = _project_search_plan(request.search_plan)
        raw = json.dumps(plan, ensure_ascii=False)
        if user.count(raw) != 1:
            raise RuntimeError("Could not locate the one projected plan")
        user = user.replace(raw, json.dumps(self.fields.plan(plan), ensure_ascii=False))
        return system, user


class RecordedPolicy(ResearchReadingPolicy):
    def resolve(self, call):
        key = call.arguments.get("option_id")
        action = self.actions.get(key) if isinstance(key, str) else None
        resolved = super().resolve(call)
        if action is not None:
            self.registry.record_choice(key, action)
        return resolved


class ProjectedPolicy(RecordedPolicy):
    def __init__(self, *args, fields, **kwargs):
        self.fields = fields
        super().__init__(*args, **kwargs)

    def _route_note(self, artifact_id):
        if not self.fields.candidate_routes:
            return ""
        note = super()._route_note(artifact_id)
        if not self.fields.rank:
            for hit in self._route_hits(artifact_id):
                note = note.replace(f"{hit['level']}/#{hit['rank']}", hit["level"])
        if not self.fields.verify:
            note = note.replace("；按计划中对应路线的 verify_on_read 核验", "")
        return note

    def project_model_context(self, observation, context):
        context = super().project_model_context(observation, context)
        if observation.tool_name == "database_search":
            return {**context, "results": [self.fields.hits(item) for item in context.get("results", [])]}
        if "reading_guidance" in context:
            context = dict(context)
            guidance = context.pop("reading_guidance")
            if self.fields.candidate_routes:
                context["reading_guidance"] = [self.fields.hits(item) for item in guidance]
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


def build_trial(request, model, condition, folder):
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
    fields = CONDITIONS[condition]
    agent = PairedResearcher(recorder, registry, standard.evidence_builder, prompts=standard.prompts,
        config=standard.config, fields=fields)
    agent.harness.action_policy_factory = lambda registry, scope: ProjectedPolicy(
        registry, scope, fields=fields, max_chars=min(standard.config.max_chars_per_read, 16000))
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


def validate_hits(rows, fields, *, page):
    hits = [h for row in rows for h in row.get("route_hits", [])]
    if not fields.candidate_routes:
        assert not any("route_hits" in row for row in rows)
        return
    assert hits, "Expected at least one real route for this discovery or page"
    for hit in hits:
        assert hit.get("strategy_id") and hit.get("level")
        assert ("rank" in hit) == fields.rank
        assert ("verify_on_read" in hit) == (page and fields.verify)


def projected_user(user, request, fields):
    plan = _project_search_plan(request.search_plan)
    shown = json.dumps(fields.plan(plan), ensure_ascii=False)
    assert user.count(shown) == 1
    return user.replace(shown, json.dumps(NONE.plan(plan), ensure_ascii=False))


async def check_projection(request, models, conditions, materials, manifests, preflight):
    """Compare actual prompts and replay the same discovery and abstract in both policies."""
    case, point = request.subject_paper_id, request.novelty_point.point_id
    summaries = {}
    for model in models:
        arms = []
        for condition in conditions:
            fields = CONDITIONS[condition]
            root = preflight / model / condition
            stage = root / case / point
            initialize_store(stage, case, materials, manifests[case])
            agent, _, _ = build_trial(request, model, condition, root)
            policy = agent.harness.action_policy_factory(agent.tools, request)
            system, user = agent._render_prompt(request)
            pair = {"system_sha256": digest(system), "normalized_user_sha256": digest(projected_user(user, request, fields)),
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
                    validate_hits(rows, fields, page=False)
                    visible = {**visible, "results": [{k:v for k,v in row.items() if k != "route_hits"} for row in rows]}
                else:
                    guidance = visible.pop("reading_guidance", [])
                    assert bool(guidance) == fields.candidate_routes
                    validate_hits(guidance, fields, page=True)
                pair["steps"].append(digest(visible))
                labels = " ".join(policy.choices().values())
                assert bool(re.search(r"route_[0-9]+/#\d+", labels)) == fields.rank
                assert ("verify_on_read" in labels) == (fields.candidate_routes and fields.verify)
            pair["menus"].append(digest(menu_signature(policy)))
            arms.append(pair)
        if any(a != arms[0] for a in arms[1:]):
            raise AssertionError(f"Projection changed inputs outside treatment: {case}/{point}/{model}: {arms}")
        summaries[model] = {**arms[0], "conditions": conditions}
    return summaries


async def run_task(request, model, condition, materials, manifests, output):
    case, point = request.subject_paper_id, request.novelty_point.point_id
    arm = model + "-" + condition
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
    agent, recorder, _ = build_trial(request, model, condition, folder)
    save(stage / "request.json", request.model_dump(mode="json"))
    save(stage / "actions.json", [])
    save(stage / "choices.json", [])
    metrics = {"arm": arm, "condition": condition, "fields": asdict(CONDITIONS[condition]),
               "model": recorder.client.profile.model, "point": point, "case": case,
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


def audit_issued_menus(stage, fields):
    """Inspect real model inputs, including the menu after the database quota reaches zero."""
    menu_marker = "Current Harness choices (only these option_id values are valid):\n"
    obs_marker = "Harness observation:\n"
    seen = set()
    nmenus = zero_db = 0
    actual_ranks = actual_pages = 0
    for path in sorted((stage / "calls").glob("*.request.json")):
        messages = read(path)["messages"]
        for msg in messages:
            text = msg.get("content") or ""
            if not text.startswith(obs_marker) or text in seen:
                continue
            seen.add(text)
            value = json.loads(text[len(obs_marker):])
            for row in value.get("results", []):
                hits = row.get("route_hits", [])
                assert fields.candidate_routes or not hits
                for hit in hits:
                    assert ("rank" in hit) == fields.rank
                    actual_ranks += int("rank" in hit)
            for row in value.get("reading_guidance", []):
                assert fields.candidate_routes
                validate_hits([row], fields, page=True)
                actual_pages += 1
        tail = messages[-1].get("content") or ""
        if not tail.startswith(menu_marker):
            continue
        nmenus += 1
        labels = list(json.loads(tail.splitlines()[1]).values())
        if not fields.rank:
            assert not any(re.search(r"route_\d+/#\d+", label) for label in labels)
        if not fields.candidate_routes:
            assert not any("按计划中对应路线" in label for label in labels)
        if not fields.verify:
            assert not any("verify_on_read" in label for label in labels)
        remaining = json.JSONDecoder().raw_decode(messages[0]["content"].split("\nBudget context: ", 1)[1])[0]
        rounds = remaining["remaining_per_tool_by_round"]
        assert set(rounds) == {"1"}
        if rounds["1"]["database_search"] == 0:
            zero_db += 1
            assert not any(label.startswith(("获取此文献全文", "执行第")) for label in labels), path
    return {"menus": nmenus, "menus_at_zero_database_budget": zero_db,
            "numeric_candidate_hits": actual_ranks, "pages_with_route_guidance": actual_pages}


def audit_live_pair(request, model, conditions, output):
    paper, point = request.subject_paper_id, request.novelty_point.point_id
    plan = _project_search_plan(request.search_plan)
    payloads = []
    effects = {}
    first_wires = {}
    for suffix in conditions:
        fields = CONDITIONS[suffix]
        stage = output / "private" / f"{model}-{suffix}" / paper / point
        if not (stage / "calls/01.request.json").exists():
            return {"status": "unavailable", "reason": f"{suffix} produced no model request"}
        payload = read(stage / "calls/01.request.json")
        user = payload["messages"][1]["content"]
        first_wires[suffix] = digest(payload)
        payload["messages"][1]["content"] = projected_user(user, request, fields)
        excluded = [key for key, visible in (("purpose", fields.purpose), ("verify_on_read", fields.verify)) if not visible]
        if excluded:
            criteria = [s[field] for s in plan["strategies"] for field in excluded]
            for path in (stage / "calls").glob("*.request.json"):
                messages = read(path)["messages"]
                # Check model inputs, including repair turns. Tool artifacts and
                # unprojected domain requests still retain their real bindings.
                text = "\n".join(m.get("content") or "" for m in messages)
                assert not any(item in text for item in criteria), path
        effects[suffix] = audit_issued_menus(stage, fields)
        payloads.append(payload)
    assert all(p == payloads[0] for p in payloads), f"First wire request differs outside treatment: {model}/{paper}/{point}"
    for suffix in ("routes", "control"):
        repeat = suffix + "-repeat"
        if repeat in first_wires:
            assert first_wires[suffix] == first_wires[repeat]
    return {"status": "matched", "normalized_first_wire_sha256": digest(payloads[0]),
            "conditions": conditions, "menu_audit": effects, "actual_first_wire_sha256": first_wires}


async def main(args):
    load_dotenv(args.env_file.resolve(strict=True), override=True)
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=args.resume)
    tasks = collect_tasks()
    models = list(PROFILES)
    receipt = configuration_receipt(tasks)
    matrix = [conditions_for(request, args.field_ablation) for request in tasks]
    receipt["condition_matrix"] = matrix
    receipt["fields"] = {name: asdict(fields) for name, fields in CONDITIONS.items() if any(name in row for row in matrix)}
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
            for request, conditions in zip(tasks, matrix):
                key = f"{request.subject_paper_id}/{request.novelty_point.point_id}"
                checks[key] = await check_projection(request, models, conditions, args.materials, manifests, Path(temporary))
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
        for i, conditions in enumerate(matrix):
            endpoints = ["routes", "control"] if first == bool(i % 2) else ["control", "routes"]
            extras = [n for n in conditions if n not in endpoints and not n.endswith("-repeat")]
            secrets.SystemRandom().shuffle(extras)
            for model in models:
                order = [endpoints[0], *extras[:1], endpoints[1], *extras[1:]]
                if endpoints[0] + "-repeat" in conditions:
                    order.extend([endpoints[0] + "-repeat", endpoints[1] + "-repeat"])
                assert set(order) == set(conditions) and len(order) == len(conditions)
                orders[model].append(order)
                endpoints.reverse()
                extras.reverse()
        save(orders_path, orders)

    async def run_model(model):
        wires = {}
        for request, order in zip(tasks, orders[model]):
            for condition in order:
                await run_task(request, model, condition, args.materials, manifests, output)
            key = f"{request.subject_paper_id}/{request.novelty_point.point_id}"
            wires[key] = audit_live_pair(request, model, order, output)
            save(output / "private" / f"{model}-wire-audit.json", wires)

    await asyncio.gather(*(run_model(model) for model in models))
    print(f"All {sum(map(len, matrix)) * len(models)} task reviews saved", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--env-file", required=True, type=Path)
    parser.add_argument("--materials", type=Path, default=MATERIALS)
    parser.add_argument("--preflight-only", action="store_true")
    parser.add_argument("--field-ablation", action="store_true",
                        help="add ViT NP-1 rank/binding contrasts and NP-2 purpose/question contrasts and repeats")
    parser.add_argument("--resume", action="store_true", help="resume an interrupted run with identical materials")
    asyncio.run(main(parser.parse_args()))
