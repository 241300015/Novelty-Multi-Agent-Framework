"""The standard workflow publishes only the checked report of a settled run."""

from __future__ import annotations

import re
import shutil
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory

from ..core.errors import WorkflowExecutionError
from ..core.runtime_artifacts import current_runtime_artifacts
from ..persistence import _atomic_write_json, paper_workspace
from ..report_inputs import check_report_approval, load_verified_report_inputs, report_digest, withhold_report
from ..schemas.domain import NoveltyReport, ReportNarrativeDraft
from ..tools.renderer import render_report
from .state import NoveltyState, NoveltyWorkflowServices


def uses_standard_role(services: NoveltyWorkflowServices) -> bool:
    roles = (services.point_extractor, services.coordinator, services.search_planner,
             services.task_researcher, services.reviewer)
    return any(getattr(owner, "execution_mode", None) == "standard"
               for role in roles for owner in (role, getattr(role, "config", None)))


def record_material_stop(root: Path, failure) -> None:
    """Record bounded diagnostics even when model transcript retention is off."""
    runtime = current_runtime_artifacts()
    if not runtime or not re.fullmatch(r"[A-Za-z0-9_-]+", runtime.run_id):
        return
    workspace = paper_workspace(runtime.paper_id, output_root=root)
    path = workspace / "recovery" / runtime.run_id / "report-materials.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    _atomic_write_json(path, {"schema_version": 1, "status": "blocked", **failure.detail})


def _pending(state: NoveltyState) -> list[str]:
    runtime = current_runtime_artifacts()
    pending = runtime.publication_pending() if runtime else []
    for result in state.get("task_research_results", []):
        for close in result.card_generation_audit:
            if close.get("kind") != "research_close":
                continue
            reason = close.get("interruption")
            if reason in {"record_failed", "dispatch_unresolved", "reconciliation_required"} or (
                close.get("recovery") or {}
            ).get("pending"):
                pending.append(f"research/{close.get('invocation_id') or result.task_id}")
    return sorted(set(pending))


class _Unsettled(WorkflowExecutionError):
    def __init__(self, pending: list[str]):
        super().__init__("Gate B 发布条件未满足")
        self.pending = pending


def require_approval(state: NoveltyState, audit: dict) -> None:
    runtime = current_runtime_artifacts()
    paper_id, run_id = state["paper"].paper_id, state["run_id"]
    if runtime and (runtime.run_id != run_id or runtime.paper_id != paper_id):
        raise WorkflowExecutionError("Gate B 运行身份不一致")
    check_report_approval(paper_id=paper_id, run_id=run_id,
                          report=state["report"].model_dump(mode="json"), audit=audit)
    if pending := _pending(state):
        raise _Unsettled(pending)


def render_approved_reports(state: NoveltyState, root: Path, audit: dict) -> dict[str, str]:
    """Prepare both templates before replacing either public file."""
    workspace = paper_workspace(state["paper"], output_root=root)
    paths = {name: workspace / "report" / f"{workspace.name}-{suffix}.md"
             for name, suffix in (("default", "report"), ("concise", "concise"))}
    # A sibling of report/ keeps the same relative links to the source files.
    with TemporaryDirectory(prefix=".render-report-", dir=workspace) as temporary:
        staged = Path(temporary)
        for template, path in paths.items():
            require_approval(state, audit)
            render_report(paper_name=state["paper"].paper_id, output_root=root,
                          expected_run_id=state["run_id"], expected_report_sha256=audit["report_sha256"],
                          template_name=template, save_path=staged / path.name)
        require_approval(state, audit)
        index, _ = load_verified_report_inputs(workspace)
        if (index["run_id"] != state["run_id"] or not index.get("require_gate_b")
                or index.get("approved_report_sha256") != audit["report_sha256"]):
            raise WorkflowExecutionError("渲染期间报告版本已变化")
        replaced = []
        try:
            for path in paths.values():
                if path.is_file():
                    shutil.copy2(path, staged / f"prior-{path.name}")
                (staged / path.name).replace(path)
                replaced.append(path)
        except OSError:
            for path in replaced:
                prior = staged / f"prior-{path.name}"
                if prior.exists():
                    prior.replace(path)
                else:
                    path.unlink(missing_ok=True)
            raise
    return {name: str(path) for name, path in paths.items()}


@contextmanager
def publication_step(state: NoveltyState, root: Path, stage: str, audit: dict, *,
                     required: bool, candidate=None):
    """Keep a failed candidate private to its run, including with debug disabled."""
    if not required:
        yield
        return
    try:
        yield
    except Exception as exc:
        # A mismatched state must never write into the run it mistakenly names.
        runtime = current_runtime_artifacts()
        run_id = runtime.run_id if runtime else state.get("run_id", "")
        paper_id = runtime.paper_id if runtime else state["paper"].paper_id
        if not re.fullmatch(r"[A-Za-z0-9_-]+", run_id):
            raise WorkflowExecutionError(f"Gate B {stage} 失败，缺少有效的恢复运行标识") from exc
        value = candidate if candidate is not None else state.get("report")
        # Never store an arbitrary model response that failed to become a typed draft.
        report = value.model_dump(mode="json") if isinstance(value, (NoveltyReport, ReportNarrativeDraft)) else None
        digest = report_digest(report) if report is not None else None
        pending = exc.pending if isinstance(exc, _Unsettled) else _pending(state)
        reason = f"{stage.split('/')[0]}_failed"
        if "budget/run_deadline_exhausted" in pending:
            reason = "run_deadline_exhausted"
        elif pending:
            reason = "reconciliation_required"
        elif audit.get("validation_passed") is False:
            reason = "gate_b_rejected"
        elif audit.get("report_sha256") and audit["report_sha256"] != digest:
            reason = "report_changed"
        workspace = paper_workspace(paper_id, output_root=root)
        path = workspace / "recovery" / run_id / "report-draft.json"
        path.parent.mkdir(parents=True, exist_ok=True)
        _atomic_write_json(path, {
            "schema_version": 1, "paper_id": paper_id, "run_id": run_id,
            "stage": stage, "status": "blocked", "reason": reason, "error_type": type(exc).__name__,
            "pending": pending, "audit": audit, "report_sha256": digest, "report": report,
        })
        if pending:
            withhold_report(workspace, run_id, reason)
        detail = {"reconciliation_required": "存在未核对的调用或写入",
                  "run_deadline_exhausted": "运行已超时"}.get(reason, "报告校验或发布失败")
        # Runtime tracebacks may be archived. Preserve the stage, code and error
        # type in the recovery record without copying arbitrary exception text.
        raise WorkflowExecutionError(f"Gate B {detail}（{stage}，{reason}），草稿已保存至 {path}") from None
