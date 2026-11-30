"""Recompare P1 archived exact-edition receipts under two year mappings."""
import argparse
from dataclasses import replace
from hashlib import sha256
from pathlib import Path

from novelty_agent_framework.core.metadata_verification import compare_metadata
from novelty_agent_framework.ports.doi import DoiMetadataRecord
from novelty_agent_framework.ports.metadata import MetadataQuery, MetadataRetrievalResult, ProviderMetadataResult
from novelty_agent_framework.tools.metadata_retrieval import assemble_metadata_cards

from .evaluate import EXP, read, write


def rehydrate(observation, query):
    providers = []
    for raw in observation["providers"]:
        records = tuple(DoiMetadataRecord(**entry) for entry in raw["records"])
        providers.append(ProviderMetadataResult(
            raw["source_id"], query, raw["status"], raw["coverage"], records,
            http_status=raw.get("http_status"), error_type=raw.get("error_type")))
    return tuple(providers)


def changed_year(provider, query):
    if provider.source_id != "arxiv":
        return provider
    records = []
    for record in provider.records:
        if (record.arxiv_id, record.arxiv_version) == (query.arxiv_id, query.arxiv_version):
            history = dict(record.arxiv_version_history)
            record = replace(record, year=int(history[query.arxiv_version][:4]))
        records.append(record)
    return replace(provider, records=tuple(records))


def observations(integrity):
    for card_id, card in integrity["metadata_authenticity"].items():
        if card.get("final_result") != "rejected":
            continue
        output = []
        for source in card["sources"]:
            query = MetadataQuery(**source["query"])
            if query.arxiv_id is None or query.arxiv_version is None:
                continue
            observation = source["retrieval"]
            providers = rehydrate(observation, query)
            exact = next((r for p in providers if p.source_id == "arxiv" for r in p.records
                          if (r.arxiv_id, r.arxiv_version) == (query.arxiv_id, query.arxiv_version)), None)
            if exact is None:
                continue
            history = dict(exact.arxiv_version_history)
            adjusted = tuple(changed_year(provider, query) for provider in providers)
            baseline = MetadataRetrievalResult(query, providers, assemble_metadata_cards(providers), observation["status"])
            experiment = MetadataRetrievalResult(query, adjusted, assemble_metadata_cards(adjusted), observation["status"])
            prior_status, _, findings = compare_metadata(query, baseline)
            scoped_status, _, remaining = compare_metadata(query, experiment)
            if prior_status != source["status"]:
                raise ValueError("Rehydrated original metadata comparison did not reproduce the live decision")
            output.append({
                "evidence_ids": source["evidence_ids"], "work_id": query.arxiv_id,
                "cited_version": query.arxiv_version, "provider_http_status": next(
                    p.http_status for p in providers if p.source_id == "arxiv"),
                "query_year": query.year, "reported_candidate_year": exact.year,
                "first_public_date": history[1], "cited_version_date": history[query.arxiv_version],
                "original_status": prior_status, "edition_year_status": scoped_status,
                "original_mismatches": [list(f.fields) for f in findings if f.fields],
                "remaining_mismatches": [list(f.fields) for f in remaining if f.fields],
            })
        if output:
            yield {"card_id": card_id, "cited_sources": output,
                   "all_compared_sources_pass_edition_year": len(output) == len(card["sources"])
                   and all(s["edition_year_status"] == "passed" for s in output)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage_artifact", type=Path)
    parser.add_argument("--output", type=Path, default=EXP / "evaluation/p1-mf-metadata-diagnostic.json")
    args = parser.parse_args()
    source = read(args.stage_artifact)
    if not source or "evidence_integrity" not in source:
        raise ValueError("Expected the formal validate_evidence stage output")
    rows = list(observations(source["evidence_integrity"]))
    write(args.output, {"scope": "offline_recomparison_of_archived_p1_metadata", "run": "p1-mf-03",
                        "stage_output_sha256": sha256(args.stage_artifact.read_bytes()).hexdigest(),
                        "candidate_edit": "Reinterpret only the official exact arXiv edition record year as its own dated edition year.",
                        "model_or_network_requests": 0, "validator_production_configuration_changed": False,
                        "still_requires_correct_card_semantics_and_workflow_revalidation": True, "cards": rows})
    print(f"Reproduced {len(rows)} rejected cards. "
          f"{sum(row['all_compared_sources_pass_edition_year'] for row in rows)} pass the isolated year counterfactual.")


if __name__ == "__main__":
    main()
