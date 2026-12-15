"""Materialize the S17 teaching example through production stores and gates, offline."""
import argparse
import json
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

import flow
import academic
from novelty_agent_framework import persistence as db
from novelty_agent_framework.agents.evidence_validator import DefaultEvidenceValidator
from novelty_agent_framework.core.integrity_gates import (
    validate_report_integrity, validate_review_integrity,
)
from novelty_agent_framework.core.recovery_planning import INITIAL_PLANNING, validate_supplement_tasks
from novelty_agent_framework.core.review_pools import pool_payloads
from novelty_agent_framework.core.report_binding import assemble_report_from_draft
from novelty_agent_framework.report_inputs import ReportInputVersionError, load_verified_report_inputs
from novelty_agent_framework.schemas import (
    Artifact, Evidence, EvidenceCard, EvidenceLocator, NoveltyBrief, NoveltyPoint,
    NoveltyPointReview, ReportNarrativeDraft, PaperInput, ResearchTask, SearchPlan, SourceRecord,
    TaskResearchResult, Work,
)
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.renderer import render_report


def materialize(data, paper, store):
    rules = academic.verify(data)
    checks = {row["card"]: row["quote_checks"] for row in rules["cards"]}
    now = datetime.now(timezone.utc)
    texts = {r["arxiv_id"]: r["abstract"] for r in data["reading"].values()}
    snapshot = flow.load("snapshot.json")["candidates"]
    works, records, artifacts, cards, evidence = [], [], [], [], []
    for uid, candidate in data["candidates"].items():
        key = uid.replace(".", "-")
        wid, sid = "arxiv-" + key, "v315-" + key
        url = "https://arxiv.org/abs/" + uid
        identifiers = [dict(namespace="arxiv", value=uid), dict(namespace="url", value=url)]
        works.append(Work(work_id=wid, work_type="article", title=candidate["title"],
                          identifiers=identifiers, canonical_source_record_id=sid))
        records.append(SourceRecord(
            work_id=wid, source_record_id=sid, source_id="arxiv-v315", source_kind="local",
            external_id=uid, title=candidate["title"], abstract=texts.get(uid),
            landing_url=url, identifiers=identifiers, observed_at=now, access_status="metadata_only",
            raw_metadata={"v1": candidate["v1"], "origins": candidate["origins"]},
        ))
    for cid, item in data["reading"].items():
        uid = item["arxiv_id"]
        key = uid.replace(".", "-")
        wid, sid, aid = "arxiv-" + key, "v315-" + key, "abstract-" + key
        text = texts[uid]
        path = store.write_document(paper.paper_id, work_id=wid, artifact_id=aid,
                                    extension="txt", content=text)
        artifacts.append(Artifact(
            artifact_id=aid, work_id=wid, source_record_id=sid, role="abstract",
            media_type="text/plain", content_extent="partial", acquired_at=now,
            relative_path=f"documents/{wid}/{path.name}", sha256=flow.digest(text),
            byte_size=len(text.encode()), language="en", version_label="v315",
        ))
        raw = data["cards"][cid]
        src, = raw["sources"]
        # E3 needs both the graph definition and the following generation procedure.
        pos, bound = snapshot[uid]["span"]
        flow.check(text[pos:bound] == src["quote"], "changed quote " + cid)
        start = text.rfind(". ", 0, pos) + 2 if ". " in text[:pos] else 0
        stop = text.find(". ", bound)
        if uid == "2110.05020":
            flow.check(stop >= 0 and text.startswith("MELONS adopts", stop + 2), "E3 procedure")
            stop = text.find(". ", stop + 2)
        end = len(text) if stop < 0 else stop + 1
        quote = text[start:end]
        flow.check(all(term in quote for term in checks[cid]), "incomplete quote " + cid)
        ev = Evidence(
            evidence_id="ev-" + cid, work_id=wid, artifact_id=aid, quote=quote,
            novelty_point_id=item["novelty_point_id"], task_id=item["task_id"],
            locator=EvidenceLocator(char_start=start, char_end=end),
            interpretation=raw["main_contribution"], confidence=raw["confidence"],
            provenance=dict(source_record_id=sid, artifact_namespace=db.ArtifactNamespace.RESEARCH_REFERENCE.value),
        )
        evidence.append(ev)
        cards.append(EvidenceCard.model_validate({
            **raw, "evidence_ids": [ev.evidence_id],
            "cited_by_paper": True if uid in rules["cited"] else None,
            "sources": [{**src, "quote": quote, "location": f"artifact {aid} chars:{start}-{end}"}],
        }))
    store.merge_manifest(paper.paper_id, works=works, source_records=records, artifacts=artifacts)
    return cards, evidence


