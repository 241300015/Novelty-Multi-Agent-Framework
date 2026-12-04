"""Paired arXiv services. Both arms see only first-edition metadata and abstracts.

Offline search executes the production adapter's fielded Boolean grammar over
the whole frozen corpus. Terms match contiguous normalized words. A matching
title contributes two points, an abstract one. Ties use the versioned ID.
An empty result is scoped to this corpus. Unsupported requests explicitly fail.
Live search uses the original arXiv ranking, then resolves exact first editions.
The manifest fixes one verification strategy for both phases. A separate Atom
request can confirm v1 consistency only. It cannot establish a revision history
or an independent publication.
"""

from contextlib import contextmanager
from dataclasses import replace
from datetime import date
import json
from pathlib import Path
from threading import RLock

from novelty_agent_framework.agents import DefaultEvidenceValidator
from novelty_agent_framework.ports import DoiMetadataRecord, ProviderMetadataResult, SearchHit
from novelty_agent_framework.ports.metadata import arxiv_abs_identifier, parse_arxiv_identifier
from novelty_agent_framework.schemas import EvidenceSource
from novelty_agent_framework.tools.database_search.providers import arxiv_web as web
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.retrieval_sources import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.structured_retrieval import ReplayMissError
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from scripts.collect_holdout_snapshot import SEARCH_POLICY, detail_coverage, rebuild
from scripts.holdout_snapshot_sources import (
    ABS, API, append, confirmation, confirmation_url, contents, edition, edition_query, excluded, feed, fetch, ids_url,
    normalize, now, search_url, sha,
)


def _rows(data):
    return [json.loads(line) for line in data.decode().splitlines()]


def _by_id(rows):
    result = {row["id"]: row for row in rows}
    if len(result) != len(rows):
        raise ValueError("duplicate edition")
    return result


def verify_snapshot(path, expected_sha256):
    """Pin every file and independently reconstruct rankings, exclusions and v1 records."""
    path = Path(path)
    root = path.parent
    data = path.read_bytes()
    if sha(data) != expected_sha256:
        raise ValueError("snapshot digest changed")
    manifest = json.loads(data)
    if manifest["schema_version"] != 1 or manifest["scope"] != "arxiv_v1_metadata_and_abstracts":
        raise ValueError("unknown snapshot contract")
    mode = manifest["verification"]
    if mode not in {"abstract_edition_history", "independent_atom_v1"}:
        raise ValueError("unknown verification strategy")
    atom = mode == "independent_atom_v1"
    ledger = "confirmations.jsonl" if atom else "editions.jsonl"
    files = {f["path"]: contents(root, f) for f in manifest["files"]}
    required = {"requests.jsonl", "index.json", ledger}
    if (len(manifest["files"]) != len(files) or not required <= files.keys() <= required | {"editions.jsonl"}):
        raise ValueError("missing or unexpected snapshot files")
    requests = _rows(files["requests.jsonl"])
    cached = {}
    for source in requests:
        url = source["url"]
        api = url.startswith(API + "?")
        identity = arxiv_abs_identifier(url)
        if not api and (not identity or identity[1] != 1):
            raise ValueError("unexpected collection URL")
        if source["path"] is not None:
            expected = "raw/" + source["sha256"] + (".atom" if api else ".html")
            if source["path"] != expected:
                raise ValueError("unbound original response")
            payload = contents(root, source)
            if source["status"] == 200:
                cached[url] = (source, payload)
        elif source["status"] == 200 or source["sha256"] is not None:
            raise ValueError("missing original response")

    def get(url):
        if url not in cached:
            raise ValueError("missing matching successful collection request")
        return cached[url]

    index, records = rebuild(manifest["plan"], manifest["exclusions"], get)
    if (json.loads(files["index.json"]) != index or any(manifest[k] != v for k, v in index.items())
            or contents(root, manifest["records_file"]) != records):
        raise ValueError("index differs from original Atom data")
    if manifest["records"] != _rows(files[ledger]):
        raise ValueError("edition status differs from collection log")
    pages = _by_id(manifest["records"])
    candidates = _by_id(_rows(records))
    if pages.keys() != candidates.keys():
        raise ValueError("edition accounting incomplete")
    if manifest["search_policy"] != SEARCH_POLICY or manifest["detail_coverage"] != detail_coverage(requests, pages):
        raise ValueError("search policy or detail coverage changed")
    if atom:
        for key, check in pages.items():
            source, payload = get(confirmation_url(check["requested"]))
            if source != check["source"]:
                raise ValueError("unbound confirmation response")
            try:
                confirmation(payload, check["requested"], source, candidates[key])
                status = "available"
            except ValueError as exc:
                status = str(exc)
            if check["status"] != status:
                raise ValueError("confirmation status differs from original Atom response")
    for key, page in _by_id(_rows(files.get("editions.jsonl", b""))).items():
        if key not in candidates:
            raise ValueError("unexpected edition")
        source = page["source"]
        if source and (source not in requests or source["url"] != ABS + key):
            raise ValueError("unbound edition response")
        if page["status"] == "available":
            original, payload = get(ABS + key)
            if source != original or edition(payload, edition_query(key)).status != "found":
                raise ValueError("unverified edition")
    return manifest


