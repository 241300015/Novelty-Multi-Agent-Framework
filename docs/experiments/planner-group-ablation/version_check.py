"""Check first and displayed version dates against the case cutoff using archived HTML."""
import gzip
import re
from collections import defaultdict
from datetime import datetime
from evaluate import merged
from plan import CASES, HERE, P, load, save


def read_dates(raw):
    text = gzip.decompress(raw.read_bytes()).decode()
    dates = {}
    for block in text.split('class="arxiv-result"')[1:]:
        ident = re.search(r'/abs/([^"?#]+)"', block)
        flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', block))
        match = re.search(r'\bSubmitted (\d+ [A-Za-z]+, \d{4});(?: v1 submitted (\d+ [A-Za-z]+, \d{4});)?', flat)
        if ident and match:
            latest, first = match.groups()
            dates[re.sub(r'v\d+$', '', ident[1])] = tuple(
                datetime.strptime(s, "%d %B, %Y").date().isoformat() for s in (first or latest, latest))
    return dates


def inspect(data):
    pool = defaultdict(dict)
    fresh = {}
    for f in sorted((data/"pages").glob("*.json")):
        row = load(f)
        if "hits" not in row:
            continue
        case = row["case"]
        cutoff = CASES[case]["last_day"]
        raw = (HERE/row["cache_source"] if row.get("cache_source") else f).with_suffix(".html.gz")
        dates = read_dates(raw)
        retained = []
        for hit in row["hits"]:
            first, latest = dates[hit["id"]]
            assert first <= cutoff, (case, hit["id"], first, cutoff)
            pool[case][hit["id"]] = dict(first=first, latest=latest, post_cutoff_revision=latest>cutoff)
            if latest <= cutoff:
                retained.append(hit)
        fresh[f.stem] = {"hits":retained}
    labels = load(data/"screening.json")
    refs = load(data/"routes.json")
    runs = load(data/"metrics.json")["runs"]
    arms = {}
    for a in P["caps"]:
        included = [r for r in runs if r["arm"]==a]
        filtered_positive = original_positive = filtered_yield = original_yield = 0
        for run in included:
            c = run["case"]
            routes = [r for r in refs if r["primary"] and (r["case"],r["arm"],r["rep"])==(c,a,run["rep"])]
            order = ["direct_precedent","similar_mechanism","similar_effect"]
            kept = merged([fresh[r["page"]] for r in sorted(routes,key=lambda r:order.index(r["level"])) if r["page"] in fresh])
            count = sum(labels[c][i]["grade"] in {"direct","component"} for i in kept)
            filtered_positive += count
            original_positive += run["positive"]
            filtered_yield += bool(count)
            original_yield += bool(run["positive"])
        arms[a] = dict(positive_rank_slots=original_positive,after_date_exclusion=filtered_positive,
                       plans_with_positive=original_yield,after_exclusion_plans=filtered_yield)
    save(data/"version-audit.json",dict(
        works=pool,case_work_pairs=sum(map(len,pool.values())),
        revised_after_cutoff=sum(r["post_cutoff_revision"] for works in pool.values() for r in works.values()),
        arms=arms))


if __name__=="__main__":
    for folder in ("data","local-data"):
        inspect(HERE/folder)
