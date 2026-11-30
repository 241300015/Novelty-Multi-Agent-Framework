"""Replay all historically identity-blocked cards through the current offline Validator."""

from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import urllib.request

import httpx

from novelty_agent_framework.agents import DefaultEvidenceValidator
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService

from .evaluate import EXP, historical_data, write
from .frozen_archive import archived_support, inputs, metadata_proof
from .historical_distdgl import deny_network, load_event, validate

EXPECTED = Counter({
    ("sketch-dbh", "2203.10983", "adapter_no_candidate"): 4,
    ("dsgnn", "2010.05337", "metadata_comparison_year"): 1,
    ("dev-01", "1905.02793", "metadata_comparison_authors"): 2,
})


def inspect_event(event, root):
    case, ident = event["case_id"], event["work_id"]
    strategies = {cell.removeprefix(f"{case}-").split("-", 1)[0] for cell in event["nominal_cell_ids"]}
    if len(strategies) != 1:
        raise ValueError("Historical physical run mixes nominal strategies")
    strategy = strategies.pop()
    pools, materials = inputs()
    pool = pools[case][strategy]
    prefix = event["allowed_works"]
    if ident not in prefix or prefix != pool["ranked"][:len(prefix)]:
        raise ValueError("Identity event is outside its frozen archive prefix")
    proof = next(row for row in metadata_proof(case, strategy, len(prefix)) if row["arxiv_id"] == ident)
    provider = archived_support()["identity"].FrozenArxivIdentityMetadata(
        {work: materials[work] for work in prefix}, pool)
    request, previous, store = load_event(event, root / event["physical_run_id"])
    historic_card_id = event["validator"]["card_id"]
    card = next(row for row in previous.evidence_cards if row.card_id == historic_card_id)
    handle = pool["works"][ident]["work_id"]
    evidence = [row for row in previous.evidence if row.evidence_id in card.evidence_ids]
    if len(evidence) != len(card.evidence_ids) or any(row.work_id != handle for row in evidence):
        raise ValueError("Historical card no longer binds to the archived Work")
    service = MetadataRetrievalService([provider])
    try:
        now = validate(DefaultEvidenceValidator(metadata_retrieval=service), store, request, [card], evidence)
    finally:
        service.close()
    row = now.integrity["metadata_authenticity"][historic_card_id]
    return {
        "case_id": case, "strategy": strategy, "arxiv_id": ident,
        "physical_run_id": event["physical_run_id"], "nominal_cell_ids": event["nominal_cell_ids"],
        "cutoff": event["cutoff"], "historical_mechanism": event["mechanism"],
        "historical_validator_codes": event["validator"]["codes"],
        "validator_accepted": bool(now.accepted), "card_id": historic_card_id,
        "evidence_count": len(evidence), "historical_stage_sha256": event["case_stage_file_sha256"],
        "historical_abstract_date": event["material_abstract_date"],
        "historical_evidence_ids": list(card.evidence_ids),
        "verified_version_receipt_sha256": proof["version_receipt_sha256"],
        "version_decisions": [source["arxiv_identity"] for source in row["sources"] if source.get("arxiv_identity")],
        "current_metadata_status": row.get("status"),
        "current_validator_codes": sorted({f.code.value for f in now.failure_events}),
    }


def main():
    events = [event for event in historical_data("failure-chains.jsonl", diagnosis=True, lines=True)
              if event["classification"] == "built_identity_block"]
    observed = Counter((event["case_id"], event["work_id"], event["mechanism"]) for event in events)
    if observed != EXPECTED:
        raise ValueError("The seven historical identity exclusions differ from the frozen register")
    with TemporaryDirectory() as tmp, patch.object(httpx.Client, "send", deny_network), \
            patch.object(httpx.AsyncClient, "send", deny_network), patch.object(urllib.request, "urlopen", deny_network):
        rows = [inspect_event(event, Path(tmp)) for event in events]
    for row in rows:
        if row["validator_accepted"] and (
                not row["version_decisions"] or any(
                    item["arxiv_id"] != row["arxiv_id"] or item["material_version"] != 1
                    or item["material_version_date"] != row["historical_abstract_date"]
                    or item["material_version_date"] > row["cutoff"]
                    for item in row["version_decisions"])):
            raise ValueError("An accepted card did not preserve historical version and cutoff")
    result = {"scope": "historical_validator_counterfactual", "events": len(rows),
              "unique_case_work_pairs": len(EXPECTED),
              "accepted": sum(row["validator_accepted"] for row in rows),
              "live_provider_requests": 0, "model_requests": 0, "reviewer_runs": 0,
              "conditions": "Revalidate the exact historical cards and evidence with current Validator and frozen arXiv version receipts.",
              "rows": rows}
    write(EXP / "evaluation/historical-identity-offline.json", result)
    print(f"{result['accepted']}/{len(rows)} historical identity exclusions passed current offline Validator.")


if __name__ == "__main__":
    main()
