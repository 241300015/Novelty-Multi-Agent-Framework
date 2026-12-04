"""Shared first-party Atom and edition-page transport for the paired arXiv study."""

from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
import hashlib
import json
from pathlib import Path
import re
import time
from urllib.parse import urlencode, urlsplit
from xml.etree import ElementTree as ET

import httpx

from novelty_agent_framework.ports.metadata import MetadataQuery, arxiv_abs_identifier, parse_arxiv_identifier
from novelty_agent_framework.tools.database_search.providers.arxiv import ATOM_NS, parse_entry
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivEditionMetadataTool
from novelty_agent_framework.tools.provider_http import meter_http


ROOT = Path(__file__).resolve().parents[1]
API = "https://export.arxiv.org/api/query"
ABS = "https://arxiv.org/abs/"
OPEN = "{http://a9.com/-/spec/opensearch/1.1/}"


def now():
    return datetime.now(timezone.utc).isoformat()


def sha(data):
    return hashlib.sha256(data).hexdigest()


def encode(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, separators=(",", ":"))


def append(path, row):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as stream:
        stream.write(encode(row) + "\n")


def search_url(query, limit):
    return API + "?" + urlencode(dict(search_query=query, start=0, max_results=limit,
                                      sortBy="relevance", sortOrder="descending"))


def ids_url(ids):
    if not ids or not all(parse_arxiv_identifier(key) for key in ids):
        raise ValueError("invalid Atom identifier list")
    return API + "?" + urlencode(dict(id_list=",".join(ids), start=0, max_results=len(ids)))


def confirmation_url(ids):
    """A separately issued exact-edition lookup, distinct from candidate acquisition."""
    if len(ids) != len(set(ids)) or any(not key.endswith("v1") for key in ids):
        raise ValueError("confirmation requires unique first editions")
    return ids_url(ids) + "&sortBy=submittedDate&sortOrder=ascending"


def contents(root, source):
    path = (root / source["path"]).resolve()
    if not path.is_relative_to(root.resolve()):
        raise ValueError("response outside snapshot")
    data = path.read_bytes()
    if sha(data) != source["sha256"]:
        raise ValueError("response digest changed")
    return data


def _delay(response):
    value = response.headers.get("retry-after")
    if not value:
        return 60 if response.status_code == 429 else 0
    if value.isdigit():
        return int(value)
    return max(0, parsedate_to_datetime(value).timestamp() - time.time())


def _reserve(lock, wait):
    # Reserve before dispatch as well as after completion. A killed process
    # releases flock but leaves the next sender a readable minimum deadline.
    lock.seek(0)
    # Fixed width avoids a transient empty file between truncate and write.
    lock.write(str(time.time() + wait).ljust(64))
    lock.flush()


def fetch(root, url, sources, *, preflight=None):
    """One metered GET. Serialize collector and live runners on this WSL host."""
    import fcntl

    api = url.startswith(API + "?")
    identity = arxiv_abs_identifier(url)
    if not api and (not identity or identity[1] != 1):
        raise ValueError("only official Atom and versioned arXiv abstract URLs are allowed")
    gate = ROOT / "outputs/refactor/arxiv-holdout-rate"
    gate.parent.mkdir(parents=True, exist_ok=True)
    row = {"url": url, "status": None, "at": now(), "path": None, "sha256": None}
    gate.touch(exist_ok=True)
    with httpx.Client(timeout=45, follow_redirects=False, headers={
        "User-Agent": "NoveltyAcademicResearch/1.0 (paired arXiv metadata study)",
    }) as client, gate.open("r+") as lock:
        request = client.build_request("GET", url)
        if preflight is not None:
            preflight(request)
        fcntl.flock(lock, fcntl.LOCK_EX)
        lock.seek(0)
        time.sleep(max(0, float(lock.read() or 0) - time.time()))
        wait = 3.2 if api else 15.2
        try:
            with meter_http(client, "arxiv", "search" if api else "edition", transport="https"):
                def admitted(request):
                    # Installed after meter_http. A rejected budget reservation
                    # must not count as an attempted physical request.
                    _reserve(lock, wait)
                    row["at"] = now()
                    sources.append(row)

                client.event_hooks["request"].append(admitted)
                response = client.send(request)
                row.update(status=response.status_code, server_date=response.headers.get("date"),
                           content_type=response.headers.get("content-type"))
                wait = max(wait, _delay(response))
                data = response.content
                if len(data) > (8 if api else 2) * 1024 * 1024:
                    raise ValueError("oversized arXiv metadata response")
                digest = sha(data)
                path = "raw/" + digest + (".atom" if api else ".html")
                (root / "raw").mkdir(parents=True, exist_ok=True)
                if not (root / path).exists():
                    (root / path).write_bytes(data)
                row.update(path=path, sha256=digest)
                response.raise_for_status()
                return data
        finally:
            if row in sources:
                _reserve(lock, wait)


