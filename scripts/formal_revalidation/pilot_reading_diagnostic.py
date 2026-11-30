"""Join the six pilot runs' observed read windows to their actual choice receipts."""
import gzip
from hashlib import sha256
import argparse
import json
import sqlite3
from collections import Counter
from pathlib import Path

from .evaluate import EXP, FROZEN, ROOT, historical_data, jsonl, read, safe_id, write

LEDGER = ROOT / "outputs/formal-revalidation-ledger/private"
ADVANCE = "继续处理本轮候选"
DEEPEN = "阅读此文献正文以核验细节"


def blob(checksum):
    path = LEDGER / "raw" / f"{safe_id(checksum)}.json.gz"
    data = gzip.decompress(path.read_bytes())
    if sha256(data).hexdigest() != checksum:
        raise ValueError("Private wire body receipt did not match its digest")
    return json.loads(data)


def research_menu_selections(connection, task_id):
    selections, receipts = Counter(), []
    for item, in connection.execute("SELECT receipt FROM calls WHERE run_id=? ORDER BY rowid", (task_id,)):
        row = json.loads(item)
        if row["phase"] != "researcher" or not row.get("response_sha256"):
            continue
        request = blob(row["request_sha256"])
        if request["response_format"]["json_schema"]["name"] == "research_card_selection":
            continue
        menu_source = next(message["content"] for message in reversed(request["messages"])
                           if "valid):\n" in message["content"])
        menu = json.JSONDecoder().raw_decode(menu_source.split("valid):\n", 1)[1])[0]
        answer = blob(row["response_sha256"])
        selected = menu[json.loads(answer["choices"][0]["message"]["content"])["option_id"]]
        if ADVANCE in menu.values() and DEEPEN in menu.values():
            if selected not in {ADVANCE, DEEPEN}:
                raise ValueError("Unexpected ambiguous abstract follow-up")
            selections["model_selected_body" if selected == DEEPEN else "model_advanced"] += 1
            receipts.append({"request_sha256": row["request_sha256"], "response_sha256": row["response_sha256"],
                             "body_offered": True, "body_selected": selected == DEEPEN})
    return dict(selections), receipts


def pilot_row(connection, cell, materials):
    run = cell["physical_run_id"]
    raw = FROZEN / safe_id(run) / "raw" / "research-result.json"
    result = read(raw)
    selected = cell["selected_ids"]
    pools = historical_data("freeze/pools.json")
    strategy = pools[cell["case_id"]][cell["strategy"]]
    handles = {w["work_id"]: key for key, w in strategy["works"].items()}
    store = next((FROZEN / safe_id(run) / "store").glob("*/references/list.json"))
    references = read(store)
    researcher_windows = Counter(r["role"] for r in result["read_results"])
    researcher_by_work = {handles[r["work_id"]] for r in result["read_results"] if r["role"] == "extracted_text"}
    parsed_works = {handles[r["work_id"]] for r in references["artifacts"] if r["role"] == "extracted_text"}
    choices, receipts = research_menu_selections(connection, run)
    return {"physical_run_id": run, "strategy": cell["strategy"], "requested_K": cell["requested_K"],
            "actual_N": len(selected), "frozen_available_originals": sum(materials[w]["body_status"] == "available" for w in selected),
            "parsed_originals_persisted_after_run": len(parsed_works), "parsed_originals_actually_read_in_research": sorted(researcher_by_work),
            "actual_read_windows_by_role": dict(researcher_windows),
            "actual_read_chars_by_role": {role: sum(r["char_end"] - r["char_start"] for r in result["read_results"] if r["role"] == role)
                                          for role in researcher_windows},
            "quotation_options": sum(len(w["options"]) for w in result["card_generation_audit"]),
            "abstract_followup_choices": choices, "choice_receipts": receipts,
            "researcher_status": result["status"], "researcher_warning_count": len(result.get("warnings", ())),
            "researcher_failure_codes": sorted({r["code"] for r in result["execution_failures"]}),
            "read_receipt_sha256": sha256(raw.read_bytes()).hexdigest()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repeat", type=int, choices=(1, 2), default=1)
    args = parser.parse_args()
    cells = [r for r in jsonl(EXP / "runs.jsonl") if r.get("phase") == "P2" and r.get("case_id") == "dev-01"
             and r.get("downstream_repeat") == args.repeat]
    if len(cells) != 6:
        raise ValueError("This diagnostic requires all six terminal ViT run receipts for the selected repeat")
    materials = historical_data("materials/index.json")["works"]
    with sqlite3.connect(f"file:{LEDGER / 'dispatch.sqlite3'}?mode=ro", uri=True) as connection:
        rows = [pilot_row(connection, cell, materials) for cell in cells]
    stem = "p2-pilot-reading-diagnostic" if args.repeat == 1 else "p2-repeat2-reading-diagnostic"
    write(EXP / f"evaluation/{stem}.json", {
        "scope": "offline_candidate_menu_and_read_reconciliation", "repeat": args.repeat,
        "interpretation": "Researcher card options derive from actual pre-Card reads. The production workflow may fetch Card full text afterward and add downstream bundles without changing the earlier observed reads.",
        "causal_limit": "The menu responses identify the immediate reason for differences in body reads. Differences in candidate sets, routes and model variability are not separated by this audit.",
        "new_requests": 0, "runs": rows,
    })
    print(f"Reconciled all six ViT choice paths and observed reads for downstream repeat {args.repeat}.")


if __name__ == "__main__":
    main()
