"""All labels, reviewers, live observations and prices below are synthetic arithmetic fixtures."""

from hashlib import sha256
import json
from pathlib import Path

import pytest

from novelty_agent_framework.experiments.agent_evaluation import evaluate, paper_interval
from novelty_agent_framework.experiments.agent_study import (
    CONTRACTS, VIOLATIONS, Review, Study, Trial, blind_id, blind_packets, digest,
)
from scripts.evaluate_agents import main


FIXTURE = Path(__file__).parent / "fixtures/agent_legacy/input.json"


def test_archived_fixture_pair_is_recomputable_without_labels_or_costs():
    archive = FIXTURE.parents[3] / "docs/agent-refactor/evaluation-replay"
    study = Study.model_validate_json((archive / "study.json").read_text(encoding="utf-8"))
    trial = Trial.model_validate_json((archive / "trial.json").read_text(encoding="utf-8"))
    records = json.loads((archive / "records.json").read_text(encoding="utf-8"))
    assert {r["run_id"]: digest(r) for r in records} == {r.run_id: r.artifact_sha256 for r in trial.runs}
    assert len({r["shared_source_sha256"] for r in records}) == 1
    arms = {r.run_id: r.arm for r in trial.runs}
    for record in records:
        for point in record["conclusions"]:
            assert point["supporting_card_ids"]
            if arms[record["run_id"]] == "standard":
                assert point["review_status"] == "insufficient_evidence" and point["verdict"] is None
            else:
                assert point["verdict"] == "not_novel"
    case = json.loads(FIXTURE.read_text(encoding="utf-8"))
    assert all(r.input_sha256 == digest(case["paper"]) and r.material_sha256 == digest(case["materials"])
               for r in trial.runs)
    result = evaluate(study, trial, [])
    assert result["kind"] == "synthetic" and result["decision"] == "remain_trial"
    assert result["cost_micros"]["total"] is None
    observed = result["phases"]["offline"]["boundary"]
    for arm, count in (("legacy", 25), ("standard", 20)):
        row = observed["arms"][arm]
        assert row["reports"]["totals"]["physical_requests"]["total"] == count
        assert row["citations"]["hits"] == row["citations"]["total"] == 2
    assert observed["intervals"]["precision"]["mean"] is None
    assert observed["intervals"]["completion"]["ci95"] is None


def synthetic(*, repeats=1, kind="synthetic"):
    case = json.loads(FIXTURE.read_text(encoding="utf-8"))
    # Fake identities deliberately exercise paper weighting. They have no empirical meaning.
    targets = {m["term"]: [m["feature"]] for m in case["materials"]}
    study = Study.model_validate({
        "kind": kind, "protocol_sha256": digest("synthetic arithmetic"),
        "comparison": "system", "reference": "legacy", "candidate": "standard",
        "configs": {k: digest(k) for k in ("legacy", "standard")},
        "papers": {p: {
            "split": "boundary" if p == "boundary" else "holdout",
            "input_sha256": digest([p, case["paper"]]), "material_sha256": digest(case["materials"]),
            "strata": dict.fromkeys(("domain", "length", "density", "availability"), "synthetic"),
            "targets": {"event": targets["event"]} if p == "one" else targets,
        } for p in ("boundary", "one", "two")},
        "phases": ["offline", "live"], "repeats": repeats, "seed": 42, "currency": "test_only",
        "approved_micros": 10_000, "min_holdout_papers": 2,
    })
    runs = []
    for cell in study.schedule():
        sample = study.papers[cell["paper"]]
        zero = {"hits": 0, "total": 0}
        runs.append({
            **cell, "run_id": "fake-" + digest(cell), "status": "completed",
            "input_sha256": sample.input_sha256, "material_sha256": sample.material_sha256,
            "config_sha256": study.configs[cell["arm"]], "artifact_sha256": digest(cell),
            "drift_note": "synthetic only", "throttled": zero, "unavailable": zero, "fixture_misses": zero,
            "tasks": {"p/t/1": {"status": "completed", "usage": {"cost_micros": 1}}},
            "usage": {"cost_micros": 2, "input_tokens": 10, "cached_input_tokens": 5,
                      "output_tokens": 7, "reasoning_tokens": 4, "elapsed_ms": 6},
            "cards": len(sample.targets),
            "citation_checks": {p: dict(source_ref="synthetic", exact=True, version=True, locator=True,
                                        chain=True) for p in sample.targets},
            "violations": dict.fromkeys(VIOLATIONS, 0), "pairing_errors": zero, "illegal_replays": zero,
            "correct_restores": zero, "unresolved_writes": 0,
            "packet": "Synthetic arithmetic only. " + " ".join(m["abstract"] for m in case["materials"]),
            "claims": {k: {"claim": v[0]} for k, v in sample.targets.items()},
        })
    trial = Trial.model_validate({
        "study_sha256": digest(study), "runs": runs, "contracts": dict.fromkeys(CONTRACTS, "passed"),
        "contract_evidence_sha256": digest("synthetic"),
    })
    return study, trial


