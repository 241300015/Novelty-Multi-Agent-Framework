"""Independent, read-only observations for the study custodian.

A worksheet covers structural references, not semantic adoption or quality.
It deliberately cannot be submitted as an ArtifactIndex or a review.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from pydantic import ValidationError

from ..config.experiment import verify_startup_snapshot
from ..core.trajectory import TrajectoryError, dispatch_history, payload_fingerprint
from ..persistence import paper_workspace
from ..report_inputs import load_verified_report_inputs, report_digest
from ..schemas.domain import NoveltyReport
from ..schemas.research import TaskResearchResult
from .agent_study import digest, load_json


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _dispatch(history, status):
    rows = history["boundaries"]
    if ([r["kind"] for r in rows if r["kind"].startswith("run.")] != ["run.started", "run.finished"]
            or rows[0]["seq"] != 1
            or rows[-1]["status"] != status or rows[-1]["kind"] != "run.finished"):
        raise ValueError("run boundaries disagree with manifest")
    tasks = {}
    stages = {}
    for row in rows:
        if row["stage_name"] != "run_research_task":
            continue
        point, task, number = row["point_id"], row["task_id"], row["attempt"]
        if (not point or not task or not number or not row["stage_id"]
                or any("/" in s or "\\" in s or s in (".", "..") for s in (point, task))):
            raise ValueError("ambiguous research attempt")
        key = f"{point}/{task}/{number}"
        stage = row["stage_id"]
        if row["kind"] == "stage.started":
            if key in tasks or stage in stages:
                raise ValueError("duplicate research dispatch")
            stages[stage] = key
            tasks[key] = dict(start=row["seq"], finish=None, stage_status=None, result_status=None,
                              result_card_count=None, failures=None, matches_stage_result=None)
        elif row["kind"] == "stage.finished":
            if stages.get(stage) != key or tasks[key]["finish"] is not None or not row["status"]:
                raise ValueError("unmatched research finish")
            tasks[key].update(finish=row["seq"], stage_status=row["status"], result_sha256=row["result_sha256"])
    return tasks


def _failures(events, path):
    return [{"origin": f"{path}#/execution_failures/{i}", "event_id": event.event_id,
             "point": event.scope.point_id, "code": event.code} for i, event in enumerate(events)]


def _stage_match(expected, result):
    # Metadata-only journals also hash the original stage output. Rebuild its
    # public business fields from the sealed task, without opening any objects.
    if not expected:
        return None
    value = {"task_research_results": [result], "raw_evidence": result["evidence"],
             "raw_evidence_cards": result["evidence_cards"], "issues": []}
    if payload_fingerprint(value) == expected:
        return True
    # A caught researcher exception also emits a WorkflowIssue outside the
    # sealed task. Leave this alternate shape pending independent inspection.
    if result["status"] == "failed" and any(
        warning.startswith("task researcher failed: ") for warning in result["warnings"]
    ):
        return None
    raise ValueError("sealed result differs from research stage")


def _task_evidence(content, tasks):
    """Reconcile every dispatch against this run's sealed attempt files."""
    evidence = {}
    pending = set(tasks)
    for path, raw in content.items():
        if not path.startswith("research-runs/"):
            continue
        parts = path.split("/")
        if len(parts) != 4:
            raise ValueError("unexpected research result path")
        _, point, task, name = parts
        number = name.removeprefix("attempt-").removesuffix(".json")
        key = f"{point}/{task}/{number}"
        if name != f"attempt-{number}.json" or key not in pending:
            raise ValueError("research result without matching dispatch")
        pending.remove(key)
        document = load_json(raw)
        result = TaskResearchResult.model_validate(document)
        attempt = tasks[key]
        if (result.novelty_point_id != point or result.task_id != task or not attempt["finish"]
                or (result.status == "completed" and attempt["stage_status"] != "SUCCESS")):
            raise ValueError("research result disagrees with dispatch")
        attempt["result_status"] = result.status.value
        attempt["result_card_count"] = len(result.evidence_cards)
        attempt["failures"] = _failures(result.execution_failures, path)
        attempt["matches_stage_result"] = _stage_match(attempt["result_sha256"], document)
        for i, item in enumerate(result.evidence):
            if (item.novelty_point_id, item.task_id) != (point, task):
                raise ValueError("evidence outside research attempt")
            evidence.setdefault((point, item.evidence_id), []).append({
                "origin": f"{path}#/evidence/{i}", "work": item.work_id,
                "artifact": item.artifact_id,
                "quote_sha256": _sha(document["evidence"][i]["quote"].encode()),
                "locator": document["evidence"][i].get("locator"),
                "namespace": item.provenance.get("artifact_namespace"),
                "source_record_id": item.provenance.get("source_record_id"),
                "read_id": item.provenance.get("read_id"),
                "artifact_hash": item.provenance.get("sha256"),
                "version_sha256": item.provenance.get("artifact_version_sha256"),
            })
    if pending:
        raise ValueError("dispatched research attempt missing from sealed results")
    return evidence