def make_reviews(data, cards, evidence):
    by_id = {c.card_id: c for c in cards}
    ledger = {e.evidence_id: e for e in evidence}
    for j in data["judgments"]:
        relevant = []
        for cid in j["core"]:
            card = by_id[cid]
            ev = ledger[card.evidence_ids[0]]
            relevant.append(dict(work_id=ev.work_id, card_ids=[cid], evidence_ids=card.evidence_ids,
                                 relevance_reason=card.overlaps[0] + card.differences[0]))
        yield NoveltyPointReview(
            novelty_point_id=j["novelty_point_id"], status=j["review_status"],
            verdict=j["verdict"], incomplete_reason=j["incomplete_reason"],
            highly_relevant_works=relevant,
        )


def check_rejections(ws, scope, cards, reviews, report):
    # Corrupt isolated copies only. A duplicate T-1 across points must not hide a wrong point.
    bad = cards[0].model_copy(deep=True)
    bad.sources[0].quote += " altered"
    result = DefaultEvidenceValidator().validate([bad, *cards[1:]], **scope)
    flow.check([cid for cid, _ in result.rejected] == [bad.card_id], "altered quote escaped")
    cross = cards[0].model_copy(update={"novelty_point_id": cards[-1].novelty_point_id})
    result = DefaultEvidenceValidator().validate([cross, *cards[1:]], **scope)
    flow.check(any("cross-point Evidence" in reason for _, reason in result.rejected), "point binding")
    gate = validate_review_integrity(reviews[:1], evidence_cards=cards, **scope)
    flow.check(gate.audit()["rejected_review_count"] == 1, "missing Review escaped")
    wrong = report.model_copy(deep=True)
    wrong.conclusions[0].supporting_card_ids = [cards[-1].card_id]
    gate = validate_report_integrity(wrong, novelty_points=scope["novelty_points"],
                                     evidence_cards=cards, novelty_reviews=reviews,
                                     evidence=scope["evidence"], reference_store=scope["reference_store"])
    flow.check(not gate.audit()["validation_passed"], "wrong report card escaped")
    with tempfile.TemporaryDirectory() as tmp:
        from shutil import copytree
        clone = copytree(ws, Path(tmp) / ws.name)
        load_verified_report_inputs(clone)
        with (clone / "report.json").open("ab") as out:
            out.write(b" ")
        try:
            load_verified_report_inputs(clone)
        except ReportInputVersionError:
            return
        raise ValueError("modified report escaped")


