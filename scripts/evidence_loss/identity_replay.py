"""Replay the seven archived identity events through the actual V0 and V1 Validators."""

from __future__ import annotations

import argparse
from collections import Counter
from dataclasses import replace
from hashlib import sha256
import json
import os
from pathlib import Path
import shutil
import socket
import subprocess
import sys
import tempfile

from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import TaskResearchRequest, TaskResearchResult
from novelty_agent_framework.tools.evidence_card_builder import normalize_quote_whitespace
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from scripts.return_count.adjudicate import FrozenVersionMetadata

ROOT = Path(__file__).resolve().parents[2]
PREVIOUS = ROOT.parent / "retrieval-return-count"
HISTORY = "470da7c40117eaaa17e020bfbd9619af1c29b834"
DATA = Path("docs/experiments/retrieval-return-count")
DEST = ROOT / "docs/experiments/evidence-loss-repair/identity-regressions"


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def read(path):
    return json.loads(path.read_bytes())


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def _forbid_network(*args, **kwargs):
    raise AssertionError("The offline identity replay cannot access a network")


def _proof(evidence, reads, manifest, materials, aliases, last_day, store, paper_id):
    """Reassert the experiment's bound read, exact version and allowed-work conditions."""
    allowed = aliases.get(evidence.work_id)
    require(allowed in materials, "work is outside the frozen K prefix")
    material = materials[allowed]
    locator = evidence.locator
    require(locator is not None, "missing citation locator")
    provenance = evidence.provenance
    visible = reads.get(provenance.get("read_id"))
    require(visible is not None, "unknown read receipt")
    require((visible.work_id, visible.artifact_id) == (evidence.work_id, evidence.artifact_id),
            "read receipt belongs to a different work or artifact")
    start, end = locator.char_start, locator.char_end
    require(start is not None and end is not None and visible.char_start <= start < end <= visible.char_end,
            "quote extends outside actual read")
    actual = visible.text[start - visible.char_start:end - visible.char_start]
    require(normalize_quote_whitespace(actual) == normalize_quote_whitespace(evidence.quote),
            "quote is not the original text from the read receipt")
    artifact, _path, content = store.verify_artifact_file(paper_id, evidence.artifact_id)
    require(visible.sha256 == artifact.sha256 == sha256(content).hexdigest(), "artifact hash changed")
    require(content.decode("utf-8")[visible.char_start:visible.char_end] == visible.text,
            "retained read text differs from persisted artifact")
    record = next(r for r in manifest.source_records if r.source_record_id == artifact.source_record_id)
    require(record.work_id == evidence.work_id and record.external_id == allowed + "v1",
            "citation does not bind to the dated source version")
    if visible.role == "abstract":
        date = material.get("abstract_date")
        version_ok = record.raw_metadata.get("version") == "v1" and material["metadata_status"] == "available"
    else:
        date = material.get("body_date")
        version_ok = artifact.version_label == "v1" and material["body_status"] == "available"
    require(version_ok and date and date <= last_day, "citation has no eligible pre-cutoff version")
    return dict(arxiv_id=allowed, date=date, version="v1", read_id=visible.read_id, artifact=artifact.artifact_id,
                artifact_sha256=artifact.sha256, read_start=visible.char_start, read_end=visible.char_end,
                quote_start=start, quote_end=end, quote_sha256=sha256(evidence.quote.encode()).hexdigest(),
                material_sha256=material["metadata_sha256"] if visible.role == "abstract" else material["sha256"])


def verify_allowed_reads(cards, evidence, read_results, pool, scoped_materials, store, paper_id):
    """Specifically check actual read receipts before a frozen terminal or task revalidation."""
    aliases = {row["work_id"]: arxiv_id for arxiv_id, row in pool["works"].items()}
    reads = {item.read_id: item for item in read_results}
    by_id = {item.evidence_id: item for item in evidence}
    require(len(reads) == len(read_results) and len(by_id) == len(evidence), "ambiguous archived read/evidence ID")
    manifest = store.load_manifest(paper_id)
    checks = []
    for card in cards:
        require(bool(card.evidence_ids), "card lacks read evidence")
        for eid in card.evidence_ids:
            require(eid in by_id, "unknown evidence ID")
            checks.append(_proof(by_id[eid], reads, manifest, scoped_materials, aliases,
                                 pool["last_day"], store, paper_id))
    return checks