def _catalog(content, paper):
    # The sealed lists identify a version. A custodian must still read that
    # version and verify offsets, wording, attribution and permission.
    entries = {}
    for namespace, path in (("research_reference", "references/list.json"),
                            ("subject_reference", "subject_references/list.json")):
        if path not in content:
            continue
        catalog = load_json(content[path])
        if catalog["subject_paper_id"] != paper:
            raise ValueError("wrong reference catalog")
        for i, item in enumerate(catalog["artifacts"]):
            key = namespace, item["artifact_id"]
            if key in entries:
                raise ValueError("ambiguous catalog artifact")
            entries[key] = {"origin": f"{path}#/artifacts/{i}", "work": item["work_id"],
                            "source_record_id": item.get("source_record_id"), "artifact_hash": item["sha256"]}
    return entries


def _references(report, evidence, catalog):
    """Enumerate separate surfaces. A work or card can summarize a comparison."""
    if report.sources is None:
        raise ValueError("report lacks an explicit card inventory")
    cards = {c.card_id: c for c in report.sources.cards}
    if len(cards) != len(report.sources.cards):
        raise ValueError("duplicate report card")
    points = {}
    for i, conclusion in enumerate(report.conclusions):
        point = conclusion.novelty_point_id
        if point in points:
            raise ValueError("duplicate report point")
        base = f"report.json#/conclusions/{i}"
        refs = {}
        comparisons = {}
        points[point] = {
            "review_status": conclusion.review_status, "verdict": conclusion.verdict,
            "incomplete_reason": conclusion.incomplete_reason,
            "report_source_card_count": sum(c.novelty_point_id == point for c in cards.values()),
            "references": refs, "comparisons": comparisons,
        }
        for j, item in enumerate(conclusion.review_evidence):
            key = (point, item.evidence_id)
            if item.novelty_point_id != point or key in evidence:
                raise ValueError("ambiguous reviewer evidence")
            evidence[key] = [{
                "origin": f"{base}/review_evidence/{j}", "work": item.work_id,
                "artifact": item.artifact_id, "quote_sha256": _sha(item.exact_quote.encode()),
                "locator": {"char_start": item.char_start, "char_end": item.char_end},
                "namespace": item.namespace, "read_id": item.read_id,
                "artifact_hash": item.artifact_hash, "origin_card_id": item.origin_card_id,
                "source_record_id": item.source_record_id,
            }]

        def record(path, ids, *, work=None, card=None):
            for k, ident in enumerate(ids):
                origins = evidence.get((point, ident), [])
                if len(origins) != 1 or (work is not None and origins[0]["work"] != work):
                    raise ValueError("missing, ambiguous or wrong-work report evidence")
                origin = origins[0]
                entry = catalog.get((origin["namespace"], origin["artifact"]))
                if entry and any(origin.get(k) is not None and entry[k] != origin[k]
                                 for k in ("work", "source_record_id", "artifact_hash")):
                    raise ValueError("reference differs from sealed catalog")
                refs[f"{path}/{k}"] = dict(evidence_id=ident, card_id=card, catalog=entry, **origin)

        for j, comparison in enumerate(conclusion.feature_comparisons):
            path = f"{base}/feature_comparisons/{j}"
            comparisons[path] = {"feature": comparison.feature_id, "relation": comparison.relation,
                                 "work": comparison.work_id,
                                 "reference_count": len(comparison.evidence_refs)}
            record(path + "/evidence_refs", comparison.evidence_refs, work=comparison.work_id)
        for j, work in enumerate(conclusion.highly_relevant_works):
            record(f"{base}/highly_relevant_works/{j}/evidence_ids", work.evidence_ids, work=work.work_id)
        for field in ("supporting_card_ids", "counter_card_ids"):
            for j, ident in enumerate(getattr(conclusion, field)):
                card = cards.get(ident)
                if not card or card.novelty_point_id != point or not card.evidence_ids:
                    raise ValueError("unresolved report card reference")
                record(f"{base}/{field}/{j}->evidence_ids", card.evidence_ids, card=ident)
    return {
        "report_source_card_count": len(cards), "partial_reviews": len(report.partial_card_reviews),
        "card_reviews": len(report.sources.card_reviews), "points": points,
        "failures": _failures(report.execution_failures, "report.json"),
        "recovery": [{"origin": f"report.json#/recovery_decisions/{i}", "point": d.point_id,
                      "action": d.action, "coordinator_status": d.coordinator_status,
                      "cause_event_ids": d.cause_event_ids, "planned_task_ids": d.planned_task_ids}
                     for i, d in enumerate(report.recovery_decisions)],
    }


