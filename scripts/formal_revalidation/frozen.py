"""Replay historical arXiv material through the current formal workflow."""

from __future__ import annotations

import argparse
import asyncio
from collections import Counter
from copy import deepcopy
import dataclasses
from functools import lru_cache
import json
from pathlib import Path
import tempfile
from unittest.mock import patch

import httpx

from backend.env import ModelResponse, ModelToolCall
from backend.env.model_client import _model_call_budget
from novelty_agent_framework.config.experiment import redact_config
from novelty_agent_framework.config.factory import build_workflow
from novelty_agent_framework.config.loader import _merge_config, load_application_config
from novelty_agent_framework.persistence import SubjectReferenceStore, _atomic_write_json
from novelty_agent_framework.schemas import TaskResearchRequest
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter

from .frozen_archive import (ROOT, EXP, OUT, archive_json, archive_manifest, archived_support,
                             digest, fingerprint, inputs, metadata_proof)

MAX_MODEL_CALLS = 400
CASES = ("dev-01", "sketch-dbh", "dsgnn", "dev-02")
STRATEGIES = ("A", "FB4")
LIMITS = (4, 8, 16)
QWEN_CONDITIONS = (
    ("sketch-dbh", "A", 8), ("sketch-dbh", "FB4", 8), ("dev-01", "A", 8),
    ("dev-01", "A", 16), ("dev-02", "A", 8), ("dsgnn", "FB4", 8),
)


@lru_cache(maxsize=2)
def configuration(model):
    profile = archive_json("luna-profile.json")
    # The historical key was never a typed deployment setting on the formal main.
    profile["models"]["gpt-6-luna"].pop("service_tier")
    profile["project"]["runtime_debug"]["max_model_calls"] = MAX_MODEL_CALLS
    if model == "qwen":
        from .qwen import resolve_qwen_overlay
        overlay = resolve_qwen_overlay()
        for key in ("researcher", "reviewer"):
            if set(overlay[key]) != {"model"}:
                raise ValueError("Local model overlay changed non-model downstream controls")
        _merge_config(profile, overlay)
    elif model != "luna":
        raise ValueError("Unknown frozen experiment model")
    cfg = load_application_config(environ={}, overrides=profile)
    if not (cfg.researcher.harness.guided_reading and cfg.reviewer.enabled):
        raise ValueError("Formal guided Researcher and Reviewer are required")
    for role in (cfg.researcher, cfg.reviewer):
        deployed = cfg.models[role.model.alias]
        if model == "luna" and (deployed.model != "gpt-6-luna" or role.model.reasoning_effort != "none"
                                or deployed.base_url.rstrip("/") != "https://api.openai.com/v1"):
            raise ValueError("Unexpected Luna deployment")
        if model == "qwen" and ("qwen" not in deployed.model.casefold()
                                or not deployed.base_url.startswith(("http://127.0.0.1:", "http://[::1]:"))):
            raise ValueError("Qwen role is not pinned to the approved loopback deployment")
    return cfg


def _assemble(case, strategy, ids, store, model, *, trace=None):
    pool, materials = inputs()
    pool = pool[case][strategy]
    support = archived_support()
    if store.exists() and any(store.iterdir()):
        raise ValueError("Initial source namespace is not empty")
    store.mkdir(parents=True, exist_ok=True)
    cfg = configuration(model)
    workflow = build_workflow(cfg, output_root=store)
    researcher = workflow.services.task_researcher
    reviewer = workflow.services.reviewer
    target = pool["target_identity"]
    identifier = target.get("arxiv_id")
    request = TaskResearchRequest(
        subject_paper_id=target.get("paper_id") or case, run_id=f"frozen-{case}-{strategy}",
        novelty_point=pool["novelty_point"], research_task=pool["research_task"], search_plan=pool["plan"],
        target_identity={"title": target["title"],
                         "identifiers": [{"namespace": "arxiv", "value": identifier}] if identifier else []})
    if not request.search_plan.is_independent_routes:
        raise ValueError("Frozen strategy must remain independent routes")
    database = researcher.tools.get("database_search")
    frozen = support["frozen_retrieval"].FrozenRetrieval(
        request, pool, ids, materials, database.reference_store)
    database.tools_by_source = {"arxiv": frozen}
    if set(researcher.tools.names) != {"reference_search", "database_search", "reader"}:
        raise ValueError("A Researcher tool is outside the frozen replay protocol")
    if set(reviewer.tools.names) != {"reader"}:
        raise ValueError("A Reviewer tool is outside the frozen replay protocol")
    for service, role in ((researcher, "researcher"), (reviewer, "reviewer")):
        registry = support["downstream"].TraceRegistry(
            [service.tools.get(name) for name in service.tools.names], trace, role)
        service.tools = registry
        service.harness.registry = registry
    return workflow, request, frozen, pool


