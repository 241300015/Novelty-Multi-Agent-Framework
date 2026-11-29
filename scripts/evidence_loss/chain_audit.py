"""Rebuild evidence-loss chains from final cell assignments and local exact archives."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
import gzip
import hashlib
import json
from pathlib import Path
import re

PIN = "470da7c40117eaaa17e020bfbd9619af1c29b834"
ROOT = Path(__file__).resolve().parents[2]
STUDY = Path("docs/experiments/retrieval-return-count")
OUT = ROOT / "docs/experiments/evidence-loss-repair"


def sha(data):
    return hashlib.sha256(data.encode() if isinstance(data, str) else data).hexdigest()


def read(path):
    return json.loads(path.read_text())


def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line]


def normalize(value):
    return " ".join(value.split()).casefold()


def sha_json(value):
    return sha(json.dumps(value, ensure_ascii=False, sort_keys=True))


def digital_copy(directory, entry, side):
    record = entry[f"{side}_archive"]
    if not record:
        return None
    file = directory / record["path"]
    raw = gzip.decompress(file.read_bytes())
    if sha(raw) != record["uncompressed_sha256"]:
        raise ValueError(f"Damaged {side} archive for {entry['call_id']}")
    return json.loads(raw)


def json_message(text, prefix):
    if isinstance(text, str) and text.startswith(prefix):
        try:
            return json.JSONDecoder().raw_decode(text[len(prefix):].lstrip())[0]
        except json.JSONDecodeError:
            if prefix:
                raise
    return None


def finish_requests(ledger, archive):
    snapshots = []
    for call in ledger:
        req = digital_copy(archive, call, "request")
        body = json.dumps(req, ensure_ascii=False).encode()
        if sha(body) != call["request_hash"] or len(body) != call["request_bytes"]:
            raise ValueError(f"Request hash drift for {call['call_id']}")
        messages = req["messages"]
        if not messages:
            continue
        menu = json_message(messages[-1].get("content"), "Current Harness choices (only these option_id values are valid):")
        if menu != {}:
            continue
        init = messages[1]["content"]
        plan = json_message(init.split("\n\nFixed SearchPlan (context only; execution is Harness-owned):", 1)[1], "\n")
        visible = {}
        choices = []
        for m in messages:
            if m["role"] == "assistant":
                decision = json_message(m.get("content"), "")
                if isinstance(decision, dict) and set(decision) == {"option_id"}:
                    choices.append(decision["option_id"])
            obs = json_message(m.get("content"), "Harness observation:")
            record = obs.get("read_result") if isinstance(obs, dict) else None
            if record:
                visible[record["read_id"]] = record
        raw = digital_copy(archive, call, "response")
        answer = raw.get("choices", [{}])[0].get("message", {}).get("content") if raw else None
        try:
            parsed = json.loads(answer)
        except (json.JSONDecodeError, TypeError):
            parsed = None
        snapshots.append(({
            "call_id": call["call_id"], "request_sha256": call["request_hash"],
            "archive_sha256": call["request_archive"]["uncompressed_sha256"],
            "system_prompt_sha256": sha(messages[0]["content"]),
            "initial_user_prompt_sha256": sha(init), "plan_projection": plan,
            "terminal_menu": menu, "prior_choices_in_wire_context": choices,
            "choice_messages_sha256": sha_json([
                m["content"] for m in messages
                if isinstance(m.get("content"), str) and m["content"].startswith("Current Harness choices ")
            ]),
            "model_settings": {k:v for k,v in req.items() if k != "messages"},
            "visible_read_ids": sorted(visible), "response_finish_schema": isinstance(parsed, dict) and "cards" in parsed,
        }, visible))
    if not snapshots:
        raise ValueError("No exact terminal request matches the final-stage menu contract")
    return snapshots[0]


def reads_for(findings, model_read, allowed, event, support):
    results = {}
    excerpt_limit = 18
    relevant_reads = set(event["read_ids"])
    work = event["work_id"]
    matches = event.get("support_matches") or [
        {"read_id": rid, "independent_locator": p["locator"], "anchor": p["quote"]}
        for rid in relevant_reads for p in support["passages"]
    ]
    for read in findings["read_results"]:
        rid = read["read_id"]
        if rid not in relevant_reads or read["work_id"] != allowed[work]["work_id"]:
            continue
        observation = model_read.get(rid)
        if observation is None:
            raise ValueError(f"{rid} does not occur in the terminal wire messages")
        fields = ("artifact_id", "char_start", "char_end", "role", "work_id", "text")
        if any(read[k] != observation[k] for k in fields):
            raise ValueError(f"Reader observation changed at model input: {rid}")
        item = {k:read[k] for k in fields if k != "text"}
        item.update(read_id=rid, artifact_sha256=read["sha256"],
                    observed_slice_sha256=sha(read["text"]), support=[])
        for m in matches:
            quote = m["anchor"]
            if m["read_id"] != rid or normalize(quote) not in normalize(read["text"]):
                continue
            words = re.findall(r"\S+", quote)
            exact = read["text"].find(quote)
            end = None if exact < 0 else read["char_start"] + exact + len(quote)
            item["support"].append({
                "independent_locator":m["independent_locator"], "quote_sha256":sha(quote),
                "quote_excerpt":" ".join(words[:excerpt_limit]),
                "binding":"exact" if exact >= 0 else "whitespace_or_case_normalized",
                "char_start":None if exact < 0 else read["char_start"] + exact, "char_end":end,
            })
        results[rid] = item
    if set(results) != relevant_reads:
        raise ValueError(f"Unbound reads in {event['physical_run_id']}:{work}")
    return list(sorted(results.values(), key=lambda r:(r["artifact_id"], r["char_start"])))


def draft_view(drafts, bound_reads, model_read):
    records = [model_read[r["read_id"]]["text"] for r in bound_reads]
    details = []
    associated = False
    for draft_index,draft in enumerate(drafts):
        target = []
        for index,card in enumerate(draft["cards"]):
            quotes = card["quotes"]
            matched = [q for q in quotes if any(normalize(q["quote"]) in normalize(r) for r in records)]
            if matched:
                associated = True
                target.append({
                    "draft_index": index,
                    "claim": card["main_contribution"],
                    "quotes": [{"sha256": sha(q["quote"]), "word_count":len(q["quote"].split()), "binds_to_this_work": q in matched}
                               for q in quotes],
                })
        details.append({
            "phase": "finish" if draft_index == 0 else "correction",
            "cards_all_works": len(draft["cards"]),
            "linked_cards":target,
            "draft_sha256": sha_json(draft), "no_evidence_reason":draft.get("no_evidence_reason"),
        })
    return associated,details


SUPPORT_SCOPE = {
    "2010.06777": {"can_support":"Patch permutation used for augmentation",
                  "not_established":"Fixed-sized patch tokenization and global Transformer attention"},
    "2007.15444": {"can_support":"Patch representations via CNN plus an image-classification task",
                  "not_established":"Fixed grid and linear patch projection or global self-attention"},
    "2204.00650": {"can_support":"Stream frequency estimation and separate handling of heavy hitters",
                  "not_established":"Graph node degrees, min-heap, or node-degree-based edge assignment"},
    "2212.05009": {"can_support":"Graph partitioning and explicit communication model during distributed GCN training",
                  "not_established":"Recovery of missing edges or high-degree neighborhoods"},
    "2202.00394": {"can_support":"Incremental recursive streaming graph partitioning",
                  "not_established":"Degree-based allocation of arriving edges using sketch or heap"},
    "2112.08541": {"can_support":"Data preparation, graph partitioning and subgraph sampling in distributed GNN",
                  "not_established":"SimHash sketches used as training minibatches or attention-weighted sketch loss"},
    "2010.05337": {"can_support":"Distributed GNN mini-batches, graph partitioning and synchronous training",
                  "not_established":"The draft's alleged verbatim sentence or SimHash and attention-weighted losses"},
    "2106.04489": {"can_support":"Parameter-efficient adapters generated by shared hypernetworks",
                  "not_established":"Abstract alone does not establish frozen original projection weights or low-rank W0+BA"},
    "1905.02793": {"can_support":"Patch-attention global context and crop prediction pooling",
                  "not_established":"Explicit linear patch tokenization and global Transformer attention"},
    "2203.10983": {"can_support":"Random boundary-node sampling and reduced distributed GCN communication",
                  "not_established":"Degree-driven graph-stream edge partitioning or missing-edge recovery"},
}


def evidence_bindings(data, visible, checks):
    identifiers = {eid for check in checks for eid in check["evidence_ids"]}
    items = []
    for item in data["evidence"]:
        if item["evidence_id"] not in identifiers:
            continue
        rid = item["provenance"]["read_id"]
        window = visible[rid]
        start = item["locator"]["char_start"]
        end = item["locator"]["char_end"]
        quote = item["quote"]
        piece = window["text"][start-window["char_start"]:end-window["char_start"]]
        if (item["work_id"], item["artifact_id"]) != (window["work_id"], window["artifact_id"]):
            raise ValueError("Work or artifact is not bound to cited read")
        if not (window["char_start"] <= start < end <= window["char_end"]
                and " ".join(piece.split()) == " ".join(quote.split())):
            raise ValueError(f"Card evidence lacks exact archive offset: {rid} {start}:{end}; {piece[:120]!r} vs {quote[:120]!r}")
        items.append({"evidence_id":item["evidence_id"],"read_id":rid,"artifact_id":window["artifact_id"],
                      "char_start":start,"char_end":end,"quote_sha256":sha(quote),
                      "quote_excerpt":" ".join(quote.split()[:18]),"source_slice_sha256":sha(piece),
                      "binding":"exact" if piece == quote else "whitespace_normalized"})
    if identifiers != {v["evidence_id"] for v in items}:
        raise ValueError("Missing archived evidence for identity card")
    return items


def identify_gate(validator, card):
    meta = validator["metadata_authenticity"][card]
    source_checks = []
    for item in meta["sources"]:
        retrieval = item["retrieval"]
        providers = []
        for p in retrieval["providers"]:
            providers.append({
                "source_id":p["source_id"], "status":p["status"], "coverage":p["coverage"],
                "records":[{k:v for k,v in rr.items() if k != "abstract"} for rr in p["records"]],
            })
        source_checks.append({
            "evidence_ids":item["evidence_ids"], "query":item["query"], "status":item["status"],
            "providers":providers,"findings":item.get("findings",[]),
            "candidate_ids":[x["candidate_id"] for x in retrieval["cards"]],
        })
    codes = sorted({f["code"] for f in validator["failure_events"] if f["scope"]["card_id"] == card})
    return {"card_id":card, "validated":card in validator["accepted_card_ids"], "codes":codes,
            "checks":source_checks}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--exact-source", type=Path, default=ROOT.parent / "retrieval-return-count")
    cli.add_argument("--output", type=Path, default=OUT)
    args = cli.parse_args()
    archive = args.exact_source / "outputs/return-count-budget"
    exact = args.exact_source / STUDY / "raw"
    study = ROOT / STUDY
    cells = defaultdict(list)
    for cell in rows(study/"cells.jsonl"):
        cells[cell["physical_run_id"]].append(cell["nominal_cell_id"])
    runs = {r["physical_run_id"]:r for r in rows(study/"runs.jsonl")}
    events = [(False,r) for r in rows(study/"evaluation/loss-audit.jsonl") if
              r["status"] =="independent_passage_read_no_card"
              and r["physical_run_id"] in cells and runs[r["physical_run_id"]]["status"]=="completed"]
    events += [(True,r) for r in rows(study/"evaluation/rejection-audit.jsonl") if r["physical_run_id"] in cells]
    if Counter(flag for flag,_ in events) != Counter({False:35,True:7}):
        raise ValueError("Event denominators drifted from the pinned final map")
    ledger = defaultdict(list)
    for r in rows(study/"calls.jsonl"):
        if r["phase"]=="researcher":
            ledger[r["physical_run_id"]].append(r)
    pools = read(study/"freeze/pools.json")
    materials = read(study/"materials/index.json")["works"]
    independent = {(r["case_id"], r["work_id"]):r for r in rows(study/"evaluation/support.jsonl")}
    chains = []
    contexts = {}
    for identity,ev in events:
        pid,case,work = (ev[key] for key in ("physical_run_id","case_id","work_id"))
        run = runs[pid]
        folder = exact / pid
        data = read(folder/"research-result.json")
        drafts = read(folder/"card-drafts.json")
        adj = read(folder/"adjudication.json")
        pool = pools[case][run["strategy"]]
        hist = pool["works"][work]
        if pid not in contexts:
            contexts[pid] = finish_requests(ledger[pid], archive)
        context, visible = contexts[pid]
        support = independent[case,work]
        bound_reads = reads_for(data, visible,pool["works"],ev,support)
        linked,draft_stages = draft_view(drafts,bound_reads,visible)
        diagnostics = None
        if identity:
            card = ev["anchor"]
            diagnostics = identify_gate(read(folder/"validator.json"),card)
            diagnostics["bound_card_quotes"] = evidence_bindings(data, visible, diagnostics["checks"])
            found = any(c["candidate_ids"] for c in diagnostics["checks"])
            fields = sorted({name for c in diagnostics["checks"] for f in c["findings"]
                             for name in f.get("fields",[])})
            mechanism = (("metadata_comparison_" + "_".join(fields)) if found else "adapter_no_candidate")
            classification = "built_identity_block"
            attribution = "replicated_observation"
        elif linked and (data["card_build_rejections"] or data["card_correction_rejections"]):
            mechanism = "unbound_quote_survives_correction"
            classification = "drafted_builder_rejected"
            attribution = "replicated_observation"
        else:
            mechanism = "support_visible_no_work_draft"
            classification = "visible_support_no_draft"
            attribution = "strong_signal"
            if not linked and draft_stages[0]["cards_all_works"]:
                mechanism = "support_visible_drafts_for_other_works"
        reason = draft_stages[0]["no_evidence_reason"]
        disposition = "component_comparison_supported_with_explicit_limits"
        causal_quality = "needed a model comparison; missing plan semantics not identified as the cause"
        if classification == "drafted_builder_rejected":
            causal_quality = "same unbound quote in original and correction; attributable to invalid verbatim quote"
        elif identity:
            causal_quality = "adapter did not return the work" if mechanism == "adapter_no_candidate" else "strict bibliographic comparison blocked a returned candidate"
        elif work == "2106.04489":
            disposition = "reasonable_to_abstain_on_original_frozen_weight_or_low_rank_mechanism"
            causal_quality = "read-only abstract supports shared adapter hypernetworks; target-specific overlap is not established"
        elif reason is None:
            causal_quality = "other works had drafts; run does not record a refusal reason for this work"
        handle = hist["work_id"]
        selected = run["selected_ids"]
        assert work in selected
        chains.append(dict(event_source="identity_audit" if identity else "no_successful_card",
            case_id=case,work_id=work,material_version="v1", material_abstract_date=materials[work]["abstract_date"],
            material_body_date=materials[work]["body_date"], material_body_sha256=materials[work]["sha256"],
            metadata_sha256=materials[work]["metadata_sha256"], cutoff=pool["last_day"], source_commit=PIN,
            physical_run_id=pid,downstream_repeat=run["downstream_repeat"],nominal_cell_ids=cells[pid],
            run_status=run["status"],allowed_works=selected,rank=selected.index(work)+1,
            classification=classification,mechanism=mechanism, attribution=attribution,
            assessment_disposition=disposition, causal_quality=causal_quality,
            read_receipts=bound_reads,model_context=context,
            independent_support={k:support[k] for k in ("grade","supported_features","partial_features","review_source")},
            drafts=draft_stages, builder={"initial_rejections":data["card_build_rejections"],
              "correction_rejections":data["card_correction_rejections"],"built_card_ids":ev.get("built_card_ids",[]) if not identity else [ev["anchor"]]},
            validator=diagnostics, reviewed_or_gate={
                "point_status":adj["metrics"]["reviewer_status"],
                "point_incomplete_reason":adj["metrics"]["reviewer_incomplete_reason"],
                "target_adopted":handle in adj["metrics"]["gate_accepted_adopted_work_ids"],
                "target_card_reviews":[{"card_id":v["card_id"],"review":v.get("review",{}).get("status")} for v in
                    adj["review_card_results"] if identity and v["card_id"]==ev["anchor"]],
            }, archived_discovery={"version":hist["version"],"title":hist["title"],"authors":hist["authors"],"year":hist["year"],
              "receipt_sources":[q["receipt"] for q in pool["queries"] if q["page_key"] in hist["page_keys"]]},
            effective_limits_profile_sha256=sha((study/"luna-profile.json").read_bytes()),
            discovery_per_run=run["metrics"]["discovery_observed"],
            support_scope=SUPPORT_SCOPE[work],
            case_stage_file_sha256={name:sha((folder/name).read_bytes()) for name in
                                    ("task-request.json","tools.jsonl.gz","card-drafts.json","research-result.json",
                                     "validator.json","reviewer.json","adjudication.json")},
            model_reported_reasons=data["warnings"]))
    out = args.output
    out.mkdir(parents=True, exist_ok=True)
    with (out/"failure-chains.jsonl").open("w") as fh:
        for chain in chains:
            fh.write(json.dumps(chain, ensure_ascii=False, sort_keys=True) + "\n")
    totals = Counter((r["case_id"],r["work_id"],r["mechanism"]) for r in chains)
    with (out/"unique-mechanisms.csv").open("w") as fh:
        writer = csv.writer(fh)
        writer.writerow(("case_id","work_id","mechanism","event_count"))
        writer.writerows((*key,count) for key,count in sorted(totals.items()))
    fixture_dir = out/"replay-fixtures"
    fixture_dir.mkdir(exist_ok=True)
    fixtures = {
        "source_commit":PIN,
        "local_roots_relative_to_original_experiment_checkout":{
            "exact_model_io":"outputs/return-count-budget/raw/",
            "researcher_drafts_and_tool_receipts":str(STUDY/"raw"),
            "isolated_material_store":"outputs/return-count-stores/",
        },
        "snapshot_kind":"original_exact_archives_sha256_verified",
        "local_reproduction_requires":"unredacted files in a prior execution checkout",
        "public_trace_limit":"positive quote snippets, coordinates and hashes; cannot reconstruct model payload",
        "indexed_runs":[{
            "physical_run_id":pid,
            "terminal_call_id":ctx[0]["call_id"],
            "wire_request_sha256":ctx[0]["request_sha256"],
            "wire_archive_sha256":ctx[0]["archive_sha256"],
            "exact_sources_sha256":next(c["case_stage_file_sha256"] for c in chains if c["physical_run_id"]==pid),
        } for pid,ctx in sorted(contexts.items())],
    }
    (fixture_dir/"historical-links.json").write_text(json.dumps(fixtures, indent=2, ensure_ascii=False, sort_keys=True)+"\n")
    print("Events:", len(chains), Counter(r["mechanism"] for r in chains))


if __name__ == "__main__":
    main()
