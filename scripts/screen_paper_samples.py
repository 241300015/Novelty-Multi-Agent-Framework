"""Recheck local candidate structure. Emit counts and identifiers only."""

from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import re
import unicodedata

import pymupdf


ROOT = Path(__file__).resolve().parents[1]
HEADING = re.compile(r"(?:(?:[ivx\d]+|第[一二三四五六七八九\d]+章)[.、]?)?"
                     r"(?:references?|bibliography|参考文献|主要参考文献):?")
YEAR = re.compile(r"(?<!\d)(?:19|20)\d{2}(?!\d)")
NUMBER = re.compile(r"^\s*\[\s*(\d{1,3})\s*\]")


def folded(text):
    return "".join(c for c in unicodedata.normalize("NFKC", text).casefold() if c.isalnum())


def local_files(directory, pattern):
    base = directory.resolve()
    for path in sorted(directory.rglob(pattern)):
        if path.is_file() and not path.is_symlink() and path.resolve().is_relative_to(base):
            yield path


def usage_index(directory, sizes):
    """Only title and paper_id join historical inputs to reports."""
    titles, reports, copies = defaultdict(Counter), Counter(), Counter()
    for path in local_files(directory, "paper.json"):
        row = json.loads(path.read_text(encoding="utf-8"))
        title = folded(row.get("title") or "")
        if title and row.get("paper_id"):
            titles[title][row["paper_id"]] += 1
    for path in local_files(directory, "report.json"):
        reports[json.loads(path.read_text(encoding="utf-8")).get("paper_id")] += 1
    for path in local_files(directory, "*.pdf"):
        if path.stat().st_size in sizes:
            copies[hashlib.sha256(path.read_bytes()).hexdigest()] += 1
    return titles, reports, copies


def measure(path, declared, usage):
    raw = path.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != declared["sha256"] or len(raw) != declared["bytes"]:
        raise ValueError(f"candidate bytes changed: {path.name}")
    titles, reports, copies = usage
    text_hash = hashlib.sha256()
    chars = suspect = years = lines = 0
    blank, empty, sparse, labels = [], [], [], set()
    heading = None
    with pymupdf.open(stream=raw, filetype="pdf") as doc:
        if doc.needs_pass or doc.is_repaired or len(doc) != declared["pages"] or not len(doc):
            raise ValueError(f"unverified PDF structure: {path.name}")
        for number, page in enumerate(doc, 1):
            pix = page.get_pixmap(matrix=pymupdf.Matrix(.5, .5), colorspace=pymupdf.csGRAY,
                                  alpha=False, annots=False)
            if pix.is_unicolor:
                blank.append(number)
            text = unicodedata.normalize("NFKC", page.get_text("text"))
            normalized = folded(text)
            if number == 1:
                matches = [ids for title, ids in titles.items() if title in normalized]
            text_hash.update(normalized.encode())
            count = sum(c.isalnum() for c in text)
            chars += count
            if count == 0:
                empty.append(number)
            if count < 100:
                sparse.append(number)
            suspect += sum(c == "\ufffd" or unicodedata.category(c) == "Co" for c in text)
            for line in text.splitlines():
                if not line.strip():
                    continue
                if HEADING.fullmatch("".join(line.split()).casefold()):
                    heading = heading or number
                elif heading is not None:
                    if match := NUMBER.match(line):
                        labels.add(int(match.group(1)))
                    if lines < 80:
                        lines += 1
                        years += bool(YEAR.search(line))
        pages, embedded = len(doc), doc.embfile_count()
    through = 0
    while through + 1 in labels:
        through += 1
    ids = {key for group in matches for key in group}
    return dict(file=path.name, sha256=digest, pages=pages, embedded_files=embedded,
                uniform=blank, no_text=empty, sparse=sparse,
                chars=chars, suspect=suspect, text_sha256=text_hash.hexdigest(),
                heading=heading, numbered_through=through, year_lines=years, window_lines=lines,
                historical_copies=copies[digest], title_inputs=sum(sum(g.values()) for g in matches),
                matched_reports=sum(reports[key] for key in ids))


def screen(root=ROOT):
    manifest = (root / "docs/agent-refactor/evaluation-samples.json").read_bytes()
    declared = json.loads(manifest)
    entries = {row["file"]: row for row in declared}
    paths = list(local_files(root / "examples/paper-samples", "*.pdf"))
    if len(entries) != len(declared) or sorted(p.name for p in paths) != sorted(entries):
        raise ValueError("candidate inventory differs from evaluation-samples.json")
    usage = usage_index(root / "docs/experiments", {row["bytes"] for row in declared})
    rows = [measure(path, entries[path.name], usage) for path in paths]
    return dict(pymupdf=pymupdf.__version__, unicode=unicodedata.unidata_version,
                manifest_sha256=hashlib.sha256(manifest).hexdigest(),
                distinct_files=len({r["sha256"] for r in rows}),
                distinct_texts=len({r["text_sha256"] for r in rows}), rows=rows)


if __name__ == "__main__":
    pymupdf.TOOLS.mupdf_display_warnings(False)
    pymupdf.TOOLS.mupdf_display_errors(False)
    print(json.dumps(screen(), ensure_ascii=False, indent=2))
