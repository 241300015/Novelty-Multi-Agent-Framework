"""Run production Validator, point/card Reviewer, and review provenance gate on one frozen view."""
from dataclasses import dataclass, replace
from datetime import date
from pathlib import Path
import re

from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.core.review_pools import review_disposition
from novelty_agent_framework.persistence import ReferenceNamespace, ReferenceStore, _atomic_write_json, paper_workspace
from novelty_agent_framework.report_inputs import INDEX_NAME, begin_report_inputs, write_report_artifact
from novelty_agent_framework.ports import DoiMetadataRecord, ProviderMetadataResult
from novelty_agent_framework.tools.metadata_retrieval import MetadataRetrievalService
from .budget import phase


@dataclass(frozen=True)
class PaperKey:
    """These three nodes only use paper_id for local persistence."""
    paper_id: str


class FrozenVersionMetadata:
    """Check local v1 Works against independent search-result receipts for the permitted works."""
    source_id = "frozen_arxiv_search"
    coverage = "archived_arxiv_search_pages_selected_works_identity_only"

    def __init__(self, materials, pool):
        self.records = []
        self.unavailable = {}
        receipts = {q["page_key"]: q for q in pool["queries"]}
        for ident, row in materials.items():
            if ident != row["id"] or ident not in pool["works"]:
                raise ValueError("Selected metadata key and arXiv ID disagree")
            if row["metadata_status"] != "available":
                # The discovery fallback already uses the archived search response in this case.
                # Its own metadata cannot independently corroborate that fallback.
                self.unavailable[ident] = row["metadata_status"]
                continue
            archive = pool["works"][ident]
            hits = [receipts[key] for key in dict.fromkeys(archive["page_keys"])]
            if (not hits or any(q["http_status"] != 200 or ident not in q["hits"]
                                or not re.fullmatch(r"[a-f0-9]{64}", q["html_sha256"]) for q in hits)):
                raise ValueError("Missing independently archived search response")
            self.records.append(DoiMetadataRecord(
                source_id=self.source_id, record_kind="bibliographic", doi=None,
                title=archive["title"], authors=tuple(archive["authors"]), year=archive["year"],
                url=archive["landing_url"],
                raw_metadata={"arxiv_id": ident, "displayed_version": archive["version"],
                              "observations": [{"url": q["url"], "body_sha256": q["html_sha256"],
                                                "archived_receipt": q["receipt"]}
                                               for q in hits]},
            ))

    def retrieve(self, query):
        def normalized(value):
            return " ".join((value or "").casefold().split())
        records = tuple(record for record in self.records if
                        (query.title and normalized(query.title) == normalized(record.title))
                        or (query.doi and record.doi and normalized(query.doi) == normalized(record.doi)))
        if records:
            return ProviderMetadataResult(self.source_id, query, "found", self.coverage, records=records)
        if self.unavailable:
            return ProviderMetadataResult(self.source_id, query, "error", self.coverage,
                error_type="FrozenMetadataUnavailable", attempts=({"unavailable": dict(self.unavailable)},))
        return ProviderMetadataResult(self.source_id, query, "not_found", self.coverage)


def _check_scope(workflow, paper_id, output_root, materials):
    root = Path(output_root).resolve()
    store = workflow.reference_store
    if store.output_root.resolve() != root or Path(workflow.output_root).resolve() != root:
        raise ValueError("Validator/Reviewer storage is outside this run")
    reader = workflow.services.reviewer.tools.get("reader").reader
    if reader.reference_store.output_root.resolve() != root:
        raise ValueError("Reviewer Reader uses a different output root")
    subject = ReferenceStore(root, namespace=ReferenceNamespace.SUBJECT_REFERENCE).load_manifest(paper_id)
    if subject.works or subject.artifacts:
        raise ValueError("Unexpected subject-reference materials in isolated Reviewer store")
    manifest = store.load_manifest(paper_id)
    works = {}
    for work in manifest.works:
        ids = {re.sub(r"v\d+$", "", ident.value) for ident in work.identifiers if ident.namespace == "arxiv"}
        if len(ids) != 1 or not ids.issubset(materials):
            raise ValueError(f"Work outside the frozen view: {work.work_id}")
        works[work.work_id] = ids.pop()
    if any(a.work_id not in works for a in manifest.artifacts):
        raise ValueError("Unbound readable artifact in isolated Reviewer store")
    return works


def _json_models(objects):
    return [item.model_dump(mode="json") for item in objects]


