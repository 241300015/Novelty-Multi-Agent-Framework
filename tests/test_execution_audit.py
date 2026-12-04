"""Offline startup evidence for the shipped, typed entrypoints."""
import json
from pathlib import Path
import sys

import pytest

from novelty_agent_framework.config import (
    build_model_registry, build_standard_full_workflow, build_workflow, load_application_config,
)
from novelty_agent_framework.config.experiment import (
    freeze_config, preflight_config, prepare_startup, verify_startup_snapshot,
)


@pytest.fixture
def config():
    return load_application_config(environ={})


def test_single_task_records_only_researcher_and_does_not_claim_workflow_limits(config):
    report = freeze_config(config, entrypoint="single_task")["execution_audit"]
    assert list(report["roles"]) == ["researcher"]
    assert report["researcher_registry"] == {
        "tools": ["reference_search", "database_search", "reader"], "sources": ["arxiv"]
    }
    limits = report["limits"]
    assert limits["max_rounds"]["owner"] is None
    assert limits["max_model_calls"]["owner"] == "RuntimeArtifactManager.record_model_call"
    assert limits["max_model_calls"]["configured"] == 210
    assert limits["provider_stages"]["run_research_task"]["configured"] == 16
    assert limits["provider_stages"]["validate_evidence"]["owner"] is None


def test_graph_projection_tracks_overrides_and_matches_registry_order(config, tmp_path):
    config.coordinator.model.alias = "deepseek-flash"
    config.researcher.tools.browser.enabled = True
    config.project.workflow.max_rounds = 3
    config.project.runtime_debug.provider_request_limits_by_stage["not_a_stage"] = 1
    report = freeze_config(config, entrypoint="paper_input")["execution_audit"]
    roles = report["roles"]
    assert set(roles) == {"point_extractor", "coordinator", "search_planner", "researcher", "reviewer"}
    registry = build_model_registry(config)
    for name, target in roles.items():
        client = registry.client_for(getattr(config, name).model.alias)
        assert target["model"] == client.profile.model
        assert target["base_url"] == client.profile.base_url
        assert target["approval_required_fallbacks"] == [p.alias for p in client._fallback_profiles]
    assert "browser" in report["researcher_registry"]["tools"]
    workflow = build_workflow(config, output_root=tmp_path)
    assert report["researcher_registry"]["tools"] == list(workflow.services.task_researcher.tools.names)
    limits = report["limits"]
    assert limits["max_rounds"]["max_supplement_rounds"] == 2
    assert limits["provider_default"]["scope"] == "stage_invocation_task"
    assert limits["provider_default"]["configured"] == 48
    assert limits["provider_stages"]["validate_evidence"]["configured"] == 40
    assert limits["provider_stages"]["validate_evidence"]["owner"] == (
        "RuntimeArtifactManager.reserve_provider_request"
    )
    assert limits["provider_stages"]["not_a_stage"]["owner"] is None
    assert limits["all_physical_requests"]["owner"] is None
    assert limits["model_budget_rmb"]["owner"] is None


def test_pdf_processing_and_unknown_entrypoint_never_infer_whole_run_caps(config):
    full = freeze_config(config, entrypoint="full_workflow")["execution_audit"]
    assert "processing.llm_model" in full["roles"]
    assert "processing.ocr_model" not in full["roles"]
    assert full["limits"]["max_model_calls"]["scope"] == "active_runtime_manager"
    assert "pdf_processing" in full["outside_runtime_manager"]
    unknown = freeze_config(config, entrypoint="custom")["execution_audit"]
    assert unknown["limits"]["max_model_calls"]["owner"] is None
    assert unknown["limits"]["max_rounds"]["owner"] is None
    assert unknown["limits"]["provider_stages"]["run_research_task"]["owner"] is None


