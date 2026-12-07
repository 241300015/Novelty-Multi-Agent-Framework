"""Apply the archived FB4 policy inside one isolated cross-domain experiment worker."""
from __future__ import annotations

import argparse
from collections import defaultdict
from contextlib import contextmanager
from dataclasses import replace
import hashlib
from itertools import zip_longest
import json
import os
from pathlib import Path
from unittest.mock import patch

from pydantic import Field

from backend.env import PromptLibrary
from novelty_agent_framework.agents import independent_search_planner
from novelty_agent_framework.schemas.domain import INDEPENDENT_ROUTE_LEVELS
from novelty_agent_framework.schemas.search_routes import ConceptGroup, RouteDraft, RouteDraftSet
from novelty_agent_framework.tools.database_search import structured_retrieval as retrieval
from scripts.cross_domain import run_unit, schedule

if __package__:
    from . import budget_worker
else:
    import budget_worker


POLICY = "FB4"
REFERENCE = "06ddbc417"
PROMPT_NAME = "search_planner/routes"
ORIGINAL_RULE = "Use one or two concept groups per route. Groups are joined by AND."
FB4_RULE = (
    "Use one to three concept groups per route. Groups are joined by AND. "
    "If there are three, order the two that make a useful broader query first, then add an "
    "optional third group for focused retrieval. The third group is queried only after the "
    "first two return hits."
)
PROMPTS = Path(independent_search_planner.__file__).parents[1] / "prompts"
REGISTRY = schedule.DOCS / "strategy-adjustments.jsonl"


class FB4RouteDraft(RouteDraft):
    concepts: tuple[ConceptGroup, ...] = Field(min_length=1, max_length=3)


class FB4RouteDraftSet(RouteDraftSet):
    routes: tuple[FB4RouteDraft, ...] = Field(min_length=3, max_length=3)


def render_prompt(render, library, name, **variables):
    prompt = render(library, name, **variables)
    if name != PROMPT_NAME:
        return prompt
    if prompt.system.count(ORIGINAL_RULE) != 1:
        raise ValueError("Pinned Planner concept-group rule changed before the FB4 override")
    return replace(prompt, system=prompt.system.replace(ORIGINAL_RULE, FB4_RULE, 1))


def binding():
    """Record the effective prompt, schema and executable independently of native source hashes."""
    rendered = render_prompt(PromptLibrary.render, PromptLibrary(PROMPTS), PROMPT_NAME,
                             payload="{payload}", schema="{schema}")
    prompt = hashlib.sha256(f"{rendered.system}\n{rendered.user}".encode()).hexdigest()
    schema = hashlib.sha256(json.dumps(
        FB4RouteDraftSet.model_json_schema(), sort_keys=True, separators=(",", ":"),
    ).encode()).hexdigest()
    return {
        "planner_policy": POLICY,
        "planner_policy_reference": REFERENCE,
        "planner_policy_worker_sha256": run_unit.sha256_file(Path(__file__)),
        "planner_policy_prompt_sha256": prompt,
        "planner_policy_schema_sha256": schema,
    }


def ranked_candidates(pending, limit):
    """Use the archived FB4 ordering and the native candidate identity at the active K."""
    groups = defaultdict(list)
    for item in pending:
        groups[item.variant.base_strategy_id].extend(item.hits)
    candidates = {}
    for group in zip_longest(*groups.values()):
        for hit in group:
            if hit is not None:
                candidates.setdefault(retrieval._candidate_key(hit), hit)
                if len(candidates) >= limit:
                    return candidates
    return candidates


def route_queries(chain):
    for base in sorted(chain, key=lambda variant: INDEPENDENT_ROUTE_LEVELS.index(variant.level)):
        groups = base.expression.split(" AND ")
        if base.variant_id != base.base_strategy_id or not 1 <= len(groups) <= 3:
            raise ValueError("FB4 expects a native independent-route base with one to three groups")
        if len(groups) == 3:
            wide = replace(base, variant_id=base.base_strategy_id + "-fb4-pair",
                           expression=" AND ".join(groups[:2]), drop_reason="fb4_first_two_groups")
            yield wide, base
        else:
            yield base, None


