"""Freeze arXiv v1 PDFs for already retrieved works, without running a search."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import time
import unicodedata

import pymupdf
import requests


ROOT = Path(__file__).resolve().parents[3]
WORKFLOW = ROOT / "outputs/planner_benchmark/workflow"
SOURCE_RUNS = (
    WORKFLOW / "20261124T035128490497Z-dev-01/runs/0001/dev-01",
    WORKFLOW / "20261124T035102564616Z-dev-02/runs/0001/dev-02",
)
ARXIV_MARK = re.compile(r"arxiv\s*:\s*(\d{4}\.\d{4,5}v\d+)", re.I)


def candidates():
    works = {}
    for source in SOURCE_RUNS:
        for path in sorted((source / "research-runs").glob("*/*/attempt-1.json")):
            task = json.loads(path.read_text())
            records = {r["source_record_id"]: r for bundle in task["research_bundles"] if bundle["search_executions"]
                       for r in bundle["source_records"]}
            for audit in task["candidate_audit"]:
                record = records[audit["source_record_id"]]
                identifier = re.sub(r"v\d+$", "", record["external_id"])
                if record["source_id"] != "arxiv" or not re.fullmatch(r"\d{4}\.\d{4,5}", identifier):
                    raise ValueError(f"Unexpected arXiv identifier: {identifier}")
                work = works.setdefault(identifier, {"arxiv_id": identifier, "version": identifier + "v1",
                    "title": record["title"], "source_url": f"https://arxiv.org/pdf/{identifier}v1",
                    "candidate_records": []})
                work["candidate_records"].append({"subject": source.name, "point": task["novelty_point_id"],
                    "source_record_id": record["source_record_id"], "external_id": record["external_id"]})
    return works


def pdf_cache(roots, keys):
    matches = {key: [] for key in keys}
    excluded = {".git", ".venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache"}
    for root in roots:
        for directory, dirs, files in os.walk(root):
            dirs[:] = [name for name in dirs if name not in excluded]
            for name in files:
                if name.lower().endswith(".pdf"):
                    for key in re.findall(r"\d{4}\.\d{4,5}", name):
                        if key in matches:
                            matches[key].append(Path(directory) / name)
    return matches


def parse_pdf(data, work, *, authoritative_url):
    if not data.startswith(b"%PDF"):
        raise ValueError("not a PDF")
    with pymupdf.open(stream=data, filetype="pdf") as doc:
        pages = [page.get_text() for page in doc]
    if not pages or sum(len(page.strip()) for page in pages) < max(1500, 150 * len(pages)):
        raise ValueError("insufficient extracted text")
    marks = ARXIV_MARK.findall(pages[0].replace("\n", " "))
    if work["version"] in marks:
        identity = "first_page_arxiv_version"
    else:
        def normalize(s):
            return "".join(c for c in unicodedata.normalize("NFKC", s).casefold() if c.isalnum())
        if not authoritative_url or marks or normalize(work["title"]) not in normalize(pages[0]):
            raise ValueError(f"unverified paper/version; first-page arXiv IDs: {marks}")
        identity = "versioned_official_pdf_and_first_page_title"
    return "\n".join(pages).encode("utf-8"), {"pages": len(pages), "identity_check": identity}


def freeze(output, cache_roots):
    works = candidates()
    cache = pdf_cache(cache_roots, works)
    print(f"Selected {len(works)} papers; cached named PDFs for {sum(bool(paths) for paths in cache.values())}.", flush=True)
    output.mkdir(parents=True, exist_ok=True)
    if (output / "manifest.json").exists():
        raise FileExistsError(f"Corpus is frozen: {output}")
    for directory in ("pdf", "texts"):
        (output / directory).mkdir(exist_ok=True)
    last_request = 0.0
    session = requests.Session()
    session.headers.update({"User-Agent": "Novelty-Planner-Benchmark/1.0 (fixed research corpus)"})
    for key, work in works.items():
        pdf = output / "pdf" / (work["version"] + ".pdf")
        text = output / "texts" / (work["version"] + ".txt")
        data = None
        for local in ([pdf] if pdf.exists() else []) + cache[key]:
            try:
                data = local.read_bytes()
                content, info = parse_pdf(data, work, authoritative_url=False)
                origin = "local_verified_pdf"
                break
            except (ValueError, RuntimeError, OSError):
                data = None
        errors = []
        if data is None:
            for _ in range(2):
                time.sleep(max(0, last_request + 3.1 - time.monotonic()))
                last_request = time.monotonic()
                response = None
                try:
                    response = session.get(work["source_url"], timeout=(10, 55))
                    response.raise_for_status()
                    data = response.content
                    content, info = parse_pdf(data, work, authoritative_url=response.url == work["source_url"])
                    origin = "arxiv_pdf"
                    break
                except (requests.RequestException, ValueError, RuntimeError) as exc:
                    errors.append(str(exc)[:350])
                    data = None
                    if isinstance(exc, requests.HTTPError) and exc.response.status_code in {403, 404}:
                        break
                    if response is not None and str(response.headers.get("Retry-After", "")).isdigit():
                        time.sleep(int(response.headers["Retry-After"]))
        if data is None:
            work.update(status="unavailable", errors=errors)
        else:
            pdf.write_bytes(data)
            text.write_bytes(content)
            work.update(status="available", origin=origin, **info,
                text_path=str(text.relative_to(output)), text_sha256=hashlib.sha256(content).hexdigest(),
                text_chars=len(content.decode()), pdf_path=str(pdf.relative_to(output)),
                pdf_sha256=hashlib.sha256(data).hexdigest())
        print(key, work["status"], work.get("pages"), work.get("errors", []), flush=True)
    manifest = {"schema_version": 1, "version_policy": "arXiv v1 for every selected candidate",
        "extraction": f"PyMuPDF {pymupdf.__version__}, page.get_text() joined with newline",
        "works": list(works.values())}
    temporary = output / "manifest.tmp"
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporary.rename(output / "manifest.json")


def record_manifest(output, record):
    raw_manifest = (output / "manifest.json").read_bytes()
    manifest = json.loads(raw_manifest)
    fields = ("arxiv_id", "version", "source_url", "status", "pages", "pdf_sha256",
              "text_sha256", "identity_check", "text_chars", "errors")
    summary = {"manifest_sha256": hashlib.sha256(raw_manifest).hexdigest(),
               "version_policy": manifest["version_policy"], "extraction": manifest["extraction"],
               "works": [{k: work[k] for k in fields if k in work} for work in manifest["works"]]}
    with record.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(summary, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--cache-root", type=Path, action="append", default=[])
    parser.add_argument("--record", type=Path, help="write a compact provenance record of this freeze")
    args = parser.parse_args()
    freeze(args.output.resolve(), args.cache_root)
    if args.record:
        record_manifest(args.output.resolve(), args.record)
