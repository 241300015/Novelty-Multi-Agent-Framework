"""Verify and open the exact terminal Researcher inputs, with only one R1 change."""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import dataclass
import gzip
import hashlib
import json
from pathlib import Path
import re
import subprocess


BASELINE = "470da7c40117eaaa17e020bfbd9619af1c29b834"
HISTORY = Path("docs/experiments/retrieval-return-count")
CURRENT = Path("docs/experiments/evidence-loss-repair")
ROOT = Path(__file__).resolve().parents[2]
START = "\nFixed SearchPlan (context only; execution is Harness-owned):\n"
END = "\n\nRequired finish schema:\n"
HARNESS_OBSERVATION = "Harness observation:\n"
HARNESS_MENU = "Current Harness choices (only these option_id values are valid):\n"
FIELDS = ("level", "description", "verify_on_read")
SCENES = {
    "sketch": ("sketch-dbh", "FB4", 4, "sketch-dbh-FB4-a16a64c18bda-r1",
               "f97810aae857464ca566e4fbd962fbdd"),
    "vit": ("dev-01", "A", 8, "dev-01-A-28f070224ac2-r2",
            "e4f6f764327e46be9be4c6432614f482"),
    "dsgnn": ("dsgnn", "A", 4, "dsgnn-A-f05325318566-r2",
              "4146b668e62f43f6bf7dbc42c0f84d08"),
}
SKETCH_EQUAL_INPUT_CALL = "dc7f59455269475ea6d609f066dbe990"


def sha(blob):
    if isinstance(blob, str):
        blob = blob.encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


def wire(data):
    """Same byte encoding used to construct the HTTP Request in backend/env/model_client.py."""
    return json.dumps(data, ensure_ascii=False).encode("utf-8")


def read(path):
    return json.loads(path.read_bytes())


def read_jsonl(path):
    return [json.loads(line) for line in path.read_bytes().splitlines() if line]


def baseline_file(relative_path):
    # Source inputs stay pinned even if a local archive checkout becomes dirty.
    return subprocess.check_output(
        ["git", "show", f"{BASELINE}:{relative_path.as_posix()}"], cwd=ROOT,
    )


def original_projection(plan):
    return {
        "concepts": [
            {"terms": item["terms"], "role": item["role"], "alias": item["alias"]}
            for item in plan["concepts"]
        ],
        "strategies": [{"expression": item["expression"]} for item in plan["strategies"]],
    }


def project_with_routes(projected, plan):
    """Add only preexisting route semantics, leaving other projection keys untouched."""
    if hasattr(plan, "model_dump"):
        plan = plan.model_dump(mode="json")
    if projected != original_projection(plan):
        raise ValueError("Captured baseline projection does not reproduce from its frozen plan")
    routes = []
    for before, bound in zip(projected["strategies"], plan["strategies"], strict=True):
        routes.append({**before, **{key: bound[key] for key in FIELDS}})
    return {**projected, "strategies": routes}


def project_r1(plan):
    """Use the already-frozen terminal intervention throughout a conditional full task."""
    if hasattr(plan, "model_dump"):
        plan = plan.model_dump(mode="json")
    return project_with_routes(original_projection(plan), plan)


def partition_plan(content):
    before, marker, tail = content.partition(START)
    payload, end, after = tail.partition(END)
    if marker != START or end != END or content.count(START) != 1 or content.count(END) != 1:
        raise ValueError("Expected exactly one archived plan and finish-schema boundary")
    return before + marker, json.loads(payload), end + after


def add_routes(payload, task_request):
    result = deepcopy(payload)
    message = result["messages"][1]
    if message["role"] != "user":
        raise ValueError("The archived task message must be a user message")
    before, original, after = partition_plan(message["content"])
    enriched = project_with_routes(original, task_request["search_plan"])
    message["content"] = before + wire(enriched).decode("utf-8") + after
    # Reversing the only change must restore the complete request byte for byte.
    for strategy in enriched["strategies"]:
        for key in FIELDS:
            strategy.pop(key)
    restored = deepcopy(result)
    restored["messages"][1]["content"] = before + wire(enriched).decode("utf-8") + after
    if wire(restored) != wire(payload):
        raise ValueError("R1 changed bytes outside the three route fields")
    return result


