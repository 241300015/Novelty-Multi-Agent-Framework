"""Offline paired agent evaluation. A release always remains a human decision."""

from __future__ import annotations

from collections import Counter, defaultdict
from hashlib import sha256
import random
from statistics import mean

from .agent_study import (
    VIOLATIONS, ArtifactIndex, Attempt, Judgment, Review, Run, Study, Trial, Usage,
    blind_id, digest, load_json,
)


def _ratio(n, d):
    return n / d if d else None


def _quantile(ordered, fraction):
    if not ordered:
        return None
    position = fraction * (len(ordered) - 1)
    left = int(position)
    right = min(left + 1, len(ordered) - 1)
    return ordered[left] + (ordered[right] - ordered[left]) * (position - left)


def paper_interval(differences: list[float], *, seed: int, draws: int = 10_000) -> dict:
    """Percentile bootstrap on one candidate-minus-reference difference per paper."""
    if draws < 1:
        raise ValueError("positive draw count required")
    result = {"papers": len(differences), "mean": mean(differences) if differences else None, "ci95": None}
    if len(differences) >= 2:
        rng = random.Random(seed)
        n = len(differences)
        estimates = sorted(sum(rng.choices(differences, k=n)) / n for _ in range(draws))
        result["ci95"] = [_quantile(estimates, 0.025), _quantile(estimates, 0.975)]
    return result


def _counted(values):
    known = [v for v in values if v is not None]
    missing = len(values) - len(known)
    return {"known_sum": sum(known), "missing": missing,
            "total": sum(known) if not missing and known else None}


def _pooled(runs, field):
    rates = [getattr(r, field) for r in runs if getattr(r, field) is not None]
    n, d = sum(r.hits for r in rates), sum(r.total for r in rates)
    return {"hits": n, "total": d, "known_rate": _ratio(n, d), "missing": len(runs) - len(rates)}


def _citations(runs: list[Run]) -> dict:
    checks = [c.passed for r in runs for c in (r.citation_checks or {}).values()]
    missing = sum(r.citation_checks is None for r in runs)
    unknown = checks.count(None)
    hits = checks.count(True)
    return {
        "hits": hits, "total": len(checks), "failed": checks.count(False),
        "unverified": unknown, "missing": missing,
        "rate": None if missing or unknown else _ratio(hits, len(checks)),
    }


def _attempts(rows: list[Attempt], *, reports: bool, missing_logs: int = 0) -> dict:
    statuses = Counter(r.status for r in rows)
    usage = [r.usage for r in rows]
    elapsed = sorted(u.elapsed_ms for u in usage if u.elapsed_ms is not None)
    peaks = [u.peak_input_tokens for u in usage if u.peak_input_tokens is not None]
    totals = {field: _counted([getattr(u, field) for u in usage])
              for field in Usage.model_fields if field != "peak_input_tokens"}
    if missing_logs:
        for total in totals.values():
            total["total"] = None
    denominator = statuses["completed"] if reports else len(rows)
    per_unit = {k: _ratio(v["total"], denominator) if v["total"] is not None else None
                for k, v in totals.items()}

    def ratio(n, d):
        numerator, denominator = totals[n]["total"], totals[d]["total"]
        return _ratio(numerator, denominator) if numerator is not None else None

    return {
        "known_started": len(rows), "statuses": dict(statuses),
        "started": None if missing_logs else len(rows),
        "completion": None if missing_logs else _ratio(statuses["completed"], len(rows)),
        "totals": totals, "per_qualified_report" if reports else "per_started_task": per_unit,
        "elapsed_ms": {"known": len(elapsed), "median": _quantile(elapsed, 0.5),
                       "p95": _quantile(elapsed, 0.95)},
        "peak_input_tokens": {"known": len(peaks), "max": max(peaks, default=None)},
        "cache_read_share": ratio("cached_input_tokens", "input_tokens"),
        "material_character_ratio": ratio("material_chars_after", "material_chars_before"),
    }


