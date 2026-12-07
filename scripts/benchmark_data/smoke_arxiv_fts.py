"""Audit a full Kaggle snapshot and check a single-category SQLite FTS5 sample."""

import argparse
import hashlib
import json
import math
import re
import sqlite3
import statistics
import tempfile
import time
from collections import Counter
from contextlib import closing
from datetime import UTC, date
from email.utils import parsedate_to_datetime
from pathlib import Path

from common import data_root, write_json

FIELDS = ("id", "title", "abstract", "categories", "authors")
ID = re.compile(r"(?:\d{4}\.\d{4,5}|[a-z][a-z0-9.-]*/\d{7})")
PHRASE = '"retrieval augmented generation"'
CONCEPTS = f'({PHRASE} OR RAG) AND ("large language model" OR "large language models")'
SCHEMA = """
CREATE TABLE papers (
    arxiv_id TEXT PRIMARY KEY, title TEXT NOT NULL, abstract TEXT NOT NULL,
    categories TEXT NOT NULL, v1_day TEXT NOT NULL, last_version_day TEXT NOT NULL,
    update_day TEXT, version_count INTEGER NOT NULL
);
CREATE VIRTUAL TABLE search USING fts5(
    title, abstract, content='papers', content_rowid='rowid',
    tokenize='unicode61'
);
"""
SQL = """
SELECT p.arxiv_id, p.v1_day, p.last_version_day, p.update_day, p.title, p.abstract
FROM search JOIN papers AS p ON p.rowid = search.rowid
WHERE search MATCH ? AND p.v1_day < ?
ORDER BY p.v1_day DESC, p.arxiv_id COLLATE BINARY ASC
"""


def versions(record, counts):
    entries = record.get("versions")
    if not isinstance(entries, list) or not entries:
        counts["missing_or_invalid_versions"] += 1
        return None
    timestamps = []
    try:
        for i, entry in enumerate(entries, 1):
            if entry["version"] != f"v{i}":
                counts["nonconsecutive_version_labels"] += 1
                counts["invalid_version_history"] += 1
                return None
            timestamp = parsedate_to_datetime(entry["created"])
            if timestamp.tzinfo is None:
                raise ValueError("missing timezone")
            timestamps.append(timestamp.astimezone(UTC))
        if timestamps != sorted(timestamps):
            counts["nonchronological_version_dates"] += 1
            counts["invalid_version_history"] += 1
            return None
    except (IndexError, KeyError, TypeError, ValueError, OverflowError):
        counts["invalid_version_entries_or_dates"] += 1
        counts["invalid_version_history"] += 1
        return None
    return timestamps[0].date().isoformat(), timestamps[-1].date().isoformat(), len(entries)


def inspect(record, counts, category):
    invalid = False
    for field in FIELDS:
        if not isinstance(record.get(field), str) or not record[field].strip():
            counts[f"missing_or_invalid_{field}"] += 1
            invalid = True
    if isinstance(record.get("id"), str) and not ID.fullmatch(record["id"]):
        counts["unexpected_id_format"] += 1
        invalid = True
    doi = record.get("doi")
    if doi is None or (isinstance(doi, str) and not doi.strip()):
        counts["missing_or_blank_doi"] += 1
    elif not isinstance(doi, str):
        counts["invalid_doi_type"] += 1
    else:
        counts["present_doi"] += 1
    try:
        raw_date = record["update_date"]
        update_day = date.fromisoformat(raw_date).isoformat()
        if raw_date != update_day:
            raise ValueError("expected ISO calendar date")
    except (KeyError, TypeError, ValueError):
        counts["missing_or_invalid_update_date"] += 1
        update_day = None
    history = versions(record, counts)
    if not isinstance(record.get("categories"), str) or category not in record["categories"].split():
        return None
    counts["category_records"] += 1
    if invalid or history is None:
        counts["category_records_skipped"] += 1
        return None
    first_day, latest_day, version_count = history
    return (
        record["id"], record["title"], record["abstract"], record["categories"],
        first_day, latest_day, update_day, version_count,
    )


def build(db, metadata, category, expected_sha256):
    counts = Counter()
    digest = hashlib.sha256()
    pending = []
    started = time.perf_counter()
    db.executescript(SCHEMA)
    with metadata.open("rb") as lines, db:
        for line in lines:
            counts["lines"] += 1
            digest.update(line)
            try:
                record = json.loads(line)
                if not isinstance(record, dict):
                    raise ValueError("expected object")
            except (UnicodeError, ValueError):
                counts["invalid_json_or_non_object"] += 1
                continue
            counts["parsed_objects"] += 1
            item = inspect(record, counts, category)
            if item is not None:
                pending.append(item)
            if len(pending) >= 4096:
                db.executemany("INSERT INTO papers VALUES (?,?,?,?,?,?,?,?)", pending)
                pending.clear()
        db.executemany("INSERT INTO papers VALUES (?,?,?,?,?,?,?,?)", pending)
        if digest.hexdigest() != expected_sha256:
            raise ValueError("Metadata SHA-256 differs from the acquisition receipt")
        populate_seconds = time.perf_counter() - started
        fts_started = time.perf_counter()
        db.execute("INSERT INTO search(search) VALUES ('rebuild')")
        db.execute("INSERT INTO search(search, rank) VALUES ('integrity-check', 1)")
    counts["indexed_records"] = db.execute("SELECT count(*) FROM papers").fetchone()[0]
    return dict(sorted(counts.items())), {
        "snapshot_scan_and_load_seconds": populate_seconds,
        "fts_rebuild_check_and_commit_seconds": time.perf_counter() - fts_started,
        "audit_and_build_seconds": time.perf_counter() - started,
    }


