"""Local document and receipt checks only. No production imports or model calls."""
from pathlib import Path
import hashlib
import pymupdf
from pilot_replay import ROOT, read, select


def require(value, reason):
    if not value:
        raise ValueError(reason)


def check(folder):
    case, plan, receipt, cards = [read(folder/f"{key}.json")
                                  for key in ("case", "plan", "receipt", "readings")]
    require(receipt["corpus"] == read(ROOT/"s17/replay.json")["corpus"], "snapshot")
    require(receipt["plan_sha256"] == hashlib.sha256((folder/"plan.json").read_bytes()).hexdigest(),
            "plan changed")
    paper = folder/case["paper"]
    require(hashlib.sha256(paper.read_bytes()).hexdigest() == case["sha256"], "paper changed")
    points = {p["id"]: p for p in case["points"]}
    with pymupdf.open(paper) as pdf:
        require(len(pdf) == case["pages"], "page count")
        for point in points.values():
            for page, text in point["locations"]:
                src = " ".join(pdf[page-1].get_text().split()).replace("- ", "").replace(" ", "")
                require(text.replace(" ", "") in src, text)
            require(len(set(point["examples"])) == 3, point["id"])
    seen = set()
    for req, row in zip(plan["routes"], receipt["rows"], strict=True):
        require(row["point"] in points and req["point"] == row["point"] and
                row["level"] == req["level"], "route")
        require(len(set(row["top"])) == len(row["top"]) == min(8, row["total"]), "limit")
        seen.update(row["top"])
    require(seen == set(receipt["candidates"]) and plan["target"] not in seen, "scope")
    require(all(v["v1"] < plan["cutoff"] for v in receipt["candidates"].values()), "date")
    for key in points:
        rows = [r["top"] for r in receipt["rows"] if r["point"] == key]
        require(select(rows) == receipt["selected"][key], key)
    for item in cards:
        pid, uid = item["point"], item["arxiv"]
        require(pid in points, pid)
        if item["origin"] == "selected":
            require(uid in receipt["selected"][pid], uid)
        elif item["origin"] == "supplement":
            require(uid not in receipt["selected"][pid], uid)
        else:
            raise ValueError(item["origin"])
        require(item["v1"] < plan["cutoff"] and uid != plan["target"], uid)
        require(uid in (folder/"README.md").read_text(encoding="utf8"), uid)
    print(folder.name, "pages", case["pages"], "candidates", len(seen), "readings", len(cards))


if __name__ == "__main__":
    for name in ("s06", "s13", "s15", "s16"):
        check(ROOT/name)