def feed(data):
    """Parse an actual first page. Never convert malformed/error feeds to zero hits."""
    root = ET.fromstring(data)
    if root.tag != ATOM_NS + "feed" or int(root.findtext(OPEN + "startIndex", "-1")) != 0:
        raise ValueError("unexpected Atom response")
    total = int(root.findtext(OPEN + "totalResults", "-1"))
    entries = []
    for entry in root.findall(ATOM_NS + "entry"):
        hit = parse_entry(entry)
        ident = parse_arxiv_identifier(hit.external_id)
        url = urlsplit(hit.raw_metadata["atom_id"])
        if (not ident or ident[1] is None or url.netloc != "arxiv.org" or url.scheme not in {"http", "https"}
                or url.path != "/abs/" + hit.external_id or url.query or url.fragment
                or not hit.title or hit.title == "Error"):
            raise ValueError("unbound arXiv entry")
        updated = entry.findtext(ATOM_NS + "updated") or ""
        published = hit.raw_metadata["published"]
        if any(datetime.fromisoformat(v).tzinfo is None for v in (published, updated)):
            raise ValueError("undated edition")
        entries.append({
            "id": hit.external_id, "title": hit.title, "authors": list(hit.authors), "doi": hit.doi,
            "abstract": hit.abstract, "abstract_sha256": sha(hit.abstract.encode()), "url": ABS + hit.external_id,
            "published": published, "updated": updated,
            "categories": [c.attrib["term"] for c in entry.findall(ATOM_NS + "category")],
        })
    if total < len(entries) or bool(total) != bool(entries):
        raise ValueError("inconsistent Atom total or missing first page")
    return total, entries


def confirmation(data, requested, source, candidate):
    """Bind one independently fetched v1 response to every field used in the study."""
    first = candidate["atom"]
    key = candidate["id"]
    times = [datetime.fromisoformat(r["at"]) for r in (first, source)]
    if (source["url"] != confirmation_url(requested) or source["status"] != 200
            or source["sha256"] != sha(data) or first["url"] == source["url"]
            or any(t.tzinfo is None for t in times) or times[0] >= times[1] or key not in requested):
        raise ValueError("unbound independent Atom request")
    total, rows = feed(data)
    by_id = {row["id"]: row for row in rows}
    if total != len(rows) or len(by_id) != len(rows) or set(by_id) != set(requested):
        raise ValueError("independent Atom response does not contain the requested editions")
    row = by_id[key]
    if (parse_arxiv_identifier(key)[1] != 1 or row["updated"] != row["published"]
            or not row["title"] or not row["authors"] or not row["abstract"]
            or any(candidate.get(field) != value for field, value in row.items())):
        raise ValueError("independent first-edition metadata missing or inconsistent")
    return row


def edition(data, query):
    """Use the production verifier's exact edition and history checks on the original bytes."""
    class Page:
        def get(self, url, **kwargs):
            return httpx.Response(200, content=data, request=httpx.Request("GET", url))

    return ArxivEditionMetadataTool(session=Page()).retrieve(query)


def edition_query(key):
    identifier, version = parse_arxiv_identifier(key)
    return MetadataQuery(arxiv_id=identifier, arxiv_version=version)


def normalize(text):
    import unicodedata

    return " ".join(re.findall(r"[^\W_]+", unicodedata.normalize("NFKC", text).casefold()))


def excluded(record, rules):
    bare, _ = parse_arxiv_identifier(record["id"])
    for rule in rules:
        if (bare in rule["arxiv"] or normalize(record["title"]) in rule["titles"]
                or (record.get("doi") or "").casefold() in rule["doi"]):
            return rule["paper_id"]
    return None
