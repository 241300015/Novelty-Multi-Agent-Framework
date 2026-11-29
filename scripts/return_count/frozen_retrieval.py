"""Inject a strictly bounded prefix at DatabaseSearchTool's provider boundary."""
from __future__ import annotations

from datetime import datetime

from novelty_agent_framework.material_store import MaterialStore
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas.materials import MaterialScope
from novelty_agent_framework.schemas.references import (
    AccessStatus, ResearchBundle, SearchExecution, SearchResultRef,
)
from novelty_agent_framework.tools.database_search.structured_retrieval import StructuredRetrievalAdapter

from .materials import register_body


class FrozenRetrieval:
    source_id = "arxiv"
    material_provider = True  # card_full_text expects registered original files

    def __init__(self, scope, pool, ids, materials, store):
        ids = list(ids)
        if len(set(ids)) != len(ids) or pool["ranked"][:len(ids)] != ids:
            raise ValueError("Run is not a unique frozen prefix")
        self.scope = scope
        self.reference_store = store
        self.material_store = MaterialStore(store)
        self.material_scope = MaterialScope(subject_paper_id=scope.subject_paper_id,
                                            namespace="research_reference")
        self.discovered = False
        self.works = {}
        self.records = {}
        self.by_record = {}
        self.materials = {key: materials[key] for key in ids}
        self.body_ids = set()
        self.warnings = []
        queries = pool["queries"]
        if not queries:
            raise ValueError("Historical receipts are required even for a zero-hit discovery")
        adapter = StructuredRetrievalAdapter()
        for ident in ids:
            material = self.materials[ident]
            archive = pool["works"][ident]
            if material["id"] != ident:
                raise ValueError(f"wrong material identity for {ident}")
            date = material.get("abstract_date")
            eligible = bool(material.get("metadata_status") == "available" and date and date <= pool["last_day"])
            if eligible and material["version"] != "v1":
                raise ValueError("Experimental material contract requires a verified first version")
            if not eligible:
                self.warnings.append(f"Historical abstract unavailable for arXiv {ident}; retained at original rank")
            if eligible and material.get("body_status") == "available":
                if not material.get("body_date") or material["body_date"] > pool["last_day"]:
                    raise ValueError("Original document cannot be opened outside cutoff")
                self.body_ids.add(ident)
            hit = SearchHit(document_id=ident, external_id=ident + ("v1" if eligible else ""),
                title=material["title"] if eligible else archive["title"],
                authors=tuple(material["authors"] if eligible else archive["authors"]),
                year=int(date[:4]) if eligible else archive["year"],
                abstract=material.get("abstract") or "" if eligible else "",
                url=material["abstract_url"] if eligible else archive["landing_url"],
                full_text_url=material.get("version_url") if ident in self.body_ids else None,
                raw_metadata={"version":material.get("version") if eligible else None,
                              "abstract_date":date if eligible else None})
            work, record, _ = adapter.adapt_hit(hit, self.source_id, datetime.fromisoformat(queries[0]["started"]))
            if work.work_id != archive["work_id"]:
                raise ValueError("Frozen ranking and formal work identity differ")
            self.works[ident] = work
            self.records[ident] = record
            self.by_record[record.source_record_id] = ident
        self.executions = []
        routes = {s.level:s.strategy_id for s in scope.search_plan.strategies}
        for q in queries:
            if q["status"] not in {"hits","zero"} or q["http_status"] != 200 or bool(q["hits"]) != (q["status"]=="hits"):
                raise ValueError("Cannot replay a provider error as successful discovery")
            refs = [SearchResultRef(source_record_id=self.records[i].source_record_id, rank=n)
                    for n,i in enumerate(q["hits"],1) if i in self.records]
            self.executions.append(SearchExecution(
                execution_id=adapter.stable_id("exe",q["page_key"],str(q["order"])),
                run_id=scope.run_id, tool_name="structured_source_retrieval", source_id=self.source_id,
                query=q["query"], parameters={"level":q["level"],"strategy_id":routes[q["level"]],
                    "params":q["params"],"page_key":q["page_key"],"receipt_sha256":q["receipt"]["sha256"],
                    "historical_status":q["status"],"source_hit_count":len(q["hits"])},
                status="succeeded", started_at=q["started"], completed_at=q["finished"], results=refs))
        self.bundle = ResearchBundle(bundle_id=adapter.stable_id("bnd", scope.subject_paper_id,
                *self.by_record), producer="frozen:arxiv", works=list(self.works.values()),
                source_records=list(self.records.values()), search_executions=self.executions,
                warnings=self.warnings)

    def check_scope(self, request):
        if (request.source_id != self.source_id or request.run_id != self.scope.run_id or
                request.subject_paper_id != self.scope.subject_paper_id or request.search_plan != self.scope.search_plan
                or request.research_task != self.scope.research_task or request.novelty_point != self.scope.novelty_point):
            raise ValueError("Frozen discovery cannot be invoked outside its bound task")

    async def ainvoke(self, request):
        self.check_scope(request)
        if not self.discovered:
            self.reference_store.merge_manifest(request.subject_paper_id, works=self.bundle.works,
                                                source_records=self.bundle.source_records)
            self.discovered = True
        return self.bundle.model_copy(deep=True)

    async def acquire_full_texts(self, request, record_ids):
        self.check_scope(request)
        if not self.discovered or not record_ids or set(record_ids) - self.by_record.keys():
            raise ValueError("Only this run's discovered source records may be opened")
        works, records, artifacts, warnings = [], [], [], []
        for record_id in dict.fromkeys(record_ids):
            ident = self.by_record[record_id]
            record = self.records[ident]
            works.append(self.works[ident])
            raw = None
            if ident in self.body_ids:
                raw = register_body(self.material_store, self.material_scope, record.work_id, record_id,
                                    record.external_id, self.materials[ident])
            if raw is None:
                warnings.append(f"Historical full text unavailable for arXiv {ident}")
            else:
                artifact = self.material_store.raw_catalog_artifact(raw.ref, record_id)
                artifacts.append(artifact)
                record = record.model_copy(update={"access_status":AccessStatus.FULL_TEXT_ACQUIRED})
            records.append(record)
        self.reference_store.merge_manifest(request.subject_paper_id, works=works, source_records=records,
                                            artifacts=artifacts)
        return ResearchBundle(bundle_id=StructuredRetrievalAdapter.stable_id("bnd","body",*record_ids),
                              producer="frozen:arxiv", works=works, source_records=records,
                              artifacts=artifacts, warnings=warnings)