async def adjudicate(workflow, request, result, output_root, summary_date, materials, raw_dir, *, pool):
    """Invoke exact graph nodes, including two-stage review, durable checkpoints and Gate A."""
    if date.fromisoformat(summary_date).isoformat() != summary_date:
        raise ValueError("summary_input_date must be a frozen ISO date")
    reviewer = workflow.services.reviewer
    reviewer.config = replace(reviewer.config, summary_input_date=summary_date)
    work_scope = _check_scope(workflow, request.subject_paper_id, output_root, materials)
    workspace = paper_workspace(request.subject_paper_id, output_root=output_root)
    if not (workspace / INDEX_NAME).exists():
        begin_report_inputs(workspace, request.subject_paper_id, request.run_id)
    write_report_artifact(workspace, workspace / "novelty-points.json",
                          {"novelty_points": _json_models([request.novelty_point])}, run_id=request.run_id)
    raw_dir = Path(raw_dir)
    raw_dir.mkdir(parents=True, exist_ok=True)
    service = MetadataRetrievalService([FrozenVersionMetadata(materials, pool)])
    validator = DefaultEvidenceValidator(workflow.validator.config, metadata_retrieval=service,
                                         metadata_query_limit=workflow.validator.metadata_query_limit)
    state = dict(paper=PaperKey(request.subject_paper_id), run_id=request.run_id, rounds=1,
                 novelty_points=[request.novelty_point], all_research_tasks=[request.research_task],
                 search_plans=[request.search_plan], raw_evidence=result.evidence,
                 raw_evidence_cards=result.evidence_cards, task_research_results=[result])
    token = workflow._run_validator.set(validator)
    try:
        with phase("validator"):
            validated = await workflow._record_stage("validate_evidence", workflow._validate_evidence)(state)
    finally:
        workflow._run_validator.reset(token)
        service.close()
    _atomic_write_json(raw_dir / "validator.json", validated["evidence_integrity"])
    state.update(validated)
    run_summary = reviewer.summarize_with_checkpoint

    async def scoped_summary(*args, **kwargs):
        with phase("reviewer_summary"):
            return await run_summary(*args, **kwargs)

    reviewer.summarize_with_checkpoint = scoped_summary
    try:
        with phase("reviewer_card"):
            reviewed = await workflow._record_stage("review_evidence", workflow._review_evidence)(state)
    finally:
        reviewer.summarize_with_checkpoint = run_summary
    before = reviewed["novelty_reviews"]
    rows = reviewed["review_card_results"] or []
    _atomic_write_json(raw_dir / "reviewer.json", {
        "review_card_results": rows, "point_reviews_before_gate": _json_models(before),
        "summary_attempts": reviewed["review_summary_attempts"],
    })
    state.update(reviewed)
    gated = await workflow._record_stage(
        "validate_synthesis_input", workflow._validate_synthesis_input)(state)
    after = gated["novelty_reviews"]
    if len(before) != 1 or len(after) != 1:
        raise ValueError("Expected exactly one point judgment")
    accepted = validated["validator_accepted_cards"]
    evidence = {item.evidence_id: item for item in result.evidence}

    def works_for(cards):
        return sorted({evidence[eid].work_id for card in accepted if card.card_id in cards
                       for eid in card.evidence_ids})

    # Pending pools retain candidates; only an explicit summary selection is adoption.
    pre = review_disposition(before[0], accepted)
    post = after[0].report_disposition
    adopted = pre.candidate_card_ids if pre.selection_status == "complete" else []
    final = (post.candidate_card_ids if post and post.selection_status == "complete"
             and post.gate_status == "passed" else [])
    observations = [obs for row in rows for obs in (row.get("review") or {}).get("reader_observations", [])]
    # The point result can contain a copy of the card-level Reader ledger.
    card_read_ids = {obs["read_id"] for obs in observations}
    observations.extend(obs.model_dump(mode="json") for obs in before[0].reader_observations
                        if obs.read_id not in card_read_ids)
    if any(obs["work_id"] not in work_scope for obs in observations):
        raise ValueError("Reviewer read outside the frozen prefix")
    positive_reads = [obs for obs in observations if obs["char_end"] > obs["char_start"]]
    return {
        "validator": validated["evidence_integrity"], "validator_accepted_cards": _json_models(accepted),
        "review_card_results": rows, "point_reviews_before_gate": _json_models(before),
        "point_reviews": _json_models(after), "summary_attempts": reviewed["review_summary_attempts"],
        "gate": gated["synthesis_integrity"],
        "issues": [issue for stage in (validated, reviewed, gated) for issue in _json_models(stage["issues"])],
        "validator_failure_events": _json_models(validated["failure_events"]),
        "metadata_coverage": FrozenVersionMetadata.coverage,
        "metrics": {
            "built_cards": len(result.evidence_cards), "validator_accepted_cards": len(accepted),
            "reviewer_adoption_status": pre.selection_status, "reviewer_adopted_cards": len(adopted),
            "reviewer_adopted_card_ids": adopted, "reviewer_adopted_work_ids": works_for(adopted),
            "gate_accepted_adopted_card_ids": final, "gate_accepted_adopted_work_ids": works_for(final),
            "reviewer_read_work_ids": sorted({obs["work_id"] for obs in positive_reads}),
            "reviewer_read_segments": len(positive_reads),
            "reviewer_read_chars": sum(obs["char_end"] - obs["char_start"] for obs in positive_reads),
            "reviewer_status": after[0].status.value, "reviewer_incomplete_reason": after[0].incomplete_reason,
            "summary_input_date": summary_date,
        },
    }