"""Read-only supplemental screening. Report paths and match types without copying source text."""

from collections import Counter
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import unicodedata
from urllib.parse import unquote

import pymupdf


TREE = Path(__file__).resolve().parents[2]
INTAKE = TREE / "outputs/refactor/holdout-intake"
TIP = "c6246bd42b236ac763af383daa360d473c9a86cb"
EXTRA = "ebe1273b387ce6ebb3d0b0d70190c48c5f45e41e"
KEYS = ("timesaf", "sparsepool", "lohrec", "anchored")
SKIP = re.compile(
    r"(^|/)(?:\.env|\.aws|\.ssh|\.codex|\.git)|credential|secret|password|private|"
    r"(^|[./_-])(?:key|token|auth|session|cookie)(?:[./_-]|$)", re.I,
)
IGNORE_DIRS = {"tmp", "candidate-history", "__pycache__", "node_modules", ".venv", ".pytest_cache"}
TEXT = set(".md .py .json .jsonl .txt .xml .csv .ts .tsx .toml .yaml .yml .html .htm .rst .js "
           ".mjs .bib .tsv .ndjson .log .tex .ris .jsonld .ndjson .ipynb .in .out .head".split())
DATABASE = {".sqlite", ".sqlite3", ".db"}
SHORT = re.compile(r"(?<![a-z0-9])(TimeSAF|SparsePool|LOHRec|Anchored Cyclic Generation)(?![a-z0-9])", re.I)


def compact(text):
    if "\\u" in text:
        text = re.sub(r"\\u([a-fA-F0-9]{4})", lambda m: chr(int(m[1], 16)), text)
    return re.sub(r"[\W_]+", "", unicodedata.normalize("NFKC", html.unescape(unquote(text))).casefold())


def markers():
    words, files = {}, {}
    for key in KEYS:
        folder = INTAKE / key
        identity = json.loads((folder / "same-source.json").read_bytes())
        paper = json.loads((folder / "paper-input.json").read_bytes())
        for value in identity["pdf_sha256"]:
            files[value] = key
            words[value[:24]] = key + "/hash"
        for values in identity["identifiers"].values():
            for value in values:
                words[compact(value)] = key + "/id"
        title = compact(identity["title"])
        words[title] = key + "/title"
        words[title[-45:]] = key + "/title-ending"
        for field, passages in (("abstract", [paper["abstract"]]),
                                ("body", paper["full_text"].split("\n\n")[1:])):
            for paragraph in passages:
                text = compact(paragraph.split("\n", 1)[-1])
                for i in range(0, len(text) - 79, 220):
                    words[text[i:i + 80]] = key + "/" + field
    return words, files


def git(*args):
    return subprocess.check_output(["git", *args], cwd=TREE)


def kind(path):
    ext = Path(path).suffix.lower()
    if SKIP.search(path):
        return None
    if ext == ".pdf":
        return "pdf"
    if ext in DATABASE:
        return "database_bytes"
    if ext in TEXT or not ext:
        return "text"
    return None


def historical():
    # One representative path per reachable object. Supplement only the named
    # snapshot. No checkout, source restoration or access to another worktree.
    objects = {}
    rows = git("-c", "core.quotePath=false", "rev-list", "--objects", TIP).decode(errors="replace")
    for line in rows.splitlines():
        oid, _, path = line.partition(" ")
        if path:
            objects[oid] = ("history", path.strip('"'))
    for row in git("ls-tree", "-rz", "--full-tree", EXTRA).split(b"\0"):
        if row:
            head, path = row.split(b"\t", 1)
            mode, _, oid = head.decode().split()
            if mode in {"100644", "100755"}:
                objects.setdefault(oid, ("supplement", path.decode(errors="replace")))
    with subprocess.Popen(["git", "cat-file", "--batch"], cwd=TREE,
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as child:
        for oid, (scope, path) in objects.items():
            if not kind(path):
                continue
            child.stdin.write(oid.encode() + b"\n")
            child.stdin.flush()
            name, obj, size = child.stdout.readline().split()
            raw = child.stdout.read(int(size))
            if name.decode() != oid or child.stdout.read(1) != b"\n":
                raise ValueError("incomplete historical object")
            if obj == b"blob":
                yield scope, path, raw
        child.stdin.close()
        if child.wait():
            raise RuntimeError("could not enumerate historical objects")


def local(unavailable):
    for base, dirs, names in os.walk(TREE / "outputs"):
        folder = Path(base)
        dirs[:] = [name for name in dirs if name not in IGNORE_DIRS and not name.startswith("holdout")
                   and not SKIP.search(name) and not (folder / name).is_symlink()]
        for name in names:
            file = folder / name
            path = file.relative_to(TREE).as_posix()
            if not kind(path) or file.is_symlink() or not file.is_file():
                continue
            try:
                yield "outputs", path, file.read_bytes()
            except OSError:
                unavailable.append(path)


def run():
    words, files = markers()
    counts, cache, hits, unavailable = Counter(), {}, [], []
    pymupdf.TOOLS.mupdf_display_errors(False)
    pymupdf.TOOLS.mupdf_display_warnings(False)
    for items in (historical(), local(unavailable)):
        for scope, path, raw in items:
            file_type = kind(path)
            counts[scope + "/" + file_type] += 1
            digest = hashlib.sha256(raw).hexdigest()
            if digest not in cache:
                found = set()
                if digest in files:
                    found.add(files[digest] + "/exact-pdf")
                text = raw.decode("utf-8", errors="ignore")
                if raw.startswith(b"%PDF-"):
                    try:
                        with pymupdf.open(stream=raw, filetype="pdf") as doc:
                            text = "\n".join(page.get_text() for page in doc)
                            if not text.strip():
                                unavailable.append(path)
                    except (RuntimeError, ValueError, pymupdf.FileDataError):
                        unavailable.append(path)
                found.update("name/" + m.lower() for m in SHORT.findall(text))
                flat = compact(text)
                found.update(label for term, label in words.items() if term in flat)
                cache[digest] = sorted(found)
            if cache[digest]:
                hits.append(dict(path=path, scope=scope, sha256=digest, matches=cache[digest]))
    return dict(history=TIP, snapshot=EXTRA, counts=counts, unique=len(cache),
                unavailable=sorted(unavailable), hits=sorted(hits, key=lambda row: row["path"]))


if __name__ == "__main__":
    print(json.dumps(run(), ensure_ascii=False, indent=2, sort_keys=True))
