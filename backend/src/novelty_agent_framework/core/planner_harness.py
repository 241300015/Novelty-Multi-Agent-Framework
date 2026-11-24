"""Prepare a literature task and orchestrate the configured search strategy."""
from __future__ import annotations

import asyncio
import json
from copy import deepcopy
from pathlib import Path

from pydantic import ValidationError
from backend.env import ModelClientError
from backend.env.model_client import ModelCallBudgetExceeded
from ..schemas.domain import INITIAL_LITERATURE_DESCRIPTION
from ..schemas.planner_v1 import (AliasChoice, ChoiceGroup, FrozenCatalog, FrozenConcept,
                                  SearchPlanV1, StrategyChoice, StrategyChoices)
from .planner_validation import (HAN, AliasReserveIssue, PlannerIssue, VerificationLimit, validate_concepts,
                                strategy_repair_feedback, validate_gradient, validate_strategy_set)
from .runtime_artifacts import current_runtime_artifacts


def load_rules(path=None):
    path = Path(path) if path else Path(__file__).parents[1] / "config" / "planner-v1.json"
    rules = json.loads(path.read_text(encoding="utf-8"))
    if (not rules["version"] or not rules["role"] or
            set(rules["necessity"]) != {"required", "optional"} or
            set(rules["levels"]) != {"strict", "medium", "broad"} or
            set(rules["operators"]) != {"AND", "OR"}):
        raise ValueError("Invalid Planner rule definitions")
    defaults = {"max_tree_depth": 16, "max_tree_nodes": 128, "max_solver_steps": 250000}
    limits = {**defaults, **rules.get("limits", {})}
    if set(limits) != set(defaults) or any(type(v) is not int or v < 1 for v in limits.values()):
        raise ValueError("Invalid Planner verification limits")
    rules["limits"] = limits
    reserve = rules.setdefault("broad_alias_reserve", 1)
    if type(reserve) is not int or reserve < 0:
        raise ValueError("broad_alias_reserve must be a nonnegative integer")
    return rules


def _follow_up_facts(context):
    """Keep search outcomes and the assigned gap, omitting internal coordination handles."""
    def records(value):
        return [row for row in value if isinstance(row, dict)] if isinstance(value, list) else []

    def select(record, *strings, counts=(), lists=()):
        if not isinstance(record, dict):
            return {}
        selected = {key: record[key] for key in strings if isinstance(record.get(key), str)}
        for key in counts:
            value = record.get(key)
            if type(value) is int and value >= 0:
                selected[key] = value
        for key in lists:
            value = record.get(key)
            if isinstance(value, list):
                selected[key] = [item for item in value if isinstance(item, str)]
        return selected

    decision = select(context.get("decision"), "action", "reason", "review_reason",
                      lists=("trigger_codes", "missing_feature_ids", "missing_aspects", "suggested_focus"))
    attempts = []
    for attempt in records(context.get("previous_attempts")):
        previous = select(attempt, "task_type", "language", "description", "status",
                          counts=("attempt", "produced_card_count"), lists=("failure_codes",))
        previous["searches"] = [select(search, "source_id", "query", "status", counts=("candidate_count",))
                                for search in records(attempt.get("searches"))]
        attempts.append(previous)
    return {**select(context, "legacy_raw_context"), "decision": decision, "previous_attempts": attempts,
            "count_gaps": [select(gap, counts=("required_card_count", "valid_card_count"))
                           for gap in records(context.get("count_gaps"))]}


def _han_text_slots(node):
    """Locate prose in the copied supplement facts for the same translation call as the claim."""
    for key, value in (node.items() if isinstance(node, dict) else enumerate(node)):
        if isinstance(value, (list, dict)):
            yield from _han_text_slots(value)
        elif isinstance(value, str) and HAN.search(value):
            yield node, key