@lru_cache(maxsize=1)
def executable_hash():
    files = []
    for parent in (ROOT / "backend/env", ROOT / "backend/src/novelty_agent_framework"):
        files.extend(p for p in parent.rglob("*") if p.is_file() and p.suffix in {".py", ".md", ".json"})
    files.extend(Path(__file__).parent.glob("frozen*.py"))
    return fingerprint([(path.relative_to(ROOT).as_posix(), digest(path.read_bytes()))
                        for path in sorted(files)])


def _local_view_config(cfg):
    return cfg.model_dump(mode="json")


def _public_config(cfg):
    clean = redact_config(_local_view_config(cfg))
    for row in clean["models"].values():
        if row["base_url"].startswith(("http://127.0.0.1:", "http://[::1]:")):
            row["base_url"] = "[LOCAL LOOPBACK]"
    return clean


def _no_network(*args, **kwargs):
    raise AssertionError("Frozen offline verifier attempted network access")


async def verify(case, strategy, ids, model):
    """Exercise discovery and test K permission using production scope and menus."""
    with tempfile.TemporaryDirectory() as directory, \
            patch.object(httpx.Client, "send", _no_network), patch.object(httpx.AsyncClient, "send", _no_network):
        store = Path(directory)
        wf, req, frozen, pool = _assemble(case, strategy, ids, store, model)
        researcher = wf.services.task_researcher
        reviewer = wf.services.reviewer
        registry = researcher.tools
        policy = researcher.harness.action_policy_factory(registry, req)
        if policy.budget_scope_count != 1:
            raise ValueError("Independent routes unexpectedly multiplied the formal reading budget")
        db_call = ModelToolCall("offline-replay", "database_search", {"source_id": "arxiv"})
        effective = {
            "executable": executable_hash(), "application": _local_view_config(configuration(model)),
            "max_physical_model_attempts": MAX_MODEL_CALLS, "request": req.model_dump(mode="json"),
            "summary_date": pool["summary_input_date"], "scope": "empty subject and research stores",
            "researcher_messages": researcher._render_prompt(req, tool_names=registry.names),
            "researcher_tools": registry.descriptions(), "reviewer_tools": reviewer.tools.descriptions(),
            "initial_menu": policy.choices(), "initial_definitions": [dataclasses.asdict(d) for d in policy.definitions()],
            "researcher_limits": dataclasses.asdict(researcher.harness.config),
            "reviewer_limits": dataclasses.asdict(reviewer.harness.config),
            "historical_executions": [row.model_dump(mode="json") for row in frozen.executions],
        }
        obs = await registry.execute("database_search", db_call.arguments, scope=policy.execution_scope(db_call))
        observed = obs.payload.get("database_search_result", {}).get("results", [])
        if not obs.succeeded or [x["work_id"] for x in observed] != [frozen.works[i].work_id for i in ids]:
            raise ValueError("Formal discovery failed or altered archived ranking")
        if obs.payload["execution_summary"]["total"] != len(pool["queries"]):
            raise ValueError("Formal discovery dropped archived query receipts")
        policy.observe(db_call, obs)
        effective.update(
            discovery=registry.project_model_context("database_search", obs),
            candidate_menu=policy.choices(), candidate_definitions=[dataclasses.asdict(d) for d in policy.definitions()],
            candidate_records=[frozen.records[i].model_dump(mode="json") for i in ids],
            readable_materials=[frozen.materials[i] for i in ids],
            metadata=metadata_proof(case, strategy, len(ids)),
        )
        outside = next((i for i in pool["ranked"] if i not in ids), None)
        outsider = (StructuredRetrievalAdapter.stable_id("src", "arxiv", outside + "v1")
                    if outside else "src_outside_frozen_prefix")
        denied = await registry.execute(
            "database_search", {"source_id": "arxiv", "full_text_source_record_ids": [outsider]}, scope=req)
        read = await registry.execute(
            "reader", {"candidate": {"source_record_id": outsider, "part": "abstract"}, "max_chars": 128},
            scope=req)
        if denied.succeeded or read.succeeded:
            raise ValueError("Formal tools allowed access beyond K")
        try:
            subject = SubjectReferenceStore(store).load_manifest(req.subject_paper_id)
        except FileNotFoundError:
            subject = None
        if subject and (subject.works or subject.artifacts):
            raise ValueError("Unexpected material in isolated subject namespace")
        return {
            "fingerprint": fingerprint(effective), "observed_works": ids,
            "discovery_sha256": fingerprint(effective["discovery"]),
            "candidate_menu_sha256": fingerprint(effective["candidate_menu"]),
            "material_permissions_sha256": fingerprint(effective["readable_materials"]),
            "metadata_proof_sha256": fingerprint(effective["metadata"]),
            "route_receipts_sha256": fingerprint(effective["historical_executions"]),
            "archived_executions": len(frozen.executions), "research_rounds": 1,
            "outside_fulltext_denied": True, "outside_reader_denied": True,
        }


