"""One archived P1 exact-edition metadata check, conditional on live coverage."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from datetime import UTC, datetime

from scripts.formal_revalidation.p1 import PRIVATE, PROFILE, ROOT, digest, read_json, relative, write_json
from scripts.formal_revalidation.p1_providers import count_provider_http, observe_provider_http
from novelty_agent_framework.config import load_application_config
from novelty_agent_framework.ports import MetadataQuery
from novelty_agent_framework.tools.metadata_retrieval import (
    DEFAULT_METADATA_SOURCE_IDS,
    build_metadata_retrieval_service,
)

ARCHIVE_COMMIT = "2b4800f5722bc79ecba32dff5c0c1a29a2077b2e"
ARCHIVE_PATH = "docs/experiments/evidence-loss-repair/identity-regressions/v1-validator.json"
CARD_ID = "card_271c54e8c1bec07e49ded249"
P1_EXPECTED_TERMINALS = ("0004", "0002")  # Latest registered MF recovery and primary MG.
TERMINALS = {"SUCCESS", "FAILED", "INTERRUPTED"}
DESTINATION = PRIVATE / "archived-exact-metadata"


def frozen_case():
    archive = subprocess.check_output(
        ["git", "show", f"{ARCHIVE_COMMIT}:{ARCHIVE_PATH}"], cwd=ROOT,
    )
    fixture = next(item for item in json.loads(archive)["fixtures"] if item["card_id"] == CARD_ID)
    editions = {
        (anchor["arxiv_id"], anchor["version"], anchor["date"]) for anchor in fixture["citation_proof"]
    }
    if len(editions) != 1:
        raise ValueError("Archived card must bind exactly one public arXiv edition")
    arxiv_id, version, material_date = editions.pop()
    if not fixture["observation"]["accepted"] or fixture["compared_editions"]["local"] != version:
        raise ValueError("Archived identity fixture is missing its accepted material binding")
    return {
        "archive_commit": ARCHIVE_COMMIT,
        "archive_path": ARCHIVE_PATH,
        "archive_sha256": hashlib.sha256(archive).hexdigest(),
        "archive_card_id": CARD_ID,
        "work_id": arxiv_id,
        "edition": int(version.removeprefix("v")),
        "expected_material_date": material_date,
    }


def natural_coverage():
    attempts = {}
    exact = {}
    for run in sorted((PRIVATE / "runs").glob("*/run.json")):
        attempts[run.parent.name] = read_json(run)["status"]
    for receipts in sorted((PRIVATE / "http").glob("p1-*.jsonl")):
        seen = count_provider_http(receipts, stage="validate_evidence")
        operation = seen.get("arxiv", {}).get("exact_edition_request")
        if operation:
            exact[receipts.stem] = dict(operation)
    missing = [number for number in P1_EXPECTED_TERMINALS if attempts.get(number) not in TERMINALS]
    return {"p1_attempts": attempts, "still_pending": missing, "natural_exact_edition_http": exact}


def check_once(case, coverage):
    workflow = load_application_config(profile_path=PROFILE, environ={}).project.workflow
    if not workflow.metadata_verification_enabled or workflow.metadata_sources is not None:
        raise ValueError("The P1 configuration must leave formal four-source metadata enabled")
    destination = DESTINATION
    destination.mkdir(parents=True, exist_ok=False)
    receipts = destination / "provider-http.jsonl"
    query = MetadataQuery(arxiv_id=case["work_id"], arxiv_version=case["edition"])
    with observe_provider_http(receipts), build_metadata_retrieval_service(workflow.metadata_sources) as service:
        configured = [provider.source_id for provider in service.providers]
        if configured != list(DEFAULT_METADATA_SOURCE_IDS):
            raise ValueError("The effective formal metadata registry no longer contains the default four sources")
        result = service.retrieve(query)
    providers = [
        {
            "source_id": item.source_id,
            "status": item.status,
            "http_status": item.http_status,
            "failure_code": item.failure_code.value if item.failure_code is not None else None,
            "record_count": len(item.records),
        }
        for item in result.providers
    ]
    bound = next(
        (
            record for provider in result.providers if provider.source_id == "arxiv"
            for record in provider.records
            if (record.arxiv_id, record.arxiv_version) == (query.arxiv_id, query.arxiv_version)
        ),
        None,
    )
    history = dict(bound.arxiv_version_history) if bound else {}
    receipt_counts = count_provider_http(receipts)
    exact_http_ok = receipt_counts.get("arxiv", {}).get("exact_edition_request", {}).get("200", 0) > 0
    edition_verified = bool(
        exact_http_ok and history.get(query.arxiv_version) == case["expected_material_date"]
        and bound is not None and bound.arxiv_history_sha256
    )
    payload = {
        "scope": "standalone_archived_case_metadata_check",
        "status": "verified_bound_edition" if edition_verified else "not_verified",
        "recorded_at_utc": datetime.now(UTC).isoformat(),
        "end_to_end_p1_coverage": False,
        "model_requests": 0,
        "historical_case": case,
        "natural_coverage": coverage,
        "formal_metadata_sources": configured,
        "registry_status": result.status,
        "provider_results": providers,
        "physical_http": receipt_counts,
        "edition_history": history,
        "arxiv_history_sha256": bound.arxiv_history_sha256 if bound else None,
        "private_receipts_path": relative(receipts),
        "private_receipts_sha256": digest(receipts),
    }
    write_json(destination / "result.json", payload)
    return payload


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--execute", action="store_true", help="Allow one real metadata check if P1 did not trigger it")
    args = parser.parse_args()
    case, coverage = frozen_case(), natural_coverage()
    summary = {"historical_case": case, "natural_coverage": coverage, "executed": False}
    if coverage["natural_exact_edition_http"]:
        summary["status"] = "skipped_naturally_triggered"
    elif coverage["still_pending"]:
        summary["status"] = "awaiting_live_p1_terminal"
    elif not args.execute:
        summary["status"] = "ready_for_single_metadata_check"
    else:
        summary = check_once(case, coverage)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