def labels(study, trial):
    return [Review.model_validate({
        "blind_id": blind_id(study, r), "reviewer": reviewer, "role": "review",
        "points": {p: {"approved": {c: True for c in claims}, "flags": []} for p, claims in r.claims.items()},
        "source_refs": ["synthetic fixture, no human review"],
    }) for r in trial.runs if r.packet for reviewer in ("fake-a", "fake-b")]


def fixture_index(study):
    """An independent synthetic dispatch/report inventory. Never derive it from the scored trial."""
    runs = {}
    for cell in study.schedule():
        targets = study.papers[cell["paper"]].targets
        runs["fake-" + digest(cell)] = {
            **cell, "artifact_sha256": digest(cell), "status": "completed", "cards": len(targets),
            "adopted_citations": dict.fromkeys(targets, "synthetic"),
            "started_tasks": {"p/t/1": "completed"},
            "support_relations": {p: {"claim": values[0]} for p, values in targets.items()},
        }
    return {"study_sha256": digest(study), "runs": runs}


def pin(index):
    data = json.dumps(index).encode()
    return {"artifact_index": data, "index_sha256": sha256(data).hexdigest()}


def score(study, trial, reviews=None, **options):
    return evaluate(study, trial, labels(study, trial) if reviews is None else reviews, **options)


def find(trial, paper="two", arm="standard", repeat=1):
    return next(r for r in trial.runs if r.cell == ("offline", paper, repeat, arm))


def test_schedule_mask_and_frozen_identity():
    study, trial = synthetic(repeats=3)
    plan = study.schedule()
    assert len(plan) == 36 and plan == study.schedule()
    assert plan[0]["paper"] == plan[1]["paper"] == plan[6]["paper"]
    assert plan[0]["arm"] != plan[1]["arm"] == plan[6]["arm"]
    packets = blind_packets(study, trial, "fake-a")
    assert packets == blind_packets(study, trial, "fake-a")
    assert packets != blind_packets(study, trial, "fake-b")
    forms = blind_packets(study, trial, "Fake-A", forms=True)
    assert [p["blind_id"] for p in forms] == [p["blind_id"] for p in packets]
    with pytest.raises(ValueError):
        Review.model_validate(forms[0])  # unfilled forms cannot pass as labels
    assert all(set(p) == {"blind_id", "packet", "targets", "claims"} for p in packets)
    assert not any(r.run_id in json.dumps(packets) for r in trial.runs)
    reviews = labels(study, trial)
    trial.runs[0].usage.cost_micros = 42
    assert score(study, trial, reviews, **pin(fixture_index(study)))["limitations"] == ["synthetic_only"]
    trial.runs[0].packet += " changed"
    with pytest.raises(ValueError, match="changed masked"):
        score(study, trial, reviews)


def test_partial_dispute_cannot_overwrite_other_agreements():
    study, trial = synthetic()
    votes = labels(study, trial)
    left, right = votes[:2]
    assert left.blind_id == right.blind_id
    point = next(iter(left.points))
    left.points[point].flags = ["chronology", "missed_gap"]
    right.points[point].flags = ["chronology"]
    ruling = left.model_copy(deep=True, update={"role": "adjudication", "reviewer": "third"})
    assert score(study, trial, votes + [ruling])["audit"][0]["review"] == "adjudicated"
    for flags in ([], ["chronology", "attribution"]):
        ruling.points[point].flags = flags
        with pytest.raises(ValueError, match="agreed flag"):
            score(study, trial, votes + [ruling])
    ruling.points[point].flags = ["chronology"]
    ruling.points[point].approved["claim"] = not left.points[point].approved["claim"]
    with pytest.raises(ValueError, match="agreed relation"):
        score(study, trial, votes + [ruling])


