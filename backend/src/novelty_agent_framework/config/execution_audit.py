"""Describe the typed entrypoints' wiring without dispatching models or tools.

An owner names a check inside the stated scope. It cannot prove that a server
accepted a request, that a tool was offered on a turn, or that I/O outside
that scope consumed the same quota.
"""
from __future__ import annotations

from typing import Any, Mapping

from backend.env.context_admission import diagnostic_endpoint
from backend.env.model_switch import MODEL_ORDER

from .schemas import ApplicationConfig


GRAPH_ENTRIES = {"workflow", "standard_full_workflow", "paper_input", "full_workflow", "full_workflow_resume",
                 "workflow_service", "web_pdf", "web_paper_input"}
PDF_ENTRIES = {"full_workflow", "web_pdf"}


def compatible_audit(previous: Mapping[str, Any], current: Mapping[str, Any]) -> bool:
    """Allow an outer run to construct its graph, never the reverse."""
    old, new = previous["entrypoint"], current["entrypoint"]
    if old == new:
        return previous == current
    if new == "standard_full_workflow" and old in {"workflow_service", "paper_input", "full_workflow"}:
        return not current["runtime_controls_supplied"] and all(
            previous["roles"].get(name) == target for name, target in current["roles"].items()
        )
    # Existing offline callers use free-form labels for snapshots and rechecks.
    known = GRAPH_ENTRIES | {"single_task"}
    return old not in known and new not in known and {**current, "entrypoint": old} == previous


def entry_scope(entrypoint: str, active_roles: tuple[str, ...] | None = None,
                include_processing: bool | None = None) -> tuple[tuple[str, ...] | None, bool]:
    """Use the same defaults for validation and for the archived projection."""
    if active_roles is None and entrypoint == "single_task":
        active_roles = ("researcher",)
    if include_processing is None:
        include_processing = entrypoint in PDF_ENTRIES
    return active_roles, include_processing


def enabled_roles(config: ApplicationConfig) -> dict[str, Any]:
    roles = {name: getattr(config, name) for name in
             ("researcher", "search_planner", "coordinator", "point_extractor")}
    if config.reviewer and config.reviewer.enabled:
        roles["reviewer"] = config.reviewer
    return roles


def processing_models(config: ApplicationConfig) -> dict[str, str]:
    options = config.project.processing
    return {key: options[key] for key in ("llm_model", "ocr_model")
            if options.get(key) and (key != "ocr_model" or options["ocr_fallback_enabled"])}


def _target(config: ApplicationConfig, alias: str) -> dict[str, Any]:
    profile = config.models[alias]
    later = MODEL_ORDER[MODEL_ORDER.index(alias) + 1:] if alias in MODEL_ORDER else ()
    return {
        "alias": alias, "provider": profile.provider, "model": profile.model,
        "base_url": diagnostic_endpoint(profile.base_url),
        "context_window": profile.context_window,
        "context_admission": profile.context_admission.mode,
        "approval_required_fallbacks": [name for name in later if name in config.models],
    }


