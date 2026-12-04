"""Model draft contract for the three semantic literature search routes."""

from __future__ import annotations

import re
from typing import Annotated, Literal

from pydantic import ConfigDict, Field, StringConstraints, model_validator

from .domain import (
    INDEPENDENT_ROUTE_LEVELS,
    ResearchTask,
    SearchConcept,
    SearchPlan,
    SearchStrategy,
    StrictModel,
)

_HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
Term = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=120)]
ConceptGroup = Annotated[tuple[Term, ...], Field(min_length=1, max_length=3)]
Explanation = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=1000)]
RouteLevel = Literal["direct_precedent", "similar_mechanism", "similar_effect"]


class RouteDraft(StrictModel):
    level: RouteLevel
    purpose: Explanation
    verify_on_read: Explanation
    concepts: tuple[ConceptGroup, ...] = Field(min_length=1, max_length=2)

    @model_validator(mode="after")
    def check_unique_terms(self) -> RouteDraft:
        terms = [_term_key(term) for group in self.concepts for term in group]
        if len(terms) != len(set(terms)):
            raise ValueError("A route must use each distinct search term only once")
        return self


class RouteDraftSet(StrictModel):
    routes: tuple[RouteDraft, ...] = Field(min_length=3, max_length=3)

    def _parts(self) -> tuple[list[SearchConcept], list[SearchStrategy]]:
        by_level = {route.level: route for route in self.routes}
        if len(by_level) != len(self.routes) or set(by_level) != set(INDEPENDENT_ROUTE_LEVELS):
            raise ValueError("Provide exactly one route per semantic level")
        keys = {
            frozenset(frozenset(_term_key(term) for term in group) for group in route.concepts)
            for route in self.routes
        }
        if len(keys) != len(self.routes):
            raise ValueError("Routes must use distinct expressions")
        # Recheck the policy boundary even for nested model instances supplied
        # directly by Python callers, which Pydantic may already consider valid.
        limit = 3 if isinstance(self, FB4RouteDraftSet) else 2
        if any(not 1 <= len(r.concepts) <= limit for r in self.routes):
            raise ValueError(f"Each route requires between one and {limit} concept groups")

        concepts: list[SearchConcept] = []
        strategies: list[SearchStrategy] = []
        for index, level in enumerate(INDEPENDENT_ROUTE_LEVELS, start=1):
            route = by_level[level]
            group_ids = []
            for group in route.concepts:
                concept_id = f"C{len(concepts) + 1}"
                terms = [" ".join(term.split()) for term in group]
                group_ids.append(concept_id)
                concepts.append(SearchConcept(concept_id=concept_id, name=terms[0], terms=terms))
            strategies.append(SearchStrategy(
                strategy_id=f"S{index}",
                level=level,
                expression=" AND ".join(group_ids),
                description=route.purpose,
                verify_on_read=route.verify_on_read,
                use_exclude=False,
            ))
        return concepts, strategies

    def bind(self, task: ResearchTask) -> SearchPlan:
        concepts, strategies = self._parts()
        if task.language == "en" and any(
            _HAN.search(text)
            for route in self.routes
            for text in (route.purpose, route.verify_on_read,
                         *(term for group in route.concepts for term in group))
        ):
            raise ValueError("English tasks require English terms, purpose and reading criteria")
        return SearchPlan(task_id=task.task_id, novelty_point_id=task.novelty_point_id,
                          concepts=concepts, strategies=strategies,
                          route_policy="fb4" if any(len(r.concepts) == 3 for r in self.routes) else None)


class FB4RouteDraft(RouteDraft):
    concepts: tuple[ConceptGroup, ...] = Field(min_length=1, max_length=3)


class FB4RouteDraftSet(RouteDraftSet):
    # Keep the published response name. The nested schema and frozen prompt
    # digest distinguish the standard three-group contract from the legacy one.
    model_config = ConfigDict(title="RouteDraftSet")
    routes: tuple[FB4RouteDraft, ...] = Field(min_length=3, max_length=3)


def validate_fb4_plan(plan: SearchPlan) -> dict[str, tuple[str, ...]]:
    """Accept only the canonical binding, including order, limits and ownership."""
    if len(plan.strategies) != 3 or len(plan.concepts) > 9:
        raise ValueError("FB4 requires three independent routes with at most three groups each")
    groups = {s.strategy_id: tuple(s.expression.split(" AND ")) for s in plan.strategies}
    terms = {c.concept_id: c.terms for c in plan.concepts}
    if (plan.route_policy != "fb4" or plan.protected_concept_ids
            or not any(len(ids) == 3 for ids in groups.values())):
        raise ValueError("FB4 requires an independent plan with at least one three-group route")
    try:
        routes = [
            {"level": s.level, "purpose": s.description, "verify_on_read": s.verify_on_read,
             "concepts": [terms[c] for c in groups[s.strategy_id]]}
            for s in plan.strategies
        ]
    except KeyError as exc:
        raise ValueError("FB4 references an unknown concept") from exc
    if FB4RouteDraftSet.model_validate({"routes": routes})._parts() != (plan.concepts, plan.strategies):
        raise ValueError("FB4 requires the complete ordered binding of three independent routes")
    return groups


def _term_key(term: str) -> str:
    return " ".join(term.casefold().split())