def test_double_review_disagreement_preserves_opinions():
    study, trial = synthetic()
    votes = labels(study, trial)
    p = next(iter(votes[0].points))
    votes[0].points[p].approved["claim"] = False
    votes[0].points[p].flags.append("unsupported_positive")
    disputed = score(study, trial, votes)
    assert disputed["audit"][0]["review"] == "disputed"
    assert disputed["audit"][0]["points"] == {}
    assert "incomplete_review" in disputed["limitations"]
    resolution = votes[0].model_copy(update={"role": "adjudication", "reviewer": "fake-judge"})
    resolved = score(study, trial, votes + [resolution])
    row = resolved["audit"][0]
    assert row["review"] == "adjudicated"
    assert [v["points"][p]["approved"]["claim"] for v in row["opinions"]] == [False, True, False]
    assert row["points"][p]["precision"] == 0
    assert row["points"][p]["coverage"] == 0
    both = resolved["phases"]["offline"]["arms"][row["arm"]]
    assert both["flagged_points"]["unsupported_positive"] == 1
    with pytest.raises(ValueError, match="distinct"):
        score(study, trial, votes + [votes[0]])
    votes[0].points[p].approved.clear()
    with pytest.raises(ValueError, match="every claimed"):
        score(study, trial, votes)


def test_macro_weight_and_bootstrap_use_papers_only():
    study, trial = synthetic(repeats=2)
    run = find(trial)
    # For one of this paper's two points and one of two repeats, accept
    # two references to the same feature, and reject two other claims.
    claims = run.claims["event"]
    claims.update(duplicate=claims["claim"], extra="out of set", other="also out of set")
    votes = labels(study, trial)
    for vote in votes:
        if vote.blind_id == blind_id(study, run):
            vote.points["event"].approved.update(extra=False, other=False)
    held = score(study, trial, votes)["phases"]["offline"]["holdout"]
    assert held["by_paper"]["two"]["precision"]["delta"] == -0.125
    assert held["intervals"]["precision"] == {
        "papers": 2, "mean": -0.0625, "ci95": [-0.125, 0.0],
        "reference_mean": 1, "candidate_mean": 0.9375,
    }
    assert held["intervals"]["coverage"]["mean"] == 0
    assert paper_interval([1], seed=13)["ci95"] is None
    assert paper_interval([], seed=13)["mean"] is None
    assert paper_interval([-1, 1], seed=13)["ci95"] == [-1, 1]


def test_zero_cards_and_unstarted_repeat_are_visible():
    study, trial = synthetic(repeats=2)
    run = find(trial)
    run.claims["event"].clear()
    run.cards = 0
    run.citation_checks.clear()
    omitted = find(trial, "one", repeat=2)
    trial.runs.remove(omitted)
    result = score(study, trial)
    assert result["missing_cells"] == [dict(phase="offline", paper="one", repeat=2, arm="standard")]
    row = next(r for r in result["audit"] if r["run_id"] == run.run_id)
    assert row["points"]["event"]["precision"] is None
    assert row["points"]["event"]["coverage"] == 0
    phase = result["phases"]["offline"]
    assert phase["arms"]["standard"]["zero_cards"]["known_rate"] == 1 / 5
    assert phase["holdout"]["intervals"]["precision"]["papers"] == 0
    assert phase["holdout"]["intervals"]["coverage"]["papers"] == 1
    assert phase["holdout"]["intervals"]["completion"]["papers"] == 1


def test_failures_cost_and_unknown_values_do_not_disappear():
    study, trial = synthetic()
    run = find(trial)
    run.status, run.reason = "partial", "source unavailable"
    task = run.tasks["p/t/1"]
    task.status, task.reason = "technical_block", "fixture missing"
    run.fixture_misses.hits = run.fixture_misses.total = 1
    run.usage.cost_micros = 0
    with pytest.raises(ValueError, match="known task charges"):
        score(study, trial)
    task.usage.cost_micros = 0
    run.usage.elapsed_ms = 16
    result = score(study, trial)
    summary = result["phases"]["offline"]["arms"]["standard"]
    reports, tasks = summary["reports"], summary["tasks"]
    assert reports["completion"] == tasks["completion"] == 2 / 3
    assert tasks["statuses"]["technical_block"] == 1 and reports["statuses"]["partial"] == 1
    assert reports["per_qualified_report"]["cost_micros"] == 2
    assert tasks["per_started_task"]["cost_micros"] == 2 / 3
    assert result["cost_micros"]["total"] == 22  # no duplicate task charges
    assert reports["totals"]["output_tokens"]["total"] == 21
    assert reports["totals"]["reasoning_tokens"]["total"] == 12
    assert reports["cache_read_share"] == 0.5
    assert reports["elapsed_ms"] == {"known": 3, "median": 6, "p95": 15}
    assert "offline.completion.lower_bound_not_established" in result["limitations"]
    assert "offline_fixture_incomplete_or_unknown" in result["limitations"]
    run.usage.cost_micros = None
    unknown = score(study, trial)
    assert unknown["cost_micros"] == {"known_sum": 22, "missing": 1, "total": None}
    assert "budget_or_cost_unknown" in unknown["limitations"]


