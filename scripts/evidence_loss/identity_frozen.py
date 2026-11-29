"""An offline arXiv metadata provider backed by exact frozen search and version receipts."""

from dataclasses import replace
from datetime import datetime, timezone
from functools import lru_cache
import gzip
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo

from lxml import html

from novelty_agent_framework.core.author_names import author_names_key
from novelty_agent_framework.ports import ProviderMetadataResult
from scripts.return_count.adjudicate import FrozenVersionMetadata
from scripts.return_count.materials import cache_path

REPO = Path(__file__).resolve().parents[2]
ARCHIVE = REPO / "docs/experiments/retrieval-return-count"
EXPECTED_HISTORY = re.compile(
    r"\[v(\d+)\]\s+(?:[A-Z][a-z]{2},?\s+)?(\d{1,2} [A-Z][a-z]{2} \d{4} \d{2}:\d{2}:\d{2}) UTC\b"
)


def _digest(data):
    return sha256(data).hexdigest()


def _clean(text):
    return " ".join(text.split())


@lru_cache(maxsize=128)
def _git_blob(commit, path, digest):
    data = subprocess.check_output(["git", "show", f"{commit}:{path}"], cwd=REPO, stderr=subprocess.DEVNULL)
    if _digest(data) != digest:
        raise ValueError("Frozen Git blob failed hash verification")
    return data


def _search_receipts(pool, entry, ident, displayed_version, version_time):
    observations = []
    for query in pool["queries"]:
        if query["page_key"] not in entry["page_keys"]:
            continue
        page = json.loads(_git_blob(**_git_reference(query["receipt"])))
        raw = gzip.decompress(_git_blob(**_git_reference(query["compressed_webpage"])))
        if (_digest(raw) != query["html_sha256"] or page["http_status"] != 200
                or query["http_status"] != 200 or page["query"] != query["query"]
                or page["params"] != query["params"] or page["url"] != query["url"]):
            raise ValueError("Selected archive result has no matching search response")
        match = [hit for hit in page["hits"] if hit["id"] == ident]
        if len(match) != 1:
            raise ValueError("Search response does not uniquely identify the allowed work")
        hit = match[0]
        if any(hit[k] != entry[k] for k in ("title", "year", "version")):
            raise ValueError("Bibliographic fields disagree with search receipt")
        doc = html.fromstring(raw.decode("utf-8"))
        entries = doc.xpath(
            '//li[contains(concat(" ", normalize-space(@class), " "), " arxiv-result ")]'
            '[.//p[contains(@class,"list-title")]/a[@href=$url]]',
            url=f"https://arxiv.org/abs/{ident}",
        )
        if len(entries) != 1:
            raise ValueError("Search HTML does not uniquely identify the work")
        node = entries[0]
        abstract_labels = node.xpath('.//*[@id=$label]/@id', label=f"{ident}v{displayed_version}-abstract-full")
        authors = tuple(_clean(author.text_content()) for author in node.xpath('.//p[@class="authors"]/a'))
        title = node.xpath('.//p[contains(concat(" ", normalize-space(@class), " "), " title ")]')
        first_line = node.xpath('.//p[@class="is-size-7"][1]')
        revision = re.search(r"Submitted (\d{1,2} [A-Za-z]+, \d{4})", _clean(first_line[0].text_content())) if first_line else None
        if (not abstract_labels or not title or _clean(title[0].text_content()) != _clean(entry["title"])
                or author_names_key(authors) != author_names_key(entry["authors"])):
            raise ValueError("Search HTML does not match archived edition, title or authors")
        display_date = datetime.strptime(revision.group(1), "%d %B, %Y").date() if revision else None
        utc_day = version_time.date()
        eastern_day = version_time.astimezone(ZoneInfo("America/New_York")).date()
        if display_date is not None and display_date not in {utc_day, eastern_day}:
            raise ValueError("Search display date conflicts with the authenticated revision timestamp")
        observations.append({
            "url": query["url"], "body_sha256": query["html_sha256"],
            "receipt": query["receipt"], "compressed_webpage": query["compressed_webpage"],
            "search_display_date": display_date.isoformat() if display_date else None,
            "edition_utc_time": version_time.isoformat(),
            "display_date_relation": ("not_listed" if display_date is None else
                                      "matches_utc_date" if display_date == utc_day else
                                      "matches_us_eastern_date"),
        })
    if not observations:
        raise ValueError("No independent archived search observation")
    return observations