def _validate(provider, request, cards, evidence, store):
    with MetadataRetrievalService([provider]) as service:
        validator = DefaultEvidenceValidator(metadata_retrieval=service)
        return validator.validate(cards, tasks=[request.research_task], evidence=evidence,
                                  novelty_points=[request.novelty_point],
                                  paper_id=request.subject_paper_id, reference_store=store)


def _summarize(result, card):
    details = result.integrity["metadata_authenticity"][card.card_id]
    source_checks = []
    for source in details["sources"]:
        providers = source.get("retrieval", {}).get("providers", [])
        receipts = []
        for provider in providers:
            for record in provider["records"]:
                if record.get("arxiv_history_sha256"):
                    receipts.append({
                        "version_history": record["arxiv_version_history"],
                        "history_url": record["arxiv_history_url"],
                        "history_sha256": record["arxiv_history_sha256"],
                        "search_observations": record["raw_metadata"]["observations"],
                    })
        source_checks.append({
            "evidence_ids": source["evidence_ids"], "query_status": source["query_status"],
            "provider_status": [provider["status"] for provider in providers],
            "fields": [dict(finding) for finding in source.get("findings", [])],
            "stable_id": source.get("query", {}).get("arxiv_id"),
            "local_version": source.get("query", {}).get("arxiv_version"),
            "version_comparison": source.get("arxiv_identity"), "version_receipts": receipts,
        })
    return {"accepted": card.card_id in result.integrity["accepted_card_ids"],
            "status": details["status"], "source_checks": source_checks,
            "failure_codes": sorted({event.code.value for event in result.failure_events})}


