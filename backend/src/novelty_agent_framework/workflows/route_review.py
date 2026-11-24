"""Bind discovery routes to evidence-bearing works at the research task boundary."""
from collections import defaultdict
from collections.abc import Sequence

from ..schemas.domain import EvidenceCard
from ..schemas.planner_v1 import SearchPlanRoutes
from ..schemas.research import CardRouteOrigin, TaskResearchRequest, TaskResearchResult
from ..schemas.route_provenance import work_route_hits


def card_route_origins(
    request: TaskResearchRequest, result: TaskResearchResult
) -> dict[str, list[CardRouteOrigin]]:
    plan = request.search_plan
    task = request.research_task
    if not isinstance(plan, SearchPlanRoutes) or not result.belongs_to(request):
        return {}

    questions = {route.strategy_id: route.verify_on_read for route in plan.strategies}
    by_work = defaultdict(dict)
    record_works = defaultdict(set)
    materials = defaultdict(set)
    for read in result.read_results:
        materials[read.artifact_id].add((read.namespace.value, read.work_id))
    for bundle in result.research_bundles:
        for artifact in bundle.artifacts:
            materials[artifact.artifact_id].add(("research_reference", artifact.work_id))
        for record in bundle.source_records:
            if record.work_id:
                record_works[record.source_record_id].add(record.work_id)
        matches = work_route_hits(plan, bundle, run_id=request.run_id, attempt=task.attempt)
        for work_id, hits in matches.items():
            for hit in hits:
                key = (hit.strategy_id, hit.source_id)
                previous = by_work[work_id].get(key)
                if previous is None or hit.rank < previous.rank:
                    by_work[work_id][key] = CardRouteOrigin(
                        work_id=work_id, source_id=hit.source_id, strategy_id=hit.strategy_id,
                        rank=hit.rank, reading_question=questions[hit.strategy_id],
                    )

    evidence_works = {}
    for evidence in result.evidence:
        namespace = evidence.provenance.get("artifact_namespace", "research_reference")
        if namespace != "research_reference":
            continue
        record_id = evidence.provenance.get("source_record_id")
        if record_id is not None and (
            not isinstance(record_id, str) or record_works.get(record_id) != {evidence.work_id}
        ):
            continue
        if "artifact_namespace" not in evidence.provenance:
            # Historical evidence defaults to the research corpus. If material
            # is present it must corroborate that default; otherwise use the
            # exact source record associated with the evidence.
            observed = materials.get(evidence.artifact_id)
            if observed and observed != {(namespace, evidence.work_id)}:
                continue
            if not observed and record_id is None:
                continue
        evidence_works[evidence.evidence_id] = evidence.work_id

    bindings = {}
    for card in result.evidence_cards:
        works = {evidence_works[eid] for eid in card.evidence_ids if eid in evidence_works}
        origins = [origin for work in sorted(works) for origin in by_work.get(work, {}).values()]
        if origins:
            bindings[card.card_id] = sorted(origins, key=lambda o: (o.strategy_id, o.work_id, o.source_id))
    return bindings


def reading_questions_for_cards(
    cards: Sequence[EvidenceCard], results: Sequence[TaskResearchResult], *, run_id: str | None
) -> dict[str, list[str]]:
    if not run_id:
        return {}
    # A stable card ID can recur across attempts. Only one producing attempt may
    # claim the accepted card and its exact evidence set.
    def binding(card):
        return card.novelty_point_id, card.task_id, card.card_id, frozenset(card.evidence_ids)

    accepted = defaultdict(set)
    for card in cards:
        accepted[card.card_id].add(binding(card))
    by_card = defaultdict(dict)
    for result in results:
        if result.run_id != run_id or result.attempt is None:
            continue
        for produced in result.evidence_cards:
            if accepted.get(produced.card_id) != {binding(produced)}:
                continue
            questions = by_card[produced.card_id].setdefault(result.attempt, {})
            for origin in result.card_route_origins.get(produced.card_id, []):
                questions[origin.reading_question] = None

    guidance = {}
    for card_id, attempts in by_card.items():
        if len(attempts) == 1:
            (questions,) = attempts.values()
            if questions:
                guidance[card_id] = list(questions)
    return guidance