class _OfflineResearcher:
    """Deterministic input-bound fixture through the real guided policy and Builder."""

    def __init__(self):
        self.cards = []
        self.exploration_calls = 0

    async def acomplete(self, messages, *, options):
        schema = (options.response_format or {}).get("json_schema", {})
        if schema.get("name") == "research_card_selection":
            payload = json.loads(messages[1].content)
            options_by_id = payload["quotation_options"]
            route_context = payload["route_context"]
            if options.tools or options.tool_choice != "none" or not options_by_id:
                raise AssertionError("Card generation was not isolated and quotation-bound")
            if route_context["scope"] != "work_bound" or not route_context["routes"]:
                raise AssertionError("Archived source receipts failed to bind P0 work-level route context")
            self.cards.append((route_context, len(options_by_id)))
            if len(self.cards) > 1:
                answer = {"card": None, "no_evidence_reason": "Offline fixture keeps one bounded evidence card."}
            else:
                answer = {"card": {
                    "main_contribution": "The archived abstract describes a technical feature.",
                    "overlaps": [], "differences": [], "possible_baseline": False, "relevance": 0.5,
                    "confidence": 0.6, "quote_selections": [{
                        "option_id": next(iter(options_by_id)), "interpretation": "An abstract-bounded comparison.",
                        "confidence": 0.8,
                    }],
                }, "no_evidence_reason": None}
        else:
            self.exploration_calls += 1
            menu_text = messages[-1].content.split("valid):\n", 1)[1]
            menu, _ = json.JSONDecoder().raw_decode(menu_text)
            preferred = next((key for key, label in menu.items() if "继续处理本轮候选" in label), None)
            answer = {"option_id": preferred or next(iter(menu))}
        return ModelResponse(content=json.dumps(answer))