@pytest.mark.parametrize("cap,expected", [(None, None), ("12.50", "RunModelBudget")])
def test_web_controls_and_processing_are_checked_in_the_saved_snapshot(
        config, tmp_path, monkeypatch, cap, expected):
    for name in ("LOCAL_VLLM_API_KEY", "SILICONFLOW_API_KEY"):
        monkeypatch.setenv(name, "synthetic-secret")
    config.project.processing["ocr_fallback_enabled"] = True
    config.models["local-qwen2.5-7b"].base_url = (
        "https://user:synthetic-secret@example.test/v1?opaque=synthetic-secret#synthetic-secret"
    )
    frozen = prepare_startup(
        config, output_root=tmp_path, entrypoint="workflow_service", include_processing=True,
        runtime_controls={"model_budget_rmb": cap, "model_max_attempts": 80},
    )
    assert "synthetic-secret" not in json.dumps(frozen)
    report = frozen["execution_audit"]
    assert report["roles"]["researcher"]["base_url"] == "https://example.test/v1"
    assert report["roles"]["processing.ocr_model"]["alias"] == "deepseek-ocr"
    assert report["roles"]["processing.ocr_model"]["model"] == "deepseek-ai/DeepSeek-OCR"
    assert report["limits"]["model_budget_rmb"]["owner"] == expected
    assert report["limits"]["model_max_attempts"]["owner"] == expected
    directory = Path(frozen["code"]["source_snapshot"]["path"])
    with pytest.raises(ValueError, match="scope or budget changed"):
        prepare_startup(config, output_root=tmp_path, entrypoint="workflow_service",
                        include_processing=True,
                        runtime_controls={"model_budget_rmb": "13.00", "model_max_attempts": 80})
    # Web builds the graph from its already-frozen outer snapshot.
    reused = prepare_startup(config, output_root=tmp_path, entrypoint="standard_full_workflow")
    assert reused["execution_audit"] == report
    saved = directory / "execution-audit.json"
    assert report == json.loads(saved.read_text())
    manifest = directory / "manifest.json"
    original = manifest.read_text()
    manifest.write_text(json.dumps({**json.loads(original), "execution_audit": {}}))
    with pytest.raises(ValueError, match="execution audit mismatch"):
        verify_startup_snapshot(directory)
    manifest.write_text(original)
    saved.write_text("{}")
    with pytest.raises(ValueError, match="checksum mismatch"):
        verify_startup_snapshot(directory)


def test_disabled_metadata_and_reviewer_cannot_claim_coverage(config):
    config.project.workflow.metadata_verification_enabled = False
    config.reviewer.enabled = False
    report = freeze_config(config, entrypoint="web_paper_input")["execution_audit"]
    assert "reviewer" not in report["roles"]
    assert "processing.llm_model" not in report["roles"]
    assert report["limits"]["provider_stages"]["validate_evidence"]["owner"] is None
    assert not report["runtime_controls_supplied"]
    assert report["limits"]["model_max_attempts"]["owner"] is None


def test_reviewer_card_and_summary_templates_are_frozen_and_checked(config):
    selected = freeze_config(config)["selected_prompts"]["reviewer"]
    assert selected["summary"]["name"] == "reviewer/summarize_reviews"
    assert selected["card"]["name"] == config.reviewer.support_prompt
    config.reviewer.support_prompt = "missing"
    issues = preflight_config(config, environ={"LOCAL_VLLM_API_KEY": "synthetic"})
    assert any(item["path"] == "reviewer.card" and item["code"] == "prompt_missing"
               for item in issues)
    config.reviewer.controlled_reading = False
    selected = freeze_config(config)["selected_prompts"]["reviewer"]
    assert selected["card"]["name"] == "reviewer/review_card"


@pytest.mark.parametrize("entrypoint", ["single_task", "paper_input", "workflow_service"])
def test_graph_rejects_a_snapshot_covering_only_the_researcher(config, tmp_path, monkeypatch, entrypoint):
    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "synthetic")
    prepare_startup(config, output_root=tmp_path, entrypoint=entrypoint,
                    active_roles=("researcher",), require_reviewer=False)
    with pytest.raises(ValueError, match="scope or budget changed"):
        build_standard_full_workflow(config, output_root=tmp_path)


