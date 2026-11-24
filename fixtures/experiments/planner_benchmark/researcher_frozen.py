"""Frozen arXiv discovery and on-demand acquisition for the Researcher replay."""
from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.persistence import ReferenceStore
from novelty_agent_framework.schemas.references import (
    AccessStatus, Artifact, ArtifactRole, ContentExtent, ResearchBundle, StructuredSourceRetrievalRequest,
)
from novelty_agent_framework.schemas.research import TaskResearchRequest


WORKFLOW = ROOT / "outputs/planner_benchmark/workflow"
SOURCES = {
    "dev-01": WORKFLOW / "20261124T035128490497Z-dev-01/runs/0001/dev-01",
    "dev-02": WORKFLOW / "20261124T035102564616Z-dev-02/runs/0001/dev-02",
}
EXPERIMENT = ROOT / "outputs/planner_benchmark/researcher-ab"


def discovery(task_file: Path) -> ResearchBundle:
    task = json.loads(task_file.read_text(encoding="utf-8"))
    bundle, = [b for b in task["research_bundles"] if b["search_executions"]]
    result = ResearchBundle.model_validate(bundle)
    if (not result.source_records or any(r.source_id != "arxiv" for r in result.source_records)
            or any(a.role != ArtifactRole.ABSTRACT for a in result.artifacts)
            or result.evidence):
        raise ValueError(f"Expected an arXiv discovery bundle with abstracts only in {task_file}")
    return result


class FrozenRetrieval:
    source_id = "arxiv"

    def __init__(self, source: Path, request: TaskResearchRequest, reference_store: ReferenceStore):
        self.reference_store = reference_store
        self.request = request
        task = request.research_task
        path = Path(source) / "research-runs" / task.novelty_point_id / task.task_id / f"attempt-{task.attempt}.json"
        self.bundle = discovery(path)
        self.records = {r.source_record_id: r for r in self.bundle.source_records}
        self.manifest = reference_store.load_manifest(request.subject_paper_id)
        self.discovered = False

    def _check_task(self, request: StructuredSourceRetrievalRequest) -> None:
        if (request.subject_paper_id != self.request.subject_paper_id or request.source_id != self.source_id
                or request.run_id != self.request.run_id or request.research_task != self.request.research_task
                or request.search_plan != self.request.search_plan):
            raise ValueError("Frozen retrieval requested outside the bound task, run or search plan")

    async def ainvoke(self, request: StructuredSourceRetrievalRequest) -> ResearchBundle:
        self._check_task(request)
        observed = {e.parameters["strategy_id"] for e in self.bundle.search_executions}
        selected = request.selected_strategy_ids
        if selected is not None and observed != set(selected):
            raise ValueError("Frozen discovery requires the recorded route selection")
        self.discovered = True
        executions = [e.model_copy(update={"run_id": request.run_id}) for e in self.bundle.search_executions]
        return self.bundle.model_copy(deep=True, update={"search_executions": executions})

    async def acquire_full_texts(self, request: StructuredSourceRetrievalRequest, record_ids: list[str]) -> ResearchBundle:
        self._check_task(request)
        wanted = dict.fromkeys(record_ids)
        if not self.discovered or not wanted or wanted.keys() - self.records.keys():
            raise ValueError("Full-text acquisition requires candidates from this task's discovery")
        artifacts = [a for a in self.manifest.artifacts if a.source_record_id in wanted]
        ready = {a.source_record_id for a in artifacts if a.role == ArtifactRole.EXTRACTED_TEXT}
        selected = [self.records[r] for r in wanted]
        work_ids = {r.work_id for r in selected}
        return ResearchBundle(
            bundle_id="frozen_" + hashlib.sha256("|".join(wanted).encode()).hexdigest()[:24],
            producer=self.bundle.producer,
            works=[w for w in self.bundle.works if w.work_id in work_ids],
            source_records=[r.model_copy(update={"access_status": AccessStatus.FULL_TEXT_ACQUIRED})
                            if r.source_record_id in ready else r for r in selected],
            artifacts=artifacts,
            warnings=[f"Full text unavailable in the frozen corpus for {r}; abstract retained"
                      for r in wanted if r not in ready],
        )