def _sealed_report(run, paper, standard, tasks, boundaries):
    workspace, run_id = run.parents[1], run.name
    raw = (workspace / "report-inputs.json").read_bytes()
    index, content = load_verified_report_inputs(workspace)
    if (load_json(raw) != index or index["run_id"] != run_id or index["paper_id"] != paper
            or (standard and index.get("require_gate_b") is not True)):
        raise ValueError("wrong or unsealed report inputs")
    report = load_json(content["report.json"])
    validated = NoveltyReport.model_validate(report)
    a, b = (load_json(content[f"integrity/gate-{gate}.json"]) for gate in "ab")
    expected = (report_digest(report) if index.get("require_gate_b")
                else _sha(validated.model_dump_json().encode()))
    if (any(type(g["validation_passed"]) is not bool or g["paper_id"] != paper
            or g.get("run_id", run_id) != run_id for g in (a, b))
            or b["report_sha256"] != expected
            or report["paper_id"] != paper):
        raise ValueError("report approval mismatch")
    outputs = [r for r in boundaries if r["kind"] == "stage.finished" and r["stage_name"] == "synthesize_report"]
    if (len(outputs) != 1 or outputs[0]["status"] != "SUCCESS"
            or outputs[0]["result_sha256"] != payload_fingerprint({"report": report})):
        raise ValueError("report differs from synthesis stage")
    sheet = _references(validated, _task_evidence(content, tasks), _catalog(content, paper))
    sheet.update(gate_a_passed=a["validation_passed"], gate_b_passed=b["validation_passed"],
                 rejected_review_count=a.get("rejected_review_count"))
    return _sha(raw), sheet


def _numbered(root, run, startup):
    """The PaperInput CLI keeps its own terminal status even with debug disabled."""
    raw = (root / "run.json").read_bytes()
    outer = load_json(raw)
    primary = "inputs/primary-input" + Path(outer["paper_json_source"]).suffix
    frozen = load_json((root / "experiment-manifest.json").read_bytes())
    if (outer["entrypoint"] != "paper_input" or outer["runtime_run_id"] != run.name
            or outer["status"] not in {"SUCCESS", "INTERRUPTED", "FAILED"}
            or outer["effective_config_sha256"] != startup["effective_config_sha256"]
            or outer["paper_sha256"] != startup["input"]["sha256"]
            or outer["paper_sha256"] != startup["snapshot_files"][primary]
            or frozen != {
                k: v for k, v in startup.items() if k not in {"snapshot_files", "snapshot_sha256"}
            }):
        raise ValueError("numbered run and startup disagree")
    # Reconstruct the PaperInput runner's original invocation, including
    # factory registry order. Later model-visible tool menus can differ.
    config = frozen.pop("effective_config")
    config["configuration_manifest"] = frozen
    options = config["researcher"]["tools"]
    tools = ["reference_search", "database_search"]
    tools.extend(k for k in ("web_search", "browser") if options[k]["enabled"])
    tools.append("reader")
    identity = {"entrypoint": "paper_input", "input_identity": {
        "paper_json": outer["paper_json_source"], "paper_sha256": outer["paper_sha256"],
        "novelty_point_id": None, "task_id": None, "search_plan_id": None,
    }, "run_number": outer["run_number"]}
    invocation = payload_fingerprint({"identity": identity, "config": config, "tools": tools})
    return outer, _sha(raw), invocation