@pytest.mark.parametrize("mode", ["fresh", "resume", "changed_pdf"])
def test_pdf_experiment_freezes_inputs_and_model_selection(config, tmp_path, monkeypatch, mode):
    from scripts import run_full_pipeline_experiment as experiment

    monkeypatch.setenv("LOCAL_VLLM_API_KEY", "synthetic")
    monkeypatch.setattr(experiment, "PROJECT_ROOT", tmp_path)
    monkeypatch.setattr(experiment, "EXPERIMENT_DIR", tmp_path / "experiment")
    monkeypatch.setattr(experiment, "_load_dev_env", lambda: None)
    monkeypatch.setattr(experiment, "load_application_config", lambda: config)
    monkeypatch.setattr(experiment.subprocess, "check_output", lambda *args, **kwargs: "offline")
    config.project.runtime_debug.output_root = str(tmp_path / "output")
    pdf = tmp_path / "paper.pdf"
    original = b"%PDF-1.4\n"
    pdf.write_bytes(original)
    argv = ["run_full_pipeline_experiment.py", "--pdf", str(pdf), "--paper-id", "p"]
    if mode == "resume":
        argv.append("--resume")
        # Stop after the startup snapshot when the experiment checks the
        # persisted parser. No model, parser or reference service is called.
        for name, value in {
            "paper-input/others/paper.json": {"paper_id": "p", "title": "Paper", "full_text": "body",
                                             "metadata": {"source": "other"}},
            "novelty-points.json": {}, "subject_references/bootstrap.json": {},
        }.items():
            target = tmp_path / "outputs/p" / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(value))

    def stop_before_processing(*args):
        if mode == "changed_pdf":
            pdf.write_bytes(original + b"changed")
            return None
        raise RuntimeError("offline stop before processing")

    monkeypatch.setattr(experiment, "_configure_processor", stop_before_processing)
    monkeypatch.setattr(sys, "argv", argv)
    assert experiment.main() == 1
    metrics = json.loads((experiment.EXPERIMENT_DIR / "metrics.json").read_text())
    expected = {"resume": "not MinerU", "fresh": "offline stop", "changed_pdf": "PDF changed"}
    assert expected[mode] in metrics["error"]
    directory = Path(metrics["startup"]["path"])
    assert verify_startup_snapshot(directory)
    report = json.loads((directory / "execution-audit.json").read_text())
    assert report["limits"]["max_rounds"]["configured"] == 1
    if mode == "resume":
        assert report["entrypoint"] == "full_workflow_resume"
        assert "processing.llm_model" not in report["roles"]
        assert report["roles"]["point_extractor"]["planned_use"] == "replaced_by_persisted_points"
        assert {p.name for p in (directory / "inputs").iterdir()} == {
            "paper.json", "novelty-points.json", "bootstrap.json",
        }
    else:
        assert report["entrypoint"] == "full_workflow"
        assert "processing.llm_model" in report["roles"]
        assert "point_extractor" in report["roles"]
        assert (directory / "inputs/primary-input.pdf").read_bytes() == original


@pytest.mark.parametrize("profile", ["local-dev-4b", "openai-gpt6-luna"])
def test_standard_preflight_audits_estimate_and_rejects_unusable_or_absent_bound(profile):
    profiles = Path(__file__).resolve().parents[1] / "config/profiles"
    config = load_application_config(environ={}, profile_path=profiles / f"{profile}.json",
                                     agent_profile_path=profiles / "agent-standard.json")
    role = freeze_config(config, entrypoint="paper_input")["execution_audit"]["roles"]["search_planner"]
    assert (role["context_admission"], role["on_unavailable"], role["context_counter"]) == (
        "enforce", "reject", "hosted_text_estimate",
    )

    def codes():
        return {issue["code"] for issue in preflight_config(
            config, environ={}, active_roles=("search_planner",),
        )}

    assert "standard_text_estimate" in codes()
    assert "standard_context_budget_conflict" not in codes()
    model = config.models[role["alias"]]
    estimate = model.context_admission.hosted_text_estimate
    model.context_admission.hosted_text_estimate = estimate.model_copy(
        update={"error_upper_bound_tokens": model.context_window}
    )
    assert "standard_context_budget_conflict" in codes()
    model.context_admission.hosted_text_estimate = None
    assert "context_counter_required" in codes()
    assert "standard_text_estimate" not in codes()
