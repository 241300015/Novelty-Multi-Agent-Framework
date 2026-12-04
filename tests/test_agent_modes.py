"""Compatibility of explicit role migrations with split-file defaults."""

import hashlib
from pathlib import Path

import pytest

from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.config.experiment import configured_prompt_names, preflight_config
from novelty_agent_framework.config.loader import legacy_shape
from novelty_agent_framework.config.schemas import ApplicationConfig


ROLES = ("researcher", "reviewer", "point_extractor", "coordinator", "search_planner")


def load(**overrides):
    return load_application_config(environ={}, overrides=overrides)


def test_legacy_stays_default_and_one_role_can_migrate():
    old = load()
    assert all(getattr(old, k).execution_mode == "legacy" for k in ROLES)
    assert old.researcher.harness.text_choices and old.reviewer.controlled_reading
    new = load(researcher={"execution_mode": "standard"})
    assert not new.researcher.harness.guided_reading
    assert not new.researcher.harness.text_choices
    assert new.reviewer == old.reviewer
    assert new.project.runtime_debug.trajectory == "metadata"
    assert configured_prompt_names(new)["researcher"] == {"research": "standard/researcher"}
    assert new._resolution["field_sources"]["researcher.harness.guided_reading"] == "standard_contract"
    assert legacy_shape(new)["task_researcher"]["execution_mode"] == "standard"


@pytest.mark.parametrize(("role", "conflict"), [
    ("researcher", {"prompt": "research/choice_only"}),
    ("researcher", {"harness": {"guided_reading": True}}),
    ("researcher", {"harness": {"enable_evidence_checkpoint": True}}),
    ("researcher", {"tools": {"database_search": {"full_text_limit_per_task": 1}}}),
    ("reviewer", {"controlled_reading": True}),
    ("reviewer", {"support_prompt": "reviewer/review_support"}),
    ("point_extractor", {"harness": {"reader_prompt": "extractor/reader_choices"}}),
    ("coordinator", {"prompt_names": {"supplement": "coordinator/supplement"}}),
    ("search_planner", {"strategy_mode": "legacy_tiers"}),
])
def test_explicit_conflicting_contract_is_rejected(role, conflict):
    with pytest.raises(ValueError, match="standard"):
        load(**{role: {"execution_mode": "standard", **conflict}})


def test_all_modes_roundtrip_and_reject_post_load_mutation():
    config = load(**{role: {"execution_mode": "standard"} for role in ROLES})
    assert all(name.startswith("standard/") for ops in configured_prompt_names(config).values()
               for name in ops.values())
    data = config.model_dump(mode="json")
    assert ApplicationConfig.model_validate(data).model_dump(mode="json") == data
    config.researcher.harness.text_choices = True
    with pytest.raises(ValueError):
        preflight_config(config, environ={})


def test_profile_conflict_is_not_hidden_by_inherited_default(tmp_path):
    profile = tmp_path / "mixed.json"
    profile.write_text('{"reviewer":{"controlled_reading":true}}')
    with pytest.raises(ValueError, match="standard"):
        load_application_config(environ={}, profile_path=profile,
                                overrides={"reviewer": {"execution_mode": "standard"}})
    with pytest.raises(ValueError, match="standard"):
        load(researcher={"prompt": "standard/researcher"})
    with pytest.raises(ValueError, match="trajectory"):
        load(researcher={"execution_mode": "standard"}, project={"runtime_debug": {"trajectory": "off"}})


def test_agent_overlay_separates_rollout_from_deployment_and_records_sources(tmp_path):
    profiles = Path(__file__).resolve().parents[1] / "config/profiles"
    path = profiles / "agent-status.json"
    config = load_application_config(profile_path=profiles / "openai-gpt6-luna.json",
                                     environ={"NOVELTY_AGENT_PROFILE": str(path)})
    assert config.researcher.standard.todos_enabled and config.reviewer.standard.status_mode == "append"
    assert legacy_shape(config)["task_researcher"]["standard"]["todos_enabled"]
    assert config._resolution["sources"]["agent_profile"]["sha256"] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert config._resolution["field_sources"]["researcher.standard.todos_enabled"] == "agent_profile"
    assert not [i for i in preflight_config(config, environ={"OPENAI_API_KEY": "synthetic"})
                if i["severity"] == "error"]
    isolated = load_application_config(environ={}, agent_profile_path=profiles / "agent-researcher.json")
    assert isolated.reviewer.execution_mode == "legacy"
    assert isolated.researcher.execution_mode == "standard"
    wrong = tmp_path / "wrong.json"
    wrong.write_text('{"researcher":{"model":{"alias":"other"}}}')
    with pytest.raises(ValueError, match="agent profile"):
        load_application_config(environ={}, agent_profile_path=wrong)


@pytest.mark.parametrize(("role", "mode", "options"), [
    ("researcher", "legacy", {"status_mode": "append"}),
    ("reviewer", "standard", {"todos_enabled": True}),
    ("search_planner", "standard", {"status_mode": "append"}),
    ("researcher", "standard", {"status_mode": "replace"}),
    ("researcher", "standard", {"status_mode": "replace", "allow_status_replace": True,
                                "compression": {"enabled": True}}),
])
def test_unsupported_options_fail_before_dispatch(role, mode, options):
    with pytest.raises(ValueError):
        load(**{role: {"execution_mode": mode, "standard": options}})


def test_compatibility_mapping_cannot_skip_typed_preflight(tmp_path):
    from novelty_agent_framework.config import build_workflow
    from novelty_agent_framework.config.experiment import ConfigurationPreflightError

    raw = legacy_shape(load(researcher={"execution_mode": "standard"}))
    with pytest.raises(ConfigurationPreflightError):
        build_workflow(raw, output_root=tmp_path)
    raw["task_researcher"]["guided_reading"] = True
    with pytest.raises(ValueError, match="conflicting standard"):
        build_workflow(raw, output_root=tmp_path)
    del raw["standard_application"]
    with pytest.raises(ValueError, match="typed role"):
        build_workflow(raw, output_root=tmp_path)


def test_standard_builder_checks_frozen_settings_and_templates(tmp_path, monkeypatch):
    from novelty_agent_framework.config import build_workflow
    from novelty_agent_framework.config.experiment import prepare_startup

    monkeypatch.setenv("OPENAI_API_KEY", "synthetic")
    profiles = Path(__file__).resolve().parents[1] / "config/profiles"
    config = load_application_config(environ={}, profile_path=profiles / "openai-gpt6-luna.json",
                                     agent_profile_path=profiles / "agent-standard.json")
    frozen = prepare_startup(config, entrypoint="single_task", output_root=tmp_path, require_reviewer=False)
    config.researcher.harness.max_turns += 1
    with pytest.raises(ValueError, match="configuration changed"):
        build_workflow(config, output_root=tmp_path)
    config.researcher.harness.max_turns -= 1
    root = Path(frozen["code"]["source_snapshot"]["path"])
    (root / "source/backend/src/novelty_agent_framework/prompts/standard/shared.md").write_text("edited")
    with pytest.raises(ValueError, match="checksum"):
        build_workflow(config, output_root=tmp_path)