class FixtureMiss(ReplayMissError):
    """The requested material or operation is outside the frozen corpus."""

    def __init__(self, reason):
        super().__init__(f"fixture_miss: {reason}")


class Unavailable(ValueError):
    """The live provider cannot supply the requested material."""


def _parse(query):
    # The production web translator widens unknown fields to 'all'. Reject those
    # before tokenization so the paired study cannot silently alter the request.
    position = 0
    while position < len(query.rstrip()):
        match = web._TOKEN_RE.match(query, position)
        if not match:
            raise ValueError("unsupported query syntax")
        field = match["field"] or match["barefield"]
        if field and field.lower() not in web._FIELD_MAP:
            raise ValueError("unsupported search field")
        term = match["phrase"] if match["phrase"] is not None else match["word"]
        if term is not None and (not normalize(term) or any(c in term for c in "*?[]")
                                 or (match["word"] and ":" in term)):
            raise ValueError("unsupported search term")
        position = match.end()
    return web._QueryParser(web._tokenize(query)).parse()


def _score(node, title, abstract):
    if isinstance(node, web._TermNode):
        term = " " + normalize(node.term.text) + " "
        field = node.term.field
        points = 2 * (field != "abstract" and term in title) + (field != "title" and term in abstract)
        return points or None
    if isinstance(node, web._NotNode):
        return 0 if _score(node.operand, title, abstract) is None else None
    scores = [_score(child, title, abstract) for child in node.operands]
    found = [s for s in scores if s is not None]
    if not found or (node.joiner == "AND" and len(found) != len(scores)):
        return None
    return sum(found)


def _rank(tree, records):
    matched = []
    for key, record in records.items():
        score = _score(tree, " " + normalize(record["title"]) + " ", " " + normalize(record["abstract"]) + " ")
        if score is not None:
            matched.append((-score, key))
    return [key for _, key in sorted(matched)]


def _hit(row):
    return SearchHit(
        source_id="arxiv", document_id=parse_arxiv_identifier(row["id"])[0], external_id=row["id"],
        title=row["title"], authors=tuple(row["authors"]), year=int(row["published"][:4]),
        doi=row["doi"], url=row["url"], abstract=row["abstract"],
        raw_metadata={"channel": "arxiv", "published": row["published"],
                      "updated": row["updated"], "abstract_sha256": row["abstract_sha256"],
                      "atom_sha256": row["atom"]["sha256"]},
    )


