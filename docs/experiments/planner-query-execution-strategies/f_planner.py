"""F: generate full group sets and ranked alternative expressions in one call."""
import argparse
import json
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Annotated

from model_runtime import NEW, call, configure, load, plan, save
from pydantic import Field, StrictInt, model_validator
from novelty_agent_framework.schemas.domain import StrictModel
from novelty_agent_framework.schemas.search_routes import (
    ConceptGroup, Explanation, RouteDraft, RouteDraftSet,
)

Index = Annotated[StrictInt, Field(ge=0, le=2)]


class Alternative(StrictModel):
    keep: tuple[Index, Index]
    purpose: Explanation
    check: Explanation


class ContingentRoute(RouteDraft):
    concepts: tuple[ConceptGroup, ...] = Field(min_length=1, max_length=3)
    primary: tuple[Index, ...] = Field(min_length=1, max_length=3)
    alternatives: tuple[Alternative, ...] = Field(max_length=3)

    @model_validator(mode="after")
    def check_expressions(self):
        indices = set(range(len(self.concepts)))
        if len(self.primary) != len(indices) or set(self.primary) != indices:
            raise ValueError("The primary expression must contain all concept groups exactly once")
        if bool(self.alternatives) != (len(indices) == 3):
            raise ValueError("Provide alternatives only for three-group routes, with at least one pair")
        seen = set()
        for alt in self.alternatives:
            pair = frozenset(alt.keep)
            if len(pair) != 2 or not pair <= indices or pair in seen:
                raise ValueError("Alternative expressions must be distinct pairs of existing indices")
            seen.add(pair)
        return self


class ContingentPlan(RouteDraftSet):
    routes: tuple[ContingentRoute, ...] = Field(min_length=3, max_length=3)


ADDENDUM = """
Also preplan ranked alternatives for execution ONLY if an actual query returns zero hits.
Use zero-based indices into concepts within each route. Set primary to the list of
all group indices. The route's purpose and verify_on_read explain this primary
query and what must be checked in papers. When there are three groups, supply
one to three distinct two-group alternatives in the order you would try them.
For each give keep (two indices), purpose (why this particular pair can
retrieve useful prior art), and check (how to check the omitted group's feature
after retrieval). With one or two groups use alternatives: []. Never introduce new
query terms during fallback. Use short explanations and fit all three routes in
the response budget.
"""


def make_messages(case):
    base = plan.prompt("B", case)
    system, user = (m.content for m in base)
    schema = json.dumps(plan.contract(3).model_json_schema(), ensure_ascii=False)
    if user.count(schema) != 1:
        raise ValueError("The production planner user message has an unexpected format")
    user = user.replace(schema, json.dumps(ContingentPlan.model_json_schema(), ensure_ascii=False))
    return [{"role": "system", "content": system + "\n" + ADDENDUM.strip()},
            {"role": "user", "content": user}]


def normalize(raw, case):
    draft = ContingentPlan.model_validate_json(raw)
    task = plan.task_for(case)
    # bind enforces unique levels, cross-route distinctness and term language.
    draft.bind(task)
    if task.language == "en" and any(
        re.search(r"[\u3400-\u4dbf\u4e00-\u9fff]", text)
        for route in draft.routes for alt in route.alternatives for text in (alt.purpose, alt.check)
    ):
        raise ValueError("English tasks require English contingency purposes and checks")
    return [
        {"level": route.level, "groups": [list(g) for g in route.concepts], "purpose": route.purpose,
         "primary": sorted(route.primary), "checks": [route.verify_on_read],
         "alternatives": [dict(keep=sorted(a.keep), purpose=a.purpose, check=a.check)
                          for a in route.alternatives]}
        for route in draft.routes
    ]


def execute(job):
    model, case, rep, retry_auth = job
    path = NEW / "model-runs" / model / "F" / f"{case}-{rep}.json"
    previous = []
    if path.exists():
        prior = load(path)
        if not retry_auth or prior.get("response") is not None:
            return
        if "expired_secret_key" not in str(prior.get("error")):
            return
        previous = prior.pop("prior_auth_failures", []) + [prior]
    row = call(model, make_messages(case))
    row.update(case=case, replicate=rep, strategy="F", valid=False)
    if not row.get("error"):
        try:
            row["routes"] = normalize(row["raw_text"], case)
            row["valid"] = True
        except (ValueError, TypeError, KeyError) as exc:
            row["error"] = {"type": type(exc).__name__, "message": str(exc)}
    if previous:
        row["prior_auth_failures"] = previous
        row["retries"] = len(previous)
    save(path, row)
    print(model, case, rep, row["valid"], flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--env-file", type=Path)
    parser.add_argument("--model", choices=["luna", "qwen"], required=True)
    parser.add_argument("--retry-expired-key", action="store_true",
                        help="After credential renewal, archive and retry authentication failures only")
    args = parser.parse_args()
    configure(args.env_file)
    # Same within-model ordering of new jobs as B in the predecessor study.
    jobs = [(args.model, c, r, args.retry_expired_key) for c, a, r in plan.schedule() if a == "B"]
    with ThreadPoolExecutor(max_workers=2) as pool:
        list(pool.map(execute, jobs))