def _report_negative_cases(inputs, provider, store, request, card, evidence, result):
    """Mutate one boundary at a time around a proven historical card."""

    pool, material = inputs["pool"], inputs["materials"]
    original = next(item for item in evidence if item.evidence_id == card.evidence_ids[0])
    fixture = []
    ident = inputs["arxiv_id"]

    class AlteredMetadata:
        source_id = provider.source_id

        def __init__(self, mutate):
            self.mutate = mutate

        def retrieve(self, query):
            response = provider.retrieve(query)
            if response.status == "found":
                return replace(response, records=tuple(self.mutate(record, query) for record in response.records))
            return response

    def try_provider(label, change):
        out = _validate(AlteredMetadata(change), request, [card], evidence, store)
        require(not out.accepted, f"invalid identity accepted: {label}")
        fixture.append(dict(case=label, layer="formal_validator", outcome=_summarize(out, card)))

    try_provider("similar_title_different_arxiv_id",
                 lambda row, query: replace(row, arxiv_id="1905.09999", title=query.title))
    try_provider("same_id_does_not_mean_same_version_fields",
                 lambda row, query: replace(row, arxiv_version=query.arxiv_version, title=query.title,
                                            authors=("Unexpected Author",), url=f"https://arxiv.org/abs/{ident}v1"))
    try_provider("missing_version_chain",
                 lambda row, query: replace(row, arxiv_version_history=()))
    try_provider("untrusted_history_source",
                 lambda row, query: replace(row, arxiv_history_url=f"https://invalid.example/abs/{ident}v1"))
    try_provider("unverifiable_version_receipt",
                 lambda row, query: replace(row, arxiv_history_sha256=None))

    # The structured card contract declares no arXiv identifier field. Test the model's
    # text surface plus a genuine binding: it cannot replace the source-owned identity.
    forged = card.model_copy(update={"main_contribution": "arXiv:1905.09999 " + card.main_contribution})
    outcome = _validate(provider, request, [forged], evidence, store)
    audit = _summarize(outcome, forged)
    require(all(s["stable_id"] == ident for s in audit["source_checks"]), "model text forged query identity")
    fixture.append(dict(case="model_supplied_id_cannot_override_bound_work", layer="stable_query",
                        outcome=audit))

    fake_quote = original.model_copy(update={"quote": original.quote + " [fabricated]"})
    changed = [fake_quote if e == original else e for e in evidence]
    blocked = _validate(provider, request, [card], changed, store)
    require(blocked.integrity["provenance_rejected_card_ids"] == [card.card_id], "false quote survived formal gate")
    fixture.append(dict(case="false_quote_with_correct_identity", layer="formal_validator",
                        outcome=_summarize(blocked, card)))

    def verify_fails(label, supplied_evidence=evidence, scoped=material, current_store=store):
        try:
            verify_allowed_reads([card], supplied_evidence, result.read_results, pool, scoped,
                                 current_store, request.subject_paper_id)
        except (RuntimeError, ValueError) as exc:
            fixture.append(dict(case=label, layer="read_and_date_replay_guard", outcome=type(exc).__name__))
        else:
            raise RuntimeError(f"invalid provenance accepted: {label}")

    visible = next(r for r in result.read_results if r.read_id == original.provenance["read_id"])
    beyond = original.model_copy(update={"locator": original.locator.model_copy(
        update={"char_start": visible.char_end, "char_end": visible.char_end + 1})})
    verify_fails("quote_beyond_actual_read", [beyond if e == original else e for e in evidence])
    verify_fails("work_outside_K", scoped={k:v for k,v in material.items() if k != ident})
    future = dict(material[ident], body_date="2099-01-01", abstract_date="2099-01-01")
    verify_fails("post_cutoff_version", scoped={**material, ident:future})

    with tempfile.TemporaryDirectory(prefix="novelty-evidence-loss-negative-") as td:
        clone = ReferenceStore(td)
        shutil.copytree(store.output_root / request.subject_paper_id,
                        Path(td) / request.subject_paper_id)
        paper_id = request.subject_paper_id
        manifest_path = Path(td) / paper_id / "references/list.json"
        saved = manifest_path.read_bytes()
        manifest = read(manifest_path)
        artifact = next(a for a in manifest["artifacts"] if a["artifact_id"] == original.artifact_id)
        record = next(r for r in manifest["source_records"] if r["source_record_id"] == artifact["source_record_id"])
        record["external_id"] = "1905.09999v1"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        mismatch = _validate(provider, request, [card], evidence, clone)
        require(not mismatch.accepted and any(ev.code.value == "validator.metadata.local_conflict"
                    for ev in mismatch.failure_events), "contradictory local Work and source record passed")
        fixture.append(dict(case="local_work_and_source_record_disagree", layer="formal_validator",
                            outcome=_summarize(mismatch, card)))
        manifest_path.write_bytes(saved)

        manifest = read(manifest_path)
        for row in manifest["source_records"]:
            if row["work_id"] == original.work_id:
                row["landing_url"] = f"https://untrusted.example/abs/{ident}v1"
        manifest_path.write_text(json.dumps(manifest, ensure_ascii=False), encoding="utf-8")
        forged_id = card.model_copy(update={"main_contribution": f"arXiv:{ident}v1 " + card.main_contribution})
        no_binding = _validate(provider, request, [forged_id], evidence, clone)
        observed = _summarize(no_binding, forged_id)
        require(not no_binding.accepted and all(s["stable_id"] is None for s in observed["source_checks"]),
                "an untrusted source and model text conferred version proof")
        fixture.append(dict(case="matching_model_id_without_trusted_source", layer="formal_validator",
                            outcome=observed))
        manifest_path.write_bytes(saved)

        _, file_path, original_bytes = clone.verify_artifact_file(paper_id, original.artifact_id)
        file_path.write_bytes(original_bytes + b"!")
        verify_fails("original_artifact_hash_mismatch", current_store=clone)
    return fixture