def test_advisory_gate_is_conservative_even_with_perfect_synthetic_scores():
    study, trial = synthetic()
    result = score(study, trial, **pin(fixture_index(study)))
    assert result["decision"] == "remain_trial"
    assert result["limitations"] == ["synthetic_only"]
    # Exercise the eligibility branch in memory only. Never export this simulated study.
    study, trial = synthetic(kind="study")
    assert score(study, trial, **pin(fixture_index(study)))["decision"] == "eligible_for_review"
    run = find(trial)
    run.pairing_errors = None
    run.throttled = None
    trial.contracts["T03"] = "unknown"
    trial.runs.reverse()
    study.approved_micros = 1
    trial.study_sha256 = digest(study)
    hold = score(study, trial)
    assert hold["decision"] == "remain_trial"
    assert {"over_approved_cost", "missing_checks_or_unresolved_writes",
            "unverified_contracts", "dispatch_order_changed"} <= set(hold["limitations"])
    run.citation_checks["event"].version = False
    run.violations["wrong_point"] = 1
    trial.contracts["T04"] = "failed"
    run.illegal_replays.hits = run.illegal_replays.total = 1
    stop = score(study, trial)
    assert stop["decision"] == "stop_and_repair"
    assert set(stop["hard_failures"]) == {
        "contract_failure", "hard_violation", "untraceable_citation", "protocol_or_recovery_failure",
    }


def test_failed_citation_cannot_disappear_by_emptying_checked_rows():
    study, trial = synthetic(kind="study")
    frozen = pin(fixture_index(study))
    run = find(trial)
    run.citation_checks["event"].version = False
    assert score(study, trial, **frozen)["decision"] == "stop_and_repair"
    run.citation_checks.clear()
    with pytest.raises(ValueError, match="adopted citations"):
        score(study, trial, **frozen)
    unindexed = score(study, trial)
    assert unindexed["decision"] == "remain_trial"
    assert "missing_independent_artifact_index" in unindexed["limitations"]


@pytest.mark.parametrize("change", [
    "one_citation_missing", "extra_citation", "swapped_locator", "empty_tasks", "missing_tasks",
    "renamed_task", "task_status", "omitted_run", "changed_artifact", "omitted_claim",
])
def test_frozen_occurrences_and_attempts_must_match_exactly(change):
    study, trial = synthetic(kind="study")
    frozen = pin(fixture_index(study))
    run = find(trial)
    if change == "one_citation_missing":
        del run.citation_checks["event"]  # same source used twice still requires two occurrence checks
    elif change == "extra_citation":
        run.citation_checks["extra"] = run.citation_checks["event"]
    elif change == "swapped_locator":
        run.citation_checks["event"].source_ref = "other edition"
    elif change == "empty_tasks":
        run.tasks.clear()
    elif change == "missing_tasks":
        run.tasks = None
    elif change == "renamed_task":
        run.tasks["p/t/2"] = run.tasks.pop("p/t/1")
    elif change == "task_status":
        run.tasks["p/t/1"].status = "failed"
    elif change == "omitted_run":
        trial.runs.remove(run)
    elif change == "changed_artifact":
        run.artifact_sha256 = digest("substitute")
    elif change == "omitted_claim":
        run.claims["event"].clear()
    with pytest.raises(ValueError, match="frozen artifact index"):
        score(study, trial, **frozen)


def test_index_requires_independent_pin_and_rejects_duplicate_keys():
    study, trial = synthetic(kind="study")
    frozen = pin(fixture_index(study))
    for bad in ({"artifact_index": frozen["artifact_index"]}, {"index_sha256": frozen["index_sha256"]},
                {**frozen, "artifact_index": frozen["artifact_index"] + b" "}):
        with pytest.raises(ValueError, match="separately frozen"):
            score(study, trial, **bad)
    duplicate = b'{"runs":{},"runs":{}}'
    with pytest.raises(ValueError, match="duplicate JSON key"):
        score(study, trial, artifact_index=duplicate, index_sha256=sha256(duplicate).hexdigest())