class _OfflineReviewer:
    """Return controlled choices and a bounded unknown judgment for one real card."""

    calls = 0

    async def acomplete(self, messages, *, options):
        self.calls += 1
        schema = options.response_format["json_schema"]["name"]
        if schema == "harness_decision":
            menu = json.loads(messages[-1].content.split("\n")[1])
            option = next((key for key, label in menu.items() if label == "部分可用"), next(iter(menu)))
            answer = {"option_id": option}
        elif schema == "reviewer_support_draft":
            context = next(json.loads(message.content) for message in reversed(messages)
                           if (message.content or "").startswith('{"state":'))
            menu = context["judgment_menu"]
            basis = next(key for key, label in menu["basis_choices"].items() if label.startswith("原文不足以"))
            judgments = {}
            for row in menu["groups"]:
                relation = next(key for key, label in row["judgments"].items() if label.startswith("已读材料不足以判断"))
                attribution = next(key for key, data in menu["attribution_choices"].items()
                                   if data["reference_work_choice"] == row["reference_work_choice"]
                                   and data["meaning"].startswith("已读材料不足以"))
                judgments[row["slot"]] = {"judgment_choice": relation, "basis_choice": basis,
                                           "attribution_choice": attribution, "reason": "未核验相应技术特征。",
                                           "evidence_choices": []}
            answer = {"material_assessment": "冻结摘要只能核验局部事实。",
                      "material_evidence_choices": [next(iter(context["evidence_choices"]))],
                      "feature_judgments": judgments, "supplement_request": None}
        else:
            answer = {"status": "insufficient_evidence", "verdict": None, "verdict_reason": None,
                      "confidence": None, "supplement_request": {
                          "reason": "冻结样例只验证逐作品流程。", "missing_aspects": [], "suggested_focus": []}}
        return ModelResponse(content=json.dumps(answer))


async def _adjudicate(workflow, request, result, store, pool, frozen, raw):
    from .ledger import phase

    support = archived_support()
    adapter = support["adjudicate"]
    adapter.FrozenVersionMetadata = support["identity"].FrozenArxivIdentityMetadata
    adapter.phase = phase
    with phase("reviewer"):
        return await adapter.adjudicate(
            workflow, request, result, store, pool["summary_input_date"], frozen.materials, raw, pool=pool)


async def offline_smoke():
    case, strategy = "dev-01", "A"
    ids = inputs()[0][case][strategy]["ranked"][:4]
    with tempfile.TemporaryDirectory() as directory, \
            patch.object(httpx.Client, "send", _no_network), patch.object(httpx.AsyncClient, "send", _no_network):
        wf, req, frozen, pool = _assemble(case, strategy, ids, Path(directory), "luna")
        fixture = _OfflineResearcher()
        researcher = wf.services.task_researcher
        researcher.model_client = researcher.harness.model_client = fixture
        result = await researcher.ainvoke(req)
        if result.status.value != "completed" or len(result.evidence_cards) != 1 or len(fixture.cards) != len(ids):
            raise ValueError(f"Expected formal per-work trace and one authorized card; "
                             f"status={result.status.value} cards={len(result.evidence_cards)} "
                             f"fixture_cards={len(fixture.cards)}")
        if any(r.work_id not in {work.work_id for work in frozen.works.values()} for r in result.read_results):
            raise ValueError("Work outside K was read by the formal Researcher")
        proof = metadata_proof(case, strategy, len(ids))
        reviewer = wf.services.reviewer
        review_fixture = _OfflineReviewer()
        reviewer.model_client = reviewer.harness.model_client = review_fixture
        verified = await _adjudicate(wf, req, result, Path(directory), pool, frozen, Path(directory) / "raw")
        if verified["metrics"]["validator_accepted_cards"] != 1 or not verified["review_card_results"]:
            raise ValueError("Frozen evidence did not reach the formal Reviewer after validation")
        return {
            "case": case, "strategy": strategy, "K": 4, "physical_model_requests": 0,
            "historical_candidate_ids": ids, "fake_exploration_calls": fixture.exploration_calls,
            "fake_independent_card_calls": len(fixture.cards), "built_cards": len(result.evidence_cards),
            "work_bound_route_calls": sum(r["scope"] == "work_bound" for r, _ in fixture.cards),
            "quote_options_per_work": [count for _, count in fixture.cards],
            "metadata_independently_verified_works": len(proof),
            "validator_accepted_cards": verified["metrics"]["validator_accepted_cards"],
            "fake_reviewer_calls": review_fixture.calls,
            "review_card_status": verified["review_card_results"][0]["status"],
            "gate_adopted_works": len(verified["metrics"]["gate_accepted_adopted_work_ids"]),
        }


