"""Review new case/work pairs against the frozen first-study rubric, using local receipts."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "planner-group-ablation"
sys.path.insert(0, str(OLD))
from manual_screen import CAT, GEN, CUES


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def write(path, value):
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    tmp.replace(path)


def blind_key(case, work):
    return hashlib.sha256(f"strategy-screen-v1/{case}/{work}".encode()).hexdigest()[:16]


def documents():
    archive = read(OLD / "blind-index.json")
    pool = {(r["case"], r["id"]): r for r in archive}
    for path in sorted((HERE / "execution" / "pages").glob("*.json")):
        page = read(path)
        for doc in page.get("hits", []):
            pool.setdefault((page["case"], doc["id"]), doc)
    index = HERE / "execution" / "index.json"
    if index.exists():
        sources = read(HERE / "execution" / "sources.json")
        receipts = {}
        for path in read(index):
            trace = read(HERE / path)
            case = trace["case"]
            for route in trace["routes"]:
                for query in route["queries"]:
                    key = query["page_key"]
                    missing = [work for work in query["hits"] if (case, work) not in pool]
                    if not missing:
                        continue
                    if key not in receipts:
                        receipts[key] = {h["id"]: h for h in read(HERE / sources[key])["hits"]}
                    for work in missing:
                        pool[case, work] = receipts[key][work]
    return {blind_key(case, work): dict(case=case, id=work, title=doc["title"], abstract=doc["abstract"])
            for (case, work), doc in pool.items()}


def excerpt(paper):
    sentences = re.split(r"(?<=[.!?])\s+(?=[A-Z(])", paper["abstract"])
    return max((s for s in sentences if s.strip()), key=lambda s: (
        len(set(re.findall(CUES[paper["case"]], s.lower()))),
        bool(re.search(r"we |our |propos|method|approach", s.lower()))), default=paper["title"])


def review(args):
    previous = read(OLD / "blind-labels.json").values()
    previous = {(r["case"], r["id"]): dict(r, source="preceding_blind_review") for r in previous}
    pool = documents()
    path = HERE / "blind-additions.json"
    added = read(path) if path.exists() else {}
    for key, code, quote in args.label or []:
        paper = pool[key]
        pair = paper["case"], paper["id"]
        if quote == "@":
            quote = excerpt(paper)
        if pair in previous:
            raise ValueError("Existing benchmark review is frozen.")
        if not quote or quote not in paper["abstract"] + " " + paper["title"]:
            raise ValueError("Evidence must be an exact quotation of metadata.")
        grade, reason = (CAT[paper["case"]] | GEN)[code]
        added[key] = dict(case=paper["case"], id=paper["id"], grade=grade, code=code, reason=reason,
                          quote=quote, quote_verified=True, source="new_blind_review")
    if args.label:
        write(path, added)
    all_ratings = dict(previous)
    for key, label in added.items():
        pair = label["case"], label["id"]
        assert key == blind_key(*pair)
        all_ratings[pair] = label
    remaining = [k for k,v in pool.items() if (v["case"],v["id"]) not in all_ratings]
    if args.show:
        for k in sorted(remaining)[:args.show]:
            p = pool[k]
            print(k,p["case"],p["title"],excerpt(p)[:365] if args.brief else p["abstract"],sep=" | ")
    for k in args.full or []:
        print(k, pool[k]["abstract"])
    nested = {case: {} for case in CAT}
    for (case,work), rating in all_ratings.items():
        nested[case][work] = rating
    write(HERE / "ratings.json", nested)
    print(f"frozen={len(previous)} new_labeled={len(added)} new_pending={len(remaining)} total={len(pool)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full", nargs="*")
    parser.add_argument("--brief", action="store_true")
    parser.add_argument("--show", type=int, metavar="COUNT")
    parser.add_argument("--label", action="append", nargs=3, metavar=("BLIND_KEY", "RUBRIC_CODE", "EVIDENCE_QUOTE"))
    review(parser.parse_args())