def _strategy_recovery_candidates(choices, catalog):
    """Relax a flat strict conjunction using its existing optional terms and aliases."""
    submitted = {strategy.level: strategy.root for strategy in choices.strategies}
    if set(submitted) != {"strict", "medium", "broad"}:
        return
    strict = submitted["strict"]
    leaves = (strict,) if isinstance(strict, AliasChoice) else strict.children
    if (isinstance(strict, ChoiceGroup) and strict.op != "AND"
            or not all(isinstance(leaf, AliasChoice) for leaf in leaves)):
        return

    concepts = {concept.id: concept for concept in catalog.concepts}
    required = {concept.id for concept in catalog.concepts if concept.necessity == "required"}
    ids = {leaf.concept_id for leaf in leaves}
    if not required <= ids <= concepts.keys() or len(ids) != len(leaves):
        return

    def root(items):
        return items[0] if len(items) == 1 else ChoiceGroup(op="AND", children=items)

    def term_key(term):
        return " ".join(term.casefold().split())

    alias_indices = [
        i for i, leaf in enumerate(leaves)
        if not leaf.use_aliases and any(
            term_key(alias) != term_key(concepts[leaf.concept_id].canonical_term)
            for alias in concepts[leaf.concept_id].aliases
        )
    ]
    enabled_leaves = tuple(
        leaf.model_copy(update={"use_aliases": True}) if i in alias_indices else leaf
        for i, leaf in enumerate(leaves)
    )
    broad = root(tuple(leaf for leaf in enabled_leaves if leaf.concept_id in required))
    medium_roots = [submitted["medium"]]
    medium_roots.extend(root(leaves[:i] + leaves[i + 1:]) for i, leaf in enumerate(leaves)
                        if leaf.concept_id not in required)
    medium_roots.extend(
        root(leaves[:i] + (enabled_leaves[i],) + leaves[i + 1:]) for i in alias_indices
    )

    for broad_root in (submitted["broad"], broad):
        for medium in medium_roots:
            if medium in (strict, broad_root):
                continue
            yield StrategyChoices(strategies=(
                StrategyChoice(level="strict", root=strict),
                StrategyChoice(level="medium", root=medium),
                StrategyChoice(level="broad", root=broad_root),
            ))