@dataclass(frozen=True)
class Snapshot:
    historical_run_id: str
    source_store: Path
    task_request: dict
    reads: list[dict]
    manifest: dict
    variants: dict

    def payload(self, arm):
        return deepcopy(self.variants[arm])


def archive_payload(prior, call, kind):
    archive = call[f"{kind}_archive"]
    p = Path("outputs/return-count-budget") / archive["path"]
    expected = Path("outputs/return-count-budget/raw") / f'{call["call_id"]}.{kind}.json.gz'
    if p != expected:
        raise ValueError("Unexpected archive path for the pinned call")
    blob = gzip.decompress((prior / p).read_bytes())
    if sha(blob) != archive["uncompressed_sha256"]:
        raise ValueError(f"Private gzip archive hash mismatch: {call['call_id']} {kind}")
    payload = json.loads(blob)
    if kind == "request" and (
        sha(wire(payload)) != call["request_hash"] or len(wire(payload)) != call["request_bytes"]
    ):
        raise ValueError("Exact historical HTTP body could not be reconstructed")
    return payload


def observations(messages):
    return [
        json.loads(m["content"][len(HARNESS_OBSERVATION):])
        for m in messages
        if m.get("role") == "user" and m.get("content", "").startswith(HARNESS_OBSERVATION)
    ]


def verify_reads(reads, trace, sources, materials, pool, ordered, cutoff):
    observed = [o["read_result"] for o in trace if "read_result" in o]
    discoveries = [o for o in trace if "results" in o]
    expected_works = {pool["works"][ident]["work_id"]: ident for ident in ordered}
    if len(discoveries) != 1 or [r["work_id"] for r in discoveries[0]["results"]] != list(expected_works):
        raise ValueError("Archived model-visible discovery differs from the selected K prefix")
    records = {r["source_record_id"]: r for r in sources["source_records"]}
    artifacts = {r["artifact_id"]: r for r in sources["artifacts"]}
    compared = []
    for visible, read_result in zip(observed, reads, strict=True):
        if any(read_result[key] != value for key, value in visible.items()):
            raise ValueError("Model-visible text or read coordinates diverge from the Reader result")
        if read_result["role"] != "abstract":
            raise ValueError("Expected the preregistered snapshot with abstract reads only")
        ident = expected_works[read_result["work_id"]]
        material = materials[ident]
        artifact = artifacts[read_result["artifact_id"]]
        record = records[artifact["source_record_id"]]
        full_text = record["abstract"]
        start, end = read_result["char_start"], read_result["char_end"]
        if (
            record["work_id"] != read_result["work_id"]
            or record["external_id"] != ident + "v1"
            or artifact["work_id"] != record["work_id"]
            or not 0 <= start < end <= len(full_text)
            or read_result["text"] != full_text[start:end]
            or sha(full_text) != artifact["sha256"] or read_result["sha256"] != artifact["sha256"]
            or artifact["byte_size"] != len(full_text.encode("utf-8"))
            or SHA_MARKER.search(full_text) or material["abstract"] != full_text
            or not material.get("abstract_date") or material["abstract_date"] > cutoff
            or material["version"] != "v1"
        ):
            raise ValueError(f"Could not bind the candidate to the historical v1 abstract: {ident}")
        compared.append({
            "arxiv_id": ident, "version": "v1", "material_date": material["abstract_date"],
            "reference_role": "abstract", "work_id": record["work_id"],
            "read_id": read_result["read_id"], "artifact_id": artifact["artifact_id"],
            "artifact_sha256": artifact["sha256"], "text_slice_sha256": sha(read_result["text"]),
            "metadata_receipt_sha256": material["metadata_sha256"],
            "char_start": start, "char_end": end,
        })
    if sorted(r["arxiv_id"] for r in compared) != sorted(ordered):
        raise ValueError("Historical read set does not match the frozen candidate prefix")
    return compared


