"""Offline DistDGL counterfactual using historical Reader and metadata receipts."""
import asyncio
import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
from unittest.mock import patch

import httpx

from backend.env import ModelResponse
from novelty_agent_framework.agents import DefaultEvidenceValidator
from novelty_agent_framework.core.research_card_harness import ResearchCardHarness
from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas import TaskResearchRequest, TaskResearchResult
from novelty_agent_framework.tools.evidence_card_builder import EvidenceCardBuilder
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService

from .evaluate import EXP, RETURN, WORKTREES, historical_data, write
from .frozen_archive import archived_support, digest, inputs

WORK = "2010.05337"
CASE = "dsgnn"
STRATEGY = "FB4"
STORE = WORKTREES / "retrieval-return-count/outputs/return-count-stores"


def deny_network(*args, **kwargs):
    raise AssertionError("Offline historical check attempted a network request")


class ArchivedSpanFixture:
    calls = 0

    async def acomplete(self, messages, *, options):
        self.calls += 1
        menu = json.loads(messages[1].content)["quotation_options"]
        choices = [key for key, row in menu.items()
                   if "DistDGL follows a synchronous training approach" in row["text"]
                   and row["role"] == "abstract"]
        if len(choices) != 1:
            raise ValueError("Expected exactly one historical abstract span")
        return ModelResponse(content=json.dumps({
            "card": {
                "main_contribution": "DistDGL uses synchronous distributed training.",
                "overlaps": ["Synchronous worker updates are a partial comparison target."], "differences": [],
                "possible_baseline": False, "relevance": 0.5, "confidence": 0.7,
                "quote_selections": [{"option_id": choices[0], "confidence": 0.9,
                                      "interpretation": "The abstract explicitly states the synchronous training mode."}],
            }, "no_evidence_reason": None,
        }))


def load_event(event, destination):
    pid = event["physical_run_id"]
    raw = RETURN / "raw" / pid
    for name, expected in event["case_stage_file_sha256"].items():
        if digest((raw / name).read_bytes()) != expected:
            raise ValueError(f"Historical file no longer matches its pinned receipt: {name}")
    request = TaskResearchRequest.model_validate_json((raw / "task-request.json").read_bytes())
    result = TaskResearchResult.model_validate_json((raw / "research-result.json").read_bytes())
    copytree(STORE / pid, destination)
    return request, result, ReferenceStore(destination)


def validate(validator, store, request, cards, evidence):
    return validator.validate(cards, tasks=[request.research_task], evidence=evidence,
                              novelty_points=[request.novelty_point], paper_id=request.subject_paper_id,
                              reference_store=store)


async def main():
    events = {e["classification"]: e for e in historical_data("failure-chains.jsonl", diagnosis=True, lines=True)
              if e["case_id"] == CASE and e["work_id"] == WORK}
    pools, materials = inputs()
    pool = pools[CASE][STRATEGY]
    handle = pool["works"][WORK]["work_id"]
    provider = archived_support()["identity"].FrozenArxivIdentityMetadata(
        {w: materials[w] for w in pool["ranked"]}, pool)
    service = MetadataRetrievalService([provider])
    validator = DefaultEvidenceValidator(metadata_retrieval=service)
    identity_error = events["built_identity_block"]
    quote_error = events["drafted_builder_rejected"]
    with TemporaryDirectory() as tmp, patch.object(httpx.Client, "send", deny_network),             patch.object(httpx.AsyncClient, "send", deny_network):
        request, result, store = load_event(identity_error, Path(tmp) / "identity")
        subset = [e for e in result.evidence if e.work_id == handle]
        eids = {e.evidence_id for e in subset}
        old_cards = [c for c in result.evidence_cards if c.evidence_ids and set(c.evidence_ids) <= eids]
        now = validate(validator, store, request, old_cards, subset)
        accepted = [c.card_id for c in now.accepted]
        if len(accepted) != 1:
            raise ValueError("Historical identity block did not replay as one accepted card")
        source = now.integrity["metadata_authenticity"][accepted[0]]["sources"][0]
        version = source["arxiv_identity"]
        if version["arxiv_id"] != WORK or version["material_version"] != 1 or version["external_version"] != 3:
            raise ValueError("A newer version replaced the historical v1 material")

        request, result, store = load_event(quote_error, Path(tmp) / "quote")
        reads = [read for read in result.read_results if read.work_id == handle]
        manual = ArchivedSpanFixture()
        harness = ResearchCardHarness(manual, EvidenceCardBuilder(store), system_prompt="Offline literal-span fixture.")
        built = await harness.run(request, reads, search_executions=result.search_executions)
        if built.failures or len(built.built.evidence) != 1 or manual.calls != 1:
            raise ValueError("Exact archived quote did not compile")
        validated = validate(validator, store, request, built.built.evidence_cards, built.built.evidence)
        evidence = built.built.evidence[0]
        quote = evidence.quote
        read = next(r for r in reads if r.read_id == evidence.provenance["read_id"])
        start, end = evidence.locator.char_start, evidence.locator.char_end
        if not validated.accepted or quote != read.text[start-read.char_start:end-read.char_start]:
            raise ValueError("The real Validator did not accept the exact span from the archived read")
        item = {
            "schema_version": 1, "scope": "offline_historical_counterfactual",
            "new_model_calls": 0, "live_provider_requests": 0, "reviewer_executed": False,
            "work_id": WORK, "cutoff": quote_error["cutoff"], "fixture_selection_count": manual.calls,
            "identity": {"old_physical_run_id": identity_error["physical_run_id"],
                         "old_disposition": identity_error["classification"], "accepted_card_ids": accepted,
                         "metadata_version_decision": version,
                         "verification_year_preserved": int(version["material_version_date"][:4])},
            "quote": {"old_physical_run_id": quote_error["physical_run_id"],
                      "old_disposition": quote_error["classification"], "read_id": read.read_id,
                      "artifact_id": read.artifact_id, "artifact_sha256": read.sha256,
                      "char_start": start, "char_end": end, "quote_sha256": digest(quote.encode()),
                      "exact_program_selected": True, "validator_accepted": True},
            "interpretation_limit": "A scripted fixture selected a known eligible span. No current model preference, Reviewer adoption, or repeated-run recovery was observed by this check.",
        }
    service.close()
    write(EXP / "evaluation/distdgl-offline.json", item)
    print("DistDGL archived v1 identity and an exact historical quotation passed deterministic offline validation.")


if __name__ == "__main__":
    asyncio.run(main())