def _atom_record(row, source):
    return DoiMetadataRecord(
        "arxiv", row["doi"], "bibliographic", title=row["title"], authors=tuple(row["authors"]),
        year=int(row["published"][:4]), abstract=row["abstract"], url=row["url"],
        arxiv_id=parse_arxiv_identifier(row["id"])[0], arxiv_version=1,
        raw_metadata={
            "basis": "independent_atom_v1", "version_history_verified": False,
            "independent_publication_verified": False, "published": row["published"], "updated": row["updated"],
            "abstract_sha256": row["abstract_sha256"], "confirmation_source": dict(source),
        },
    )


class _FirstEditionValidator(DefaultEvidenceValidator):
    """Opt in only for this study. The ordinary Validator still requires the revision history."""

    def __init__(self, service):
        super().__init__(metadata_retrieval=MetadataRetrievalService([service], prefer_exact_arxiv=True))
        self.verify_arxiv_first_edition = service._prove_first_edition


def summarize_audit(path):
    path = Path(path)
    rows = _rows(path.read_bytes()) if path.exists() else []
    offline = [r for r in rows if r["phase"] == "offline"]
    materials = [r for r in rows if r["operation"] in {"resolve", "verify", "full_text"}]
    return {
        "fixture_misses": {"hits": sum(r["outcome"] == "fixture_miss" for r in offline), "total": len(offline)},
        "throttled": {"hits": sum(r["throttled"] for r in rows), "total": sum(r["physical_requests"] for r in rows)},
        "unavailable": {"hits": sum(r["outcome"] != "ok" for r in materials), "total": len(materials)},
    }