SHA_MARKER = re.compile(r'(?:"_omitted"\s*:|\[source-span\s)', re.I)


def load_snapshots(prior: Path):
    """Resolve the preregistered private snapshots and validate them against the public index."""
    prior = prior.resolve()
    cells = [json.loads(line) for line in baseline_file(HISTORY / "cells.jsonl").splitlines()]
    calls = {c["call_id"]: c for c in map(json.loads, baseline_file(HISTORY / "calls.jsonl").splitlines())}
    pools = json.loads(baseline_file(HISTORY / "freeze/pools.json"))
    materials = json.loads(baseline_file(HISTORY / "materials/index.json"))["works"]
    original_budget = json.loads(baseline_file(HISTORY / "budget_protocol.json"))
    baseline_limits = original_budget["ceilings"]
    snapshots = {}
    for label, (case, strategy, k, historical_run, call_id) in SCENES.items():
        cell, = (c for c in cells if c["physical_run_id"] == historical_run and c["requested_K"] == k)
        call = calls[call_id]
        pool = pools[case][strategy]
        if (
            call["physical_run_id"] != historical_run or call["phase"] != "researcher"
            or call["status"] != "response_received" or not call["transport_invoked"]
            or cell["selected_ids"] != pool["ranked"][:k]
        ):
            raise ValueError(f"Unexpected call or candidate view: {label}")
        p = archive_payload(prior, call, "request")
        response = archive_payload(prior, call, "response")
        original_outcome = json.loads(response["choices"][0]["message"]["content"])
        if not isinstance(original_outcome.get("cards"), list) or SHA_MARKER.search(wire(p).decode("utf-8")):
            raise ValueError("Snapshot is not an exact terminal response with an unredacted request")
        params = {key: value for key, value in p.items() if key != "messages"}
        if params != dict(model="gpt-6-luna", temperature=0.3, service_tier="default",
                          reasoning_effort="none", max_completion_tokens=4096):
            raise ValueError("Terminal request must use the original tool-free Luna settings")
        final_menu = p["messages"][-1]["content"]
        if not final_menu.startswith(HARNESS_MENU + "{}\n"):
            raise ValueError("The cassette contains live Harness choices")
        raw_dir = HISTORY / "raw" / historical_run
        request_file = prior / raw_dir / "task-request.json"
        result_file = prior / raw_dir / "research-result.json"
        request = read(request_file)
        if request["search_plan"] != pool["plan"] or request["novelty_point"] != pool["novelty_point"]:
            raise ValueError("Private task request is not the historical frozen Planner input")
        read_results = read(result_file)["read_results"]
        state = Path("outputs/return-count-stores") / historical_run
        store = state / request["subject_paper_id"] / "references/list.json"
        read_audit = verify_reads(read_results, observations(p["messages"]), read(prior / store),
                                  materials, pool, cell["selected_ids"], pool["last_day"])
        protected = add_routes(p, request)
        manifest = {
            "historical_physical_run_id": historical_run, "historical_final_call_id": call_id,
            "snapshot_status": "exact_private_archive", "historical_response_archive": call["response_archive"],
            "historical_request_archive": call["request_archive"],
            "historical_charge_reference": {
                key: call[key] for key in ("input_tokens", "output_tokens", "reserved_charge", "usage_estimated_charge",
                                           "cached_input_tokens", "cache_write_input_tokens", "reasoning_tokens")
            },
            "R0_wire_sha256": call["request_hash"], "R1_wire_sha256": sha(wire(protected)),
            "wire_bytes": {"R0": len(wire(p)), "R1": len(wire(protected))},
            "wire_model_settings": params, "final_menu_sha256": sha(final_menu), "tool_choices": [],
            "terminal_budget_state": "archived exhausted menu; no additional reading or search",
            "prior_effective_researcher_limits": {k: v for k, v in baseline_limits.items() if k.startswith("researcher_")},
            "message_count": len(p["messages"]), "case_id": case, "strategy": strategy,
            "candidate_k": k, "selected_arxiv_ids": cell["selected_ids"], "last_day": pool["last_day"],
            "source_files": {
                raw_dir.joinpath("task-request.json").as_posix(): sha(request_file.read_bytes()),
                raw_dir.joinpath("research-result.json").as_posix(): sha(result_file.read_bytes()),
                store.as_posix(): sha((prior / store).read_bytes()),
            },
            "verified_original_reads": read_audit,
            "historical_final_draft_cards": len(original_outcome["cards"]),
        }
        if label == "sketch":
            peer_call = calls[SKETCH_EQUAL_INPUT_CALL]
            peer = archive_payload(prior, peer_call, "request")
            peer_reply = archive_payload(prior, peer_call, "response")
            peer_cards = json.loads(peer_reply["choices"][0]["message"]["content"])["cards"]
            if wire(peer) != wire(p) or peer_cards == original_outcome["cards"]:
                raise ValueError("Sketch equivalent historical final requests were not confirmed")
            manifest["equal_wire_historical_peer"] = {
                "physical_run_id": peer_call["physical_run_id"],
                "call_id": SKETCH_EQUAL_INPUT_CALL, "wire_sha256": peer_call["request_hash"],
                "historical_final_draft_cards": len(peer_cards),
            }
        snapshots[label] = Snapshot(historical_run, prior / state, request, read_results,
                                   manifest, {"R0": p, "R1": protected})
    return snapshots