def retrieve(db, query, cutoff, top=None):
    tail = " LIMIT ?" if top is not None else ""
    params = (query, cutoff) if top is None else (query, cutoff, top)
    return db.execute(SQL + tail, params).fetchall()


def require(condition, message):
    if not condition:
        raise ValueError(message)


def smoke(db, cutoff, repeats):
    report = {}
    for name, expression in (("phrase", PHRASE), ("boolean_concepts", CONCEPTS)):
        full = retrieve(db, expression, cutoff)
        require(len(full) > 8, f"{name} needs more than eight matches in this sample")
        require(all(row[1] < cutoff for row in full), "date cutoff returned an ineligible row")
        expected = sorted(full, key=lambda row: row[0])
        expected.sort(key=lambda row: row[1], reverse=True)
        require(full == expected, "non-deterministic ordering or wrong tie-break")
        durations = []
        for _ in range(repeats):
            started = time.perf_counter_ns()
            top = retrieve(db, expression, cutoff, 8)
            durations.append((time.perf_counter_ns() - started) / 1_000_000)
            require(top == expected[:8], "Top-8 differs from the independently ordered results")
        boundary_day = full[0][1]
        boundary_rows = retrieve(db, expression, boundary_day)
        ties = [row for row in full if row[1] == boundary_day]
        require(boundary_rows == full[len(ties):], "exact cutoff day was not excluded")
        if name == "phrase":
            phrase = re.compile(r"\bretrieval[\W_]+augmented[\W_]+generation\b", re.I)
            require(all(phrase.search(row[4]) or phrase.search(row[5]) for row in full),
                    "phrase match found without adjacent tokens in a single field")
        else:
            a = {r[0] for r in retrieve(db, f"{PHRASE} OR RAG", cutoff)}
            b = {r[0] for r in retrieve(db, '"large language model" OR "large language models"', cutoff)}
            require({r[0] for r in full} == a & b, "Boolean grouping did not match set intersection")
        report[name] = {
            "match": expression, "qualified_matches": len(full), "top_k": len(top),
            "top_ids": [row[0] for row in top],
            "equal_cutoff_probe_utc_day": boundary_day,
            "excluded_matching_rows_on_that_day": len(ties),
            "latency_ms": {
                "median": statistics.median(durations),
                "p95": sorted(durations)[math.ceil(0.95 * repeats) - 1],
            },
        }
    eligible, revised, update_flag, last_equal_cutoff = db.execute("""
        SELECT count(*), sum(last_version_day > ?), sum(update_day >= ?), sum(last_version_day = ?)
        FROM papers WHERE v1_day < ?
        """, (cutoff, cutoff, cutoff, cutoff)).fetchone()
    risk = {
        "date_eligible": eligible,
        "last_version_after_cutoff": revised,
        "last_version_on_cutoff_day": last_equal_cutoff,
        "record_updated_on_or_after_cutoff": update_flag,
    }
    return report, risk


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("version", type=int)
    parser.add_argument("--category", default="cs.CL")
    parser.add_argument("--cutoff", type=date.fromisoformat, required=True)
    parser.add_argument("--repeats", type=int, default=25)
    args = parser.parse_args()
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9.-]*", args.category) or args.repeats < 1 or args.version < 1:
        parser.error("invalid category, repeats or version")
    root = data_root()
    stem = f"kaggle-arxiv-v{args.version}"
    receipt = json.loads((root / "manifests" / f"{stem}.json").read_text())
    metadata = root / "arxiv/metadata" / f"{stem}.jsonl"
    index = root / "arxiv/index" / f"{stem}-{args.category}.sqlite3"
    index.parent.mkdir(parents=True, exist_ok=True)
    journal_cutoff = args.cutoff.isoformat()
    nonce = f"{stem}-{args.category}-{journal_cutoff}"
    with tempfile.TemporaryDirectory(dir=index.parent) as stage:
        temporary = Path(stage) / index.name
        with closing(sqlite3.connect(temporary)) as db:
            counts, build_timing = build(db, metadata, args.category, receipt["metadata_sha256"])
            queries, risk = smoke(db, journal_cutoff, args.repeats)
        with temporary.open("rb") as handle:
            index_sha256 = hashlib.file_digest(handle, "sha256").hexdigest()
        result = {
            "dataset_version": args.version, "metadata_sha256": receipt["metadata_sha256"],
            "fields": counts, "category": args.category, "sqlite_version": sqlite3.sqlite_version,
            "index_path": index.relative_to(root).as_posix(),
            "index_bytes": temporary.stat().st_size, "index_sha256": index_sha256,
            "timing": build_timing, "cutoff_utc_day_exclusive": journal_cutoff,
            "order": ["v1_utc_day DESC", "arxiv_id BINARY ASC"], "tokenizer": "unicode61",
            "fts_columns": ["title", "abstract"],
            "version_risk": risk, "warm_repeats_per_query": args.repeats, "queries": queries,
        }
        temporary.replace(index)
    write_json(root / "manifests" / f"{nonce}-fts5.json", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
