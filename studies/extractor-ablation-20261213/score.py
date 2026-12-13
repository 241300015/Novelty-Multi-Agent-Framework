"""Offline audit of local extraction results. No model calls."""
import csv
import json
import re
from collections import Counter
from trial import OUT, PaperReader, PAPERS, PORTS
from novelty_agent_framework.schemas.domain import PaperReadingReference

ANCHORS = {
    "activity": [
        (["手动", "手工", "人工", "manual"], ["manual"]),
        (["投票", "voting"], ["vot"]),
        (["遮挡", "遮蔽", "occlusion"], ["occlusion"]),
    ],
    "land": [
        (["微调", "fine-tun", "fine tun"], ["fine-tun", "fine tun"]),
        (["旋转", "rotat"], ["rotat"]),
        (["san diego", "圣迭戈"], ["san diego"]),
    ],
}


def corpus(name):
    ref = PaperReadingReference.model_validate_json((OUT/name/"ref.json").read_text())
    reader = PaperReader(ref)
    paper, index = reader.load()
    prefix = f"paper:{ref.run_id}:{ref.sha256}:"
    texts = {prefix+k: getattr(paper, k) for k in ("abstract", "english_abstract", "claimed_contributions")
             if getattr(paper, k)}
    for s in index["segments"]:
        r = reader.read(s["segment_id"])
        texts[r["source_location"]] = r["text"]
    return texts


def audit(path, texts):
    d = json.loads(path.read_text())
    name = d["paper"]
    pts = d.get("points", [])
    pairs = [(" ".join([p["claim"], *p["technical_features"]]).lower(),
              " ".join(texts[k] for k in p["source_locations"]).lower()) for p in pts]
    hits, linked = [], []
    for words, markers in ANCHORS.get(name, []):
        matches = [src for claim, src in pairs if any(w in claim for w in words)]
        hits.append(bool(matches))
        linked.append(any(w in src for w in markers for src in matches))
    stats = Counter(prompt=0, completion=0, cached=0, unknown=0, cache_unknown=0, requests=0, decode_tokens=0, decode_ms=0)
    for file in sorted(path.parent.glob("call-*.json")):
        stats["requests"] += 1
        result = json.loads(file.read_text()).get("result", {})
        timings = result.get("timings", {})
        if timings.get("predicted_ms"):
            stats["decode_tokens"] += timings["predicted_n"]
            stats["decode_ms"] += timings["predicted_ms"]
        usage = result.get("usage") or {}
        if not {"prompt_tokens", "completion_tokens"} <= usage.keys():
            stats["unknown"] += 1
            continue
        stats["prompt"] += usage["prompt_tokens"]
        stats["completion"] += usage["completion_tokens"]
        cache = usage.get("prompt_tokens_details", {}).get("cached_tokens")
        stats["cache_unknown"] += cache is None
        stats["cached"] += cache or 0
    selection = "all"
    failure = ""
    if d["group"] == "PE0":
        trace = json.loads((path.parent / "trace.json").read_text())
        last = trace["calls"][-1]
        ids = [s["segment_id"] for s in last["input"].get("reads", [])]
        selection = " ".join(ids)
        d["segments"] = len(ids)
        if d["status"] == "failed":
            failure = last["input"]["phase"]
    elif d["group"] == "PE4":
        response = json.loads((path.parent / "call-01.json").read_text())["result"]
        selection = " ".join(json.loads(response["choices"][0]["message"]["content"])["segments"])
    stats["decode_ms"] = round(stats["decode_ms"], 3)
    return dict(model=d["model"], paper=name, group=d["group"], status=d["status"],
                points=len(pts), segments=d.get("segments", ""), seconds=d["seconds"],
                hits=sum(hits) if hits else "", linked=sum(linked) if hits else "",
                no_han_claims=sum(not re.search("[一-鿿]", p["claim"]) for p in pts),
                selection=selection, failed_phase=failure, **stats)


def main():
    rows = []
    for paper in PAPERS:
        texts = corpus(paper)
        for model in PORTS:
            for group in ["PE0", "PE1", "PE2", "PE3", "PE4", "LONG"]:
                path = OUT/model/paper/group/"result.json"
                rows.append(audit(path, texts))
            short = audit(OUT/"short"/model/paper/"PE0"/"result.json", texts)
            rows.append(dict(short, group="SHORT"))
    with (OUT/"audit.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    for model in PORTS:
        group = [r for r in rows if r["model"] == model]
        print(model, sum(r["decode_tokens"] for r in group)*1000/sum(r["decode_ms"] for r in group))
    for g in ["PE0", "PE1", "PE2", "PE3", "PE4", "LONG", "SHORT", "total"]:
        subset = [r for r in rows if g in ("total", r["group"])]
        print(g, Counter(r["status"] for r in subset),
              {k:sum(r[k] or 0 for r in subset) for k in
               ("hits","linked","requests","prompt","completion","cached","unknown","cache_unknown")})


if __name__ == "__main__":
    main()
