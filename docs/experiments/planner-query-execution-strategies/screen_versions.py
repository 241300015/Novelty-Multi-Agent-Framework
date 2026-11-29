"""Audit cutoff dates from archived arXiv receipts, with no further network requests."""
from screen_candidates import HERE, OLD, documents, read, write
from version_check import read_dates


def main():
    cases = read(OLD / "inputs" / "fixed.json")
    date_by_id = {}
    for name in ("data", "local-data"):
        for works in read(OLD / name / "version-audit.json")["works"].values():
            for work, dates in works.items():
                date_by_id[work] = dates["first"], dates["latest"]
    for path in sorted((HERE / "execution" / "pages").glob("*.json")):
        row = read(path)
        if not row.get("hits"):
            continue
        shown = read_dates(path.with_suffix(".html.gz"))
        for hit in row["hits"]:
            work = hit["id"]
            first, latest = shown[work]
            if work in date_by_id:
                old_first, old_latest = date_by_id[work]
                if first != old_first:
                    raise ValueError(f"Inconsistent v1 date for {work}: {first}, {old_first}")
                latest = max(latest, old_latest)
            date_by_id[work] = first, latest
    out = {case: {} for case in cases}
    for doc in documents().values():
        case, work = doc["case"], doc["id"]
        cutoff = cases[case]["last_day"]
        first, latest = date_by_id[work]
        out[case][work] = dict(first=first, latest=latest, cutoff=cutoff, v1_within_cutoff=first<=cutoff,
                               post_cutoff_revision=latest>cutoff)
    write(HERE / "metadata-versions.json", out)
    passed = sum(r["v1_within_cutoff"] for by_id in out.values() for r in by_id.values())
    revised = sum(r["post_cutoff_revision"] for by_id in out.values() for r in by_id.values())
    print(f"v1 within cutoff: {passed}/{sum(map(len,out.values()))}, post-cutoff revision: {revised}")


if __name__ == "__main__":
    main()