async def fb4_search(native, tool, chain, request):
    if tool.source_id != "arxiv" or not request.search_plan.is_independent_routes:
        return await native(tool, chain, request)

    pending, failed, warnings = [], [], []
    requests_used = 0
    blocked = None
    runtime = retrieval.current_runtime_artifacts()

    def record(variant, stage, reason, **data):
        if runtime is not None:
            runtime.record_retrieval_event({
                "phase": "fb4_decision", "policy": POLICY,
                "source_id": tool.source_id, "task_id": request.research_task.task_id,
                "route": variant.level, "variant_id": variant.variant_id, "stage": stage,
                "reason": reason, "request_count": requests_used, **data,
            })

    async def run_query(variant, stage):
        nonlocal blocked, requests_used
        if requests_used >= tool.max_provider_requests and blocked is None:
            blocked = "retrieval_incomplete_budget"
            warnings.append(blocked)
        if blocked is not None:
            record(variant, stage, "skipped", blocking_reason=blocked)
            return None
        # The pinned arXiv compiler emits exactly one query for one native variant.
        # Treat a compile failure separately from a successful empty response.
        compiled = tool._compile_variant(variant, request.search_plan)
        if not compiled:
            warnings.append(f"FB4 {variant.variant_id} failed to compile; skipped")
            record(variant, stage, "compile_failed")
            return None
        if len(compiled) != 1:
            raise ValueError("FB4 arXiv request accounting requires exactly one query per variant")

        requests_used += 1
        returned, errors, _, notes = await native(tool, [variant], request)
        pending.extend(returned)
        failed.extend(errors)
        warnings.extend(notes)
        hit_count = sum(len(item.hits) for item in returned)
        if errors:
            status = errors[0].status.value
            reason = errors[0].parameters.get("not_run_reason")
            if status.casefold() == "failed":
                blocked = "provider_failed"
            elif reason == "retrieval_incomplete_budget":
                blocked = reason
                requests_used -= 1
            record(variant, stage, "provider_error", provider_status=status,
                   provider_reason=reason)
            return None
        if not returned:
            record(variant, stage, "no_success_receipt")
            return None
        record(variant, stage, "positive" if hit_count else "empty", hits=hit_count)
        return hit_count

    for primary, strict in route_queries(chain):
        hits = await run_query(primary, "pair" if strict else "full")
        if strict is not None:
            if hits:
                record(strict, "deepening", "positive_pair", pair_hits=hits)
                await run_query(strict, "deepening")
            else:
                record(strict, "deepening", "pair_has_no_positive_receipt",
                       pair_hits=hits, blocking_reason=blocked)

    return pending, failed, ranked_candidates(pending, tool.candidate_limit), warnings


@contextmanager
def isolated_policy(spec, control):
    prompt_render = PromptLibrary.render
    native_search = retrieval.StructuredSourceRetrievalTool._search
    startup = run_unit.prepare_startup
    write_json = run_unit.write_json
    root = run_unit.resolve_path(spec["run_private_root"])

    def render(library, name, **variables):
        return render_prompt(prompt_render, library, name, **variables)

    async def search(tool, chain, request):
        return await fb4_search(native_search, tool, chain, request)

    def snapshot(*args, **kwargs):
        kwargs["runtime_controls"] = {**kwargs["runtime_controls"], **control}
        return startup(*args, **kwargs)

    def write(path, value):
        if path == root / "terminal.json":
            value.update(control)
            write_json(root / "strategy-condition.json", {"run_id": spec["run_id"], **control})
        write_json(path, value)

    with (
        patch.object(PromptLibrary, "render", render),
        patch.object(independent_search_planner, "RouteDraftSet", FB4RouteDraftSet),
        patch.object(retrieval.StructuredSourceRetrievalTool, "_search", search),
        patch.object(run_unit, "prepare_startup", snapshot),
        patch.object(run_unit, "write_json", write),
    ):
        yield


def execute(assignment):
    spec = run_unit.read_json(assignment)
    run_unit.validate_spec(spec)
    control = binding()
    registered = [json.loads(line) for line in REGISTRY.read_text(encoding="utf-8").splitlines()]
    if spec not in registered or any(spec.get(key) != val for key, val in control.items()):
        raise ValueError("FB4 run does not match its immutable policy amendment")
    with isolated_policy(spec, control):
        return budget_worker.execute(assignment)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--assignment", type=Path, required=True)
    args = parser.parse_args()
    os.umask(0o077)
    row = execute(args.assignment)
    print(json.dumps({key: row.get(key) for key in ("run_id", "status", "stop_reason", "planner_policy")}))
    if row["status"] != "completed":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
