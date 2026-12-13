"""Offline S17 stage fixtures. No network, production writes or live model calls."""
import argparse
import hashlib
import json
from pathlib import Path

import pymupdf
from novelty_agent_framework.schemas.domain import (
    EvidenceCard, NoveltyPoint, NoveltyReport, PaperInput, ResearchTask,
)
from novelty_agent_framework.schemas.search_routes import FB4RouteDraftSet

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf8"))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def check(value, detail):
    if not value:
        raise ValueError(detail)


def build(corpus=None):
    case, flow, snap = map(load, ("case.json", "trajectory.json", "snapshot.json"))
    pdf = ROOT / case["paper"]
    check(hashlib.sha256(pdf.read_bytes()).hexdigest() == case["sha256"], "PDF changed")
    with pymupdf.open(pdf) as doc:
        pages = [p.get_text() for p in doc]
    check(len(pages) == 74, "page count")
    for n, phrase in {"1": flow["title"], **flow["page_checks"]}.items():
        check(phrase in "".join(pages[int(n)-1].split()), "PDF page " + n)
    text = "\f".join(pages)
    check(digest(text) == snap["text_sha256"], "text drift; baseline PyMuPDF " + snap["parser"])
    paper = PaperInput(
        paper_id=flow["paper_id"], title=flow["title"], full_text=text,
        abstract=pages[3].split("摘\n要\n")[1].split("关键词：")[0].strip(),
        english_abstract=(pages[4].split("Abstract\n")[1] + pages[5].removeprefix("6\n"))
        .split("keywords:")[0].strip(),
    )
    points, plans, tasks = {}, {}, {}
    replay = load("replay.json")
    pool = replay["plans"]["reference"]
    origins = {}
    for index, p in enumerate(case["points"]):
        key = p["id"]
        en = snap["planner_inputs"][key]
        points[key] = NoveltyPoint(
            point_id=key, claim=p["claim"], technical_features=p["required"],
            source_locations=[f"PDF p.{n}" for n in p["pdf_pages"]], **en,
        ).model_dump()
        task = ResearchTask(task_id="T-1", novelty_point_id=key, task_type="literature_search",
                            language="en", description="Find earlier work relevant to this technical claim.")
        tasks[key] = task.model_dump()
        draft = FB4RouteDraftSet(routes=p["routes"])
        plans[key] = draft.bind(task).model_dump(mode="json")
        for j, route in enumerate(p["routes"]):
            row = pool["routes"][3*index+j]
            check(row["query"] == route["concepts"], "route drift")
            for rank, uid in enumerate(row["top"], 1):
                origins.setdefault(uid, []).append([key, task.task_id, route["level"], rank])
    db = snap["candidates"]
    check(set(db) == set(origins) and len(db) == flow["expected_unique"] == pool["size"], "pool")
    check(all(v["v1"] < case["cutoff_exclusive"] and k not in case["exclude"]
              for k, v in db.items()), "cutoff")
    check(sorted(set(db) & case["anchors"].keys()) == pool["hits"], "anchor count")
    selected = {e["arxiv_id"] for e in flow["readings"]}
    texts = {}
    if corpus:
        # Check the source file before interpreting offsets in normalized abstracts.
        sha = hashlib.sha256()
        with corpus.open("rb") as stream:
            for line in stream:
                sha.update(line)
                if line.startswith(b'{"id":"') and line[7:17].decode("ascii") in selected:
                    row = json.loads(line)
                    texts[row["id"]] = " ".join(row["abstract"].split())
        check(sha.hexdigest() == replay["corpus"]["sha256"], "wrong corpus")
        check(texts.keys() == selected, "missing abstracts")
    cards, core, reading = {}, {}, {}
    for e in flow["readings"]:
        key, uid, cid = e["novelty_point_id"], e["arxiv_id"], e["card_id"]
        row = db[uid]
        check(cid not in cards and e["namespace"] == "references" and
              any(o[:2] == [key, e["task_id"]] for o in origins[uid]), cid)
        start, end = row["span"]
        check(end-start == len(e["quote"]), cid)
        if corpus:
            check(digest(texts[uid]) == row["abstract_sha256"] and
                  texts[uid][start:end] == e["quote"], "abstract " + cid)
        url = "https://arxiv.org/abs/" + uid
        item = dict(namespace=e["namespace"], task_id=e["task_id"], novelty_point_id=key,
                    arxiv_id=uid, title=row["title"], url=url)
        if corpus:
            item["abstract"] = texts[uid]
        reading[cid] = item
        if e["role"] == "core":
            core[cid] = item
        cards[cid] = EvidenceCard(
            card_id=cid, task_id=e["task_id"], novelty_point_id=key, document_title=row["title"],
            main_contribution=e["main_contribution"], overlaps=[e["overlap"]],
            differences=[e["difference"]], relevance=0.8 if cid in core else 0.4,
            confidence=0.8, sources=[dict(title=row["title"], quote=e["quote"], url=url,
                                         location=f"v315 normalized abstract [{start},{end})")],
        ).model_dump()
    conclusions = []
    used = []
    for j in flow["judgments"]:
        key = j["novelty_point_id"]
        for role in ("core", "context"):
            for cid in j[role]:
                check(cards[cid]["novelty_point_id"] == key and (cid in core) == (role == "core"), cid)
                used.append(cid)
        check(j["review_status"] == "insufficient_evidence" and j["verdict"] is None, key)
        conclusions.append({k: v for k, v in j.items() if k not in ("core", "context")})
    check(sorted(used) == sorted(cards) and [c["novelty_point_id"] for c in conclusions]
          == list(points), "judgment coverage")
    report = NoveltyReport(paper_id=paper.paper_id, conclusions=conclusions,
                           limitations=["仅核对所选材料，不能断言首创。"])
    md = (ROOT / "report.md").read_text(encoding="utf8")
    for e in flow["readings"]:
        check(e["card_id"] in md and e["arxiv_id"] in md, "report citation")
    for j in flow["judgments"]:
        check(j["summary"] in md, "report conclusion drift")
    # Exclude card IDs, selection labels, route provenance and judgments from blind inputs.
    fixed = {key: dict(point=points[key], task=tasks[key],
                       references=sorted((v for v in reading.values() if v["novelty_point_id"] == key),
                                         key=lambda v: v["arxiv_id"])) for key in points}
    return dict(paper=paper.model_dump(), parsed=pages, points=points, tasks=tasks, plans=plans,
                fixed=fixed,
                candidates={u: dict(title=db[u]["title"], v1=db[u]["v1"], origins=o)
                            for u, o in origins.items()},
                core=core, reading=reading, cards=cards, judgments=flow["judgments"],
                report=report.model_dump(mode="json"), markdown=md, rubric=flow["rubric"])


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", nargs="?", default="check")
    parser.add_argument("--corpus", type=Path)
    args = parser.parse_args()
    data = build(args.corpus)
    if args.stage == "check":
        print("S17 OK", {k: len(data[k]) for k in
                         ("parsed", "points", "plans", "candidates", "core", "cards", "judgments")})
        print("source abstracts:", "verified" if args.corpus else "not checked (use --corpus)")
    elif args.stage in data:
        print(json.dumps(data[args.stage], ensure_ascii=False, indent=2))
    else:
        parser.error("choose check or " + ", ".join(data))