def _limits(config: ApplicationConfig, entrypoint: str, roles: set[str],
            controls: Mapping[str, Any]) -> dict[str, Any]:
    graph = entrypoint in GRAPH_ENTRIES
    manager = graph or entrypoint == "single_task"
    workflow = config.project.workflow
    debug = config.project.runtime_debug
    physical = "RuntimeArtifactManager.reserve_provider_request" if manager else None

    # Only name stages with an identified provider path. A configured spelling
    # alone does not establish that the graph reaches it or propagates context.
    provider_stages = set()
    if "researcher" in roles:
        provider_stages.add("run_research_task")
    if graph and workflow.metadata_verification_enabled:
        provider_stages.add("validate_evidence")

    def limit(value: Any, scope: str, owner: str | None) -> dict[str, Any]:
        return {"configured": value, "scope": scope, "owner": owner}

    # The service only installs this separate reservation ledger with an RMB
    # cap. Its default max_attempts value by itself cannot enforce a limit.
    cap = controls.get("model_budget_rmb")
    attempts = controls.get("model_max_attempts")
    ledger = "RunModelBudget" if entrypoint == "workflow_service" and cap is not None else None
    return {
        "max_rounds": {
            **limit(workflow.max_rounds, "including_initial_round",
                    "NoveltyWorkflow._plan_supplement" if graph else None),
            "max_supplement_rounds": workflow.max_rounds - 1 if graph else None,
        },
        "max_model_calls": limit(debug.max_model_calls, "active_runtime_manager",
                                 "RuntimeArtifactManager.record_model_call" if manager else None),
        **{name: limit(value, "active_runtime_manager", "RuntimeArtifactManager" if manager else None)
           for name, value in (
               ("max_run_model_tokens", debug.max_run_model_tokens),
               ("max_run_model_cost_rmb", str(debug.max_run_model_cost_rmb)
                if debug.max_run_model_cost_rmb is not None else None),
               ("max_run_seconds", debug.max_run_seconds),
           ) if value is not None},
        "provider_default": limit(debug.max_physical_provider_requests,
                                  "stage_invocation_task", physical),
        "provider_stages": {
            name: limit(value, "stage_invocation_task", physical if name in provider_stages else None)
            for name, value in debug.provider_request_limits_by_stage.items()
        },
        "all_physical_requests": limit(debug.max_run_provider_requests, "whole_run",
                                       physical if debug.max_run_provider_requests is not None else None),
        "provider_totals_by_stage": {name: limit(value, "stage_across_run", physical if name in provider_stages else None)
                                     for name, value in debug.provider_totals_by_stage.items()},
        "provider_totals_by_source": {name: limit(value, "provider_across_run", physical)
                                      for name, value in debug.provider_totals_by_source.items()},
        "model_budget_rmb": limit(cap, "web_run_reservations", ledger),
        "model_max_attempts": limit(attempts, "web_run_reservations",
                                    ledger if attempts is not None else None),
    }


def execution_audit(config: ApplicationConfig, *, entrypoint: str,
                    active_roles: tuple[str, ...] | None = None,
                    include_processing: bool | None = None,
                    runtime_controls: Mapping[str, Any] | None = None) -> dict[str, Any]:
    active_roles, include_processing = entry_scope(entrypoint, active_roles, include_processing)
    roles = {name: {**_target(config, role.model.alias), "execution_mode": role.execution_mode}
             for name, role in enabled_roles(config).items()
             if active_roles is None or name in active_roles}
    debug = config.project.runtime_debug
    metered = (entrypoint in GRAPH_ENTRIES or entrypoint == "single_task") and (
        debug.max_run_model_tokens is not None or debug.max_run_model_cost_rmb is not None
    )
    for target in roles.values():
        if target["execution_mode"] == "standard" or metered:
            admission = config.models[target["alias"]].context_admission
            target["context_admission"] = "enforce"
            target["on_unavailable"] = "reject"
            target["context_counter"] = (
                "hosted_text_estimate" if admission.counter == "none" and admission.hosted_text_estimate
                else admission.counter
            )
    if entrypoint == "full_workflow_resume" and "point_extractor" in roles:
        # The factory still builds and checks this client. The experiment
        # replaces it only after loading and validating its saved points.
        roles["point_extractor"]["planned_use"] = "replaced_by_persisted_points"
    outside = []
    if include_processing:
        roles.update({f"processing.{field}": _target(config, alias)
                      for field, alias in processing_models(config).items()})
        outside.append("pdf_processing")
    if entrypoint in {"paper_input", "full_workflow"}:
        outside.append("reference_bootstrap_before_graph")

    registry = None
    if "researcher" in roles:
        tools = config.researcher.tools
        names = ["reference_search", "database_search"]
        names.extend(name for name in ("web_search", "browser") if getattr(tools, name).enabled)
        names.append("reader")
        if config.researcher.execution_mode == "standard":
            names.extend(["submit_evidence", "load_skill"])
            if config.researcher.standard.todos_enabled:
                names.extend(["rewrite_todo_list", "update_todo_status"])
            names.sort()
        registry = {
            "tools": names,
            "sources": [name for name, source in tools.database_search.providers.items()
                        if source.get("enabled") is True and not source.get("testing_only")],
        }
    return {
        "basis": "configured_wiring_only", "entrypoint": entrypoint,
        "runtime_controls_supplied": runtime_controls is not None,
        "roles": roles, "researcher_registry": registry,
        "limits": _limits(config, entrypoint, set(roles), runtime_controls or {}),
        "outside_runtime_manager": outside,
    }
