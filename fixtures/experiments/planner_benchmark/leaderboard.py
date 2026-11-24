"""Rebuild the development leaderboard from archived retrieval runs."""

import argparse
from collections import defaultdict
from fractions import Fraction
import hashlib
import json
from pathlib import Path

from score import TOP_K, score_case, work_id


ROOT = Path(__file__).resolve().parent


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def fingerprint(value):
    data = json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def summarize(run, cases, judgments):
    if run["cases_sha256"] != fingerprint(cases):
        raise ValueError("开发题输入版本不一致")
    if run["cases"].keys() != judgments.keys():
        raise ValueError("需要全部开发题的记录")
    protocol = run["protocol"]
    counts = []
    total_queries = 0
    for case in cases:
        key = case["case_id"]
        detail = run["cases"][key]
        queries = detail["queries"]
        if detail["cutoff_utc"] != case["cutoff_utc"] or detail.get("planning_error"):
            raise ValueError(f"{key} 截止时间不一致或规划失败")
        if not 1 <= len(queries) <= protocol["query_budget_per_case"]:
            raise ValueError(f"{key} 查询数超出口径")
        if not 0 <= detail["full_text_reads"] <= protocol["full_text_budget_per_case"]:
            raise ValueError(f"{key} 阅读数超出口径")
        observed = set()
        for query in queries:
            if (query.get("error") or not isinstance(query.get("hits"), list)
                    or len(query["hits"]) > protocol["per_query_limit"]):
                raise ValueError(f"{key} 查询失败、缺少返回记录或超过返回上限")
            observed.update(work_id(hit["arxiv_id"]) for hit in query["hits"])
        if any(work_id(paper) not in observed for paper in detail["ranking"]):
            raise ValueError(f"{key} 排名中存在没有检索记录的文献")
        counts.append(score_case(detail["ranking"], judgments[key]["papers"]))
        total_queries += len(queries)

    recall = sum(Fraction(row["core_hits"], row["known_core_total"]) for row in counts) / len(counts)
    ranks = [row["first_core_rank"] for row in counts]
    mrr = sum((Fraction(1, rank) for rank in ranks if rank), Fraction()) / len(ranks)
    return (recall, mrr), ranks, sum(row["candidates_scored"] for row in counts), total_queries


def render(root):
    cases = read(root / "dev/cases.json")
    judgments = read(root / "dev/judgments.json")
    if {c["case_id"] for c in cases} != judgments.keys():
        raise ValueError("开发题与标注的题号不一致")
    groups = defaultdict(list)
    for path in sorted((root / "runs/dev").glob("*.json")):
        run = read(path)
        try:
            score, ranks, candidates, queries = summarize(run, cases, judgments)
        except (KeyError, TypeError, ValueError, ZeroDivisionError) as error:
            raise ValueError(f"{path.name}: {error}") from error
        protocol_key = json.dumps(run["protocol"], sort_keys=True)
        entry = f'{run["planner"]} · {run["model"]}'
        link = path.relative_to(root).as_posix()
        groups[protocol_key].append((score, entry, link, run["started_utc"][:10], ranks, candidates, queries))

    lines = [
        "# Planner 开发集榜单", "",
        f"按逐题平均的核心文献 Recall@{TOP_K} 排名，分数相同时比较 MRR@{TOP_K}，两项相同则并列。",
        "MRR 取每题首篇核心文献名次倒数的平均值，未命中计 0。表中每行对应一次完整运行。",
        f"标注版本（规范化 JSON 的 SHA-256 前 12 位）为 `{fingerprint(judgments)[:12]}`。", "",
    ]
    for number, (key, entries) in enumerate(sorted(groups.items()), 1):
        p = json.loads(key)
        lines.extend([
            f"## 评测条件 {number}", "",
            f"检索通道 `{p['transport']}`，每题最多 {p['query_budget_per_case']} 次查询、"
            f"{p['full_text_budget_per_case']} 篇全文，每式保留 {p['per_query_limit']} 篇，网页每页 {p['web_page_size']} 篇。",
            f"日期过滤 `{p['date_filter']}`，库内排序 `{p['sort']}`，合并方式 `{p['rank_merge']}`。", "",
        ])
        headers = ["名次", "Planner · 模型", f"核心 Recall@{TOP_K}", f"MRR@{TOP_K}"]
        headers += [c["case_id"] + " 首篇核心" for c in cases]
        headers += ["候选总数", "查询总数", "记录（UTC 日期）"]
        lines.append("| " + " | ".join(headers) + " |")
        lines.append("| " + " | ".join("---" for _ in headers) + " |")
        previous = None
        for index, (score, entry, link, day, ranks, candidates, queries) in enumerate(
                sorted(entries, key=lambda row: row[0], reverse=True), start=1):
            if score != previous:
                place = index
                previous = score
            cells = [str(place), entry, f"{float(score[0]):.1%}", f"{float(score[1]):.3f}"]
            cells += [str(rank) if rank else "未命中" for rank in ranks]
            cells += [str(candidates), str(queries), f"[{day}]({link})"]
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify the checked-in table")
    args = parser.parse_args()
    output = ROOT / "LEADERBOARD.md"
    board = render(ROOT)
    if args.check:
        if not output.exists() or output.read_text(encoding="utf-8") != board:
            parser.exit(1, "LEADERBOARD.md 需要重新生成\n")
    else:
        output.write_text(board, encoding="utf-8", newline="\n")