def _git_reference(receipt):
    return {"commit": receipt["commit"], "path": receipt["path"], "digest": receipt["sha256"]}


def _version_history(ident, material):
    version_url = f"https://arxiv.org/abs/{ident}v1"
    digest = material["metadata_sha256"]
    receipt_path = ARCHIVE / "materials/receipts" / (_digest(version_url.encode()) + ".json")
    receipt = json.loads(receipt_path.read_bytes())
    data = cache_path(digest).read_bytes()
    if (receipt["status"] != 200 or receipt["url"] != version_url or receipt["sha256"] != digest
            or _digest(data) != digest or material["abstract_url"] != version_url):
        raise ValueError("Authoritative version receipt failed identity or hash verification")
    doc = html.fromstring(data.decode("utf-8"))
    citation = doc.xpath('//meta[@name="citation_arxiv_id"]/@content')
    roots = doc.xpath('//*[@class="submission-history"]')
    if (citation not in ([ident], [ident + "v1"]) or len(roots) != 1
            or roots[0].xpath(".//strong[not(.//a)]/text()") != ["[v1]"]
            or f"/pdf/{ident}v1" not in doc.xpath("//a/@href")):
        raise ValueError("Authoritative response did not select v1 of the requested work")
    stamps = EXPECTED_HISTORY.findall(_clean(roots[0].text_content()))
    timestamps = {
        int(version): datetime.strptime(stamp, "%d %b %Y %H:%M:%S").replace(tzinfo=timezone.utc)
        for version, stamp in stamps
    }
    if (len(stamps) != len(timestamps) or not timestamps
            or list(timestamps) != list(range(1, len(timestamps) + 1))
            or list(timestamps.values()) != sorted(timestamps.values())
            or [str(v) for v in timestamps] != material["submission_versions"]
            or timestamps[1].date().isoformat() != material["first_public_date"]
            or timestamps[1].date().isoformat() != material["abstract_date"]):
        raise ValueError("Archived arXiv submission dates disagree with the selected v1 receipt")
    return timestamps, version_url, digest


class FrozenArxivIdentityMetadata(FrozenVersionMetadata):
    """Find only the selected stable arXiv work; present the observed external edition."""

    def __init__(self, materials, pool):
        super().__init__(materials, pool)
        positions = set(pool["ranked"][:len(materials)])
        if set(materials) != positions:
            raise ValueError("Metadata provider's allowed set must be one frozen prefix")
        self.pool = pool
        self.materials = materials
        self._by_id = {row.raw_metadata["arxiv_id"]: row for row in self.records}

    def retrieve(self, query):
        if not query.arxiv_id:
            return super().retrieve(query)
        if query.arxiv_id in self.unavailable:
            return ProviderMetadataResult(self.source_id, query, "error", self.coverage,
                                          error_type="FrozenMetadataUnavailable")
        record = self._by_id.get(query.arxiv_id)
        if record is None:
            return ProviderMetadataResult(self.source_id, query, "not_found", self.coverage)
        ident = query.arxiv_id
        entry = self.pool["works"][ident]
        displayed = re.fullmatch(re.escape(ident) + r"v([1-9]\d*)", entry["version"] or "")
        if not displayed:
            raise ValueError("Frozen search row does not specify its displayed edition")
        displayed_version = int(displayed[1])
        history, history_url, history_sha256 = _version_history(ident, self.materials[ident])
        if displayed_version not in history:
            raise ValueError("Displayed edition is absent from the authenticated version history")
        observations = _search_receipts(self.pool, entry, ident, displayed_version, history[displayed_version])
        external = replace(
            record, arxiv_id=ident, arxiv_version=displayed_version,
            arxiv_version_history=tuple((version, stamp.date().isoformat()) for version, stamp in history.items()),
            arxiv_history_url=history_url,
            arxiv_history_sha256=history_sha256,
            url=f"https://arxiv.org/abs/{ident}v{displayed_version}",
            raw_metadata={**record.raw_metadata, "observations": observations},
        )
        return ProviderMetadataResult(self.source_id, query, "found", self.coverage, records=(external,))
