"""Audit source data and original material receipts without invoking workflow code."""
from collections import defaultdict
from datetime import date
from hashlib import sha256
import json
import re
import unicodedata
from urllib.parse import unquote, urlsplit


ARXIV = re.compile(r"(\d{4}\.\d{4,5}|[a-z][a-z.-]*/\d{7})(v[1-9]\d*)?", re.I)
DOI = re.compile(r"10\.\d{4,9}/\S+", re.I)
SOURCE_NS = "research_reference"
VERSION_STATES = {"same_version", "same_work_cross_version"}


def read(path, default=None):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default


def lines(path):
    if path.is_file():
        with path.open(encoding="utf-8") as handle:
            for line in handle:
                if line.strip():
                    yield json.loads(line)


def records(value):
    return value.values() if isinstance(value, dict) else value or ()


def walk(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from walk(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk(child)


def day(value):
    if not isinstance(value, str) or len(value) != 10 and value[10:11] not in ("T", " "):
        return None
    try:
        return date.fromisoformat(value[:10]).isoformat()
    except ValueError:
        return None


def text_hash(text):
    return sha256(text.encode("utf-8")).hexdigest()


def digest(data):
    return text_hash(json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":")))


def fold(text):
    return " ".join(text.split())


def title_key(text):
    return "".join(c for c in unicodedata.normalize("NFKC", text).casefold() if c.isalnum())


def link(value):
    if not isinstance(value, str) or not value.strip():
        return None
    value = unquote(value.strip())
    parts = urlsplit(value)
    host, path = parts.hostname, parts.path.strip("/")
    if host in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        folder, _, local = path.partition("/")
        match = ARXIV.fullmatch(local.removesuffix(".pdf"))
        if match and folder in {"abs", "pdf", "html"}:
            return ("arxiv", match.group().casefold())
    if host in {"doi.org", "dx.doi.org"}:
        value = path
    value = value.casefold().removeprefix("doi:").strip()
    if DOI.fullmatch(value):
        return ("doi", value)
    match = ARXIV.fullmatch(value.removeprefix("arxiv:").strip())
    return ("arxiv", match.group().casefold()) if match else None


def work_identity(ident):
    if not ident:
        return None
    namespace, versioned = ident
    return f"{namespace}:{ARXIV.fullmatch(versioned)[1] if namespace == 'arxiv' else versioned}"


def known_identifiers(record):
    found = set()
    for identifier in records(record.get("identifiers")):
        namespace, spelling = identifier.get("namespace"), identifier.get("value")
        parsed = link(spelling)
        if parsed is not None and parsed[0] == namespace:
            found.add(work_identity(parsed))
    return found


def date_state(source_day, cutoff):
    if not cutoff:
        return "no_cutoff"
    if not source_day:
        return "unknown_version_date"
    if source_day > cutoff:
        return "post_cutoff"
    if source_day == cutoff:
        return "same_day_unknown_order"
    return "eligible"


def observed_depth(observations):
    intervals = defaultdict(list)
    for row in observations:
        intervals[(row["work_id"], row["artifact_id"], row["role"], row.get("content_extent"))].append((row["char_start"], row["char_end"]))
    depth = defaultdict(lambda: {"characters": 0, "materials": 0, "full_text": 0, "body_materials": 0,
                                 "abstract_materials": 0})
    for (work_id, _, role, extent), spans in intervals.items():
        bounding_end = 0
        target = depth[work_id]
        for start, end in sorted(spans):
            target["characters"] += max(0, end - max(start, bounding_end))
            bounding_end = max(bounding_end, end)
        target["materials"] += 1
        target["body_materials"] += role == "extracted_text"
        target["full_text"] += role == "extracted_text" and extent == "full"
        target["abstract_materials"] += role == "abstract"
    return dict(depth)


