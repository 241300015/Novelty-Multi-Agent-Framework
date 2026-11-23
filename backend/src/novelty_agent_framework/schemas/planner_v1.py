"""Versioned, database-independent planning data. Collections freeze at admission."""
from __future__ import annotations

import json
import re
from typing import Annotated, Callable, Literal

from pydantic import AfterValidator, BaseModel, ConfigDict, Field, StrictBool, StringConstraints, model_validator

HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U000323af]")


def _nonblank(value: str) -> str:
    if not value.strip():
        raise ValueError("Expected a nonblank string")
    return value


Text = Annotated[str, StringConstraints(min_length=1), AfterValidator(_nonblank)]
Level = Literal["strict", "medium", "broad"]
LEVELS = ("strict", "medium", "broad")


class FrozenModel(BaseModel):
    model_config = ConfigDict(extra="forbid", frozen=True)


class ConceptDraft(FrozenModel):
    canonical_term: Text
    aliases: tuple[Text, ...]
    role: Text
    necessity: Literal["required", "optional"]


class ConceptDraftSet(FrozenModel):
    concepts: tuple[ConceptDraft, ...] = Field(min_length=1)


class FrozenConcept(ConceptDraft):
    id: str = Field(pattern=r"^C[1-9]\d*$")


class FrozenCatalog(FrozenModel):
    task_id: Text
    novelty_point_id: Text
    language: Literal["zh", "en"]
    ruleset_version: Text
    concepts: tuple[FrozenConcept, ...] = Field(min_length=1)

    @model_validator(mode="after")
    def check_catalog(self):
        if [c.id for c in self.concepts] != [f"C{i}" for i in range(1, len(self.concepts) + 1)]:
            raise ValueError("Catalog IDs must be consecutive")
        if not any(c.necessity == "required" for c in self.concepts):
            raise ValueError("Catalog needs a required concept")
        if self.language == "en" and any(HAN.search(term) for c in self.concepts
                                         for term in (c.canonical_term, *c.aliases)):
            raise ValueError("English catalog contains untranslated terms")
        return self


class ConceptRef(FrozenModel):
    concept_id: Text
    selected_aliases: tuple[Text, ...]


class ConceptGroup(FrozenModel):
    op: Literal["AND", "OR"]
    children: tuple[ConceptRef | ConceptGroup, ...] = Field(min_length=2)


class StrategyDraft(FrozenModel):
    level: Level
    root: ConceptRef | ConceptGroup


class StrategyDraftSet(FrozenModel):
    strategies: tuple[StrategyDraft, ...] = Field(min_length=3, max_length=3)


class AliasChoice(FrozenModel):
    concept_id: Text
    use_aliases: StrictBool


class ChoiceGroup(FrozenModel):
    op: Literal["AND", "OR"]
    children: tuple[AliasChoice | ChoiceGroup, ...] = Field(min_length=2)


class StrategyChoice(FrozenModel):
    level: Level
    root: AliasChoice | ChoiceGroup


class StrategyChoices(FrozenModel):
    """Model decisions before binding each occurrence to its catalog terms."""

    strategies: tuple[StrategyChoice, ...] = Field(min_length=3, max_length=3)

    def reserve_aliases(self, concept_ids) -> StrategyChoices:
        selected = set(concept_ids)

        def update(node, enabled):
            if isinstance(node, AliasChoice):
                if node.concept_id in selected:
                    return node.model_copy(update={"use_aliases": enabled})
                return node
            return ChoiceGroup(op=node.op, children=tuple(update(c, enabled) for c in node.children))

        return StrategyChoices(strategies=tuple(
            s if s.level == "strict" else StrategyChoice(level=s.level, root=update(s.root, s.level == "broad"))
            for s in self.strategies
        ))

    def bind(self, catalog: FrozenCatalog) -> StrategyDraftSet:
        aliases = {c.id: c.aliases for c in catalog.concepts}

        def bind_node(node):
            if isinstance(node, AliasChoice):
                # Unknown IDs remain visible to the existing path-aware validator.
                selected = aliases.get(node.concept_id, ()) if node.use_aliases else ()
                return ConceptRef(concept_id=node.concept_id, selected_aliases=selected)
            return ConceptGroup(op=node.op, children=tuple(bind_node(c) for c in node.children))

        return StrategyDraftSet(strategies=tuple(
            StrategyDraft(level=s.level, root=bind_node(s.root)) for s in self.strategies
        ))


class Term(FrozenModel):
    term: Text


class TermGroup(FrozenModel):
    op: Literal["AND", "OR"]
    children: tuple[Term | TermGroup, ...] = Field(min_length=2)


Expression = Term | TermGroup


def render_expression(node: Expression, render_term: Callable[[str], str] | None = None) -> str:
    if isinstance(node, Term):
        return render_term(node.term) if render_term else json.dumps(node.term, ensure_ascii=False)
    return "(" + f" {node.op} ".join(render_expression(c, render_term) for c in node.children) + ")"


class CompiledStrategy(FrozenModel):
    strategy_id: Text
    level: Level
    expression: Expression


class SearchPlanV1(FrozenModel):
    schema_version: Literal["planner.search-plan.v1"]
    catalog: FrozenCatalog
    strategies: tuple[CompiledStrategy, ...] = Field(min_length=3, max_length=3)

    @model_validator(mode="after")
    def check_strategies(self):
        if tuple(s.level for s in self.strategies) != LEVELS:
            raise ValueError("Expected strict, medium and broad in order")
        if tuple(s.strategy_id for s in self.strategies) != ("S1", "S2", "S3"):
            raise ValueError("Expected S1, S2, S3")
        allowed = {t for c in self.catalog.concepts for t in (c.canonical_term, *c.aliases)}
        def validate_terms(node):
            if isinstance(node, Term):
                if node.term not in allowed:
                    raise ValueError("Expression term outside frozen catalog")
            else:
                for child in node.children:
                    validate_terms(child)
        for strategy in self.strategies:
            validate_terms(strategy.expression)
        return self

    @property
    def task_id(self):
        return self.catalog.task_id

    @property
    def novelty_point_id(self):
        return self.catalog.novelty_point_id
