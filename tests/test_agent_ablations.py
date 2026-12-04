"""Controlled offline diagnostics. No language-model quality is inferred from these tests."""

import json

import pytest

from agent_ablation_fixture import ROOT, run_all


@pytest.fixture(scope="module")
def observed(tmp_path_factory):
    destination = tmp_path_factory.mktemp("ablations") / "run"
    rows = run_all(destination)
    with pytest.raises(FileExistsError):
        run_all(destination)
    return rows


def test_actions_change_order_only_within_each_budget(observed):
    for budget, pair in observed["actions"].items():
        normal, forced = pair["standard"], pair["restricted_actions"]
        for key in ("system_sha256", "tools_sha256", "turn_limit"):
            assert normal[key] == forced[key]
        assert normal["turn_limit"] == int(budget)
        assert normal["status"] == "completed" and normal["verified_close"]
        assert normal["path"] == ["search", "target", "submit", "close"]
        assert forced["path"][:4] == ["search", "distractor", "target", "submit"]
        assert forced["read_chars"] > normal["read_chars"] and forced["distractor_reads"] == 1
        assert normal["cards"] == forced["cards"] == 1
        if budget == "4":
            assert forced["status"] == "partial" and not forced["verified_close"]
            assert forced["failure_codes"] == ["harness.budget.turns_exhausted"]
        else:
            assert forced["status"] == "completed" and forced["verified_close"]
            assert forced["model_dispatches"] == normal["model_dispatches"] + 1


def test_real_binding_disambiguates_repeated_sentence_and_copy_perturbations(observed):
    rows = {r["case"]: r for r in observed["quotation_offline"]["rows"]}
    for name in ("unique", "repeated_first"):
        assert rows[name]["span"] == rows[name]["copy"]
        assert rows[name]["span"]["matched_intent"]
    repeated = rows["repeated_last"]
    assert repeated["span"]["matched_intent"] and not repeated["copy"]["matched_intent"]
    assert repeated["span"]["verbatim"] and repeated["copy"]["verbatim"]
    assert rows["copy_typography_changed"]["copy"]["matched_intent"]
    assert not rows["copy_typography_changed"]["copy"]["verbatim"]
    assert rows["copy_word_changed"]["copy"]["rejections"] == ["builder.quote.unmatched"]
    assert all(rows["no_selection"][arm]["start"] is None for arm in ("span", "copy"))


def test_optional_manual_changes_only_the_prompt_and_load_path(observed):
    arms = observed["skill"]
    assert len({r["tools_sha256"] for r in arms.values()}) == 1
    assert all(r["verified_close"] and r["cards"] == 1 and r["cost"] is None for r in arms.values())
    none, requested, full = (arms[k] for k in ("none", "on_demand", "full"))
    assert none["first_system_chars"] < requested["first_system_chars"] < full["first_system_chars"]
    assert requested["path"] == ["load", *none["path"]]
    assert none["path"] == full["path"]


def test_status_masks_never_change_owner_counts(observed):
    projections = observed["status_projection"]
    assert len(projections) == 8
    assert all((row["owner_dispatches"], row["owner_chars"]) == (1, 4) for row in projections.values())
    final = {k: v["views"][-1] for k, v in projections.items()}
    assert final["off"]["visible_status"] == []
    assert final["append"]["visible_status"] == [1, 2, 3]
    assert final["replace"]["visible_status"] == [3]
    initial, group = ["system", "user"], ["assistant", "tool"]
    assert final["off"]["roles"] == initial + group * 2
    assert final["append"]["roles"] == initial + (group + ["user"]) * 2
    assert final["replace"]["roles"] == initial + group * 2 + ["user"]
    for mode, prefixes in (("off", [0, 2, 4]), ("append", [0, 2, 5]), ("replace", [0, 1, 4])):
        assert [v["unchanged_prefix_messages"] for v in projections[mode]["views"]] == prefixes
    for name, row in final.items():
        if name.startswith("without_"):
            assert row["roles"] == final["append"]["roles"]
            assert row["visible_status"] == final["append"]["visible_status"]
    assert all(row["content_chars"] < final["append"]["content_chars"]
               for name, row in final.items() if name.startswith("without_"))


def test_boundary_counts_and_summary_recovery(observed):
    rows = observed["threshold"]
    assert len(rows) == 18
    for row in rows:
        expected = row["fixture_count"] >= round(row["input_budget"] * row["high_water"])
        assert row["changed"] is expected and row["summary_requests"] == int(expected)
        assert row["restored"] is (True if expected else None)
        assert row["cost"] is None
    assert not observed["invalid_summary"]["changed"] and observed["invalid_summary"]["summary_requests"] == 1
    limits = observed["summary_call_cap"]
    assert not limits["0"]["changed"] and limits["1"]["restored"]
    assert limits["0"]["retained_material_chars"] > limits["1"]["retained_material_chars"]


def test_public_continuation_only_and_archived_results(observed):
    checks = observed["history_protocol"]
    assert checks["public"] == {"model_dispatches": 2, "reads": 1, "status": "completed"}
    assert all(r == {"model_dispatches": 0, "reason": "handoff_required"}
               for r in checks["refusal_checks_only"].values())
    archive = ROOT / "docs/agent-refactor/evaluation-ablations.json"
    frozen = json.loads(archive.read_text(encoding="utf-8"))
    assert frozen["kind"] == observed["kind"] == "synthetic"
    # Fresh edits may change prose lengths or tool schema fingerprints. Keep
    # the historical record unchanged and compare the behavior under test.
    assert frozen["quotation_offline"] == observed["quotation_offline"]
    assert frozen["history_protocol"] == checks
    assert frozen["threshold"] == observed["threshold"]