def _prepare_subject(source, store, papers, corpus_root, frozen_at):
    original = ReferenceStore(output_root=source.parent)
    paper_id = source.name
    historical = original.load_manifest(paper_id)
    effective = json.loads((source.parent / "effective-config.json").read_text(encoding="utf-8"))
    max_chars = effective["researcher"]["tools"]["database_search"]["providers"]["arxiv"]["full_text_max_chars"]
    tasks, discovery_hashes = {}, {}
    records, works, abstracts = {}, {}, {}
    for path in sorted((source / "research-runs").glob("*/*/attempt-1.json")):
        data = discovery(path)
        point = path.parent.parent.name
        tasks[point] = [r.source_record_id for r in data.source_records]
        encoded = json.dumps(data.model_dump(mode="json"), sort_keys=True, separators=(",", ":")).encode()
        discovery_hashes[point] = hashlib.sha256(encoded).hexdigest()
        records.update((r.source_record_id, r) for r in data.source_records)
        works.update((w.work_id, w) for w in data.works)
        abstracts.update((a.artifact_id, a) for a in data.artifacts)
    if {r.source_record_id for r in records.values()} != {a.source_record_id for a in abstracts.values()}:
        raise ValueError("Every frozen candidate must have a verified historical abstract")

    for artifact in abstracts.values():
        _, _, raw = original.verify_artifact_file(paper_id, artifact.artifact_id)
        if hashlib.sha256(raw).hexdigest() != artifact.sha256:
            raise ValueError(f"Historical discovery and manifest disagree for {artifact.artifact_id}")
        store.write_document(paper_id, work_id=artifact.work_id, artifact_id=artifact.artifact_id,
                             extension="txt", content=raw.decode("utf-8"))
    artifacts = list(abstracts.values())
    available, truncated = [], []
    for record in records.values():
        arxiv_id = record.external_id.split("v")[0]
        paper = papers[arxiv_id]
        if paper["status"] == "unavailable":
            continue
        if paper["status"] != "available" or paper["version"] != arxiv_id + "v1":
            raise ValueError(f"Invalid frozen version or status for {arxiv_id}")
        path = (corpus_root / paper["text_path"]).resolve(strict=True)
        if not path.is_relative_to(corpus_root):
            raise ValueError(f"Corpus file outside the material snapshot for {arxiv_id}")
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != paper["text_sha256"] or not raw.strip():
            raise ValueError(f"Invalid corpus text for {arxiv_id}")
        whole = raw.decode("utf-8")
        exposed = whole[:max_chars]
        if len(whole) > max_chars:
            truncated.append(arxiv_id)
        readable = exposed.encode("utf-8")
        sha = hashlib.sha256(readable).hexdigest()
        key = "|".join([record.source_record_id, paper["version"], sha])
        aid = "art_" + hashlib.sha256(key.encode()).hexdigest()[:24]
        store.write_document(paper_id, work_id=record.work_id, artifact_id=aid,
                             extension="txt", content=exposed)
        artifacts.append(Artifact(
            artifact_id=aid, work_id=record.work_id, source_record_id=record.source_record_id,
            role=ArtifactRole.EXTRACTED_TEXT, media_type="text/plain",
            relative_path=f"documents/{record.work_id}/{aid}.txt", sha256=sha, byte_size=len(readable),
            version_label=paper["version"], acquired_at=frozen_at,
            content_extent=ContentExtent.PARTIAL if len(whole) > max_chars else ContentExtent.UNKNOWN,
            provenance={
                "source": "frozen_arxiv_v1", "source_url": paper["source_url"],
                "corpus_text_sha256": paper["text_sha256"], "corpus_text_chars": len(whole),
                "readable_chars": len(exposed),
            },
        ))
        available.append(arxiv_id)
    manifest = historical.model_copy(update={"works": list(works.values()), "source_records": list(records.values()),
        "artifacts": artifacts, "updated_at": frozen_at})
    manifest_path = store.persist_manifest(paper_id, manifest)
    for artifact in artifacts:
        store.verify_artifact_file(paper_id, artifact.artifact_id)
    return {"tasks": tasks, "discovery_sha256": discovery_hashes,
            "available": sorted(available), "truncated": sorted(truncated),
            "full_text_max_chars": max_chars,
            "candidates": sorted(r.external_id.split("v")[0] for r in records.values()),
            "manifest_sha256": hashlib.sha256(manifest_path.read_bytes()).hexdigest()}


def prepare_sources(corpus_manifest: Path, destination: Path = EXPERIMENT / "frozen-materials") -> Path:
    corpus_manifest = Path(corpus_manifest).resolve(strict=True)
    raw = corpus_manifest.read_bytes()
    corpus = json.loads(raw)
    papers = {p["arxiv_id"]: p for p in corpus["works"]}
    if len(papers) != len(corpus["works"]):
        raise ValueError("Duplicate arXiv ID in the frozen corpus")
    destination = Path(destination)
    if destination.exists():
        raise FileExistsError(f"Use a fresh material destination: {destination}")
    destination.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory(dir=destination.parent) as temporary:
        staging = Path(temporary) / "frozen-materials"
        store = ReferenceStore(output_root=staging)
        frozen_at = datetime.now(timezone.utc)
        subjects = {key: _prepare_subject(source, store, papers, corpus_manifest.parent, frozen_at)
                    for key, source in SOURCES.items()}
        if set(papers) != {key for s in subjects.values() for key in s["candidates"]}:
            raise ValueError("Corpus membership differs from the archived candidate lists")
        meta = {"corpus_sha256": hashlib.sha256(raw).hexdigest(), "subjects": subjects}
        (staging / "freeze.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        staging.rename(destination)
    return destination


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--corpus-manifest", type=Path, default=EXPERIMENT / "corpus/manifest.json")
    parser.add_argument("--destination", type=Path, default=EXPERIMENT / "frozen-materials")
    args = parser.parse_args()
    print(prepare_sources(args.corpus_manifest, args.destination))