def _matrix(models):
    for model in models:
        phase = "P2" if model == "luna" else "P3"
        conditions = ((case, strategy, k) for case in CASES for strategy in STRATEGIES for k in LIMITS)
        if phase == "P3":
            conditions = iter(QWEN_CONDITIONS)
        conditions = tuple(conditions)
        for repeat in (1, 2):
            for case, strategy, k in conditions:
                yield phase, model, case, strategy, k, repeat


def _cell(phase, model, case, strategy, k, repeat, proof):
    fingerprint_hash = proof["fingerprint"]
    physical = f"{phase.lower()}-{model}-{case}-{strategy.lower()}-r{repeat}-{fingerprint_hash[:16]}"
    return {
        "phase": phase, "model": model, "case_id": case, "strategy": strategy, "requested_K": k,
        "downstream_repeat": repeat, "nominal_cell_id": f"{phase.lower()}-{model}-{case}-{strategy.lower()}-k{k}-r{repeat}",
        "physical_run_id": physical, "input_fingerprint": fingerprint_hash, "selected_ids": proof["observed_works"],
        "actual_n": len(proof["observed_works"]), "raw_dir": str((OUT / physical / "raw").relative_to(ROOT)),
    }


async def prepare(models):
    pools, materials = inputs()
    key_proofs = {}
    rows = []
    for phase, model, case, strategy, k, repeat in _matrix(models):
        selected = pools[case][strategy]["ranked"][:k]
        key = phase, case, strategy, tuple(selected)
        if key not in key_proofs:
            key_proofs[key] = await verify(case, strategy, selected, model)
        rows.append(_cell(phase, model, case, strategy, k, repeat, key_proofs[key]))
    for case, strategies in pools.items():
        for strategy, pool in strategies.items():
            metadata_proof(case, strategy, len(pool["ranked"]))
    amount = {phase: {"nominal": len(values), "physical": len({r["physical_run_id"] for r in values})}
              for phase in ("P2", "P3") if (values := [r for r in rows if r["phase"] == phase])}
    for phase, count in amount.items():
        if count["nominal"] != {"P2": 48, "P3": 12}[phase]:
            raise ValueError("Frozen matrix disagrees with the taskbook")
    smoke = await offline_smoke()
    public = {
        **archive_manifest(), "max_model_attempts_per_run": MAX_MODEL_CALLS, "matrix_counts": amount,
        "executable_sha256": executable_hash(), "model_profiles": {model: _public_config(configuration(model)) for model in models},
        "cutoffs": {case: {strategy: {
            "last_eligible_date": row["last_day"], "reviewer_summary_input_date": row["summary_input_date"],
            "ranked_ids": row["ranked"],
        } for strategy, row in strategies.items()} for case, strategies in pools.items()},
        "offline_verification": list(key_proofs.values()), "formal_offline_smoke": smoke,
        "k_policy": "For each ranked list, only its first min(K, N) IDs may be discovered, independently verified or read.",
        "equivalence": "Same case, frozen strategy, model, repeat, complete model and execution fingerprint.",
    }
    _atomic_write_json(EXP / "frozen-manifest.json", public)
    log_path = EXP / "cells.jsonl"
    temp = log_path.with_suffix(".tmp")
    temp.write_text("".join(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows),
                    encoding="utf-8")
    temp.replace(log_path)
    print(json.dumps(amount, sort_keys=True))


def _record_card_drafts(researcher, raw):
    builder = researcher.evidence_builder
    original_build = builder.build
    drafts = []

    def build_and_record(draft, **kwargs):
        drafts.append(draft.model_dump(mode="json"))
        _atomic_write_json(raw / "card-drafts.json", drafts)
        return original_build(draft, **kwargs)

    builder.build = build_and_record
    return drafts