def actual_replay(mode, previous):
    socket.getaddrinfo = _forbid_network
    socket.create_connection = _forbid_network
    if mode == "v1":
        from scripts.evidence_loss.identity_frozen import FrozenArxivIdentityMetadata
        provider_class = FrozenArxivIdentityMetadata
    else:
        provider_class = FrozenVersionMetadata
    old = previous / DATA
    active = {}
    for cell in rows(old / "cells.jsonl"):
        key = cell["physical_run_id"]
        core = {k:v for k,v in cell.items() if k not in ("requested_K", "nominal_cell_id")}
        if key in active:
            require(active[key][0] == core, "ambiguous physical input")
            active[key][1].append(cell["nominal_cell_id"])
        else:
            active[key] = core, [cell["nominal_cell_id"]]
    events = [item for item in rows(old / "evaluation/rejection-audit.jsonl")
              if item["physical_run_id"] in active and item["confirmed_technical_false_exclusion"]]
    require(len(events) == 7 and sorted(Counter(r["work_id"] for r in events).values()) == [1, 2, 4],
            "selected history must have seven final identity events and three works")
    pools = read(old / "freeze/pools.json")
    base_materials = read(old / "materials/index.json")["works"]
    changed_materials = read(old / "amendment/corrected-materials.json")["works"]
    results = []
    negatives = []
    historical_runs = {row["physical_run_id"]:row for row in rows(old / "runs.jsonl")}
    for event in events:
        run, ident = event["physical_run_id"], event["work_id"]
        cell, nominal_ids = active[run]
        pool = pools[cell["case_id"]][cell["strategy"]]
        exact = previous / "outputs/return-count-stores" / run
        raw = old / "raw" / run
        sources = ("task-request.json", "research-result.json", "validator.json")
        require(exact.is_dir() and all((raw / name).is_file() for name in sources),
                f"missing original local inputs for {run}; redacted files are unsuitable")
        request = TaskResearchRequest.model_validate(read(raw / sources[0]))
        result = TaskResearchResult.model_validate(read(raw / sources[1]))
        reviewed = read(raw / sources[2])
        store = ReferenceStore(exact)
        work = pool["works"][ident]["work_id"]
        by_id = {e.evidence_id: e for e in result.evidence}
        cards = [c for c in result.evidence_cards
                 if set(by_id[eid].work_id for eid in c.evidence_ids) == {work}]
        require(len(cards) == 1, "cannot resolve the exact original card")
        card = cards[0]
        require(card.card_id in reviewed["rejected_card_ids"], "archive did not reject selected card")
        material = dict(base_materials)
        if cell.get("amendment") == "byline-v2":
            material.update(changed_materials)
        selected = {i:material[i] for i in cell["selected_ids"]}
        evidence = [by_id[eid] for eid in card.evidence_ids]
        proof = verify_allowed_reads(cards, evidence, result.read_results, pool, selected, store,
                                     request.subject_paper_id)
        provider = provider_class(selected, pool)
        outcome = _validate(provider, request, cards, evidence, store)
        summary = _summarize(outcome, card)
        legacy_expected = "validator.metadata.no_match" if ident == "2203.10983" else "validator.metadata.identity_mismatch"
        if mode == "v0":
            require(not summary["accepted"] and legacy_expected in summary["failure_codes"],
                    f"V0 failed to reproduce the exact historical rejection for {run}")
            old_checks = reviewed["metadata_authenticity"][card.card_id]["sources"]
            require([x["provider_status"] for x in summary["source_checks"]] ==
                    [[p["status"] for p in y["retrieval"]["providers"]] for y in old_checks],
                    "V0 failed to reproduce the archived candidate-retrieval status")
            require(json.loads(json.dumps([x["fields"] for x in summary["source_checks"]])) ==
                    [y["findings"] for y in old_checks], "V0 comparator findings differ from archive")
        else:
            require(summary["accepted"], f"Verified cross-version identity failed for {run}: {summary}")
            if not negatives and ident == "1905.02793":
                negatives = _report_negative_cases(dict(pool=pool, materials=selected, arxiv_id=ident),
                                                   provider, store, request, card, evidence, result)
        results.append(dict(case_id=event["case_id"], work_id=ident, physical_run_id=run,
                            nominal_ids=nominal_ids, historical_outcome=historical_runs[run]["status"],
                            downstream_repeat=cell["downstream_repeat"], card_id=card.card_id,
                            selected_K_prefix=cell["selected_ids"], search_cutoff=pool["last_day"],
                            exact_original_files={name:digest(raw / name) for name in sources},
                            reference_manifest_sha256=digest(exact / request.subject_paper_id / "references/list.json"),
                            citation_proof=proof, observation=summary,
                            compared_editions={"local":selected[ident]["version"],
                                               "external":pool["works"][ident]["version"],
                                               "local_authors_n":len(selected[ident]["authors"]),
                                               "external_authors_n":len(pool["works"][ident]["authors"]),
                                               "local_year":int(selected[ident]["abstract_date"][:4]),
                                               "external_display_year":pool["works"][ident]["year"],
                                               "external_search_page_keys":pool["works"][ident]["page_keys"]},
                            reviewer_replayed=False))
    return dict(mode=mode, prior_git_commit=HISTORY, fixtures=results, negative_fixtures=negatives,
                model_calls=0, network_requests=0)


