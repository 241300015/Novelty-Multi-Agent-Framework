"""Resolve role contracts before Pydantic fills legacy defaults.

Only inherited settings in the bundled split files may be replaced. Intent
from a custom file, profile or override survives until conflict validation.
"""

from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, Field, model_validator

from .context_options import CompressionOptions

ExecutionMode = Literal["legacy", "standard"]
ResearchDirective = Literal["retry_request", "change_provider", "fetch_fulltext", "read_artifact",
                            "replan_query", "research_gap"]


class StandardOptions(BaseModel):
    """Role settings. Replacing sent context requires deployment-specific approval."""

    model_config = ConfigDict(extra="forbid", strict=True, hide_input_in_errors=True)

    status_mode: Literal["off", "append", "replace"] = "off"
    allow_status_replace: bool = False
    todos_enabled: bool = False
    recovery_auxiliary_tools: dict[ResearchDirective, list[Literal["load_skill", "todos"]]] = Field(default_factory=dict)
    compression: CompressionOptions = Field(default_factory=CompressionOptions)

    @model_validator(mode="after")
    def check_replacement(self):
        if self.status_mode == "replace" and not self.allow_status_replace:
            raise ValueError("replace requires verified deployment support and allow_status_replace")
        if self.status_mode == "replace" and self.compression.enabled:
            raise ValueError("status replacement cannot be combined with compression")
        for names in self.recovery_auxiliary_tools.values():
            if len(set(names)) != len(names) or ("todos" in names and not self.todos_enabled):
                raise ValueError("recovery helpers must be unique and enabled for the role")
        return self


# These are fixed for the first standard version. Keep the resolved values
# serializable so a frozen configuration can be validated without its origins.
CONTRACTS = {
    "researcher": {
        "prompt": "standard/researcher",
        "harness.guided_reading": False,
        "harness.text_choices": False,
        "harness.enable_evidence_checkpoint": False,
        "harness.runtime_state_projection": False,
        "harness.reuse_reader_results": False,
    },
    "reviewer": {
        "controlled_reading": False,
        "prompt": "standard/reviewer_summary",
        "support_prompt": "standard/reviewer_card",
    },
    "point_extractor": {
        "harness.generate_prompt": "standard/extractor_generate",
        "harness.review_prompt": "standard/extractor_review",
        "harness.correction_prompt": "standard/extractor_correct",
        "harness.reader_prompt": "",  # paper_read has no separate model prompt
    },
    "search_planner": {
        "strategy_mode": "independent_routes",
        "routes_prompt": "standard/planner_routes",
        "prompt": "standard/planner_routes",
    },
    "coordinator": {
        "prompt_names.supplement": "standard/coordinator_supplement",
        "prompt_names.synthesize": "standard/coordinator_synthesize",
        "prompts": [],
    },
}


def has_standard_roles(config: Any) -> bool:
    return any(getattr(getattr(config, role), "execution_mode", None) == "standard" for role in CONTRACTS)


def resolve_modes(raw: dict, origins: dict[str, str], *, custom_files: set[str]) -> None:
    migrate = False
    for role, fields in CONTRACTS.items():
        config = raw.get(role)
        if not isinstance(config, dict) or config.get("execution_mode") != "standard":
            continue
        migrate = True
        for path, expected in fields.items():
            parent = config
            *parts, key = path.split(".")
            for part in parts:
                parent = parent.setdefault(part, {})
                if not isinstance(parent, dict):
                    raise ValueError(f"invalid standard {role}.{part}")
            name = f"{role}.{path}"
            inherited = role not in custom_files and origins.get(name) == "split_files"
            if key in parent and not inherited:
                if parent[key] != expected:
                    raise ValueError(f"standard {role} conflicts with explicit {name}")
                continue
            parent[key] = [] if isinstance(expected, list) else expected
            origins[name] = "standard_contract"
    if migrate:
        debug = raw["project"].setdefault("runtime_debug", {})
        if "trajectory" not in debug:
            debug["trajectory"] = "metadata"
            origins["project.runtime_debug.trajectory"] = "standard_contract"


def validate_modes(config: Any) -> None:
    debug = config.project.runtime_debug
    if debug.public_resume_ttl_seconds is not None and (not debug.enabled or debug.trajectory != "approved"):
        raise ValueError("public resume requires explicitly approved detailed replay")
    for role, fields in CONTRACTS.items():
        settings = getattr(config, role)
        if settings is None:
            continue
        standard = settings.execution_mode == "standard"
        options = settings.standard
        if not standard and options != StandardOptions():
            raise ValueError(f"{role}.standard requires standard execution_mode")
        if (options.todos_enabled or options.recovery_auxiliary_tools) and role != "researcher":
            raise ValueError("only standard researcher exposes TODO or research recovery tools")
        if role == "search_planner" and options.status_mode != "off":
            raise ValueError("single submission planner has no status bar")
        if role == "search_planner" and options.compression.enabled:
            raise ValueError("single submission planner has no history to compress")
        for path, expected in fields.items():
            value = settings
            for name in path.split("."):
                value = getattr(value, name)
            if standard and value != expected:
                raise ValueError(f"standard {role} conflicts with {path}")
            if not standard and isinstance(value, str) and value.startswith("standard/"):
                raise ValueError(f"{role}.{path} requires standard execution_mode")
        if standard:
            if role == "researcher" and settings.tools.database_search.full_text_limit_per_task != 0:
                raise ValueError("standard discovery requires full_text_limit_per_task=0; choose records explicitly")
            if config.project.runtime_debug.trajectory == "off":
                raise ValueError("standard agents require a trajectory for budget and receipt reconciliation")
            if role != "search_planner" and settings.model.tool_choice not in (None, "auto"):
                raise ValueError(f"standard {role} requires automatic tool choice")