def _arm(runs: list[Run]) -> dict:
    cards = [r.cards for r in runs if r.cards is not None]
    missing_logs = sum(r.tasks is None for r in runs)
    return {
        "reports": _attempts(runs, reports=True),
        "tasks": _attempts([t for r in runs for t in (r.tasks or {}).values()],
                           reports=False, missing_logs=missing_logs),
        "missing_task_logs": missing_logs,
        "citations": _citations(runs),
        "zero_cards": {"hits": cards.count(0), "known": len(cards),
                       "known_rate": _ratio(cards.count(0), len(cards)), "missing": len(runs) - len(cards)},
        **{field: _pooled(runs, field) for field in
           ("pairing_errors", "illegal_replays", "correct_restores",
            "throttled", "unavailable", "fixture_misses")},
        **{field: _counted([getattr(r, field) for r in runs]) for field in
           ("refusals", "repairs", "circuit_breaks", "unresolved_writes")},
        "violations": {v: _counted([r.violations.get(v) for r in runs]) for v in VIOLATIONS},
    }


def _validate_judgment(run: Run, review: Review):
    if not run.packet or review.points.keys() != run.claims.keys():
        raise ValueError("review does not match the masked report")
    for point, judgment in review.points.items():
        if judgment.approved.keys() != run.claims[point].keys():
            raise ValueError("judge every claimed relation")


def _resolve(reviews: list[Review]) -> tuple[str, dict[str, Judgment] | None]:
    if len({r.reviewer for r in reviews}) != len(reviews):
        raise ValueError("reviewers and adjudicator must be distinct")
    opinions = [r for r in reviews if r.role == "review"]
    resolutions = [r for r in reviews if r.role == "adjudication"]
    if len(opinions) > 2 or len(resolutions) > 1 or (resolutions and len(opinions) != 2):
        raise ValueError("expected two independent reviews before adjudication")
    if len(opinions) < 2:
        return "missing_reviews", None
    if opinions[0].points == opinions[1].points:
        if resolutions:
            raise ValueError("adjudication cannot replace agreement")
        return "agreement", opinions[0].points
    if resolutions:
        decided = resolutions[0].points
        for point, final in decided.items():
            left, right = (vote.points[point] for vote in opinions)
            for claim, value in final.approved.items():
                if left.approved[claim] == right.approved[claim] != value:
                    raise ValueError("adjudication cannot replace an agreed relation")
            a, b, c = set(left.flags), set(right.flags), set(final.flags)
            if not (a & b) <= c <= (a | b):
                raise ValueError("adjudication cannot replace an agreed flag")
        return "adjudicated", decided
    return "disputed", None


def _point_scores(study: Study, run: Run, judged: dict[str, Judgment]) -> dict:
    rows = {}
    for point, verdict in judged.items():
        claims = run.claims[point]
        gold = set(study.papers[run.paper].targets[point])
        approved = [key for key, ok in verdict.approved.items() if ok]
        hits = gold & {claims[k] for k in approved}
        rows[point] = {"approved": len(approved), "claimed": len(claims),
                       "precision": _ratio(len(approved), len(claims)),
                       "covered": sorted(hits), "supportable": len(gold),
                       "coverage": _ratio(len(hits), len(gold)), "flags": verdict.flags}
    return rows


def _paired_values(left: Run, right: Run, metric: str, scores: dict):
    if metric == "completion":
        return int(left.status == "completed"), int(right.status == "completed")

    def points(run):
        return {k: row[metric] for k, row in scores[run.run_id].items() if row[metric] is not None}

    a, b = points(left), points(right)
    # A missing denominator is not zero. Do not compare different sets of points.
    return (mean(a.values()), mean(b.values())) if a and a.keys() == b.keys() else None