def run_both(previous):
    version = subprocess.check_output(["git", "-C", str(previous), "rev-parse", "HEAD"], text=True).strip()
    require(version == HISTORY, "V0 must resolve to the pinned original checkout")
    outputs = []
    for mode, checkout in (("v0", previous), ("v1", ROOT)):
        environ = {**os.environ, "PYTHONPATH":os.pathsep.join([str(checkout), str(checkout / "backend/src")])}
        issued = subprocess.check_output([sys.executable, str(Path(__file__).resolve()),
                                          "--previous", str(previous), "--mode", mode],
                                         cwd=checkout, env=environ)
        outputs.append(json.loads(issued))
    old, new = outputs
    for first, second in zip(old["fixtures"], new["fixtures"], strict=True):
        require({k:v for k,v in first.items() if k!="observation"} ==
                {k:v for k,v in second.items() if k!="observation"},
                "V0 and V1 inputs were not identical")
    DEST.mkdir(parents=True, exist_ok=True)
    for output in outputs:
        path = DEST / (output["mode"] + "-validator.json")
        path.write_text(json.dumps(output, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return {"same_exact_inputs": len(old["fixtures"]), "v0_accepted": 0, "v1_accepted": len(new["fixtures"]),
            "negative_checks": len(new["negative_fixtures"]), "reviewer_replayed": False}


def preflight_all_frozen_records():
    from novelty_agent_framework.ports import MetadataQuery
    from scripts.evidence_loss.identity_frozen import FrozenArxivIdentityMetadata

    source = ROOT / DATA
    pools = read(source / "freeze/pools.json")
    materials = read(source / "materials/index.json")["works"]
    tested, counts = [], Counter()
    for case, strategies in pools.items():
        for strategy, pool in strategies.items():
            provider = FrozenArxivIdentityMetadata({i: materials[i] for i in pool["ranked"]}, pool)
            for ident in pool["ranked"]:
                response = provider.retrieve(MetadataQuery(arxiv_id=ident, arxiv_version=1,
                                                           title=materials[ident]["title"]))
                require(response.status == "found" and len(response.records) == 1,
                        "frozen record failed authenticated version retrieval")
                record = response.records[0]
                observations = record.raw_metadata["observations"]
                counts.update(o["display_date_relation"] for o in observations)
                tested.append(dict(case=case, strategy=strategy, arxiv_id=ident,
                    version=record.arxiv_version, version_history=record.arxiv_version_history,
                    version_receipt_sha256=record.arxiv_history_sha256,
                    observations=[{k:o[k] for k in ("search_display_date", "edition_utc_time",
                                                   "display_date_relation", "body_sha256")}
                                  for o in observations]))
    return dict(checked=len(tested), unique_works=len({r["arxiv_id"] for r in tested}),
                search_observations_by_date_relation=dict(counts), data=tested,
                model_calls=0, network_requests=0)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous", type=Path, default=PREVIOUS,
                        help="checkout of the exact prior study with its private raw stores")
    parser.add_argument("--mode", choices=("both", "v0", "v1"), default="both")
    parser.add_argument("--preflight", action="store_true", help="also verify every frozen candidate receipt")
    args = parser.parse_args()
    payload = run_both(args.previous.resolve()) if args.mode == "both" else actual_replay(args.mode, args.previous.resolve())
    if args.preflight:
        socket.getaddrinfo = _forbid_network
        socket.create_connection = _forbid_network
        preflight = preflight_all_frozen_records()
        (DEST / "candidate-receipt-preflight.json").write_text(
            json.dumps(preflight, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        payload["preflight"] = {k: value for k, value in preflight.items() if k != "data"}
    print(json.dumps(payload, ensure_ascii=False, default=str))