def test_retaining_one_task_cannot_hide_a_failed_attempt():
    study, trial = synthetic(kind="study")
    index = fixture_index(study)
    run = find(trial)
    index["runs"][run.run_id]["started_tasks"]["p/t/2"] = "failed"
    with pytest.raises(ValueError, match="started tasks"):
        score(study, trial, **pin(index))


def test_real_empty_inventory_is_distinct_from_missing_or_uncited_support():
    study, trial = synthetic(kind="study")
    index = fixture_index(study)
    run = find(trial, "boundary")
    row = index["runs"][run.run_id]
    run.citation_checks.clear()
    row["adopted_citations"].clear()
    with pytest.raises(ValueError, match="claimed support"):
        score(study, trial, **pin(index))
    run.cards = row["cards"] = 0
    run.claims = {p: {} for p in run.claims}
    row["support_relations"] = {p: {} for p in run.claims}
    run.tasks.clear()
    row["started_tasks"].clear()
    frozen = pin(index)
    result = score(study, trial, **frozen)
    assert result["index_sha256"] == frozen["index_sha256"]
    assert result["decision"] == "eligible_for_review"
    arm = result["phases"]["offline"]["boundary"]["arms"]["standard"]
    assert arm["zero_cards"]["known_rate"] == 1 and arm["citations"]["rate"] is None
    assert arm["tasks"]["started"] == 0 and arm["tasks"]["completion"] is None
    run.citation_checks = None
    with pytest.raises(ValueError, match="adopted citations"):
        score(study, trial, **frozen)


def test_no_inferred_review_or_traces():
    study, trial = synthetic()
    for run in trial.runs:
        run.citation_checks.clear()
        run.tasks = None
        run.drift_note = None
        run.packet = None
        run.claims.clear()
    result = score(study, trial, [])
    assert {"incomplete_review", "citation_rate_not_applicable", "missing_live_observations",
            "missing_checks_or_unresolved_writes"} <= set(result["limitations"])
    assert not result["hard_failures"]
    arm = result["phases"]["live"]["arms"]["standard"]
    assert arm["citations"]["rate"] is None and arm["missing_task_logs"] == 3
    assert arm["tasks"]["completion"] is None


def test_partial_records_cannot_be_mistaken_for_verified_totals():
    study, trial = synthetic()
    run = find(trial)
    run.citation_checks["event"].locator = None
    run.tasks = None
    votes = labels(study, trial)
    votes[0].reviewer = "substitute"
    result = score(study, trial, votes)
    assert not result["hard_failures"]
    assert {"missing_checks_or_unresolved_writes", "review_panel_changed_or_overlapping"} <= set(
        result["limitations"]
    )
    arm = result["phases"]["offline"]["holdout"]["arms"]["standard"]
    assert arm["citations"] == {
        "total": 3, "hits": 2, "failed": 0, "unverified": 1, "missing": 0, "rate": None,
    }
    assert arm["tasks"]["known_started"] == 1 and arm["tasks"]["started"] is None
    assert arm["tasks"]["per_started_task"]["cost_micros"] is None
    run.citation_checks["event"].chain = False
    assert "untraceable_citation" in score(study, trial)["hard_failures"]


def test_failed_and_cancelled_reports_count_even_without_outputs():
    study, trial = synthetic()
    for paper, status in (("one", "failed"), ("two", "cancelled")):
        run = find(trial, paper)
        run.status, run.reason = status, "synthetic interruption"
        run.packet = None
        run.claims.clear()
    result = score(study, trial)
    held = result["phases"]["offline"]["holdout"]
    reports = held["arms"]["standard"]["reports"]
    assert reports["statuses"] == {"failed": 1, "cancelled": 1}
    assert reports["completion"] == 0 and reports["per_qualified_report"]["cost_micros"] is None
    assert reports["totals"]["cost_micros"]["total"] == 4
    assert held["intervals"]["completion"]["ci95"] == [-1, -1]
    assert held["intervals"]["precision"]["papers"] == 0
    assert "no_qualified_holdout_report" in result["limitations"]