def inspect_archive(directory: Path) -> dict:
    """Inspect a quiescent, authorized full workflow archive, including failed runs."""
    run = directory.resolve(strict=True)
    try:
        workspace = run.parents[1]
        numbered = (workspace.parent / "run.json").is_file()
        manifest_path = run / "manifest.json"
        raw = manifest_path.read_bytes() if manifest_path.exists() else None
        manifest = load_json(raw) if raw is not None else None
        if not numbered and not manifest:
            raise ValueError("missing run manifest")
        # Resolve the local layout, never the original absolute recorded path.
        if numbered:
            root, name = workspace.parent, "startup"
        else:
            root = workspace.parent / ".startup"
            source = manifest["runtime_config"]["configuration_manifest"]["code"]["source_snapshot"]
            name = Path(source["path"]).name
        startup = (root / name).resolve()
        if not name or startup.parent != root or not startup.is_dir():
            raise ValueError("missing local startup snapshot")
        verify_startup_snapshot(startup)
        saved = (startup / "manifest.json").read_bytes()
        startup_manifest = load_json(saved)
        effective = load_json((startup / "effective-config.json").read_bytes())
        source = startup_manifest["code"]["source_snapshot"]
        if (startup_manifest["snapshot_sha256"] != source["snapshot_sha256"]
                or startup_manifest["effective_config"] != effective
                or digest(effective) != startup_manifest["effective_config_sha256"]):
            raise ValueError("startup snapshot disagrees with run")
        outer, outer_sha, invocation = (
            _numbered(workspace.parent, run, startup_manifest) if numbered else (None, None, None)
        )
        if manifest is None and effective["project"]["runtime_debug"]["enabled"]:
            raise ValueError("missing debug run manifest")
        paper = (outer or manifest)["paper_id"]
        if (run.parent.name != "runtime"
                or workspace != paper_workspace(paper, output_root=workspace.parent, create=False)):
            raise ValueError("wrong run directory")
        history = dispatch_history(run, run_id=run.name, paper_id=paper)
        if numbered and history["startup_sha256"] != invocation:
            raise ValueError("numbered invocation differs from first event")
        terminal, = [r for r in history["boundaries"] if r["kind"] == "run.finished"]
        status = terminal["status"]
        if not status or (outer and outer["status"] == "SUCCESS" and status != "SUCCESS"):
            raise ValueError("invalid terminal status")
        tasks = _dispatch(history, status)
        config = effective
        if manifest is not None:
            config = manifest["runtime_config"]
            frozen = config["configuration_manifest"]
            if (manifest["run_id"] != run.name or manifest["paper_id"] != paper
                    or manifest["status"] != status or frozen["code"]["source_snapshot"] != source
                    or frozen["effective_config_sha256"] != startup_manifest["effective_config_sha256"]
                    or not terminal["seq"] <= manifest["trajectory"]["last_seq"] <= history["last_seq"]):
                raise ValueError("debug manifest disagrees with startup or event history")
        roles = {k: config[k]["execution_mode"] for k in (
            "point_extractor", "search_planner", "researcher", "reviewer", "coordinator",
        )}
        if any(v not in {"legacy", "standard"} or v != effective[k]["execution_mode"]
               for k, v in roles.items()):
            raise ValueError("execution modes differ from startup")
        report_sha = report = None
        if status == "SUCCESS":
            if history["unresolved"] != 0:
                raise ValueError("successful run lacks confirmed write closure")
            report_sha, report = _sealed_report(run, paper, "standard" in roles.values(), tasks,
                                                history["boundaries"])
        hashes = {"manifest": _sha(raw) if raw else None, "runner": outer_sha, "startup_manifest": _sha(saved),
                  "event_head": history["head_sha256"], "report_inputs": report_sha}
        return {
            "kind": "custodian_worksheet", "run_id": run.name, "paper": paper,
            "status": outer["status"] if outer else status, "workflow_status": status,
            "start_time": outer["started_at"] if outer else manifest["start_time"],
            "start_source": "runner" if outer else "workflow", "roles": roles,
            "effective_config_sha256": startup_manifest["effective_config_sha256"],
            "hashes": hashes, "artifact_sha256": digest(hashes),
            "unresolved_at_finish": history["unresolved"], "events_after_finish": history["after_finish"],
            "tasks": tasks, "report": report,
        }
    except ValidationError:
        raise ValueError("invalid archived task or report schema") from None
    except (KeyError, TypeError, AttributeError, IndexError, TrajectoryError) as exc:
        raise ValueError("invalid or incomplete workflow archive") from exc
