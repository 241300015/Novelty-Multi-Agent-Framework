"""Offline group metrics, preserving incomplete reviews and checking exact source spans."""
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

from novelty_agent_framework.persistence import reference_store_for_artifact_namespace
from novelty_agent_framework.runtime_trace import read_trace
from novelty_agent_framework.schemas import ArtifactNamespace


def load(path):
    return json.loads(path.read_text())


def request_hash(payload):
    # Compact Trace interns messages separately. Restore model_client._build_payload order.
    wire = {"model": payload["model"], "messages": payload["messages"], **payload}
    return hashlib.sha256(json.dumps(wire, ensure_ascii=False).encode()).hexdigest()


def audit(path, hashes):
    folder = next(path.glob("MF*"))
    runtime = next((folder / "runtime").iterdir())
    summary = load(runtime / "summary.json")
    events = list(read_trace(runtime / "traces/stage_0001.jsonl"))
    requests = [i["data"] for i in events if i["type"] == "model.request"]
    responses = [i["data"] for i in events if i["type"] == "model.response"]
    assert {r["client_call_id"] for r in requests} == {r["client_call_id"] for r in responses}
    assert all(r["request_payload"]["model"] == "gpt-6-luna" for r in requests)
    hashes.update(request_hash(r["request_payload"]) for r in requests)
    if path.name == "c":
        example = [e for e in events if e["type"] in {"model.request", "model.response"}
                   and e["data"].get("independent_summary_point") == "NP-4"]
        (path.parent / "sample-c-np4.json").write_text(json.dumps(example, ensure_ascii=False, indent=2))
    menus = [r["request_payload"]["messages"][-1]["content"] for r in requests
             if "point-level Reviewer" in str(r["request_payload"]["messages"][0])
             and "rs_" in str(r["request_payload"]["messages"][-1])]
    rows = load(folder / "reviewer/card-reviews.json")["card_reviews"]
    points = load(folder / "novelty-reviews.json")["reviews"]
    phases = [load(f) for f in (runtime / "reviewer_events").glob("*.json")]
    card_calls = sum(i["model_calls"] for i in phases if i["phase"] in {"single_card_result", "single_card_incomplete"})
    tools = [i["data"] for i in events if i["type"] == "tool.end" and i["data"]["tool_name"] == "reader"]
    spans = {}
    cards = []
    for row in rows:
        review = row.get("review") or {}
        reads = review.get("harness_state", {}).get("read_history", [])
        features = review.get("feature_comparisons", [])
        refs = {ref for x in features for ref in x["evidence_refs"]}
        for e in review.get("review_evidence", []):
            store = reference_store_for_artifact_namespace(ArtifactNamespace(e["namespace"]), output_root=path)
            part = store.read_document_slice(folder.name, artifact_id=e["artifact_id"],
                char_start=e["char_start"], max_chars=e["char_end"] - e["char_start"])
            assert part.text == e["exact_quote"] and part.sha256 == e["artifact_hash"]
            spans[e["evidence_id"]] = len(part.text)
        cards.append(dict(index=row["index"], point=row["novelty_point_id"], reused=row["reused"],
                          support=review.get("support_status"), incomplete=review.get("incomplete_reason"),
                          reads=len(reads), chars=sum(x.get("char_end", x["char_start"]) - x["char_start"] for x in reads),
                          relations={x["feature_id"]:x["relation"] for x in features},
                          references=len(refs), linked_chars=sum(spans.get(k, 0) for k in refs)))
    assert all(r["model"] == "gpt-6-luna" for r in responses)
    return dict(reviewer_ms=next(e["data"]["duration_ms"] for e in events if e["type"] == "stage.end"),
                recheck_options=sum(str(menu).count("Recheck selected Evidence") for menu in menus),
                menus=len(menus), summary_calls=len(requests)-card_calls, input_hash=load(path / "conditions.json")["input_sha256"],
                budget=summary["synthesis_budget"], usage=summary["llm_usage"]["by_model"],
                gate=load(folder / "integrity/gate-a.json"), calls=len(requests),
                card_calls=card_calls, reads=len(tools), verified_spans=len(spans),
                peak_input=max((r["tokens"]["input_tokens"] for r in responses), default=0),
                phases=dict(Counter(i["phase"] for i in phases)), cards=cards,
                points=[dict(point=r["novelty_point_id"], stage=r["summary_harness_state"].get("stage"),
                             verdict=r["verdict"], reason=r["incomplete_reason"],
                             comparisons=len(r["feature_comparisons"]), **r["report_disposition"]) for r in points])


if __name__ == "__main__":
    root = Path(sys.argv[1])
    hashes = Counter()
    results = {path.name: audit(path, hashes) for path in sorted(root.glob("?")) if list(path.glob("MF*/runtime/*/summary.json"))}
    ledger = load(root / "ledger.json")
    if hashes != Counter(i["payload_sha256"] for i in ledger["attempts"]):
        raise ValueError("restored request hashes differ from dispatch ledger")
    print(sum(hashes.values()), "dispatch hashes verified")
    (root / "audit.json").write_text(json.dumps(results, indent=2, ensure_ascii=False))
    for name, r in results.items():
        print(name, r["calls"], r["card_calls"], r["reads"], r["verified_spans"], r["peak_input"],
              sum(c["chars"] for c in r["cards"]), [x["verdict"] or x["reason"] for x in r["points"]])