def test_identity_and_design_validation():
    study, trial = synthetic()
    duplicate = study.model_dump()
    duplicate["papers"]["one"]["input_sha256"] = duplicate["papers"]["boundary"]["input_sha256"]
    with pytest.raises(ValueError, match="cross splits"):
        Study.model_validate(duplicate)
    with pytest.raises(ValueError, match="offline only"):
        Study.model_validate({**study.model_dump(), "comparison": "quotation_offline",
                              "reference": "span", "candidate": "copy",
                              "configs": {"span": digest(1), "copy": digest(2)}})
    trial.runs[0].material_sha256 = digest("changed")
    with pytest.raises(ValueError, match="offline material"):
        score(study, trial)
    trial.runs[0].artifact_sha256 = trial.runs[1].artifact_sha256
    with pytest.raises(ValueError, match="duplicate run manifest"):
        score(study, trial)


def write_demo(directory):
    """Persist only explicitly synthetic examples, including the withheld decision."""
    directory.mkdir(parents=True, exist_ok=True)
    study, trial = synthetic()
    study_path = directory / "synthetic-study.json"
    study_path.write_text(study.model_dump_json(indent=2), encoding="utf-8")
    assert main(["plan", str(study_path), "--output", str(directory / "plan.json")]) == 0
    frozen = pin(fixture_index(study))
    index_path = directory / "synthetic-index.json"
    index_path.write_bytes(frozen["artifact_index"])
    for name in ("positive", "negative"):
        if name == "negative":
            run = find(trial)
            run.citation_checks["event"].locator = False
            run.violations["wrong_point"] = 1
        path = directory / (name + "-trial.json")
        path.write_text(trial.model_dump_json(indent=2), encoding="utf-8")
        votes = labels(study, trial)
        if name == "negative":
            for vote in votes:
                if vote.blind_id == blind_id(study, run):
                    vote.points["event"].approved["claim"] = False
        ballots = directory / (name + "-synthetic-reviews.json")
        ballots.write_text(json.dumps([v.model_dump() for v in votes]), encoding="utf-8")
        result = directory / (name + "-result.json")
        assert main(["score", str(study_path), str(path), str(ballots), "--output", str(result),
                     "--artifact-index", str(index_path), "--index-sha256", frozen["index_sha256"]]) == 1
    assert main(["blind", str(study_path), str(path), "--reviewer", "fake-a",
                 "--output", str(directory / "masked.json")]) == 0


def test_cli_positive_negative_and_no_overwrite(tmp_path):
    write_demo(tmp_path)
    matrix = tmp_path / "matrix.json"
    assert main(["matrix", "--output", str(matrix)]) == 0
    guide = json.loads(matrix.read_text(encoding="utf-8"))
    assert guide["contracts"] == list(CONTRACTS) and guide["violations"] == list(VIOLATIONS)
    assert set(guide["schemas"]) == {"Study", "Trial", "Review", "ArtifactIndex"}
    positive = json.loads((tmp_path / "positive-result.json").read_text())
    negative = json.loads((tmp_path / "negative-result.json").read_text())
    assert positive["decision"] == "remain_trial" and positive["kind"] == "synthetic"
    assert positive["index_sha256"] == sha256((tmp_path / "synthetic-index.json").read_bytes()).hexdigest()
    assert negative["decision"] == "stop_and_repair"
    assert "offline.precision.lower_bound_not_established" in negative["limitations"]
    incomplete = json.loads((tmp_path / "negative-trial.json").read_text(encoding="utf-8"))
    incomplete["runs"][0]["tasks"] = {}
    broken = tmp_path / "incomplete.json"
    broken.write_text(json.dumps(incomplete), encoding="utf-8")
    invalid_result = tmp_path / "invalid-result.json"
    with pytest.raises(SystemExit) as exc:
        main(["score", str(tmp_path / "synthetic-study.json"), str(broken),
              "--artifact-index", str(tmp_path / "synthetic-index.json"),
              "--index-sha256", positive["index_sha256"], "--output", str(invalid_result)])
    assert exc.value.code == 2 and not invalid_result.exists()
    for command in (["matrix", "--output", str(tmp_path / "plan.json")],
                    ["inventory", str(tmp_path / "absent")]):
        with pytest.raises(SystemExit) as exc:
            main(command)
        assert exc.value.code == 2
    duplicate = tmp_path / "duplicate.json"
    duplicate.write_text('{"a":1,"a":2}', encoding="utf-8")
    with pytest.raises(SystemExit) as exc:
        main(["plan", str(duplicate)])
    assert exc.value.code == 2
