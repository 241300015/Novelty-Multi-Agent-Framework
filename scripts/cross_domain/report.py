"""Summarize independently archived runs without treating unobserved results as zero."""

from __future__ import annotations

import argparse
import csv
from datetime import datetime
import hashlib
import math
import re
from collections import Counter
import json
from pathlib import Path
import sqlite3

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / 'docs/experiments/cross-domain-generalization'


def read_json(path, default=None):
    return json.loads(path.read_text(encoding="utf8")) if path.is_file() else default


def lines(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line] if path.is_file() else []


def write_csv(path, rows):
    if not rows:
        path.write_text("", encoding="utf8")
        return
    fields = list(dict.fromkeys(key for row in rows for key in row))
    with path.open("w", newline="", encoding="utf8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def provider_count(nested, key):
    source = nested.get(key)
    if not isinstance(source, dict):
        return None
    return sum(count for results in source.values() if isinstance(results, dict)
               for count in results.values() if type(count) is int)


def export_ledgers(assignments):
    from .ledger import _archive_check, _group_summary
    from .ledger_pricing import estimate_usage

    states = []
    call_path = DOCS / "calls.jsonl"
    tmp = call_path.with_suffix(".jsonl.tmp")
    with tmp.open("w", encoding="utf8") as target:
        for row in assignments:
            ledger = ROOT / row["run_private_root"] / "ledger"
            database = ledger / "dispatch.sqlite3"
            if not database.is_file():
                continue
            with sqlite3.connect(f"{database.as_uri()}?mode=ro", uri=True) as db:
                manifest_raw = db.execute("SELECT manifest FROM runs").fetchall()
                actual = []
                for admitted, body in db.execute("SELECT admitted,receipt FROM calls ORDER BY rowid"):
                    receipt = json.loads(body)
                    receipt["admitted"] = bool(admitted)
                    receipt.update(estimate_usage(receipt))
                    actual.append(receipt)
            if len(manifest_raw) != 1 or any(r["physical_run_id"] != row["run_id"] for r in actual):
                raise ValueError("Physical dispatch ledger is not isolated")
            manifest = json.loads(manifest_raw[0][0])
            if manifest["physical_run_id"] != row["run_id"]:
                raise ValueError("Physical ledger identity differs from register")
            for receipt in actual:
                target.write(json.dumps(receipt, ensure_ascii=False, sort_keys=True) + "\n")
            index = _archive_check(ledger, actual)
            states.append({**manifest, **_group_summary(actual), "private_archive": index})
    tmp.replace(call_path)
    (DOCS / "dispatch-ledgers.json").write_text(json.dumps(states, ensure_ascii=False, sort_keys=True, indent=2)+"\n",
                                               encoding="utf8")
    return {row["physical_run_id"]: row for row in states}


def row_metrics(run, ledgers, sample):
    metrics = run.get("metrics", {})
    search = metrics.get("searches", {})
    pdf = run.get("pdf", {})
    provider = metrics.get("provider_http", {})
    ledger = ledgers.get(run["run_id"], {})
    def used(key):
        return ledger.get("reported_token_subtotals", {}).get(key, {}).get("tokens")
    return {
        "run_id": run["run_id"], "phase": run["phase"], "sample_id":run["sample_id"],
        "language_preflight": sample.get("language"), "case_topic_evaluator_only": sample.get("topic_evaluator_only"),
        "repeat": run["repeat"], "model_family": run["model_family"], "status": run.get("status"),
        "actual_max_model_calls": run.get("max_calls"),
        "original_max_model_calls": run.get("original_max_calls", 210),
        "budget_condition": run.get("budget_condition"),
        "planner_policy": run.get("planner_policy", "A") if run.get("started_at") else None,
        "recovery_of": run.get("recovery_of"),
        "stop_reason": run.get("stop_reason"), "failed_stage": run.get("failed_stage"),
        "parsed": pdf.get("parse_status"), "parser": pdf.get("actual_parser"),
        "parsed_pages": pdf.get("pages"), "parse_queue_seconds": pdf.get("parse_queue_seconds"),
        "parse_wall_seconds": pdf.get("parse_wall_seconds"), "run_wall_seconds":run.get("run_wall_seconds"),
        "novelty_points": metrics.get("novelty_points"), "logical_queries":search.get("logical_count"),
        "observed_unique_works":search.get("observed_unique_works"),
        "arxiv_http": provider_count(provider, "arxiv"),
        "springer_http": provider_count(provider, "springer"),
        "validator_passed_cards":metrics.get("accepted_cards"),
        "validator_rejected_cards":metrics.get("rejected_cards"), "review_records":metrics.get("reviews"),
        "report_present": bool(run["reports"].get("primary")) if "reports" in run else None,
        "model_logical_calls":ledger.get("logical_calls"), "model_physical_dispatches":ledger.get("real_dispatches"),
        "input_tokens":used("input_tokens"),"output_tokens":used("output_tokens"),
        "cached_input_tokens":used("cached_input_tokens"),"cache_write_input_tokens":used("cache_write_input_tokens"),
        "reasoning_tokens":used("reasoning_tokens"),"usage_unknown":ledger.get("unknown_or_incomplete_usage"),
        "estimated_usd_known_subtotal":ledger.get("usage_estimated_charge_usd_known_subtotal"),
        "actual_bill":ledger.get("actual_bill"),
        "receipt_index_missing_or_bad":len(ledger["private_archive"]["missing_or_invalid_sha256"]) if ledger else None,
    }


def export_provider_timing(assignments):
    """Publish replayable HTTP timing without queries, response text, or endpoints."""
    records = DOCS / "provider-requests.jsonl"
    temporary = records.with_suffix(".jsonl.tmp")
    index = {}
    with temporary.open("w", encoding="utf8") as target:
        for row in assignments:
            run_id = row["run_id"]
            source = ROOT / row["run_private_root"] / "provider-http.jsonl"
            if not source.is_file():
                continue
            raw = source.read_bytes()
            count = 0
            for ordinal, line in enumerate(raw.splitlines(), 1):
                event = json.loads(line)
                public = {"physical_run_id": run_id, "request_ordinal": ordinal}
                for key in ("source_id", "operation", "channel", "workflow_stage", "error_type"):
                    value = event.get(key)
                    if value is not None and (not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_.-]{1,100}", value)):
                        raise ValueError(f"Unrecognized Provider timing symbol in {run_id}")
                    public[key] = value
                public["recorded_at"] = datetime.fromisoformat(event["recorded_at"]).isoformat()
                for key in ("queue_ms", "elapsed_ms"):
                    value = event.get(key)
                    if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
                        raise ValueError(f"Invalid elapsed Provider timing in {run_id}")
                    public[key] = value
                code = event.get("status_code")
                if code is not None and (type(code) is not int or not 100 <= code <= 599):
                    raise ValueError(f"Invalid Provider HTTP status in {run_id}")
                if type(event.get("sent")) is not bool:
                    raise ValueError(f"Missing Provider dispatch state in {run_id}")
                public.update(status_code=code, sent=event["sent"])
                target.write(json.dumps(public, ensure_ascii=False, sort_keys=True) + "\n")
                count += 1
            index[run_id] = {"observed_receipts": count, "private_log_sha256": hashlib.sha256(raw).hexdigest()}
    temporary.replace(records)
    (DOCS / "provider-request-index.json").write_text(
        json.dumps(index, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf8"
    )


def public_ledgers(assignments):
    ledger_path = DOCS / "dispatch-ledgers.json"
    call_path = DOCS / "calls.jsonl"
    if not ledger_path.is_file() or not call_path.is_file():
        raise FileNotFoundError("The published calls and ledger indexes are required to recompute results")
    index = read_json(ledger_path)
    counts = Counter(row["physical_run_id"] for row in lines(call_path))
    expected = {row["run_id"] for row in assignments}
    ledgers = {row["physical_run_id"]: row for row in index}
    if (len(ledgers) != len(index) or not ledgers.keys() <= expected or not counts.keys() <= ledgers.keys()
            or any(row["logical_calls"] != counts[run_id] for run_id, row in ledgers.items())):
        raise ValueError("Public call and ledger indexes disagree with the assignment register")
    return ledgers


def source_audit_summary():
    main_runs = lines(DOCS / "evidence-runs.jsonl")
    supplemental = lines(DOCS / "evidence-supplement-runs.jsonl")
    all_claims = lines(DOCS / "evidence-claims.jsonl") + lines(DOCS / "evidence-supplement-claims.jsonl")
    claims_by_run = {}
    for row in all_claims:
        if row.get("adopted"):
            claims_by_run.setdefault(row["physical_id"], []).append(row)
    if not (main_runs or supplemental):
        return []
    cohorts = [(phase, [row for row in main_runs if row["phase"] == phase]) for phase in ("P1", "P2", "P3")]
    if supplemental:
        cohorts.append(("预算补跑", supplemental))
    result = [
        "", "## 独立证据核查", "",
        "| 条件 | 已审物理运行 | 已出报告 | 采纳作品 | 原文匹配／核查引文 | 确认自命中 | 语义已审／采纳陈述 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    sem = []
    for name, rows in cohorts:
        if not rows:
            continue
        counts = Counter()
        for row in rows:
            if row.get("report_present"):
                counts["reports"] += 1
            counts["works"] += len(row.get("adopted_works") or [])
            counts["self"] += len(row.get("confirmed_subject_adoptions") or [])
            citation = row.get("citation_metrics") or {}
            counts["citations"] += citation.get("citations_checked_in_rendered_full_report") or 0
            counts["matched_quotes"] += citation.get("citations_with_matching_quote") or 0
            claims = claims_by_run.get(row["physical_id"], [])
            counts["claims"] += len(claims)
            for claim in claims:
                grade = claim.get("grade")
                if grade in {"supported", "contradicted", "overstated", "unsupported", "insufficient"}:
                    counts["graded"] += 1
                    counts[grade] += 1
        result.append(f"| {name} | {len(rows)} | {counts['reports']} | {counts['works']} | "
                      f"{counts['matched_quotes']}／{counts['citations']} | {counts['self']} | "
                      f"{counts['graded']}／{counts['claims']} |")
        if counts["claims"]:
            sem.append(f"{name} 的已审采纳陈述中，{counts['supported']} 项支持、"
                       f"{counts['overstated']} 项表述过强、{counts['contradicted']} 项与原文矛盾、"
                       f"{counts['unsupported']} 项缺少支持、{counts['insufficient']} 项材料不足。")
    result += [
        "", "同一物理运行内按作品去重。确认自命中按采纳记录统计。引文定位与语义支持分别核查。",
        "日期和版本资格、无足够证据的查新点及技术覆盖见 [证据汇总](evidence-runs.jsonl)。",
        "",
    ]
    result += sem
    return result


def build(output_dir=DOCS, *, from_public=False):
    samples = read_json(DOCS / "sample-manifest.json", {}).get("samples", [])
    sample = {row["sample_id"]: row for row in samples}
    assignments = lines(DOCS / "assignments.jsonl")
    runs = lines(DOCS / "runs.jsonl")
    recovery_assignments = lines(DOCS / "budget-recovery-assignments.jsonl")
    recovery_runs = lines(DOCS / "budget-recovery-runs.jsonl")
    if {r["run_id"] for r in recovery_assignments} != {r["run_id"] for r in recovery_runs}:
        raise ValueError("Supplemental budget assignments and dispositions disagree")
    physical_assignments = assignments + recovery_assignments
    if not assignments or len(assignments) != len(runs):
        raise ValueError("A complete registration and disposition table is required")
    if from_public:
        ledgers = public_ledgers(physical_assignments)
    else:
        private = ROOT / "outputs/cross-domain"
        if not private.is_dir() or not any(private.glob("*/terminal.json")):
            raise FileNotFoundError("Private run receipts are unavailable. Use --from-public to replay published tables.")
        ledgers = export_ledgers(physical_assignments)
        export_provider_timing(physical_assignments)
    output_dir.mkdir(parents=True, exist_ok=True)
    rows = [row_metrics(run, ledgers, sample.get(run["sample_id"], {})) for run in runs]
    write_csv(output_dir / "results.csv", rows)
    recovery = [row_metrics(run, ledgers, sample.get(run["sample_id"], {})) for run in recovery_runs]
    if recovery_assignments:
        write_csv(output_dir / "budget-recovery-results.csv", recovery)
    all_rows = rows + recovery
    observed = Counter((row["phase"],row["status"]) for row in rows)
    status_text = "\n".join(f"| {phase} | {status} | {count} |" for (phase,status), count in sorted(observed.items()))
    known_usd = sum(row["estimated_usd_known_subtotal"] or 0 for row in all_rows)
    unknown = sum(row["usage_unknown"] or 0 for row in all_rows)
    gap_count = sum(row["receipt_index_missing_or_bad"] or 0 for row in all_rows)
    interrupted = [row for row in all_rows if row["status"] != "completed" or row.get("stop_reason")]
    write_csv(output_dir / "coverage-failures.csv", interrupted)
    freeze = read_json(DOCS / "frozen-experiment.json", {})
    written = sum(row["report_present"] is True for row in rows)
    supplements = sum(row["report_present"] is True for row in recovery)
    budget_details = []
    transition = read_json(DOCS / "budget-transition.json", {})
    if transition:
        before = sum(row["actual_max_model_calls"] == 210 for row in rows)
        after = sum(row["actual_max_model_calls"] == 420 for row in rows)
        budget_details = [
            f"用户确认将后续运行的单次调用上限从 210 次提高到 420 次。"
            f"本次登记的 {len(rows)} 个条件中，记录 210 次的有 {before} 项，记录 420 次的有 {after} 项。"
            f"{len(recovery)} 个补跑另行计量，其中 {supplements} 个生成报告。"
            "见 [预算变更](budget-transition.json)、[名义条件修订](budget-adjustments.jsonl) 和 [补跑结果](budget-recovery-results.csv)。",
            "",
        ]
    policy_details = []
    strategy = read_json(DOCS / "strategy-transition.json", {})
    if strategy:
        counts = Counter(row["planner_policy"] for row in rows if row["planner_policy"])
        policy_details = [
            f"阶段 P1 已派发的运行及补跑沿用 A。剩余名义条件切换到 FB4，"
            f"已开始的名义运行中 A 有 {counts['A']} 项，FB4 有 {counts['FB4']} 项。",
            "同一份 PDF 的 P1 和 P3 同时改变了模型和 Planner 策略。跨阶段差异只能描述两项设置共同变化后的表现。",
            "同一份 PDF 的两条 P2 复跑以 FB4 和 420 次预算构成可配对条件。",
            "见 [策略变更](strategy-transition.json)、[修订分配](strategy-adjustments.jsonl) 和 [FB4 执行摘要](fb4-execution.json)。",
            "",
        ]
    sections = [
        "# Novelty 跨领域正式流程复验", "",
        f"正式基线为 `{freeze['main_commit']}`。"
        "每个运行从独立原始 PDF 开始，使用相同的 arXiv 发现范围、K=8 和单式返回深度 8。",
        "",
        f"样例集含 {len(samples)} 份独立 PDF。已核验的正式报告 {written} 份。"
        "本报告将来源覆盖、超窗、预算和技术问题按实际运行阶段记录。",
        "",
        "| 阶段 | 终态 | 运行数 |", "| --- | --- | ---: |", status_text, "",
        *budget_details,
        *policy_details,
        f"账本中可估价的 Luna 用量小计为 {known_usd:.6f} USD。共有 {unknown} 次物理派发的用量缺失或不完整。"
        f"原始回执索引缺件 {gap_count} 个。实际账单未随技术账本提供。",
        "",
        "分项记录见 [运行表](results.csv)、[缺测与覆盖](coverage-failures.csv)、"
        "[调用记录](calls.jsonl)及[逐运行账本](dispatch-ledgers.json)。"
    ]
    sections.extend(source_audit_summary())
    findings = DOCS / "FINDINGS.md"
    if findings.is_file():
        sections += ["", findings.read_text(encoding="utf8").strip()]
    (output_dir / "REPORT.md").write_text("\n".join(sections) + "\n", encoding="utf8")
    print(dict(observed))


def main():
    global DOCS
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--from-public", action="store_true",
                     help="Use committed run and ledger indexes without accessing private archives")
    cli.add_argument("--data-dir", type=Path, help="Read the complete or a standalone published cohort.")
    cli.add_argument("--output-dir", type=Path)
    args = cli.parse_args()
    if args.data_dir:
        DOCS = args.data_dir.resolve(strict=True)
    output_dir = args.output_dir or DOCS
    if args.from_public and output_dir.resolve() == DOCS.resolve():
        cli.error("--from-public requires an --output-dir outside the original publication")
    build(output_dir, from_public=args.from_public)


if __name__ == "__main__":
    main()
