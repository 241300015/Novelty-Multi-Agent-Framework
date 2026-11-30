"""Verify actual workflow reads against stored source records and version receipts."""
from datetime import date
import gzip
import hashlib
import json
import re
from pathlib import Path

DATE = re.compile(r"^\d{4}-\d\d-\d\d(?:$|T)")
ARXIV_VERSION = re.compile(r"^(\d{4}\.\d+|[a-z.-]+/\d{7})(v\d+)?$", re.I)


def read(path, default=None):
    if path.is_file():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def jsonl(path):
    if path.is_file():
        with path.open(encoding="utf-8") as handle:
            yield from (json.loads(line) for line in handle if line.strip())


def objects(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from objects(child)


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def digest(item):
    return sha(json.dumps(item, ensure_ascii=False, sort_keys=True))


def identifier(work):
    for name in ("arxiv", "doi"):
        for item in work.get("identifiers", ()):
            if item.get("namespace", "").lower() != name:
                continue
            value = item["value"]
            match = ARXIV_VERSION.fullmatch(value) if name == "arxiv" else None
            return match[1] if match else value.lower()
    return work.get("work_id")


def calendar_date(raw, *keys):
    for key in keys:
        value = raw.get(key)
        if isinstance(value, str) and DATE.match(value):
            try:
                return date.fromisoformat(value[:10]).isoformat()
            except ValueError:
                continue
    return None


def fold(text):
    return " ".join(text.split())


def records(collection):
    return collection.values() if isinstance(collection, dict) else collection or ()


class Receipts:
    def __init__(self, workspace, material=None, parser_receipts=None, cutoff=None):
        self.work = {}
        self.source = {}
        self.artifact = {}
        self.reads = {}
        self.cache = {}
        self.verified_versions = {}
        self.material = material or {}
        self.parser_receipts = parser_receipts or {}
        self.cutoff = cutoff
        if not workspace:
            return
        for folder, namespace in (("references", "research_reference"), ("subject_references", "subject_reference")):
            root = workspace / folder
            manifest = read(root / "list.json", {})
            for work in records(manifest.get("works")):
                self.work[(namespace, work["work_id"])] = work
            for source in records(manifest.get("source_records")):
                self.source[(namespace, source["source_record_id"])] = source
            for artifact in records(manifest.get("artifacts")):
                self.artifact[(namespace, artifact["artifact_id"])] = (root.resolve(), artifact)

    def public_work(self, handle, namespace="research_reference"):
        return identifier(self.work.get((namespace, handle), {"work_id": handle}))

    def index(self, data):
        for row in objects(data):
            if not {"read_id", "artifact_id", "work_id", "char_start", "char_end"}.issubset(row):
                continue
            raw = row.get("text")
            if not isinstance(raw, str) and not row.get("text_sha256"):
                continue
            namespace = row.get("namespace", "research_reference")
            key = (namespace, row["read_id"])
            if isinstance(raw, str) or key not in self.reads:
                self.reads[key] = row

    def index_trace(self, path):
        if path.is_file():
            with gzip.open(path, "rt", encoding="utf-8") as handle:
                for line in handle:
                    event = json.loads(line)
                    if event.get("tool") == "reader":
                        self.index(event.get("observation"))

    def document(self, namespace, artifact_id):
        key = (namespace, artifact_id)
        if key in self.cache:
            return self.cache[key]
        pair = self.artifact.get(key)
        if not pair:
            return None, {}, {}
        root, artifact = pair
        source = self.source.get((namespace, artifact["source_record_id"]), {})
        if artifact["role"] == "abstract":
            blob = source.get(artifact.get("source_field") or "abstract")
        else:
            relative = artifact.get("relative_path")
            path = (root / relative).resolve() if relative else None
            blob = path.read_bytes().decode("utf-8") if path and path.is_relative_to(root) and path.is_file() and artifact["role"] == "extracted_text" else None
        if not isinstance(blob, str) or sha(blob) != artifact["sha256"]:
            blob = None
        self.cache[key] = (blob, artifact, source)
        return self.cache[key]

    def version(self, work, artifact, source):
        external = source.get("external_id") or ""
        explicit = artifact.get("version_label")
        if explicit and re.fullmatch(r"v\d+", explicit) and ARXIV_VERSION.fullmatch(external):
            explicit = re.sub(r"v\d+$", "", external) + explicit
        version = explicit or (external if ARXIV_VERSION.fullmatch(external) else None)
        published = None
        historical = self.material.get(work)
        extent = artifact.get("role")
        hashed = artifact.get("sha256")
        if historical:
            body = extent == "extracted_text" and hashed == self.parser_receipts.get(work, {}).get("parsed_sha256")
            abstract = extent == "abstract" and hashed == sha(historical.get("abstract") or "")
            if (body or abstract) and version in {historical.get("version"), str(work) + str(historical.get("version"))}:
                published = historical["body_date" if body else "abstract_date"]
                return version, published, True
            return version, None, False
        if (work, version) in self.verified_versions:
            return version, self.verified_versions[work, version], True
        metadata = source.get("publication_stage_provenance") or {}
        metadata_date = calendar_date(metadata, "version_date", "date", "published_at", "published_date")
        raw = source.get("raw_metadata") or {}
        if ARXIV_VERSION.fullmatch(external):
            if version == external and re.search(r"v1$", external):
                published = calendar_date(raw, "published", "published_at", "publication_date", "first_public_date")
            elif version == external and re.search(r"v\d+$", external):
                published = calendar_date(raw, "version_date", "updated")
            if not published and version == external:
                published = metadata_date
        else:
            published = calendar_date(raw, "datePublished", "published_date", "publication_date", "publicationDate") or metadata_date
        return version, published, True

    def index_versions(self, data):
        for row in objects(data):
            if row.get("status") not in {"same_work_cross_version", "same_version"}:
                continue
            ident, number = row.get("arxiv_id"), row.get("material_version")
            actual = calendar_date(row, "material_version_date")
            if ident and type(number) is int and actual:
                key = (ident, f"{ident}v{number}")
                if key in self.verified_versions and self.verified_versions[key] != actual:
                    raise ValueError("Conflicting dates for the same verified edition")
                self.verified_versions[key] = actual

    def observed(self, namespace, read_id):
        row = self.reads.get((namespace, read_id), {})
        blob, artifact, source = self.document(namespace, row.get("artifact_id"))
        left, right = row.get("char_start"), row.get("char_end")
        if blob is None or not isinstance(left, int) or not isinstance(right, int) or not 0 <= left < right <= len(blob):
            return row, None, artifact, source
        window = blob[left:right]
        receipt_hash = row.get("artifact_hash", row.get("sha256"))
        if row.get("work_id") != artifact["work_id"] or receipt_hash != artifact["sha256"]:
            return row, None, artifact, source
        if "text" in row and row["text"] != window or "text_sha256" in row and row["text_sha256"] != sha(window):
            return row, None, artifact, source
        return row, window, artifact, source

    def anchor(self, evidence):
        prov = evidence.get("provenance") or {}
        ns = evidence.get("namespace", prov.get("artifact_namespace", "research_reference"))
        rid = evidence.get("read_id", prov.get("read_id"))
        locator = evidence.get("locator") or evidence
        quote = evidence.get("exact_quote", evidence.get("quote", ""))
        start, end = locator.get("char_start"), locator.get("char_end")
        row, window, artifact, source = self.observed(ns, rid)
        handle = evidence["work_id"]
        local_work = self.public_work(handle, ns)
        source_id = evidence.get("source_record_id", prov.get("source_record_id"))
        identity = (bool(artifact) and handle == row.get("work_id") == artifact["work_id"] == source.get("work_id")
                    and evidence.get("artifact_id") == row.get("artifact_id")
                    and source_id == artifact["source_record_id"] == source.get("source_record_id")
                    and evidence.get("artifact_hash", artifact["sha256"]) == artifact["sha256"])
        coordinates = (window is not None and isinstance(start, int) and isinstance(end, int)
                       and row["char_start"] <= start < end <= row["char_end"]
                       and prov.get("quote_char_start", start) == start and prov.get("quote_char_end", end) == end
                       and prov.get("read_char_start", row["char_start"]) == row["char_start"]
                       and prov.get("read_char_end", row["char_end"]) == row["char_end"])
        delta = row.get("char_start", 0)
        exact = window[start - delta:end - delta] if coordinates else ""
        match = "unbound"
        if identity and exact and fold(quote) == fold(exact):
            match = "exact" if quote == exact else "whitespace_normalized"
        version, published, version_verified = self.version(local_work, artifact, source)
        if evidence.get("version_label") not in (None, artifact.get("version_label")):
            version_verified = False
        date_verified = bool(published and self.cutoff and published <= self.cutoff)
        if not self.cutoff and not published:
            date_state = "unknown_date"
        elif not self.cutoff:
            date_state = "cutoff_unavailable"
        else:
            date_state = "eligible" if date_verified else "post_cutoff" if published else "unknown_date"
        return {"evidence_id": evidence["evidence_id"], "work_id": local_work,
                "artifact_id": evidence.get("artifact_id"), "artifact_sha256": artifact.get("sha256"),
                "namespace": ns, "read_id": rid, "source_record_id": source_id,
                "char_start": start, "char_end": end, "match": match,
                "locator_verified": match != "unbound", "version": version, "source_date": published,
                "date_state": date_state, "extent": artifact.get("role"), "quote_sha256": sha(quote),
                "verified": match != "unbound" and version_verified and date_verified,
                "context": window[max(0, start - delta - 320):end - delta + 320] if coordinates else "",
                "quote": quote}