def _terminal_state(result, outcome, budget):
    """Provider and accounting faults take precedence over an evidence disposition."""
    codes = {failure.code.value for failure in result.execution_failures}
    if result.card_correction_failure:
        codes.add(result.card_correction_failure.code.value)
    provider_codes = {
        "model.config.credential_missing", "model.request.authentication_failed",
        "model.request.authorization_failed", "model.request.rate_limited",
        "model.request.server_error", "model.timeout", "model.transport",
    }
    technical = sorted(codes & provider_codes)
    if technical:
        return "provider_failure", ", ".join(technical)
    return archived_support()["downstream"].terminal_state(result, outcome)


async def run_cell(case, strategy, k, repeat, model, run_id):
    """Run one physical downstream replay under the caller's approved ledger."""
    from .ledger import RunBudget, phase

    guard = _model_call_budget.get()
    budget = getattr(guard, "__self__", None)
    if not isinstance(budget, RunBudget) or budget.config["max_calls"] != MAX_MODEL_CALLS:
        raise RuntimeError("Physical replay requires the registered experiment dispatch cap")
    phase_name = {"luna": "P2", "qwen": "P3"}[model]
    if (phase_name, model, case, strategy, k, repeat) not in set(_matrix((model,))):
        raise ValueError("Run is outside the preregistered frozen matrix")
    pools, _ = inputs()
    ids = pools[case][strategy]["ranked"][:k]
    if not ids:
        raise ValueError("An empty prefix does not dispatch the downstream model")
    actual = _cell(phase_name, model, case, strategy, k, repeat, await verify(case, strategy, ids, model))
    if actual["physical_run_id"] != run_id:
        raise ValueError("Effective replay input changed after registration")
    registered = [json.loads(line) for line in (EXP / "cells.jsonl").read_text().splitlines()]
    if actual not in registered:
        raise ValueError("Physical replay lacks an exact registered nominal cell")
    run_dir = OUT / run_id
    run_dir.mkdir(parents=True, mode=0o700)
    raw = run_dir / "raw"
    raw.mkdir()
    store = run_dir / "store"
    workflow, request, frozen, pool = _assemble(case, strategy, ids, store, model, trace=raw / "tools.jsonl.gz")
    _atomic_write_json(raw / "task-request.json", request.model_dump(mode="json"))
    _atomic_write_json(raw / "effective-config.json", _local_view_config(configuration(model)))
    researcher = workflow.services.task_researcher
    drafts = _record_card_drafts(researcher, raw)
    with phase("researcher"):
        result = await researcher.ainvoke(request)
    _atomic_write_json(raw / "research-result.json", result.model_dump(mode="json"))
    allowed = {work.work_id for work in frozen.works.values()}
    if any(row.work_id not in allowed for row in [*result.read_results, *result.evidence]):
        raise ValueError("Formal Researcher crossed the allowed material boundary")
    decision = await _adjudicate(workflow, request, result, store, pool, frozen, raw)
    _atomic_write_json(raw / "adjudication.json", decision)
    if _model_call_budget.get() is not guard:
        raise RuntimeError("Formal workflow changed the dispatch ledger")
    status, reason = _terminal_state(result, decision, budget)
    phases = Counter(str(row.get("status") or row.get("outcome") or "unreported")
                     for row in result.card_generation_audit)
    metrics = {
        **decision["metrics"], "researcher_status": result.status.value, "steps_used": result.steps_used,
        "discovery_observed": frozen.discovered, "actual_n": len(ids),
        "draft_cards": sum(len(row["cards"]) for row in drafts),
        "card_generation_audit_counts": dict(phases),
        "researcher_read_work_ids": sorted({read.work_id for read in result.read_results}),
        "researcher_read_segments": len(result.read_results),
    }
    return {"status": status, "stop_reason": reason, "metrics": metrics, "raw_dir": actual["raw_dir"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("prepare", "smoke"))
    parser.add_argument("--phase", choices=("P2", "P3"))
    args = parser.parse_args()
    if args.action == "smoke":
        print(json.dumps(asyncio.run(offline_smoke()), sort_keys=True))
    else:
        models = {"P2": ("luna",), "P3": ("qwen",), None: ("luna", "qwen")}[args.phase]
        asyncio.run(prepare(models))


if __name__ == "__main__":
    main()
