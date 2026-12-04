"""Offline checks on the pre-registered references. Semantic support needs independent review."""

import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re


def unique(pairs):
    data = dict(pairs)
    if len(data) != len(pairs):
        raise ValueError("duplicate field")
    return data


def parse(raw):
    return json.loads(raw, object_pairs_hook=unique)


def fingerprint(text):
    return sha256(text.encode("utf-8")).hexdigest()


def catalog(path):
    result = {}
    for line in path.read_bytes().splitlines():
        row = parse(line)
        key = row["id"]
        if key in result or fingerprint(row["abstract"]) != row["abstract_sha256"]:
            raise ValueError("duplicate record or changed abstract")
        result[key] = row
    return result


def reference(row, start, end):
    abstract = row["abstract"]
    if not 0 <= start < end <= len(abstract) or not abstract[start:end].strip():
        raise ValueError("invalid abstract span")
    return f'arXiv:{row["id"]} abstract[{start}:{end}] sha256={fingerprint(abstract[start:end])}'


def verify(directory, records):
    target = parse((directory / "paper-input.json").read_bytes())
    same = parse((directory / "same-source.json").read_bytes())
    raw = (directory / "labels.json").read_bytes()
    labels = parse(raw)
    if same["paper_id"] != target["paper_id"] or not labels["points"]:
        raise ValueError("mismatched target or missing points")
    year = int(target["metadata"]["publication_year"])
    excluded = set(same["identifiers"].get("arxiv", []))
    counts = {}
    for point, label in labels["points"].items():
        counts[point] = len(label["features"])
        for feature in label["features"].values():
            loc = feature["locator"]
            m = re.fullmatch(r"arXiv:([0-9]{4}\.[0-9]{4,5}v1) abstract\[([0-9]+):([0-9]+)\] sha256=[0-9a-f]{64}", loc)
            if not m or m[1] not in records:
                raise ValueError("unknown version or malformed locator")
            row = records[m[1]]
            dates = [datetime.fromisoformat(row[name]) for name in ("published", "updated")]
            if (row["url"] != "https://arxiv.org/abs/" + m[1] or dates[0] > dates[1]
                    or any(t.tzinfo is None for t in dates)):
                raise ValueError("invalid edition URL or date")
            if m[1][:-2] in excluded or any(t.year >= year for t in dates):
                raise ValueError("same work or version not demonstrably earlier by year")
            if reference(row, int(m[2]), int(m[3])) != loc:
                raise ValueError("reference span changed")
    return {"paper": target["paper_id"], "labels_sha256": sha256(raw).hexdigest(), "features": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--intake", type=Path, default=Path("outputs/refactor/holdout-intake"))
    parser.add_argument("--records", type=Path, default=Path("outputs/refactor/holdout-snapshot/records.jsonl"))
    args = parser.parse_args()
    records = catalog(args.records)
    result = [verify(args.intake / name, records) for name in ("timesaf", "sparsepool", "lohrec", "anchored")]
    if len({item["paper"] for item in result}) != len(result):
        raise ValueError("duplicate paper")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
