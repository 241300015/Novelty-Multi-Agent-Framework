"""报告输入版本登记及编译前门控；不调度业务或修复产物。"""

from __future__ import annotations

import hashlib
import json
import shutil
import threading
import uuid
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

INDEX_NAME = "report-inputs.json"
ARTIFACT_FILES = (
    ("paper", "paper-input/others/paper.json", "论文输入", True),
    ("input_manifest", "paper-input/content-list.json", "解析状态", False),
    ("points", "novelty-points.json", "最终提取结果", True),
    ("plans", "retrieval-plans.json", "规划与实际检索", True),
    ("candidate_audit", "candidate-audit.json", "候选审计", False),
    ("references", "references/list.json", "检索文献与材料目录", False),
    ("subject_references", "subject_references/list.json", "原论文参考文献目录", False),
    ("evidence", "evidence-cards.json", "证据构建、Validator 与拒卡", True),
    ("reviews", "novelty-reviews.json", "正式查新点评审与 Gate A 摘要", False),
    ("reviewer_cards", "reviewer/card-reviews.json", "Reviewer 原始单卡记录", False),
    ("reviewer_points", "reviewer/point-reviews.json", "Reviewer 原始汇总", False),
    ("review_candidates", "reviewer/candidates.json", "待审池与 Gate A 状态", False),
    ("review_discarded", "reviewer/discarded.json", "弃用及未选中记录，仅供审计", False),
    ("gate_a", "integrity/gate-a.json", "Gate A 审计", False),
    ("gate_b", "integrity/gate-b.json", "Gate B 非阻断审计", False),
    ("report", "report.json", "结论、局部成果、补检与限制", True),
)
_DEPENDENCIES = {
    "novelty-points.json": ("paper-input/others/paper.json",),
    "retrieval-plans.json": ("novelty-points.json",),
    "evidence-cards.json": ("retrieval-plans.json",),
    "novelty-reviews.json": ("evidence-cards.json",),
    "report.json": ("novelty-points.json", "retrieval-plans.json", "evidence-cards.json", "novelty-reviews.json"),
}
_POOL_DEPENDENCIES = {
    "reviewer/card-reviews.json": ("evidence-cards.json",),
    "reviewer/point-reviews.json": ("reviewer/card-reviews.json",),
    "reviewer/candidates.json": ("reviewer/point-reviews.json",),
    "reviewer/discarded.json": ("reviewer/point-reviews.json",),
    "integrity/gate-a.json": ("reviewer/candidates.json", "reviewer/discarded.json"),
    "integrity/gate-b.json": ("novelty-reviews.json", "reviewer/candidates.json"),
}


def _dependencies(index, relative):
    # Version 1 manifests retain their exact dependency contract; no migration.
    base = _DEPENDENCIES.get(relative, ())
    if index["schema_version"] == 1:
        return base
    if relative == "novelty-reviews.json":
        return (*base, "integrity/gate-a.json")
    if relative == "report.json":
        return (*base, "reviewer/candidates.json", "integrity/gate-b.json")
    return _POOL_DEPENDENCIES.get(relative, base)

_LOCK = threading.RLock()


class ReportInputVersionError(ValueError):
    """输入不属于同一份完整、未变更的报告材料。"""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds")


def _read_index(workspace: Path) -> dict[str, Any]:
    value = json.loads((workspace / INDEX_NAME).read_text(encoding="utf-8"))
    if (not isinstance(value, dict) or value.get("schema_version") not in {1, 2}
            or not isinstance(value.get("artifacts"), dict)
            or not isinstance(value.get("run_id"), str) or not value["run_id"]
            or not isinstance(value.get("paper_id"), str) or not value["paper_id"]):
        raise ReportInputVersionError("报告版本记录格式或版本不受支持")
    return value


def _save(workspace: Path, index: dict[str, Any]) -> None:
    from .persistence import _atomic_write_json
    _atomic_write_json(workspace / INDEX_NAME, index)


def begin_report_inputs(workspace: Path, paper_id: str, run_id: str | None = None, *,
                        require_gate_b: bool = False) -> None:
    """新运行清空登记，不将目录中遗留的阶段产物纳入新运行。"""
    with _LOCK:
        _save(workspace, {"schema_version": 2, "paper_id": paper_id,
                         "run_id": run_id or f"run-{uuid.uuid4().hex}",
                         **({"require_gate_b": True} if require_gate_b else {}),
                         "started_at": _now(), "materials_as_of": None,
                         "status": "collecting", "artifacts": {}})


def _check_run(index: dict[str, Any], run_id: str | None) -> None:
    if run_id is not None and index["run_id"] != run_id:
        raise ReportInputVersionError("报告产物运行 ID 不一致；当前工作目录已被另一运行使用")
    if index.get("publication_blocked"):
        raise ReportInputVersionError("Gate B 已阻止本次运行发布")