def verify_boundary_examples(snapshots, rubric):
    snap = snapshots["dsgnn"]
    visible_text = {r["read_id"]: r["text"] for r in snap.reads}
    references = {r["arxiv_id"]: r for r in snap.manifest["verified_original_reads"]}
    labels = rubric["scene_checks"]["dsgnn"]["all_terminal_abstracts_reviewed"]
    if labels.keys() != references.keys():
        raise ValueError("Every observed DSGNN abstract requires independent screening")
    for ident, label in labels.items():
        start, end = label["locator"]
        actual = visible_text[references[ident]["read_id"]]
        if not 0 <= start < end <= len(actual) or sha(actual[start:end]) != label["passage_sha256"]:
            raise ValueError(f"Boundary evidence does not match the exact Reader range: {ident}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prior", type=Path, default=ROOT.parent / "retrieval-return-count")
    parser.add_argument("--manifest", type=Path, default=ROOT / CURRENT / "replay-manifest.json")
    args = parser.parse_args()
    snapshots = load_snapshots(args.prior)
    rubric_file = ROOT / CURRENT / "replay-rubric.json"
    verify_boundary_examples(snapshots, read(rubric_file))
    record = {
        "archive_commit": BASELINE, "phase": "terminal_replay", "provenance": "original private capture",
        "placement": "/messages/1/content, only the fixed SearchPlan JSON block",
        "R1_only_new_fields_per_strategy": list(FIELDS),
        "R1_mutation_reversal_restores_original_wire_bytes": True,
        "evaluation_rubric_sha256": sha(rubric_file.read_bytes()),
        "forbidden_model_inputs": ["evaluation labels", "target evidence quotations", "redacted source placeholders"],
        "logical_budget": {"initial_requests": 12, "format_only_repairs": 12, "quote_corrections": 12, "max_dispatch": 36},
        "scenes": {k: v.manifest for k, v in snapshots.items()},
    }
    rendered = json.dumps(record, ensure_ascii=False, indent=2) + "\n"
    if args.manifest.exists() and args.manifest.read_text(encoding="utf-8") != rendered:
        raise ValueError("Archived replay manifest differs from current exact inputs")
    args.manifest.write_text(rendered, encoding="utf-8", newline="\n")
    print("3 exact terminal snapshots verified; Sketch historical peer wire bytes identical")


if __name__ == "__main__":
    main()