def _paired(study: Study, phase: str, split: str, runs: list[Run], scores: dict, draws: int):
    by_cell = {r.cell: r for r in runs}
    differences = {}
    intervals = {}
    for metric in ("precision", "coverage", "completion"):
        values = []
        for paper, sample in sorted(study.papers.items()):
            if sample.split != split:
                continue
            paired = []
            for repeat in range(1, study.repeats + 1):
                key = phase, paper, repeat
                a, b = by_cell.get((*key, study.reference)), by_cell.get((*key, study.candidate))
                if a and b:
                    pair = _paired_values(a, b, metric, scores)
                    if pair is not None:
                        paired.append(pair)
            reference = candidate = delta = None
            if len(paired) == study.repeats:
                reference, candidate = (mean(v) for v in zip(*paired))
                delta = mean(b - a for a, b in paired)
                values.append(delta)
            differences.setdefault(paper, {})[metric] = {
                "paired_repeats": len(paired), "reference": reference, "candidate": candidate,
                "delta": delta,
            }
        intervals[metric] = paper_interval(values, seed=study.seed, draws=draws)
        for side in ("reference", "candidate"):
            matched = [p[metric][side] for p in differences.values() if p[metric]["delta"] is not None]
            intervals[metric][side + "_mean"] = mean(matched) if matched else None
    return {"by_paper": differences, "intervals": intervals}