def withhold_report(workspace: Path, run_id: str, reason: str) -> None:
    """A late unresolved operation also blocks independent rendering of this run."""
    with _LOCK:
        if not (workspace / INDEX_NAME).is_file():
            return
        index = _read_index(workspace)
        if index["run_id"] == run_id and index.get("require_gate_b"):
            index.update(status="blocked", publication_blocked=reason)
            _save(workspace, index)


def _record(workspace: Path, index: dict[str, Any], relative: str, *, origin: str = "stage") -> None:
    path = workspace / relative
    if not path.resolve().is_relative_to(workspace.resolve()):
        raise ReportInputVersionError(f"报告产物路径超出工作目录：{relative}")
    artifacts = index["artifacts"]
    artifacts[relative] = {
        "run_id": index["run_id"], "sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
        "recorded_at": _now(), "origin": origin,
        "dependencies": {name: (artifacts.get(name) or {}).get("sha256")
                         for name in _dependencies(index, relative)},
    }
    index["status"] = "collecting"
    index["materials_as_of"] = None


def record_report_input_files(workspace: Path, relatives: tuple[str, ...], *, run_id: str | None = None) -> None:
    """登记本次明确接收的论文输入，不扫描其他阶段文件。"""
    with _LOCK:
        index = _read_index(workspace)
        _check_run(index, run_id)
        for relative in relatives:
            _record(workspace, index, relative, origin="input")
        _save(workspace, index)


