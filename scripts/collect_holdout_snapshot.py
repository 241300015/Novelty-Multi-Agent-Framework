"""Collect arXiv metadata. Run index, confirm, then freeze. Editions is the optional HTML route."""

import argparse
import json
from pathlib import Path

from scripts.holdout_snapshot_sources import (
    ABS, ROOT, append, confirmation, confirmation_url, contents, edition, edition_query, encode, excluded, feed, fetch, ids_url,
    normalize, now, search_url, sha,
)


PLAN = Path(__file__).with_name("holdout_snapshot_queries.json")
DEFAULT = ROOT / "outputs/refactor/holdout-snapshot"
SEARCH_POLICY = {
    "fields": ["all", "ti", "title", "abs", "abstract"],
    "all": "title or abstract",
    "operators": ["AND", "OR", "ANDNOT", "parentheses"],
    "terms": "contiguous NFKC case-folded words in one field",
    "order": "sum matching positive terms (title 2, abstract 1), descending, then ascending versioned ID",
    "empty": "no match in the frozen corpus only",
    "unsupported": "fixture_miss",
}
TARGETS = {
    "timesaf": ("TimeSAF: Towards LLM-Guided Semantic Asynchronous Fusion for Time Series Forecasting",
                "10.18653/v1/2026.acl-long.1208", "2604.12648"),
    "sparsepool": ("SparsePool: A Graph Pooling Framework via Sparse Representation for Graph Classification",
                   "10.3390/s26092627", None),
    "lohrec": ("LOHRec: Leveraging Order and Hierarchy in Generative Sequential Recommendation",
               "10.18653/v1/2025.findings-emnlp.977", None),
    "anchored": ("Anchored Cyclic Generation: A Novel Paradigm for Long-Sequence Symbolic Music Generation",
                 "10.18653/v1/2026.findings-acl.1574", "2604.05343"),
}


def read(path):
    return json.loads(path.read_bytes())


def write(path, value):
    path.write_text(encode(value) + "\n", encoding="utf-8")


def rules(root):
    result = []
    for name, (title, doi, identifier) in TARGETS.items():
        path = root.parent / "holdout-intake" / name / "same-source.json"
        extra = read(path) if path.exists() else {}
        ids = extra.get("identifiers", {})
        result.append({
            "paper_id": name,
            "titles": sorted({normalize(t) for t in (title, extra.get("title"), *extra.get("aliases", [])) if t}),
            "doi": sorted({d.casefold() for d in (doi, *ids.get("doi", [])) if d}),
            "arxiv": sorted({key.split("v")[0] for key in (identifier, *ids.get("arxiv", [])) if key}),
            "intake_sha256": sha(path.read_bytes()) if path.exists() else None,
        })
    return result


def detail_coverage(requests, keys):
    """Record attempted, unavailable and unrequested pages separately, including throttles."""
    attempts = {}
    for row in requests:
        if row["url"].startswith(ABS):
            attempts.setdefault(row["url"][len(ABS):], []).append(row["status"])
    return [{"id": key, "http_attempts": attempts.get(key, []),
             "status": ("not_requested" if key not in attempts else
                        "received" if attempts[key][-1] == 200 else "unavailable")} for key in sorted(keys)]


def rebuild(plan, exclusions, get, *, progress=lambda *args, **kwargs: None):
    queries, lookups, removed, origins = [], [], [], {}
    rejected = set()
    observed = {}
    for paper, directions in sorted(plan["directions"].items()):
        extra = plan.get("custodian_supplement_before_runs", {}).get(paper, [])
        searches = [(name, expression, plan["limit"]) for name, expression in directions]
        for name, expression, limit in searches + extra:
            query = f'({expression}) AND submittedDate:[199101010000 TO {plan["through"][paper]}2359]'
            source, data = get(search_url(query, limit))
            total, hits = feed(data)
            if len(hits) > limit or any(r["published"][:10].replace("-", "") > plan["through"][paper] for r in hits):
                raise ValueError("response exceeds registered query limits")
            queries.append({"paper": paper, "direction": name, "query": query, "total": total,
                            "ids": [r["id"] for r in hits], "source": source})
            progress(paper, name, len(hits), "of", total, flush=True)
            for rank, hit in enumerate(hits, 1):
                key = hit["id"].rsplit("v", 1)[0] + "v1"
                if hit["id"] == key and observed.setdefault(key, hit) != hit:
                    raise ValueError("conflicting first-edition search results")
                if target := excluded(hit, exclusions):
                    removed.append({"id": hit["id"], "reason": "same_source", "target": target})
                    rejected.add(key)
                    continue
                origins.setdefault(key, []).append({"paper": paper, "direction": name, "rank": rank})
    keys = sorted(origins.keys() - rejected)
    records = []
    for start in range(0, len(keys), 20):
        batch = keys[start:start + 20]
        source, data = get(ids_url(batch))
        _, hits = feed(data)
        lookups.append({"requested": batch, "source": source})
        by_id = {hit["id"]: hit for hit in hits}
        if len(by_id) != len(hits) or set(by_id) - set(batch):
            raise ValueError("unexpected edition in batch lookup")
        for key in batch:
            hit = by_id.get(key)
            if not hit or not hit["abstract"] or not hit["authors"]:
                removed.append({"id": key, "reason": "missing_v1_metadata"})
            elif target := excluded(hit, exclusions):
                removed.append({"id": key, "reason": "same_source", "target": target})
            elif hit["published"] != hit["updated"] or not key.endswith("v1"):
                raise ValueError("versioned Atom record does not describe first submission")
            elif key in observed and observed[key] != hit:
                raise ValueError("first-edition lookup conflicts with search result")
            else:
                records.append({**hit, "atom": source, "origins": origins[key]})
        progress("versioned records", len(records), "of", len(keys), flush=True)
    if not records:
        raise ValueError("empty corpus")
    data = "".join(encode(row) + "\n" for row in records).encode()
    return {
        "plan": plan, "queries": queries, "lookups": lookups, "exclusions": exclusions, "excluded": removed,
        "records_file": {"path": "records.jsonl", "sha256": sha(data)},
    }, data