def evaluate(study: Study, trial: Trial, reviews: list[Review], *,
             artifact_index: bytes | None = None, index_sha256: str | None = None) -> dict:
    trial.check(study)
    draws = 10_000
    runs = trial.runs
    stop, hold = set(), set()
    if artifact_index is None and index_sha256 is None:
        hold.add("missing_independent_artifact_index")
    elif artifact_index is None or sha256(artifact_index).hexdigest() != index_sha256:
        raise ValueError("provide the independent artifact index and its separately frozen SHA-256")
    else:
        ArtifactIndex.model_validate(load_json(artifact_index)).check(trial)
    if study.kind == "synthetic":
        hold.add("synthetic_only")
    if study.comparison != "system":
        hold.add("descriptive_ablation")
    if set(study.phases) != {"offline", "live"}:
        hold.add("missing_phase")
    if not any(p.split == "boundary" for p in study.papers.values()):
        hold.add("missing_boundary_set")
    if "failed" in trial.contracts.values():
        stop.add("contract_failure")
    if not trial.contract_evidence_sha256 or "unknown" in trial.contracts.values():
        hold.add("unverified_contracts")

    actual = {r.cell for r in runs}
    schedule = study.schedule()
    planned = [(c["phase"], c["paper"], c["repeat"], c["arm"]) for c in schedule]
    missing = [c for c, cell in zip(schedule, planned) if cell not in actual]
    if [r.cell for r in runs] != [c for c in planned if c in actual]:
        hold.add("dispatch_order_changed")
    if missing:
        hold.add("unstarted_cells")
    spent = _counted([r.usage.cost_micros for r in runs])
    if study.approved_micros is None or spent["total"] is None:
        hold.add("budget_or_cost_unknown")
    if study.approved_micros is not None and spent["known_sum"] > study.approved_micros:
        hold.add("over_approved_cost")

    masked = {blind_id(study, run): run for run in runs}
    by_report = defaultdict(list)
    panel = {r.reviewer for r in reviews if r.role == "review"}
    judges = {r.reviewer for r in reviews if r.role == "adjudication"}
    if len(panel) > 2 or panel & judges:
        hold.add("review_panel_changed_or_overlapping")
    for review in reviews:
        if review.blind_id not in masked:
            raise ValueError("unknown or changed masked report")
        _validate_judgment(masked[review.blind_id], review)
        by_report[review.blind_id].append(review)

    audit, scores = [], {}
    flags = defaultdict(Counter)
    for key, run in masked.items():
        if any(run.violations.values()):
            stop.add("hard_violation")
        citations = _citations([run])
        if citations["failed"]:
            stop.add("untraceable_citation")
        if ((run.pairing_errors and run.pairing_errors.hits)
                or (run.illegal_replays and run.illegal_replays.hits)
                or (run.correct_restores and run.correct_restores.hits != run.correct_restores.total)):
            stop.add("protocol_or_recovery_failure")
        if (set(run.violations) != set(VIOLATIONS) or citations["missing"] or citations["unverified"]
                or run.cards is None
                or run.tasks is None or run.unresolved_writes != 0
                or run.pairing_errors is None or run.illegal_replays is None or run.correct_restores is None):
            hold.add("missing_checks_or_unresolved_writes")
        if run.phase == "live" and (not run.drift_note or run.throttled is None or run.unavailable is None):
            hold.add("missing_live_observations")
        if run.phase == "offline" and (run.fixture_misses is None or run.fixture_misses.hits):
            hold.add("offline_fixture_incomplete_or_unknown")
        status, verdict = _resolve(by_report[key])
        if verdict is None:
            hold.add("incomplete_review")
        scores[run.run_id] = _point_scores(study, run, verdict) if verdict else {}
        for point in scores[run.run_id].values():
            flags[run.phase, run.arm].update(point["flags"])
        audit.append({"run_id": run.run_id, "paper": run.paper, "phase": run.phase, "arm": run.arm,
                      "repeat": run.repeat, "status": run.status, "reason": run.reason,
                      "drift_note": run.drift_note, "artifact_sha256": run.artifact_sha256,
                      "cost_micros": run.usage.cost_micros, "material_sha256": run.material_sha256,
                      "citation_checks": run.model_dump(include={"citation_checks"})["citation_checks"],
                      "blind_id": key, "review": status, "points": scores[run.run_id],
                      "opinions": [r.model_dump() for r in by_report[key]],
                      "incomplete_tasks": {name: t.model_dump() for name, t in (run.tasks or {}).items()
                                           if t.status != "completed"}})

    phases = {}
    for phase in study.phases:
        arms = {}
        for arm in (study.reference, study.candidate):
            rows = [r for r in runs if r.phase == phase and r.arm == arm]
            arms[arm] = {**_arm(rows), "flagged_points": dict(flags[phase, arm])}
            held_rows = [r for r in rows if study.papers[r.paper].split == "holdout"]
            if not _citations(held_rows)["total"]:
                hold.add("citation_rate_not_applicable")
            if not any(r.status == "completed" for r in held_rows):
                hold.add("no_qualified_holdout_report")
        groups = {}
        for split in ("boundary", "holdout"):
            subset = [r for r in runs if r.phase == phase and study.papers[r.paper].split == split]
            groups[split] = _paired(study, phase, split, subset, scores, draws)
            groups[split]["arms"] = {
                arm: _arm([r for r in subset if r.arm == arm]) for arm in arms
            }
        held = groups["holdout"]
        size = len(held["by_paper"])
        if study.min_holdout_papers is None or size < study.min_holdout_papers:
            hold.add("holdout_size_not_established")
        for metric, row in held["intervals"].items():
            if row["papers"] != size or row["ci95"] is None or row["ci95"][0] < 0:
                hold.add(f"{phase}.{metric}.lower_bound_not_established")
        phases[phase] = {"arms": arms, **groups}
    return {
        "kind": study.kind, "protocol_sha256": study.protocol_sha256,
        "index_sha256": index_sha256,
        "study_sha256": digest(study), "trial_sha256": digest(trial),
        "reviews_sha256": digest([r.model_dump() for r in reviews]),
        "contracts": trial.contracts, "contract_evidence_sha256": trial.contract_evidence_sha256,
        "comparison": study.comparison, "direction": [study.candidate, "minus", study.reference],
        "seed": study.seed, "draws": draws, "currency": study.currency,
        "cost_micros": spent, "approved_micros": study.approved_micros,
        "missing_cells": missing, "audit": audit, "phases": phases,
        "decision": "stop_and_repair" if stop else "remain_trial" if hold else "eligible_for_review",
        "hard_failures": sorted(stop), "limitations": sorted(hold),
    }