class HoldoutSnapshot:
    phase = "offline"
    source_id = "arxiv"
    coverage = "arxiv_versioned_abstract"
    missing = FixtureMiss

    def __init__(self, path, *, expected_sha256, audit_path):
        self.root = Path(path).parent
        self.audit = Path(audit_path)
        self.digest = expected_sha256
        self.manifest = verify_snapshot(path, expected_sha256)
        self.frozen = _by_id(_rows(contents(self.root, self.manifest["records_file"])))
        self.pages = _by_id(self.manifest["records"])
        self.atom_verification = self.manifest["verification"] == "independent_atom_v1"
        if self.atom_verification:
            self.coverage = "arxiv_separate_atom_v1_consistency_only"
        self.originals = {(k, row["atom"]["sha256"]): row for k, row in self.frozen.items()}
        self.proofs = {}
        self.denied = {}
        self.conflicts = set()
        self.material_root = self.root
        self.lock = RLock()
        self.closed = False

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()

    def close(self):
        with self.lock:
            self.closed = True

    @property
    def fixture_misses(self):
        with self.lock:
            return summarize_audit(self.audit)["fixture_misses"]

    def registry(self):
        registry = RetrievalSourceRegistry()
        registry.register("arxiv", lambda options: RetrievalSource(
            source_id="arxiv", query_adapter=ArxivQueryAdapter(render_v2=bool(options.get("render_v2", True))),
            search_tool=self, metadata_tool=self, metadata_retrieval_tool=self, full_text_tool=self,
        ))
        return registry

    def validator(self):
        if self.atom_verification:
            return _FirstEditionValidator(self)
        return DefaultEvidenceValidator(metadata_retrieval=MetadataRetrievalService([self], prefer_exact_arxiv=True))

    @contextmanager
    def _action(self, operation, **parameters):
        with self.lock:
            if self.closed:
                raise RuntimeError("arXiv service closed")
            log = dict(at=now(), phase=self.phase, operation=operation, parameters=parameters,
                       snapshot_sha256=self.digest, outcome="ok", reason="", ids=[], sources=[], requests=[])
            try:
                yield log
            except BaseException as exc:
                log["outcome"] = ("fixture_miss" if isinstance(exc, FixtureMiss) else
                                  "unavailable" if isinstance(exc, Unavailable) else "error")
                log["reason"] = str(exc) if isinstance(exc, (FixtureMiss, Unavailable)) else type(exc).__name__
                raise
            finally:
                requests = log.pop("requests")
                log["sources"].extend(requests)
                log.update(physical_requests=len(requests), throttled=sum(r["status"] == 429 for r in requests))
                append(self.audit, log)

    def _record(self, key, log):
        if key not in self.frozen:
            raise FixtureMiss("requested arXiv edition is outside the snapshot")
        row = self.frozen[key]
        if row["atom"] not in log["sources"]:
            contents(self.root, row["atom"])
            log["sources"].append(row["atom"])
        return row

    def _search(self, query, tree, limit, log):
        keys = _rank(tree, self.frozen)
        log.update(total=len(keys), scope="frozen_title_and_abstract", ids=keys[:limit])
        return [self._record(key, log) for key in log["ids"]]

    def search(self, query, *, limit=10):
        with self._action("search", query=query, limit=limit) as log:
            try:
                if not isinstance(query, str) or type(limit) is not int or limit < 1:
                    raise ValueError("invalid search parameters")
                if query.startswith("id:"):
                    parsed = parse_arxiv_identifier(query[3:])
                    if not parsed or parsed[1] not in {None, 1}:
                        raise ValueError("unsupported arXiv edition")
                    log["ids"] = [parsed[0] + "v1"]
                    return [_hit(self._record(log["ids"][0], log))]
                tree = _parse(query)
            except ValueError as exc:
                raise self.missing(f"unsupported arXiv request ({exc})") from exc
            rows = self._search(query, tree, limit, log)
            if not rows:
                log["outcome"] = "empty"
            return [_hit(row) for row in rows]

    def _resolve(self, identifier, namespace):
        with self._action("resolve", namespace=namespace, value=identifier) as log:
            parsed = parse_arxiv_identifier(identifier)
            if namespace != "arxiv" or not parsed or parsed[1] not in {None, 1}:
                raise self.missing("only arXiv work IDs and v1 are covered")
            key = parsed[0] + "v1"
            log["ids"] = [key]
            return self._record(key, log)

    def resolve_identifier(self, identifier):
        return _hit(self._resolve(identifier.value, identifier.namespace))

    def resolve(self, document_id):
        row = self._resolve(document_id, "arxiv")
        return EvidenceSource(title=row["title"], doi=row["doi"], url=row["url"])

    def search_known_item(self, citation, *, limit=5):
        if citation.arxiv_id:
            return [_hit(self._resolve(citation.arxiv_id, "arxiv"))]
        return self.search("ti:" + json.dumps(citation.title or "", ensure_ascii=False), limit=limit)

    def fetch(self, document_id):
        with self._action("full_text", document_id=document_id):
            raise self.missing("only arXiv metadata and abstracts are available")

    def _page(self, key, log):
        page = self.pages[key]
        if page["source"]:
            log["sources"].append(page["source"])
        if page["status"] != "available":
            raise FixtureMiss("independent arXiv edition verification unavailable")
        return contents(self.root, page["source"])

    def _confirmation(self, key, log):
        check = self.pages[key]
        if check["status"] != "available":
            log["sources"].append(check["source"])
            raise FixtureMiss("independent Atom confirmation unavailable")
        return check["requested"], check["source"], self._page(key, log)

    def _prove_first_edition(self, query, record, bound):
        """Rebind both raw receipts to the actual source cited by this card."""
        with self.lock:
            if self.closed or not self.atom_verification or query.arxiv_version != 1:
                return None
            key = query.arxiv_id + "v1"
            if query.arxiv_id in self.denied or key in self.conflicts:
                return None
            candidate = self.originals.get((key, bound.raw_metadata.get("atom_sha256")))
            source = record.raw_metadata.get("confirmation_source", {})
            proof = self.proofs.get((key, source.get("sha256"), source.get("at")))
            if not candidate or not proof or proof[1] != source:
                return None
            identifiers = [parse_arxiv_identifier(i.value) for i in bound.identifiers if i.namespace == "arxiv"]
            if (not identifiers or any(i not in {(query.arxiv_id, None), (query.arxiv_id, 1)} for i in identifiers)
                    or bound.source_id != "arxiv" or bound.source_kind != "structured_database"
                    or bound.external_id != key or bound.landing_url != ABS + key):
                return None
            try:
                first = candidate["atom"]
                _, originals = feed(contents(self.material_root, first))
                original = _by_id(originals)[key]
                if first["status"] != 200 or any(candidate.get(k) != v for k, v in original.items()):
                    return None
                requested, receipt = proof
                row = confirmation(contents(self.material_root, receipt), requested, receipt, candidate)
            except (KeyError, OSError, ValueError):
                return None
            expected = _atom_record(row, receipt)
            # Metadata card assembly lowercases DOI values. Compare that field
            # case-insensitively on copies and keep both source responses intact.
            doi = expected.doi.lower() if expected.doi is not None else None
            if ((record.doi.lower() if record.doi is not None else None) != doi
                    or (query.doi.lower() if query.doi is not None else None) != doi
                    or replace(record, doi=expected.doi) != expected
                    or bound.raw_metadata != _hit(candidate).raw_metadata
                    or bound.abstract != record.abstract or bound.title != record.title or query.title != record.title
                    or tuple(bound.authors) != record.authors or query.authors != record.authors
                    or bound.publication_year != record.year or query.year != record.year):
                return None
            return date.fromisoformat(row["published"][:10])

    def retrieve(self, query):
        with self._action("verify", arxiv_id=query.arxiv_id, arxiv_version=query.arxiv_version) as log:
            if not query.arxiv_id or query.arxiv_version != 1:
                raise self.missing("verification requires an exact arXiv v1 binding")
            key = query.arxiv_id + "v1"
            log["ids"] = [key]
            candidate = self._record(key, log)
            if self.atom_verification:
                requested, source, payload = self._confirmation(key, log)
                row = confirmation(payload, requested, source, candidate)
                self.proofs[key, source["sha256"], source["at"]] = (requested, dict(source))
                log.update(basis="independent_atom_v1", version_history_verified=False,
                           independent_publication_verified=False)
                return ProviderMetadataResult("arxiv", query, "found", self.coverage,
                                              records=(_atom_record(row, source),), http_status=200)
            result = edition(self._page(key, log), query)
            if result.status != "found":
                raise self.missing("arXiv edition unavailable")
            return result