class SourceAudit:
    """Index exact persisted read windows, material editions and evidence anchors."""

    def __init__(self, workspace, physical_id, scope):
        self.physical_id = physical_id
        self.scope = scope
        self.works, self.sources, self.artifacts = {}, {}, {}
        self.reads, self.version_days = defaultdict(list), defaultdict(set)
        self.first_arxiv_days = defaultdict(set)
        self.documents = {}
        for folder, namespace in (("references", SOURCE_NS), ("subject_references", "subject_reference")):
            directory = workspace / folder
            manifest = read(directory / "list.json", {})
            for work in records(manifest.get("works")):
                self.works[namespace, work["work_id"]] = work
            for source in records(manifest.get("source_records")):
                self.sources[namespace, source["source_record_id"]] = source
            for artifact in records(manifest.get("artifacts")):
                self.artifacts[namespace, artifact["artifact_id"]] = (directory.resolve(), artifact)

    def work_key(self, handle, namespace=SOURCE_NS):
        work = self.works.get((namespace, handle), {})
        identifiers = known_identifiers(work)
        for provider in ("arxiv:", "doi:"):
            matching = {key for key in identifiers if key.startswith(provider)}
            if len(matching) == 1:
                return next(iter(matching))
            if len(matching) > 1:
                break
        return f"local:{self.physical_id}:{handle}" if handle else None

    def index(self, data):
        for row in walk(data):
            needed = {"work_id", "artifact_id", "read_id", "char_start", "char_end"}
            if not needed.issubset(row) or not (isinstance(row.get("text"), str) or row.get("text_sha256")):
                continue
            key = row.get("namespace", SOURCE_NS), row["read_id"]
            self.reads[key].append(row)

    def index_versions(self, data):
        for row in walk(data):
            if row.get("status") not in VERSION_STATES:
                continue
            parsed = link(row.get("arxiv_id"))
            version = row.get("material_version")
            actual_day = day(row.get("material_version_date"))
            if parsed and parsed[0] == "arxiv" and type(version) is int and version > 0 and actual_day:
                key = work_identity(parsed)
                self.version_days[key, f"v{version}"].add(actual_day)
                if first_day := day(row.get("first_public_date")):
                    self.first_arxiv_days[key].add(first_day)

    def document(self, namespace, artifact_id):
        key = namespace, artifact_id
        if key not in self.documents:
            root, artifact = self.artifacts.get(key, (None, {}))
            source = self.sources.get((namespace, artifact.get("source_record_id")), {})
            blob = None
            if artifact.get("role") == "abstract":
                blob = source.get(artifact.get("source_field") or "abstract")
            elif artifact.get("role") == "extracted_text":
                path = (root / artifact["relative_path"]).resolve()
                if path.is_relative_to(root) and path.is_file():
                    try:
                        blob = path.read_bytes().decode("utf-8")
                    except UnicodeDecodeError:
                        pass
            if not isinstance(blob, str) or text_hash(blob) != artifact.get("sha256"):
                blob = None
            self.documents[key] = blob, artifact, source
        return self.documents[key]

    def observation(self, namespace, read_id):
        valid = {}
        for row in self.reads.get((namespace, read_id), ()):
            blob, artifact, source = self.document(namespace, row["artifact_id"])
            start, end = row["char_start"], row["char_end"]
            if blob is None or type(start) is not int or type(end) is not int or not 0 <= start < end <= len(blob):
                continue
            if row["work_id"] != artifact.get("work_id") or row.get("artifact_hash", row.get("sha256")) != artifact.get("sha256"):
                continue
            exact = blob[start:end]
            if "text" in row and exact != row["text"] or "text_sha256" in row and text_hash(exact) != row["text_sha256"]:
                continue
            key = (row["work_id"], row["artifact_id"], start, end, artifact["sha256"])
            valid[key] = row, exact, artifact, source
        return next(iter(valid.values())) if len(valid) == 1 else ({}, None, {}, {})

    def version(self, work_id, artifact, source):
        if not work_id or not work_id.startswith("arxiv:"):
            return None, None, "version_unavailable"
        external = link(source.get("external_id"))
        landing = link(source.get("landing_url"))
        if source.get("source_id") != "arxiv" or work_identity(external) != work_id or work_identity(landing) != work_id:
            return None, None, "version_identity_mismatch"
        source_edition, url_edition = ARXIV.fullmatch(external[1])[2], ARXIV.fullmatch(landing[1])[2]
        material_edition = artifact.get("version_label")
        if (source_edition and material_edition and source_edition != material_edition
                or url_edition and source_edition and url_edition != source_edition
                or url_edition and material_edition and url_edition != material_edition
                or any(k.startswith("arxiv:") and k != work_id for k in known_identifiers(source))):
            return material_edition, None, "version_identity_mismatch"
        edition = material_edition or source_edition
        if not edition or not re.fullmatch(r"v[1-9]\d*", edition):
            return None, None, "version_unavailable"
        dates = self.version_days.get((work_id, edition), set())
        raw = source.get("raw_metadata") or {}
        if source_edition == edition:
            keys = ("version_date", "published", "first_public_date") if edition == "v1" else ("version_date", "updated")
            dates = dates | {val for key in keys if (val := day(raw.get(key)))}
        if len(dates) > 1:
            return edition, None, "version_date_conflict"
        return edition, next(iter(dates), None), "identified"

    def target_identities(self):
        reliable = set()
        for raw in self.scope.get("tentative_identifiers", ()):
            if (raw.get("basis") or "").startswith(("PDF page 1 arXiv v", "PDF page 1 DOI")) or raw.get("reliable") is True:
                parsed = link(raw.get("value"))
                if parsed and parsed[0] == raw.get("namespace"):
                    reliable.add(work_identity(parsed))
        return reliable

    def target_match(self, namespace, handle, key):
        if not key:
            return "unavailable"
        work = self.works.get((namespace, handle), {})
        reliable = self.target_identities()
        if ({key} | known_identifiers(work)) & reliable:
            return "confirmed_self_match"
        original, found = self.scope.get("target_title"), work.get("title")
        if original and found and title_key(original) == title_key(found):
            return "title_match_needs_confirmation"
        return "no_observed_match" if original or reliable else "unavailable"

    def anchor(self, evidence):
        provenance = evidence.get("provenance") or {}
        ns = evidence.get("namespace", provenance.get("artifact_namespace", SOURCE_NS))
        read_id = evidence.get("read_id", provenance.get("read_id"))
        row, window, artifact, source = self.observation(ns, read_id)
        locator = evidence.get("locator") or evidence
        left, right = locator.get("char_start"), locator.get("char_end")
        source_id = evidence.get("source_record_id", provenance.get("source_record_id"))
        work_handle = evidence["work_id"]
        work_id = self.work_key(work_handle, ns)
        quote = evidence.get("exact_quote", evidence.get("quote", ""))
        identity = bool(artifact and source and work_handle == row["work_id"] == artifact["work_id"] == source.get("work_id")
                        and evidence.get("artifact_id") == row["artifact_id"]
                        and source_id == artifact.get("source_record_id") == source["source_record_id"]
                        and evidence.get("artifact_hash", artifact["sha256"]) == artifact["sha256"])
        offsets = (window is not None and type(left) is int and type(right) is int
                   and row["char_start"] <= left < right <= row["char_end"]
                   and provenance.get("quote_char_start", left) == left and provenance.get("quote_char_end", right) == right
                   and provenance.get("read_char_start", row["char_start"]) == row["char_start"]
                   and provenance.get("read_char_end", row["char_end"]) == row["char_end"])
        exact, context = "", ""
        if offsets:
            start, end = left - row["char_start"], right - row["char_start"]
            exact = window[start:end]
            context = window[max(0, start - 350):end + 350]
        match = "unbound"
        if identity and exact and fold(quote) == fold(exact):
            match = "exact" if quote == exact else "whitespace_normalized"
        edition, source_day, version_state = self.version(work_id, artifact, source)
        if evidence.get("version_label") not in (None, artifact.get("version_label")):
            version_state = "version_identity_mismatch"
        target_match = self.target_match(ns, work_handle, work_id)
        independent_cutoff = self.scope.get("independent_cutoff")
        workflow_cutoff = self.scope.get("workflow_cutoff")
        comparison_date_state = date_state(source_day, independent_cutoff or workflow_cutoff)
        return {
            "evidence_id": evidence["evidence_id"], "work_id": work_id, "source_record_id": source_id,
            "namespace": ns, "read_id": read_id, "artifact_id": evidence.get("artifact_id"),
            "artifact_sha256": artifact.get("sha256"), "char_start": left, "char_end": right,
            "identity_bound": identity, "range_in_read": offsets, "match": match,
            "edition": edition, "version_state": version_state, "version_date": source_day, "date_state": comparison_date_state,
            "workflow_date_state": date_state(source_day, workflow_cutoff),
            "independent_date_state": date_state(source_day, independent_cutoff),
            "material_role": artifact.get("role"), "content_extent": artifact.get("content_extent"),
            "target_match": target_match, "quote_sha256": text_hash(quote), "quote": quote, "context": context,
        }