def build(data, root):
    paper = PaperInput.model_validate(data["paper"])
    def models(stage, model):
        return [model.model_validate(v) for v in data[stage].values()]

    points = models("points", NoveltyPoint)
    tasks = models("tasks", ResearchTask)
    plans = models("plans", SearchPlan)
    brief = NoveltyBrief(paper_summary=paper.abstract, novelty_points=points, research_tasks=tasks)
    validate_supplement_tasks(tasks, brief=brief, decisions=(), languages=("en",),
                              attempt=1, planning_type=INITIAL_PLANNING)
    flow.check([(p.novelty_point_id, p.task_id) for p in plans] ==
               [(t.novelty_point_id, t.task_id) for t in tasks], "plan binding")
    for plan in plans:
        flow.check(len(ArxivQueryAdapter().compile(plan)) == 3, "query compilation")
    run = "golden-" + uuid4().hex
    kw = dict(output_root=root, run_id=run)
    ws = db.persist_workflow_input(paper, **kw)
    db.persist_novelty_points(paper, points, **kw)
    queries = []
    routes = flow.load("replay.json")["plans"]["reference"]["routes"]
    for task, rows in zip(tasks, (routes[:3], routes[3:]), strict=True):
        for row in rows:
            query = " AND ".join("(" + " OR ".join(json.dumps(term) for term in group) + ")"
                                 for group in row["query"])
            queries.append(dict(novelty_point_id=task.novelty_point_id, task_id=task.task_id,
                                database="arXiv v315 离线题名与摘要回放", query=query,
                                status="succeeded", result_marker="has_hits" if row["total"] else "zero_hits",
                                total=row["total"], top=row["top"]))
    db.persist_retrieval_plans(paper, tasks, search_plans=plans, executed_queries=queries, rounds=1, **kw)
    store = db.ReferenceStore(root)
    cards, evidence = materialize(data, paper, store)
    for task in tasks:
        def scoped(items):
            return [x for x in items if (x.novelty_point_id, x.task_id) ==
                    (task.novelty_point_id, task.task_id)]
        record = TaskResearchResult(
            task_id=task.task_id, novelty_point_id=task.novelty_point_id, status="completed",
            steps_used=0, evidence=scoped(evidence), evidence_cards=scoped(cards),
            warnings=["人工整理的离线基准，未调用 Researcher。"],
        )
        db.persist_task_research_result(paper.paper_id, record, attempt=1, **kw)
    # Re-read the persisted ledger so missing or damaged task artifacts fail here.
    saved = [TaskResearchResult.model_validate_json(
        (ws / "research-runs" / t.novelty_point_id / t.task_id / "attempt-1.json").read_bytes())
        for t in tasks]
    cards = [c for record in saved for c in record.evidence_cards]
    evidence = [e for record in saved for e in record.evidence]
    scope = dict(tasks=tasks, novelty_points=points, paper_id=paper.paper_id, reference_store=store,
                 evidence=evidence)
    result = DefaultEvidenceValidator().validate(cards, **scope)
    flow.check(not result.rejected and len(result.accepted) == 5, str(result.rejected))
    accepted = result.accepted
    db.persist_evidence_cards(paper, raw_cards=cards, accepted_cards=accepted,
                              validator_accepted_cards=accepted, rejected_evidence=[],
                              validator_integrity=result.integrity, **kw)
    reviews = list(make_reviews(data, accepted, evidence))
    # Direct point reviews. No model-driven single-card reviewer run or read receipts.
    db.persist_reviewer_artifact(paper, "card-reviews", {"card_reviews": [], "phase": "complete"}, **kw)
    db.persist_reviewer_artifact(paper, "point-reviews",
                                 {"reviews": [r.model_dump(mode="json") for r in reviews]}, **kw)
    a = validate_review_integrity(reviews, evidence_cards=accepted, **scope)
    flow.check(a.audit()["validation_passed"], str(a.audit()))
    for name, payload in zip(("candidates", "discarded"), pool_payloads(a.reviews, accepted, [])):
        db.persist_reviewer_artifact(paper, name, payload, **kw)
    db.persist_integrity_audit(paper, "gate-a", a.audit(), **kw)
    db.persist_novelty_reviews(paper, a.reviews, integrity=a.audit(), **kw)
    draft = ReportNarrativeDraft(conclusions=[
        dict(novelty_point_id=j["novelty_point_id"], summary=j["summary"], supporting_card_ids=j["core"])
        for j in data["judgments"]])
    report = assemble_report_from_draft(draft, paper_id=paper.paper_id, novelty_reviews=a.reviews,
                                        novelty_points=points, evidence_cards=accepted)
    report.limitations.append("S17 离线教学样例，沿用 v315 回放的 42 篇候选，仅核验 5 篇摘要。"
                              "未执行联网检索、模型评审或外部元数据核验。两点均证据不足。")
    b = validate_report_integrity(report, novelty_points=points, evidence_cards=accepted,
                                  novelty_reviews=a.reviews, evidence=evidence, reference_store=store)
    flow.check(b.audit()["validation_passed"], str(b.audit()))
    flow.check(b.audit()["referenced_card_count"] == 4, "expected four core cards")
    db.persist_integrity_audit(paper, "gate-b", b.audit(), **kw)
    db.persist_report(paper, report, **kw)
    index, _ = load_verified_report_inputs(ws)
    flow.check(index["run_id"] == run, "wrong run")
    md = render_report(paper_name=paper.paper_id, save_path=ws / "rendered.md",
                       output_root=root, expected_run_id=run)
    rendered = md.read_text(encoding="utf8")
    for j in data["judgments"]:
        flow.check(j["summary"] in rendered, "missing rendered summary")
    check_rejections(ws, scope, accepted, a.reviews, report)
    print(ws, md.stat().st_size, a.audit(), b.audit())
    print("Five negative checks passed. Local validation only.")
    return ws, scope, accepted, a.reviews, report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--corpus", type=Path, default=Path.home() / "download/novelty/arxiv/metadata/kaggle-arxiv-v315.jsonl")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    data = flow.build(args.corpus)
    if args.output:
        args.output.mkdir(parents=True, exist_ok=False)
        build(data, args.output)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            build(data, Path(tmp))