class LiveArxiv(HoldoutSnapshot):
    """Use the snapshot for exclusions and drift measurement only."""

    phase = "live"
    missing = Unavailable

    def __init__(self, *, snapshot_path, expected_sha256, audit_path, preflight=None):
        super().__init__(snapshot_path, expected_sha256=expected_sha256, audit_path=audit_path)
        self.preflight = preflight
        self.material_root = self.audit.parent
        self.originals = {}
        self.observed = {}
        self.versions = {}
        self.denied = {key: rule["paper_id"] for rule in self.manifest["exclusions"] for key in rule["arxiv"]}
        self.denied.update({parse_arxiv_identifier(r["id"])[0]: r["target"]
                            for r in self.manifest["excluded"] if r["reason"] == "same_source"})

    def _get(self, url, log):
        return fetch(self.audit.parent, url, log["requests"], preflight=self.preflight)

    def _observe(self, data, log):
        """A contradiction about the same explicit v1 revokes it for the rest of this run."""
        total, rows = feed(data)
        blocked = set()
        for row in rows:
            key = row["id"]
            if parse_arxiv_identifier(key)[1] != 1:
                continue
            if self.versions.setdefault(key, row) != row:
                self.conflicts.add(key)
            if key in self.conflicts:
                blocked.add(key)
                self.observed.pop(key, None)
                for cache in (self.originals, self.proofs):
                    for ref in [ref for ref in cache if ref[0] == key]:
                        del cache[ref]
        if blocked:
            log["conflicting_ids"] = sorted(blocked)
            raise Unavailable("conflicting first-edition metadata in this run")
        return total, rows

    def _reject(self, row, log):
        bare = parse_arxiv_identifier(row["id"])[0]
        target = self.denied.get(bare) or excluded(row, self.manifest["exclusions"])
        if target:
            self.denied[bare] = target
            self.observed.pop(bare + "v1", None)
            log.setdefault("excluded", []).append({"id": row["id"], "target": target, "reason": "same_source"})
        return bool(target)

    def _first_editions(self, keys, log):
        if not keys:
            return []
        total, rows = self._observe(self._get(ids_url(keys), log), log)
        source = log["requests"][-1]
        by_id = _by_id(rows)
        if total != len(rows) or set(by_id) != set(keys):
            raise Unavailable("live arXiv did not return the requested first editions")
        allowed = []
        for key in keys:
            row = by_id[key]
            if not row["abstract"] or not row["authors"] or row["published"] != row["updated"]:
                raise Unavailable("incomplete first-edition metadata")
            if self._reject(row, log):
                continue
            old = self.frozen.get(key)
            changed = sorted(k for k, value in row.items() if old and old[k] != value)
            log.setdefault("edition_drift", []).append({
                "id": key, "in_snapshot": old is not None, "changed_fields": changed,
                "abstract_sha256": row["abstract_sha256"],
            })
            allowed.append({**row, "atom": source})
        self.observed.update(_by_id(allowed))
        self.originals.update({(r["id"], r["atom"]["sha256"]): r for r in allowed})
        return allowed

    def _record(self, key, log):
        bare = parse_arxiv_identifier(key)[0]
        if key in self.conflicts:
            log["conflicting_ids"] = [key]
            raise Unavailable("conflicting first-edition metadata in this run")
        if bare in self.denied:
            self._reject({"id": key}, log)
            raise Unavailable("same-source work excluded")
        if key in self.observed:
            row = self.observed[key]
            contents(self.audit.parent, row["atom"])
            log["sources"].append(row["atom"])
            return row
        # An earlier title alone can conceal a renamed target. Bind both the
        # current work and v1 even when resolution started from a bare ID.
        total, latest = self._observe(self._get(ids_url([bare]), log), log)
        if total != 1 or len(latest) != 1 or parse_arxiv_identifier(latest[0]["id"])[0] != bare:
            raise Unavailable("arXiv did not bind the requested work")
        if self._reject(latest[0], log):
            raise Unavailable("same-source work excluded")
        rows = self._first_editions([key], log)
        if not rows:
            raise Unavailable("same-source work excluded")
        return rows[0]

    def _search(self, query, tree, limit, log):
        total, hits = self._observe(self._get(search_url(query, limit), log), log)
        if len(hits) > limit:
            raise ValueError("arXiv returned more than requested")
        log.update(scope="live_arxiv", total=total, original_ids=[r["id"] for r in hits],
                   snapshot_ids=_rank(tree, self.frozen)[:limit], excluded=[])
        keys = []
        for row in hits:
            if self._reject(row, log):
                continue
            key = parse_arxiv_identifier(row["id"])[0] + "v1"
            if key not in keys:
                keys.append(key)
        keys = [k for k in keys if parse_arxiv_identifier(k)[0] not in self.denied]
        rows = []
        for start in range(0, len(keys), 20):
            rows.extend(self._first_editions(keys[start:start + 20], log))
        log["ids"] = [r["id"] for r in rows]
        log["ranking_differs"] = log["ids"] != log["snapshot_ids"]
        if hits and not rows:
            log["reason"] = "all_returned_results_same_source"
        return rows

    def _page(self, key, log):
        return self._get(ABS + key, log)

    def _confirmation(self, key, log):
        data = self._get(confirmation_url([key]), log)
        self._observe(data, log)
        return [key], log["requests"][-1], data
