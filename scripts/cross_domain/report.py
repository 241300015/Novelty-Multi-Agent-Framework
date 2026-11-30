"""Summarize independently archived runs without treating unobserved results as zero."""

from __future__ import annotations

import csv
from collections import Counter
import json
import sqlite3

from .freeze import DOCS, ROOT
from .ledger import _archive_check, _group_summary
from .ledger_pricing import estimate_usage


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


def build():
    samples = read_json(DOCS / "sample-manifest.json", {}).get("samples", [])
    sample = {row["sample_id"]: row for row in samples}
    assignments = lines(DOCS / "assignments.jsonl")
    runs = lines(DOCS / "runs.jsonl")
    ledgers = export_ledgers(assignments)
    rows = [row_metrics(run, ledgers, sample.get(run["sample_id"], {})) for run in runs]
    write_csv(DOCS / "results.csv", rows)
    observed = Counter((row["phase"],row["status"]) for row in rows)
    status_text = "\n".join(f"| {phase} | {status} | {count} |" for (phase,status), count in sorted(observed.items()))
    known_usd = sum(row["estimated_usd_known_subtotal"] or 0 for row in rows)
    unknown = sum(row["usage_unknown"] or 0 for row in rows)
    gap_count = sum(row["receipt_index_missing_or_bad"] or 0 for row in rows)
    interrupted = [row for row in rows if row["status"] != "completed" or row.get("stop_reason")]
    write_csv(DOCS / "coverage-failures.csv", interrupted)
    freeze = read_json(DOCS / "frozen-experiment.json", {})
    written = sum(row["report_present"] is True for row in rows)
    sections = [
        "# Novelty 跨领域正式流程复验", "",
        f"正式基线为 `{freeze['main_commit']}`。"
        "每个运行从独立原始 PDF 开始，使用相同的 arXiv 发现范围、正式 A 策略、K=8 和单式返回深度 8。",
        "",
        f"样例集含 {len(samples)} 份独立 PDF。已核验的正式报告 {written} 份。"
        "本报告将来源覆盖、超窗、预算和技术问题按实际运行阶段记录。",
        "",
        "| 阶段 | 终态 | 运行数 |", "| --- | --- | ---: |", status_text, "",
        f"账本中可估价的 Luna 用量小计为 {known_usd:.6f} USD。共有 {unknown} 次物理派发的用量缺失或不完整。"
        f"原始回执索引缺件 {gap_count} 个。实际账单未随技术账本提供。",
        "",
        "分项记录见 [运行表](results.csv)、[缺测与覆盖](coverage-failures.csv)、"
        "[调用记录](calls.jsonl)及[逐运行账本](dispatch-ledgers.json)。"
    ]
    findings = DOCS / "FINDINGS.md"
    if findings.is_file():
        sections += ["", findings.read_text(encoding="utf8").strip()]
    (DOCS / "REPORT.md").write_text("\n".join(sections) + "\n", encoding="utf8")
    print(dict(observed))


if __name__ == "__main__":
    build()
