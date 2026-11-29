"""Offline audit of query transport, exact zero results and arXiv first-version dates."""
import gzip
import hashlib
from html import unescape
import json
from pathlib import Path
import re
from urllib.parse import parse_qsl, urlsplit

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "planner-group-ablation"
def READ(path):
    return json.loads(path.read_text(encoding="utf-8"))

CUT = {c: r["last_day"] for c, r in READ(BASE / "inputs/fixed.json").items()}


def compact(s):
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", s)).split())


def read_dates(block):
    from datetime import datetime
    match = re.search(r"\bSubmitted (\d+ [A-Za-z]+, \d{4});(?: v1 submitted (\d+ [A-Za-z]+, \d{4});)?", compact(block))
    latest, initial = match.groups()
    return [datetime.strptime(x, "%d %B, %Y").date().isoformat() for x in (initial or latest, latest)]


def check_receipt(path, page_key, case):
    row = READ(path)
    params = row["params"]
    assert hashlib.sha256(json.dumps(params, sort_keys=True).encode()).hexdigest()[:24] == page_key, path
    assert str(params["size"]) == "25" and params["order"] == "-announced_date_first", path
    assert params["date-date_type"] == "submitted_date_first" and params["date-to_date"] == CUT[case], path
    assert not row.get("notes"), (path, row["notes"])
    if row.get("error"):
        assert not row.get("hits")
        return {"error": str(row["error"]), "id_dates": {}}
    assert row["http_status"] == 200
    url = urlsplit(row["url"])
    assert url.hostname == "arxiv.org" and url.path == "/search/advanced", row["url"]
    url_params = dict(parse_qsl(url.query, keep_blank_values=True))
    assert url_params == {k: str(v) for k, v in params.items()}, path
    gz = path.with_suffix(".html.gz")
    if row.get("cache_source") and not gz.is_file():
        gz = (BASE / row["cache_source"]).with_suffix(".html.gz")
    html = gzip.decompress(gz.read_bytes()).decode()
    reflected = re.search(r'Query: <a href="([^"]+)"', html)
    assert reflected, path
    reflected_params = dict(parse_qsl(urlsplit(unescape(reflected[1])).query, keep_blank_values=True))
    assert all(reflected_params.get(k) == str(v) for k,v in params.items()
               if k.startswith(("terms-","date-"))), path
    h1 = compact(re.search(r"<h1\b.*?</h1>", html, re.S).group())
    hits = row["hits"]
    blocks = re.split(r'<li\s+class="arxiv-result"\s*>', html)[1:]
    assert bool(hits) == bool(blocks), path
    assert len(hits) == min(8, len(blocks)), path
    if not hits:
        assert h1 == "Sorry, your query returned no results", (path,h1)
    else:
        assert re.search(r"Showing\s+1[–-]\d+\s+of\s+[\d,]+\s+results?", h1, re.I), (path,h1)
    dates = {}
    for h, block in zip(hits, blocks):
        work = re.search(r'href="https://arxiv\.org/abs/([^"]+)"', block).group(1)
        work = re.sub(r"v\d+$", "", work)
        assert work == h["id"] and work not in dates, path
        dates[work] = read_dates(block)
        assert dates[work][0] <= CUT[case], (path, work, dates[work])
    return {"error": None, "id_dates": dates}


def verify_slots(row, groups, selected):
    expected = [" OR ".join('"'+w+'"' for w in groups[i]) for i in selected]
    slots = [row["params"][f"terms-{i}-term"] for i in range(len(expected))]
    assert slots == expected, (slots, expected)
    assert f"terms-{len(expected)}-term" not in row["params"]
    assert all(row["params"][f"terms-{i}-operator"] == "AND" and
               row["params"][f"terms-{i}-field"] == "all" for i in range(len(expected)))
