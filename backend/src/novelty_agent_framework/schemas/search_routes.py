"""Model draft contract for the three semantic literature search routes."""

from __future__ import annotations

import re
from typing import Annotated, ClassVar, Literal

from pydantic import Field, StringConstraints, model_validator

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
    retrieval_policy: ClassVar[Literal["fb4"] | None] = None
    routes: tuple[RouteDraft, ...] = Field(min_length=3, max_length=3)

    def bind(self, task: ResearchTask) -> SearchPlan:
        by_level = {route.level: route for route in self.routes}
        if set(by_level) != set(INDEPENDENT_ROUTE_LEVELS):
            raise ValueError("Provide exactly one route per semantic level")
        keys = {
            frozenset(frozenset(_term_key(term) for term in group) for group in route.concepts)
            for route in self.routes
        }
        if len(keys) != len(self.routes):
            raise ValueError("Routes must use distinct expressions")
        if task.language == "en" and any(
            _HAN.search(text)
            for route in self.routes
            for text in (route.purpose, route.verify_on_read,
                         *(term for group in route.concepts for term in group))
        ):
            raise ValueError("English tasks require English terms, purpose and reading criteria")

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
        return SearchPlan(task_id=task.task_id, novelty_point_id=task.novelty_point_id,
                          concepts=concepts, strategies=strategies, retrieval_policy=self.retrieval_policy)


class FB4RouteDraft(RouteDraft):
    concepts: tuple[ConceptGroup, ...] = Field(min_length=1, max_length=3)

    @model_validator(mode="after")
    def check_unique_terms(self) -> FB4RouteDraft:
        # OR alternatives can overlap across AND operands. Removing a shared
        # term changes the query. Keep each group distinct and non-redundant.
        groups: list[set[str]] = []
        for group in self.concepts:
            keys = {_term_key(term) for term in group}
            if len(keys) != len(group):
                raise ValueError("Duplicate alternative within a concept group")
            if any(keys <= other or other <= keys for other in groups):
                raise ValueError("Duplicate or redundant concept group")
            groups.append(keys)
        return self


class FB4RouteDraftSet(RouteDraftSet):
    retrieval_policy = "fb4"
    routes: tuple[FB4RouteDraft, ...] = Field(min_length=3, max_length=3)


def _term_key(term: str) -> str:
    return " ".join(term.casefold().split())