class Collector:
    def __init__(self, root):
        self.root = root
        root.mkdir(parents=True, exist_ok=True)
        if (root / "manifest.json").exists():
            raise ValueError("snapshot already frozen")
        self.log = root / "requests.jsonl"
        rows = self.log.read_text(encoding="utf-8").splitlines() if self.log.exists() else []
        self.cache = {row["url"]: row for row in map(json.loads, rows) if row["status"] == 200 and row["sha256"]}

    def get(self, url):
        if url not in self.cache:
            rows = []
            try:
                fetch(self.root, url, rows)
            finally:
                for row in rows:
                    append(self.log, row)
            self.cache[url] = rows[0]
        source = self.cache[url]
        return source, contents(self.root, source)

    def index(self, plan):
        index, data = rebuild(plan, rules(self.root), self.get, progress=print)
        (self.root / "records.jsonl").write_bytes(data)
        write(self.root / "index.json", index)

    def editions(self):
        index = read(self.root / "index.json")
        rows = contents(self.root, index["records_file"]).decode().splitlines()
        path = self.root / "editions.jsonl"
        done = {r["id"] for r in map(json.loads, path.read_text(encoding="utf-8").splitlines())} if path.exists() else set()
        for number, row in enumerate(map(json.loads, rows), 1):
            if row["id"] in done:
                continue
            source = None
            try:
                source, data = self.get(row["url"])
                result = edition(data, edition_query(row["id"]))
                if result.status != "found":
                    raise ValueError("edition unavailable")
                status = "available"
            except (OSError, ValueError, RuntimeError) as exc:
                status = type(exc).__name__
            except Exception as exc:
                import httpx

                if not isinstance(exc, httpx.HTTPError):
                    raise
                status = type(exc).__name__
                if isinstance(exc, httpx.HTTPStatusError):
                    source = json.loads(self.log.read_text(encoding="utf-8").splitlines()[-1])
                    if exc.response.status_code == 429:
                        raise
            append(path, {"id": row["id"], "source": source, "status": status})
            print(number, len(rows), row["id"], status, flush=True)

    def confirm(self):
        index = read(self.root / "index.json")
        records = {r["id"]: r for r in map(json.loads, contents(self.root, index["records_file"]).decode().splitlines())}
        keys = sorted(records, reverse=True)
        rows = []
        for start in range(0, len(keys), 10):
            requested = keys[start:start + 10]
            source, data = self.get(confirmation_url(requested))
            for key in requested:
                try:
                    confirmation(data, requested, source, records[key])
                    status = "available"
                except ValueError as exc:
                    status = str(exc)
                rows.append({"id": key, "requested": requested, "source": source, "status": status})
            print("independent Atom", len(rows), "of", len(keys), flush=True)
        (self.root / "confirmations.jsonl").write_bytes("".join(encode(r) + "\n" for r in rows).encode())

    def freeze(self):
        from scripts.holdout_snapshot import verify_snapshot

        index = read(self.root / "index.json")
        if index["exclusions"] != rules(self.root):
            raise ValueError("refresh index after changes to same-source rules")
        atom = (self.root / "confirmations.jsonl").exists()
        ledger = "confirmations.jsonl" if atom else "editions.jsonl"
        rows = list(map(json.loads, (self.root / ledger).read_text(encoding="utf-8").splitlines()))
        names = ["requests.jsonl", "index.json", ledger]
        if atom and (self.root / "editions.jsonl").exists():
            names.append("editions.jsonl")
        files = [{"path": name, "sha256": sha((self.root / name).read_bytes())}
                 for name in names]
        requests = list(map(json.loads, self.log.read_text(encoding="utf-8").splitlines()))
        path = self.root / "manifest.pending"
        write(path, {**index, "schema_version": 1, "scope": "arxiv_v1_metadata_and_abstracts",
                     "search_policy": SEARCH_POLICY,
                     "detail_coverage": detail_coverage(requests, [r["id"] for r in rows]),
                     "verification": "independent_atom_v1" if atom else "abstract_edition_history",
                     "created_at": now(), "records": rows, "files": files})
        digest = sha(path.read_bytes())
        verify_snapshot(path, digest)
        path.rename(self.root / "manifest.json")
        print("manifest.json", digest)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=["index", "editions", "confirm", "freeze"])
    parser.add_argument("--root", type=Path, default=DEFAULT)
    parser.add_argument("--plan", type=Path, default=PLAN)
    args = parser.parse_args()
    collector = Collector(args.root)
    if args.action == "index":
        collector.index(read(args.plan))
    elif args.action == "editions":
        collector.editions()
    elif args.action == "confirm":
        collector.confirm()
    else:
        collector.freeze()