def report_digest(report: dict[str, Any]) -> str:
    """Use the same compact JSON for the candidate, saved report and renderer."""
    raw = json.dumps(report, ensure_ascii=False, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def check_report_approval(*, paper_id: str, run_id: str, report: dict, audit: dict) -> None:
    if (audit.get("validation_passed") is not True or not run_id
            or audit.get("run_id") != run_id or audit.get("paper_id") != paper_id
            or report.get("paper_id") != paper_id
            or audit.get("report_sha256") != report_digest(report)):
        raise ReportInputVersionError("Gate B 未通过或与本次运行的最终报告不一致")


def _check_registered_approval(index: dict, gate: bytes, report: dict) -> None:
    entry = index["artifacts"].get("integrity/gate-b.json") or {}
    if (entry.get("run_id") != index["run_id"]
            or entry.get("sha256") != hashlib.sha256(gate).hexdigest()):
        raise ReportInputVersionError("Gate B 审计版本不一致")
    audit = json.loads(gate)
    check_report_approval(paper_id=index["paper_id"], run_id=index["run_id"], report=report, audit=audit)
    if index.get("approved_report_sha256") != audit["report_sha256"]:
        raise ReportInputVersionError("Gate B 审批后报告发生变化")


@contextmanager
def report_commit(workspace: Path, run_id: str | None, *, require_gate_b: bool):
    """Keep the previous report available if registration or sealing fails.

    The ready index is the commit record. A process interruption leaves the
    collecting index ineligible for rendering, even if a file was replaced.
    """
    with _LOCK:
        index = _read_index(workspace) if (workspace / INDEX_NAME).exists() else None
        if not (index and index.get("require_gate_b") is True):
            if require_gate_b:
                raise ReportInputVersionError("缺少本次运行的 Gate B 发布登记")
            yield
            return
        _check_run(index, run_id)
        path = workspace / "report.json"
        with TemporaryDirectory(prefix=".prior-report-", dir=workspace) as temporary:
            previous = Path(temporary) / path.name
            if path.is_file():
                shutil.copy2(path, previous)
            try:
                yield
            except Exception:
                current = _read_index(workspace)
                if current["run_id"] == index["run_id"]:
                    if previous.is_file():
                        if not path.is_file() or path.read_bytes() != previous.read_bytes():
                            previous.replace(path)
                    else:
                        path.unlink(missing_ok=True)
                    if current != index:
                        _save(workspace, index)
                raise


def write_report_artifact(workspace: Path, path: Path, payload: Any, *, run_id: str | None = None) -> None:
    """在阶段写入时记录版本；无运行入口的历史调用只保留原有落盘行为。"""
    from .persistence import _atomic_write_json
    with _LOCK:
        index = _read_index(workspace) if (workspace / INDEX_NAME).exists() else None
        if index is not None:
            _check_run(index, run_id)
        elif run_id is not None:
            raise ReportInputVersionError("缺少报告运行版本记录，请先持久化工作流输入")
        if index and index.get("require_gate_b"):
            relative = path.relative_to(workspace).as_posix()
            if relative == "integrity/gate-b.json":
                approved = index.setdefault("approved_report_sha256", payload.get("report_sha256"))
                if not approved or approved != payload.get("report_sha256"):
                    raise ReportInputVersionError("同一次运行不能替换 Gate B 已核验的报告")
            elif relative == "report.json":
                gate = (workspace / "integrity/gate-b.json").read_bytes()
                _check_registered_approval(index, gate, payload)
            if relative in {"integrity/gate-b.json", "report.json"}:
                entry = index["artifacts"].get(relative)
                if entry and path.is_file():
                    saved = path.read_bytes()
                    if hashlib.sha256(saved).hexdigest() == entry["sha256"] and json.loads(saved) == payload:
                        return
        _atomic_write_json(path, payload)
        if index is not None:
            _record(workspace, index, path.relative_to(workspace).as_posix())
            _save(workspace, index)


def finalize_report_inputs(workspace: Path, *, run_id: str | None = None) -> None:
    """报告落盘后封存版本。可复用文献目录作为显式输入，不重登记阶段成果。"""
    with _LOCK:
        if not (workspace / INDEX_NAME).exists():
            return
        index = _read_index(workspace)
        _check_run(index, run_id)
        if index.get("require_gate_b") and index["status"] == "ready":
            load_verified_report_inputs(workspace)
            return
        for relative in ("references/list.json", "subject_references/list.json"):
            if (workspace / relative).is_file():
                _record(workspace, index, relative, origin="reference_input")
            else:
                index["artifacts"][relative] = None
        for _, relative, _, _ in ARTIFACT_FILES:
            index["artifacts"].setdefault(relative, None)
        index["status"] = "ready"
        index["materials_as_of"] = _now()
        if index.get("require_gate_b"):
            _verify_report_inputs(workspace, sealing=index)
        _save(workspace, index)


def load_verified_report_inputs(workspace: Path) -> tuple[dict[str, Any], dict[str, bytes]]:
    """核验后返回同一批字节，Renderer 不再重新读取未核验的业务内容。"""
    return _verify_report_inputs(workspace)


def _verify_report_inputs(workspace: Path, *, sealing: dict | None = None):
    try:
        if not (workspace / INDEX_NAME).is_file():
            raise ReportInputVersionError("缺少报告版本记录 report-inputs.json；旧目录需重新落盘运行产物")
        current = _read_index(workspace)
        index = current if sealing is None else sealing
        _check_run(current, index["run_id"])
        if index.get("status") != "ready":
            raise ReportInputVersionError("报告材料尚未封存，不能编译")
        start = datetime.fromisoformat(index["started_at"])
        end = datetime.fromisoformat(index["materials_as_of"])
        if start.tzinfo is None or end.tzinfo is None or start > end:
            raise ReportInputVersionError("材料所属时间无效")
        artifacts = index["artifacts"]
        for _, relative, _, required in ARTIFACT_FILES:
            if required and not artifacts.get(relative):
                raise ReportInputVersionError(f"缺少本次运行的报告输入版本：{relative}")
            if not artifacts.get(relative) and (workspace / relative).exists():
                raise ReportInputVersionError(f"发现未登记或旧运行产物：{relative}")
        content = {}
        for relative, entry in artifacts.items():
            if entry is None:
                continue
            if not isinstance(entry, dict) or entry.get("run_id") != index["run_id"]:
                raise ReportInputVersionError(f"报告产物运行 ID 不一致：{relative}")
            path = workspace / relative
            if Path(relative).is_absolute() or not path.resolve().is_relative_to(workspace.resolve()):
                raise ReportInputVersionError(f"报告产物路径超出工作目录：{relative}")
            raw = path.read_bytes()
            if hashlib.sha256(raw).hexdigest() != entry.get("sha256"):
                raise ReportInputVersionError(f"报告产物版本不一致：{relative}")
            dependencies = entry.get("dependencies")
            if not isinstance(dependencies, dict) or set(dependencies) != set(_dependencies(index, relative)):
                raise ReportInputVersionError(f"报告产物依赖版本记录不完整：{relative}")
            for dependency, digest in dependencies.items():
                if (artifacts.get(dependency) or {}).get("sha256") != digest:
                    raise ReportInputVersionError(f"报告产物依赖版本已变化：{relative} → {dependency}")
            content[relative] = raw
        if index.get("require_gate_b"):
            _check_registered_approval(index, content["integrity/gate-b.json"], json.loads(content["report.json"]))
        if _read_index(workspace) != current:
            raise ReportInputVersionError("报告核验期间版本记录发生变化，请重试")
        return index, content
    except ReportInputVersionError:
        raise
    except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
        raise ReportInputVersionError(f"报告版本核验失败：{exc}") from exc