class PlannerHarness:
    def __init__(self, agent, point, task, *, asynchronous):
        self.agent, self.point, self.task = agent, point, task
        self.asynchronous = asynchronous
        self.rules = deepcopy(agent.planning_rules)
        self.calls = 0
        self.history = []
        self.runtime = current_runtime_artifacts()

    def record(self, stage, step, value):
        if self.runtime:
            self.runtime.record_planner_event({
                "point_id": self.point.point_id, "task_id": self.task.task_id,
                "task_attempt": self.task.attempt, "attempt": self.calls, "stage": stage,
                "strategy_mode": self.agent.strategy_mode, "step": step, "payload": value,
                **({"ruleset_version": self.rules["version"]} if self.rules else {})})

    def stop(self, stage, reason, message, code=None):
        from ..agents.search_planner import SearchPlannerExhaustedError
        from ..schemas.failures import FailureCode
        error = SearchPlannerExhaustedError(
            novelty_point_id=self.point.point_id, task_id=self.task.task_id, attempts=self.calls,
            last_error=message, failure_category=stage, terminal_reason=reason,
            code=code or FailureCode.PLANNER_COMPILE_INVALID, history=self.history)
        self.record(stage, "planning_terminated", error.audit)
        raise error

    async def generate(self, stage, payload, accept, reserve, *, recover=None):
        from ..agents.search_planner import _DraftOutputError, _TRANSIENT_MODEL_CODES, _transport_retry_delay
        from ..schemas.failures import FailureCode
        from .failure_classification import model_failure_code

        request = payload.copy()
        transport_retries = 0
        while self.calls + reserve < self.agent.max_attempts:
            self.calls += 1
            output = None
            try:
                method = getattr(self.agent, ("a" if self.asynchronous else "") + stage)
                output = await method(request) if self.asynchronous else method(request)
                try:
                    return accept(output)
                except AliasReserveIssue as exc:
                    if recover and self.calls + reserve >= self.agent.max_attempts:
                        raise
                    self.history.append({"stage": stage, "attempt": self.calls, "issues": [exc.issue]})
                    self.record(stage, "candidate_rejected", {"previous_output": output, "issues": [exc.issue]})
                    decision = {
                        "novelty_point": payload["novelty_point"], "task": payload["task"],
                        "candidates": [c for c in payload["catalog"]["concepts"] if c["id"] in exc.eligible_ids],
                        "count": exc.count,
                    }
                    ids = await self.generate("select_reserved_aliases", decision, exc.validate_selection, reserve)
                    output = output.reserve_aliases(ids)
                    self.record(stage, "alias_reserve_applied",
                                {"concept_ids": ids, "candidate": output.model_dump(mode="json")})
                    return accept(output)
            except (ModelClientError, TimeoutError, ModelCallBudgetExceeded) as exc:
                code = model_failure_code(exc)
                delay = _transport_retry_delay(exc)
                if code not in _TRANSIENT_MODEL_CODES or transport_retries or delay > 30:
                    self.stop(stage, "transport_failure", str(exc), code)
                transport_retries += 1
                self.record(stage, "retry_request", {"code": code.value})
                await asyncio.sleep(delay)
                continue
            except _DraftOutputError as exc:
                if exc.code == FailureCode.MODEL_OUTPUT_TRUNCATED:
                    self.stop(stage, "truncated", str(exc), exc.code)
                output = exc.output
                issues = exc.issues if exc.code == FailureCode.MODEL_SCHEMA_INVALID else [
                    {"code": exc.code.value, "path": "", "message": "Return one valid JSON object"}]
            except ValidationError as exc:
                issues = [{"code": e["type"], "path": "/" + "/".join(
                    str(k).replace("~", "~0").replace("/", "~1") for k in e["loc"]),
                    "message": e["msg"]} for e in exc.errors(include_input=False)][:12]
            except PlannerIssue as exc:
                issues = [exc.issue]
            except VerificationLimit as exc:
                self.stop(stage, "verification_budget", str(exc))
            previous = output.model_dump(mode="json") if hasattr(output, "model_dump") else output
            if self.task.language == "en" and stage != "translate_inputs":
                if HAN.search(json.dumps(previous, ensure_ascii=False)):
                    previous = "[Previous candidate contained untranslated text]"
                issues = json.loads(HAN.sub("_", json.dumps(issues, ensure_ascii=False)))
            repair = {"previous_output": previous, "issues": issues}
            if stage == "generate_strategies" and isinstance(output, StrategyChoices):
                repair.update(strategy_repair_feedback(output, payload["required_ids"], payload["rules"]["limits"]))
            self.history.append({"stage": stage, "attempt": self.calls, "issues": issues})
            self.record(stage, "candidate_rejected", {**repair, "previous_output": output})
            request = {**payload, "repair": repair}
            if recover and self.calls + reserve >= self.agent.max_attempts:
                recovered = recover(output, issues)
                if recovered is not None:
                    return recovered
        self.stop(stage, "attempt_limit", str(self.history[-1:] or "Insufficient planning budget"))

    async def prepare(self, *, reserve=2, follow_up=None):
        p, t = self.point, self.task
        if t.language not in ("zh", "en") or t.novelty_point_id != p.point_id:
            raise ValueError("Invalid planning language or task binding")
        claim, features, description = p.claim, list(p.technical_features), t.description
        # Older initial tasks repeated their routing language in a canned instruction.
        if description.strip() in {INITIAL_LITERATURE_DESCRIPTION,
                                   "针对该查新点执行英文文献检索。", "针对该查新点执行中文文献检索。",
                                   "Search the English-language literature for this novelty point."}:
            description = ""
        if t.language == "en":
            source = {"claim": claim, "description": description}
            source.update({f"feature_{i}": v for i, v in enumerate(features)})
            slots = list(_han_text_slots(follow_up or {}))
            for i, (node, key) in enumerate(slots):
                source[f"follow_up_{i}"] = node[key]
            english = {"claim": p.claim_en or (claim if not HAN.search(claim) else ""), "description": description}
            # An incomplete list has no reliable positional alignment. Translate from source.
            if not features or len(features) == len(p.technical_features_en):
                english.update({f"feature_{i}": v for i, v in enumerate(p.technical_features_en)})
            for key, value in source.items():
                if not english.get(key) and not HAN.search(value):
                    english[key] = value
            missing = {k: v for k, v in source.items() if v.strip() and (
                not english.get(k, "").strip() or HAN.search(english[k]))}
            for key, value in english.items():
                if HAN.search(value) and key not in missing:
                    missing[key] = value
            if missing:
                def accept(data):
                    values = data.get("translations") if isinstance(data, dict) else None
                    if not isinstance(data, dict) or set(data) != {"translations"} or not isinstance(values, dict) or set(values) != set(missing) or any(
                        not isinstance(v, str) or not v.strip() or HAN.search(v) for v in values.values()
                    ):
                        raise PlannerIssue("incomplete_translation", "/translations", "Translate each keyed item to English")
                    return values
                self.record("language_preparation", "translation_fields", missing)
                english.update(await self.generate("translate_inputs", {"fields": missing}, accept, reserve))
            claim, description = english["claim"], english["description"]
            features = [english[k] for k in sorted((k for k in english if k.startswith("feature_")),
                                                   key=lambda k: int(k.split("_")[1]))]
            for i, (node, key) in enumerate(slots):
                node[key] = english[f"follow_up_{i}"]
        snapshot = {"novelty_point": {"claim": claim, "technical_features": features},
                    "task": {"language": t.language, "description": description, "task_type": t.task_type}}
        if follow_up is not None:
            snapshot["follow_up"] = follow_up
        self.record("language_preparation", "prepared_input", snapshot)
        return snapshot

    async def run_routes(self):
        follow_up = None
        if self.task.task_type != "literature_search":
            follow_up = _follow_up_facts(self.task.supplement_context or {})
        snapshot = await self.prepare(reserve=1, follow_up=follow_up)

        def compile_candidate(draft):
            return draft.bind(task_id=self.task.task_id, novelty_point_id=self.point.point_id,
                              language=self.task.language)

        plan = await self.generate("generate_routes", snapshot, compile_candidate, 0)
        self.record("generate_routes", "compiled_plan", plan.model_dump(mode="json"))
        return plan

    async def run(self):
        from ..agents.search_plan_compiler import compile_strategies
        from ..schemas.planner_v1 import ConceptDraftSet
        snapshot = await self.prepare()
        rules = self.rules
        def freeze(raw):
            draft = ConceptDraftSet.model_validate(raw)
            validate_concepts(draft, rules, self.task.language)
            limits = self.agent.semantic_limits
            if limits and (len(draft.concepts) > limits.max_concepts or any(
                    len(c.aliases) > limits.max_alias_per_concept for c in draft.concepts)):
                raise PlannerIssue("catalog_limit", "/concepts", "Respect the configured catalog limits")
            return FrozenCatalog(task_id=self.task.task_id, novelty_point_id=self.point.point_id,
                language=self.task.language, ruleset_version=rules["version"],
                concepts=tuple(FrozenConcept(id=f"C{i}", **c.model_dump()) for i,c in enumerate(draft.concepts, 1)))
        concept_rules = {k: rules[k] for k in ("version", "role", "necessity")}
        if self.agent.semantic_limits:
            concept_rules.update(max_concepts=self.agent.semantic_limits.max_concepts,
                                 max_aliases=self.agent.semantic_limits.max_alias_per_concept)
        concept_input = {**snapshot, "rules": concept_rules}
        if snapshot["task"]["description"]:
            concept_input["scope"] = snapshot["task"]["description"]
        catalog = await self.generate("generate_concepts", concept_input, freeze, 1)
        self.record("generate_concepts", "frozen_catalog", catalog.model_dump(mode="json"))
        if len(catalog.concepts) == 1:
            self.stop("generate_strategies", "insufficient_catalog",
                      "One concept has at most two distinct searches with aliases off or on")
        def compile_candidate(raw):
            draft = raw.bind(catalog)
            limits = rules["limits"]
            validate_strategy_set(draft, catalog, max_depth=limits["max_tree_depth"],
                                  max_nodes=limits["max_tree_nodes"])
            compiled = compile_strategies(draft, catalog)
            witnesses = validate_gradient(compiled, draft, catalog=catalog, max_steps=limits["max_solver_steps"],
                                          broad_alias_reserve=rules["broad_alias_reserve"])
            self.record("generate_strategies", "gradient_witnesses", witnesses)
            self.record("generate_strategies", "accepted_skeleton", draft.model_dump(mode="json"))
            return SearchPlanV1(schema_version="planner.search-plan.v1", catalog=catalog, strategies=compiled)
        def recover(choices, issues):
            if not isinstance(choices, StrategyChoices):
                return None
            broad_paths = {f"/strategies/{i}/root" for i, strategy in enumerate(choices.strategies)
                           if strategy.level == "broad"}
            if not any(issue["code"] == "mixed_role_or" or (
                    issue["code"] == "equivalent" and issue["path"] in broad_paths) for issue in issues):
                return None
            for candidate in _strategy_recovery_candidates(choices, catalog):
                try:
                    plan = compile_candidate(candidate)
                except PlannerIssue:
                    continue
                except VerificationLimit:
                    break
                self.record("generate_strategies", "strategy_recovered", {"issues": issues})
                return plan
            return None

        request = {**snapshot, "catalog": catalog.model_dump(mode="json"),
                   "required_ids": [c.id for c in catalog.concepts if c.necessity == "required"],
                   "optional_ids": [c.id for c in catalog.concepts if c.necessity == "optional"],
                   "rules": {k: rules[k] for k in ("version", "levels", "operators", "limits")}}
        plan = await self.generate("generate_strategies", request, compile_candidate, 0, recover=recover)
        self.record("generate_strategies", "compiled_plan", plan.model_dump(mode="json"))
        return plan
