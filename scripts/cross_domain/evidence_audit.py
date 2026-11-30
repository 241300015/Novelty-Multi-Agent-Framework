"""Independently audit finalized physical run receipts and produce masked grading input."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import combinations
import json
import re
from pathlib import Path

from .source_audit import (
    SOURCE_NS, SourceAudit, date_state, day, digest, fold, known_identifiers, lines, link, observed_depth,
    read, records, text_hash, title_key, walk, work_identity,
)


GRADE_LABELS = {"supported", "overstated", "contradicted", "unsupported", "insufficient"}
COMPARISON_FIELDS = ("feature_id", "relation", "basis_type", "reason", "source_context")
PRIORITY_CLAIMS = {"feature_comparison", "retention_reason", "point_verdict", "report_summary"}


def indexed(items, key):
    return {item[key]: item for item in records(items) if item.get(key)}


def scoped_hash(path, root, expected):
    path = path.resolve()
    return bool(expected and path.is_relative_to(root.resolve()) and path.is_file()
                and sha256(path.read_bytes()).hexdigest() == expected)


def stable_ids(sources, handles):
    ids = {sources.work_key(h) for h in handles if h}
    return sorted(i for i in ids if not i.startswith("local:")), sum(i.startswith("local:") for i in ids)


def check_report(physical, workspace, terminal, report, cards, anchors, accepted):
    faults = []
    counts = Counter()
    rendered = {}
    main_work = physical / "workflow"
    full_markdown = None
    for role, receipt in (terminal.get("reports") or {}).items():
        valid = scoped_hash(main_work / receipt["path"], main_work, receipt.get("sha256"))
        rendered[role] = valid
        path = main_work / receipt["path"]
        if valid and role in {"full", "default", "primary"} and path.suffix == ".md":
            if role == "full" or full_markdown is None and not path.name.endswith("-concise.md"):
                full_markdown = fold(path.read_text(encoding="utf-8"))
        if not valid:
            faults.append({"kind": "rendered_report_hash_unverified", "role": role})
    if not report:
        return faults, {"rendered_report_receipts": rendered}
    counts.update({key: 0 for key in (
        "citations_checked", "citations_with_matching_quote", "citations_with_verified_range",
        "citations_with_verified_work_link", "citations_with_explicit_matching_version_link",
    )})
    if full_markdown is not None:
        counts.update({key: 0 for key in (
            "cards_checked_in_rendered_full_report", "cards_found_in_rendered_full_report",
            "citations_checked_in_rendered_full_report", "citations_found_in_rendered_full_report",
        )})
    report_entry = read(workspace / "report-inputs.json", {}).get("artifacts", {}).get("report.json", {})
    declared_runtime = terminal.get("runtime_run_id")
    if not declared_runtime:
        declared_runtime = read(main_work / "run.json", {}).get("runtime_run_id")
    dependencies = {"report.json": report_entry.get("sha256"), **(report_entry.get("dependencies") or {})}
    hashes = {name: scoped_hash(workspace / name, workspace, expected) for name, expected in dependencies.items()}
    if not all(hashes.values()) or not declared_runtime or declared_runtime != report_entry.get("run_id"):
        faults.append({"kind": "report_input_receipt_unverified"})
    projected_works = (report.get("sources") or {}).get("card_work_ids", {})
    for card_id, card in cards.items():
        if card != accepted.get(card_id):
            faults.append({"kind": "report_card_differs_from_accepted_receipt", "card_id": card_id})
        refs = [anchors[eid] for eid in card.get("evidence_ids", ()) if eid in anchors]
        if full_markdown is not None:
            counts["cards_checked_in_rendered_full_report"] += 1
            shown = all(fold(text) in full_markdown for text in (card_id, card["document_title"], card["novelty_point_id"]))
            counts["cards_found_in_rendered_full_report"] += shown
            if not shown:
                faults.append({"kind": "rendered_full_report_card_missing", "card_id": card_id})
        if not refs:
            faults.append({"kind": "report_card_has_no_source_anchors", "card_id": card_id})
        observed_handles = {a.get("work_handle") for a in refs}
        if observed_handles != set(projected_works.get(card_id, ())):
            faults.append({"kind": "report_card_work_binding_differs", "card_id": card_id})
        for index, source in enumerate(card.get("sources", ())):
            counts["citations_checked"] += 1
            issue = {"card_id": card_id, "citation": index}
            quote = source.get("quote")
            matching = [a for a in refs if quote and text_hash(quote) == a["quote_sha256"]]
            if not matching:
                faults.append({"kind": "report_citation_quote_unbound", **issue})
                continue
            counts["citations_with_matching_quote"] += 1
            best = [a for a in matching if a["match"] != "unbound" and source.get("location") ==
                    f"artifact {a['artifact_id']} chars:{a['char_start']}-{a['char_end']}"]
            if not best:
                faults.append({"kind": "report_citation_range_unverified", **issue})
                continue
            counts["citations_with_verified_range"] += 1
            if full_markdown is not None:
                counts["citations_checked_in_rendered_full_report"] += 1
                shown = fold(quote) in full_markdown and fold(source["location"]) in full_markdown
                counts["citations_found_in_rendered_full_report"] += shown
                if not shown:
                    faults.append({"kind": "rendered_full_report_citation_missing", **issue})
            links = {ref for key in ("doi", "url") if (ref := link(source.get(key)))}
            work_match, edition_match = False, False
            for anchor in best:
                _, artifact, record = anchors.source.document(anchor["namespace"], anchor["artifact_id"])
                work = anchors.source.works.get((anchor["namespace"], anchor["work_handle"]), {})
                identities = known_identifiers(work) | known_identifiers(record)
                work_match = work_match or any(work_identity(href) in identities for href in links)
                edition_match = edition_match or bool(anchor["edition"] and anchor["work_id"] and
                    ("arxiv", anchor["work_id"].removeprefix("arxiv:") + anchor["edition"]) in links)
                if source.get("title") and record.get("title"):
                    counts["citation_titles_compared"] += 1
                    counts["citation_titles_match_bound_source"] += title_key(source["title"]) == title_key(record["title"])
                    break
            counts["citations_with_verified_work_link"] += work_match
            counts["citations_with_explicit_matching_version_link"] += edition_match
            if not work_match:
                faults.append({"kind": "report_citation_missing_or_mismatched_work_link", **issue})
    return faults, {"frozen_report_dependencies": hashes, "rendered_report_receipts": rendered, **counts}


class AnchorIndex(dict):
    def __init__(self, source, evidence):
        super().__init__()
        self.source = source
        for eid, item in evidence.items():
            self[eid] = {**source.anchor(item), "work_handle": item["work_id"],
                         "point_id": item.get("novelty_point_id")}


def observations(sources):
    rows = []
    for namespace, rid in sources.reads:
        row, window, artifact, _ = sources.observation(namespace, rid)
        if window is not None and namespace == SOURCE_NS:
            key = sources.work_key(row["work_id"], namespace)
            rows.append({
                "work_id": key, "artifact_id": row["artifact_id"], "role": artifact["role"],
                "char_start": row["char_start"], "char_end": row["char_end"],
                "content_extent": artifact.get("content_extent"),
            })
    return rows


def search_trace(physical, plans):
    path = physical / "search-executions.private.jsonl"
    if not path.is_file():
        return None
    plan_by_strategy = {}
    for plan in plans.get("novelty_point_plans", ()):
        for entry in plan.get("search_plans", ()):
            for strategy in entry.get("strategies", ()):
                key = (entry.get("novelty_point_id") or plan["novelty_point_id"],
                       entry.get("task_id"), strategy["strategy_id"])
                plan_by_strategy[key] = strategy["expression"]
    result = []
    for row in lines(path):
        if row.get("source_id") != "arxiv":
            continue
        params = row.get("parameters") or {}
        hits = params.get("observed_hits")
        identities = []
        if isinstance(hits, list):
            for hit in sorted(hits, key=lambda h: h.get("rank", 0)):
                ident = link(hit.get("document_id"))
                if ident:
                    identities.append(work_identity(ident))
                else:
                    identities = None
                    break
        else:
            identities = None
        request_scope = digest({"source": "arxiv", "limit": params.get("limit"),
                                "query_scope": "compiled_logical_query"})
        result.append({
            "planned_query": plan_by_strategy.get((params.get("novelty_point_id"), params.get("task_id"), params.get("strategy_id"))),
            "effective_query": row.get("query"),
            "boundary": "SearchTool.search",
            "request_scope": request_scope,
            "status": row.get("status"),
            "success": row.get("status") in {"succeeded", "partial"} and identities is not None,
            "route": params.get("level"),
            "timestamp": row.get("started_at"),
            "completed_at": row.get("completed_at"),
            "result_works": identities,
        })
    return result


def collect_evidence(rounds, review, report):
    evidence = {}
    collisions = set()
    for item in walk([rounds, review, report]):
        eid = item.get("evidence_id")
        if not (eid and item.get("work_id") and item.get("artifact_id") and ("quote" in item or "exact_quote" in item)):
            continue
        if eid in evidence and evidence[eid] != item:
            collisions.add(eid)
        evidence[eid] = item
    return {key: value for key, value in evidence.items() if key not in collisions}, [
        {"kind": "conflicting_evidence_receipt", "evidence_id": key} for key in sorted(collisions)
    ]


def extract_claims(sample_id, report, cards_receipt, point_map, anchors, issues):
    claims = []
    adopted = set()
    report_cards = indexed((report.get("sources") or {}).get("cards"), "card_id")
    interim_cards = indexed(cards_receipt.get("raw_evidence_cards"), "card_id")
    review_work = {}
    for conclusion in report.get("conclusions", ()):
        pid = conclusion["novelty_point_id"]
        for matter in conclusion.get("highly_relevant_works", ()):
            adopted.update(matter["card_ids"])
            review_work[(pid, matter["work_id"])] = matter

    def add(point_id, work, label, statement, evidence_ids, adopted, *, card_id=None, feature=None, excluded=False):
        refs = []
        for eid in dict.fromkeys(evidence_ids):
            item = anchors.get(eid)
            if not item or work and item["work_handle"] != work or item["point_id"] not in (None, point_id):
                issues.append({"kind": "claim_evidence_missing_or_wrong_work_or_point",
                               "evidence_id": eid, "point_id": point_id, "card_id": card_id})
            else:
                refs.append(item)
        point = point_map.get(point_id, {})
        technical_features = point.get("technical_features_en") or point.get("technical_features", ())
        feature_match = re.fullmatch(r"F([1-9][0-9]*)", feature) if feature else None
        position = int(feature_match[1]) - 1 if feature_match else None
        target_feature = technical_features[position] if position is not None and position < len(technical_features) else None
        if feature and target_feature is None:
            issues.append({"kind": "feature_id_not_bound_to_novelty_point", "point_id": point_id, "feature_id": feature})
        anchor_signatures = [
            (a["work_id"], a["artifact_sha256"], a["char_start"], a["char_end"], a["quote_sha256"],
             a["edition"], a["version_date"], a["match"]) for a in refs
        ]
        key = digest([sample_id, label, statement, technical_features, target_feature, sorted(anchor_signatures, key=repr)])
        claims.append({
            "key": key, "point_id": point_id, "kind": label, "statement": statement,
            "technical_features": technical_features, "target_feature": target_feature, "card_id": card_id, "adopted": adopted,
            "feature_id": feature, "anchor_ids": [r["evidence_id"] for r in refs],
            "work_id": anchors.source.work_key(work), "excluded": excluded,
        })

    rejected = set(indexed(cards_receipt.get("rejected_evidence"), "card_id"))
    review_discards = {
        cid for conclusion in report.get("conclusions", ())
        for cid in (conclusion.get("report_disposition") or {}).get("discarded_card_ids", ())
    }
    exclusions = rejected | review_discards
    for card_id in sorted(adopted | exclusions):
        card = report_cards.get(card_id) if card_id in adopted else interim_cards.get(card_id)
        if not card:
            if card_id in adopted:
                issues.append({"kind": "report_adopts_missing_card", "card_id": card_id})
            continue
        pid = card["novelty_point_id"]
        if pid not in point_map:
            issues.append({"kind": "report_card_point_missing", "card_id": card_id, "point_id": pid})
        refs = card.get("evidence_ids", ())
        work_ids = {anchors[eid]["work_handle"] for eid in refs if eid in anchors}
        work = next(iter(work_ids)) if len(work_ids) == 1 else None
        if card_id in adopted and (not work or (pid, work) not in review_work):
            issues.append({"kind": "adopted_card_not_bound_to_one_report_work", "card_id": card_id, "point_id": pid})
        for label, statements in (
            ("card_contribution", [card.get("main_contribution")]),
            ("card_overlap", card.get("overlaps", ())),
            ("card_difference", card.get("differences", ())),
        ):
            for statement in filter(None, statements):
                add(pid, work, label, statement, refs, card_id in adopted,
                    card_id=card_id, excluded=card_id in exclusions and card_id not in adopted)
    for conclusion in report.get("conclusions", ()):
        pid = conclusion["novelty_point_id"]
        refs = []
        for work in conclusion.get("highly_relevant_works", ()):
            refs.extend(work.get("evidence_ids", ()))
            add(pid, work["work_id"], "retention_reason", work["relevance_reason"], work["evidence_ids"], True)
        for card_group in ("supporting_card_ids", "counter_card_ids"):
            for card_id in conclusion.get(card_group, ()):
                if report_cards.get(card_id, {}).get("novelty_point_id") != pid:
                    issues.append({"kind": "report_conclusion_card_point_mismatch", "card_id": card_id, "point_id": pid})
        for feature in conclusion.get("feature_comparisons", ()):
            refs.extend(feature.get("evidence_refs", ()))
            add(pid, feature["work_id"], "feature_comparison",
                {key: feature.get(key) for key in COMPARISON_FIELDS if key != "feature_id"},
                feature["evidence_refs"], (pid, feature["work_id"]) in review_work, feature=feature["feature_id"])
        if conclusion.get("review_status") == "reviewed":
            add(pid, None, "point_verdict", {k: conclusion.get(k) for k in ("verdict", "verdict_reason")}, refs, False)
        if conclusion.get("summary") and conclusion.get("summary") != conclusion.get("verdict_reason"):
            add(pid, None, "report_summary", conclusion["summary"], refs, False)
    return claims, adopted, review_work, report_cards


def study_scope(workflow, target):
    paper = read(workflow / "paper-input.json", {})
    meta = paper.get("metadata") or {}
    explicit = next((value for key in ("cutoff_date", "cutoff", "novelty_cutoff", "novelty_cutoff_date")
                     if (value := day(meta.get(key)))), None)
    target_day = day(target.get("target_publication_date"))
    return {**target, "workflow_cutoff": explicit, "independent_cutoff": target_day}


def grade_run(claims, anchors, decisions):
    verified = set()
    supported_date_unknown = set()
    semantic_features = set()
    dated_features = set()
    comparisons_by_relation = {name: set() for name in ("supported", "partially_supported", "contradicted")}
    related = set()
    related_eligible = set()
    grade_counts = Counter()
    incorrect_adoptions = set()
    unsupported_conclusions = set()
    exclusion_flags = set()
    for row in claims:
        anchor_rows = [anchors[key] for key in row["anchor_ids"]]
        structural = [a for a in anchor_rows if a["match"] != "unbound" and a["version_state"] == "identified"
                      and a["target_match"] not in {"confirmed_self_match", "title_match_needs_confirmation"}]
        eligible = [a for a in structural if a["date_state"] == "eligible"]
        grade = decisions.get(row["key"])
        row["grade"] = grade["label"] if grade else "unrated"
        grade_counts[f"{'adopted' if row['adopted'] else 'other'}_{row['grade']}"] += 1
        if not grade:
            continue
        if row["excluded"] and grade.get("exclusion") == "confirmed_incorrect" and row["grade"] == "supported":
            exclusion_flags.add(row["card_id"])
        if row["grade"] in {"overstated", "unsupported", "contradicted"}:
            if row["adopted"]:
                incorrect_adoptions.add(row["card_id"] or row["key"])
            if row["kind"] in {"point_verdict", "report_summary"}:
                unsupported_conclusions.add(row["point_id"])
        if row["grade"] != "supported" or not row["adopted"]:
            continue
        if row["kind"] == "retention_reason" and structural:
            related.add(row["work_id"])
            if eligible:
                related_eligible.add(row["work_id"])
        if row["kind"] != "feature_comparison" or not row["feature_id"]:
            continue
        relation = row["statement"]["relation"]
        if structural and relation in comparisons_by_relation:
            comparisons_by_relation[relation].add((row["point_id"], row["feature_id"]))
        if relation != "supported":
            continue
        if structural:
            semantic_features.add((row["point_id"], row["feature_id"]))
        if eligible:
            dated_features.add((row["point_id"], row["feature_id"]))
            verified.add(row["work_id"])
        elif any(a["date_state"] in {"no_cutoff", "unknown_version_date", "same_day_unknown_order"} for a in structural):
            supported_date_unknown.add(row["work_id"])
    return {
        "verified_works": sorted(verified),
        "verified_work_count_lower_bound": len(verified),
        "independently_grounded_retention_works_lower_bound": sorted(related),
        "independently_grounded_dated_retention_works_lower_bound": sorted(related_eligible),
        "grounded_comparison_features_by_relation_lower_bound": {
            relation: len(pairs) for relation, pairs in comparisons_by_relation.items()
        },
        "independently_supported_feature_count_lower_bound": len(semantic_features),
        "eligible_supported_feature_count_lower_bound": len(dated_features),
        "supported_works_date_unknown": sorted(supported_date_unknown - verified),
        "supported_feature_count": len(semantic_features),
        "eligible_supported_feature_count": len(dated_features),
        "semantic_grades": dict(grade_counts),
        "confirmed_incorrect_adoption_items": len(incorrect_adoptions),
        "confirmed_incorrect_exclusion_card_count": len(exclusion_flags),
        "unsupported_conclusion_points": sorted(unsupported_conclusions),
    }


def retrospective_arxiv_dates(source, adopted_anchors):
    target = {key for key in source.target_identities() if key.startswith("arxiv:")}
    if len(target) != 1:
        return None
    target_id = next(iter(target))
    first_days = source.first_arxiv_days[target_id]
    if len(first_days) != 1:
        return None
    cutoff = next(iter(first_days))
    work_categories = set()
    anchors_by_date = Counter()
    for row in adopted_anchors:
        state = "self" if row["target_match"] == "confirmed_self_match" else date_state(row["version_date"], cutoff)
        anchors_by_date[state] += 1
        work_categories.add((state, row["work_id"]))
    return {
        "scope": "retrospective_first_arxiv_release",
        "subject_work_id": target_id,
        "subject_first_arxiv_date": cutoff,
        "adopted_anchors_by_date_state": dict(anchors_by_date),
        "distinct_works_by_date_state": dict(Counter(state for state, _ in work_categories)),
    }


def audit(physical, target, decisions):
    terminal = read(physical / "terminal.json")
    physical_id = terminal["run_id"]
    if physical_id != physical.name:
        raise ValueError("terminal run identity differs from directory")
    workflow = physical / "workflow"
    workspace = workflow / physical_id
    report = read(workspace / "report.json", {})
    cutoff = study_scope(workflow, target)
    source = SourceAudit(workspace, physical_id, cutoff)
    rounds = [read(path) for path in sorted((workspace / "research-runs").glob("*/*/attempt-*.json"))]
    stored_review_document = read(workspace / "novelty-reviews.json")
    stored_reviews = stored_review_document or {}
    cards_receipt = read(workspace / "evidence-cards.json", {})
    plans = read(workspace / "retrieval-plans.json", {})
    point_document = read(workspace / "novelty-points.json")
    point_map = indexed((point_document or {}).get("novelty_points"), "point_id")
    for data in (rounds, stored_reviews, report):
        source.index(data)
    for directory in ("reviewer", "reviewer-checkpoints"):
        for path in sorted((workspace / directory).rglob("*.json")):
            source.index(read(path))
    source.index_versions(cards_receipt.get("validator_sources_history"))
    for path in (workspace / "runtime").glob("*/stages/*_validate_evidence/output.json"):
        source.index_versions(read(path).get("evidence_integrity"))
    evidence, issues = collect_evidence(rounds, stored_reviews, report)
    anchors = AnchorIndex(source, evidence)
    claims, adopted, review_work, cards = extract_claims(terminal["sample_id"], report, cards_receipt, point_map, anchors, issues)
    accepted = indexed(cards_receipt.get("accepted_evidence_cards") or cards_receipt.get("validator_accepted_cards"), "card_id")
    report_issues, citation_metrics = check_report(physical, workspace, terminal, report, cards, anchors, accepted)
    issues.extend(report_issues)
    if report and report.get("paper_id") != physical_id:
        issues.append({"kind": "report_paper_identity_mismatch"})
    point_ids = [point.get("novelty_point_id") for point in report.get("conclusions", ())]
    if report and (set(point_ids) != set(point_map) or len(point_ids) != len(set(point_ids))):
        issues.append({"kind": "report_point_coverage_mismatch"})
    if terminal["status"] == "completed" and not report:
        issues.append({"kind": "completed_run_without_structured_report"})
    candidates = read(workspace / "candidate-audit.json")
    candidate_rows = [candidate for task in (candidates or {}).get("tasks", ()) for candidate in task.get("candidates", ())]
    if not candidate_rows:
        candidate_rows = [row for result in rounds for row in result.get("candidate_audit", ())]
    candidate_works, unresolved_candidate = stable_ids(source, (x.get("work_id") for x in candidate_rows))
    adopted_works, unresolved_adopted = stable_ids(source, (work for _, work in review_work))
    self_adoptions = []
    for pid, work in review_work:
        key = source.work_key(work)
        if source.target_match(SOURCE_NS, work, key) == "confirmed_self_match":
            event = {"kind": "adopts_confirmed_subject_work", "point_id": pid, "work_id": key}
            issues.append(event)
            self_adoptions.append(event)
    adopted_anchor_ids = {eid for claim in claims if claim["adopted"] for eid in claim["anchor_ids"]}
    adopted_anchors = [anchors[eid] for eid in adopted_anchor_ids]
    for row in adopted_anchors:
        if row["match"] == "unbound" or row["version_state"] == "version_identity_mismatch":
            issues.append({"kind": "adopted_anchor_chain_unverified", "evidence_id": row["evidence_id"]})
    reviewer_matters = [
        matter for review in stored_reviews.get("reviews", ()) for matter in review.get("highly_relevant_works", ())
    ]
    reviewer_card_ids = {cid for matter in reviewer_matters for cid in matter.get("card_ids", ())}
    reviewer_works, unresolved_reviewer = stable_ids(source, (matter.get("work_id") for matter in reviewer_matters))
    observed = observations(source)
    depth = observed_depth(observed)
    observed_roots = {row["work_id"] for row in observed}
    graded = grade_run(claims, anchors, decisions)
    declared = {
        "physical_id": physical_id, "sample_id": terminal["sample_id"], "repeat": terminal.get("repeat"),
        "phase": terminal["phase"], "status": terminal["status"], "report_present": bool(report),
        "novelty_point_count": len(point_map) if point_document is not None else None,
        "recovery_of": terminal.get("recovery_of"), "role": terminal.get("role"),
        "max_calls": terminal.get("max_calls"),
        "planner_policy": terminal.get("planner_policy", "A"),
        "model_family": terminal.get("model_family"),
        "budget_condition": terminal.get("budget_condition"),
        "prior_max_calls": terminal.get("prior_max_calls"),
        "replaces_unstarted": terminal.get("replaces_unstarted"),
        "unresolved_candidate_works": unresolved_candidate, "unresolved_adopted_works": unresolved_adopted,
        "unresolved_read_works": sum(key.startswith("local:") for key in observed_roots),
        "candidate_works": candidate_works if candidates is not None or rounds else None,
        "adopted_works": adopted_works if report else None,
        "adopted_card_count": len(adopted) if report else None,
        "native_reviewer_adopted_card_count": len(reviewer_card_ids) if stored_review_document is not None else None,
        "native_reviewer_adopted_works": reviewer_works if stored_review_document is not None else None,
        "native_reviewer_unresolved_work_count": unresolved_reviewer,
        "citation_audit_status": "checked" if report else "no_structured_report",
        "adopted_anchor_range_states": dict(Counter(row["match"] for row in adopted_anchors)),
        "adopted_anchor_version_states": dict(Counter(row["version_state"] for row in adopted_anchors)),
        "adopted_anchor_date_states": dict(Counter(row["date_state"] for row in adopted_anchors)),
        "adopted_anchors_with_version_dates": sum(bool(row["version_date"]) for row in adopted_anchors),
        "retrospective_first_arxiv_diagnostic": retrospective_arxiv_dates(source, adopted_anchors),
        "confirmed_subject_adoptions": self_adoptions,

        "read_works": sorted(key for key in observed_roots if not key.startswith("local:")) if rounds or observed else None,
        "read_depth": {work: depth[work] for work in depth if not work.startswith("local:")},
        "read_receipt_count": len(observed),
        "read_receipts_unverified": sum(ns == SOURCE_NS for ns, _ in source.reads) - len(observed),
        "workflow_cutoff": cutoff["workflow_cutoff"], "independent_cutoff": cutoff["independent_cutoff"],
        "cutoff_basis": cutoff.get("publication_date_basis"),
        "target_prior_labels": "unavailable",
        "target_candidate_matches": dict(Counter(
            source.target_match(SOURCE_NS, handle, source.work_key(handle))
            for handle in {row["work_id"] for row in candidate_rows if row.get("work_id")})),
        "target_adopted_matches": dict(Counter(
            source.target_match(SOURCE_NS, handle, source.work_key(handle))
            for handle in {work for _, work in review_work})),
        "issue_counts": dict(Counter(x["kind"] for x in issues)),
        "citation_metrics": citation_metrics,
        "point_coverage": [
            {"point_id": point["novelty_point_id"], "review_status": point.get("review_status"),
             "verdict": point.get("verdict"), "incomplete_reason": point.get("incomplete_reason"),
             "technical_feature_count": len(point_map.get(point["novelty_point_id"], {}).get("technical_features", ())),
             "adopted_work_count": len(point.get("highly_relevant_works", ())),
             "subject_self_adoption_work_ids": [event["work_id"] for event in self_adoptions
                                                if event["point_id"] == point["novelty_point_id"]],

             "feature_comparison_count": len(point.get("feature_comparisons", ())) }
            for point in report.get("conclusions", ())
        ],
        **graded,
    }
    if not report or any(row["kind"] == "feature_comparison" and row["adopted"] and row["grade"] == "unrated" for row in claims):
        declared["verified_works"] = None
        declared["supported_feature_count"] = None
        declared["eligible_supported_feature_count"] = None
    proposed = [x["expression"] for x in walk(plans) if x.get("strategy_id") and x.get("expression")]
    return declared, {
        **declared, "report_issues": issues, "claims": claims,
        "provider_queries": search_trace(physical, plans), "planned_queries": proposed if plans else None,
        "points": list(point_map.values()), "plans": plans,
        "conclusions": [{"point_id": row["novelty_point_id"], "summary": row["summary"],
                         "review_status": row["review_status"], "verdict": row.get("verdict"),
                         "verdict_reason": row.get("verdict_reason")} for row in report.get("conclusions", ())],
    }, anchors


def masked_pair_inputs(rows):
    """Make neutral A/B documents and separate decoding receipts for P2 ratings."""
    by_sample = {}
    for row in rows:
        phase = row["phase"]
        if phase in {"P1", "P2"} and row["sample_id"] in {"S06", "S13", "S15", "S16", "S17"}:
            by_sample.setdefault(row["sample_id"], []).append(row)

    def snapshot(row):
        points = row["points"]
        conclusions = {item["point_id"]: item for item in row["conclusions"]}
        result = []
        for point in points:
            pid = point["point_id"]
            plans = [plan for plan in row["plans"].get("novelty_point_plans", ())
                     if plan.get("novelty_point_id") == pid]
            routes = {
                (s.get("level"), s.get("description"), s.get("verify_on_read"))
                for s in walk(plans) if s.get("strategy_id") and s.get("level")
            }
            planned = [{"route": level, "purpose": reason, "reading_checks": verification}
                       for level, reason, verification in sorted(routes, key=repr)]
            comparison = [
                {"feature_id": item["feature_id"], "target_feature": item["target_feature"],
                 "comparison": item["statement"], "grade": item["grade"]}
                for item in row["claims"]
                if item["point_id"] == pid and item["kind"] == "feature_comparison" and item["adopted"]
            ]
            conclusion = conclusions.get(pid, {})
            result.append({
                "claim": point.get("claim_en") or point.get("claim"),
                "features": point.get("technical_features_en") or point.get("technical_features"),
                "route_purposes": planned,
                "independent_feature_grades": comparison,
                "conclusion": {k: conclusion[k] for k in ("summary", "review_status", "verdict", "verdict_reason")
                               if k in conclusion} if conclusion else None,
            })
        return result

    packets, mapping = [], []
    for sample, runs in sorted(by_sample.items()):
        runs.sort(key=lambda row: row["physical_id"])
        nominal = {row["physical_id"]: row for row in runs if not row.get("recovery_of") and row.get("role") != "recovery"}
        for left, right in combinations(runs, 2):
            keys = left["physical_id"], right["physical_id"]
            extras = [row for row in (left, right) if row["physical_id"] not in nominal]
            pair_type = "nominal"
            if len(extras) == 2 or left.get("repeat") == right.get("repeat"):
                continue
            if extras:
                extra = extras[0]
                origin = nominal.get(extra.get("recovery_of"))
                if (not origin or origin.get("repeat") != extra.get("repeat")
                        or left.get("max_calls") is None or left["max_calls"] != right.get("max_calls")):
                    continue
                pair_type = "supplement_equal_cap"
            pair_id = digest((sample, *keys, "stability"))[:24]
            if int(pair_id[0], 16) % 2:
                left, right = right, left
            packets.append({"key": pair_id, "A": snapshot(left), "B": snapshot(right)})
            mapping.append({"key": pair_id, "pair_type": pair_type, "left_physical_id": left["physical_id"],
                            "right_physical_id": right["physical_id"]})
    return packets, mapping


def write_lines(destination, rows):
    destination.parent.mkdir(parents=True, exist_ok=True)
    temporary = destination.with_name(destination.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        for row in rows:
            handle.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + "\n")
    temporary.replace(destination)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=Path, required=True)
    parser.add_argument("--private", type=Path, required=True)
    parser.add_argument("--publication", type=Path, required=True)
    parser.add_argument("--targets", type=Path)
    parser.add_argument("--decisions", type=Path)
    args = parser.parse_args()
    targets = indexed(read(args.targets, {}).get("samples"), "sample_id") if args.targets else {}
    decisions = {}
    if args.decisions:
        for row in lines(args.decisions):
            if row.get("label") not in GRADE_LABELS or not row.get("key") or row["key"] in decisions:
                raise ValueError("invalid or duplicate independent grade")
            decisions[row["key"]] = row
    public, private, citations, queue, reviewed_claims = [], [], [], {}, []
    for path in sorted(args.runs.glob("*/terminal.json")):
        terminal = read(path)
        if terminal.get("phase") not in {"P1", "P2", "P3"}:
            continue
        physical = path.parent
        summary, raw, anchors = audit(physical, targets.get(terminal["sample_id"], {}), decisions)
        public.append(summary)
        private.append(raw)
        for row in raw["claims"]:
            anchor_rows = [anchors[eid] for eid in row["anchor_ids"]]
            reviewed_claims.append({
                "physical_id": summary["physical_id"], "sample_id": summary["sample_id"],
                **{k: v for k, v in row.items() if k not in {"statement", "technical_features", "target_feature"}},
                "date_states": sorted({a["date_state"] for a in anchor_rows}),
                "grading_priority": 0 if row["kind"] in PRIORITY_CLAIMS else 1 if row["adopted"] else 2,
            })
            if row["grade"] != "unrated" or row["key"] in queue:
                continue
            queue[row["key"]] = {
                "key": row["key"], "kind": row["kind"], "claim": row["statement"],
                "technical_features": row["technical_features"], "target_feature": row["target_feature"],
                "source_passages": [{k: a[k] for k in ("quote", "context", "material_role", "content_extent", "match")}
                                    for a in anchor_rows if a["match"] != "unbound"],
            }
        cited = {eid for row in raw["claims"] for eid in row["anchor_ids"]}
        for eid in sorted(cited):
            citations.append({"physical_id": summary["physical_id"], **{
                k: v for k, v in anchors[eid].items() if k not in {"context", "quote", "work_handle"}}})
    supplement_ids = {row["physical_id"] for row in public if row.get("recovery_of") or row.get("role") == "recovery"}
    for kind, rows in (("runs", public), ("citations", citations), ("claims", reviewed_claims)):
        write_lines(args.publication / f"evidence-{kind}.jsonl",
                    (row for row in rows if row["physical_id"] not in supplement_ids))
        if supplement_ids:
            write_lines(args.publication / f"evidence-supplement-{kind}.jsonl",
                        (row for row in rows if row["physical_id"] in supplement_ids))
    write_lines(args.private / "evidence-runs.private.jsonl", private)
    write_lines(args.private / "masked-claims.private.jsonl", [queue[key] for key in sorted(queue)])
    packets, mapping = masked_pair_inputs(private)
    write_lines(args.private / "masked-stability-pairs.private.jsonl", packets)
    write_lines(args.private / "stability-pair-decode.private.jsonl", mapping)
    print(json.dumps({"audited_physical_runs": len(public), "masked_ungraded_claims": len(queue),
                      "citation_receipts": len(citations)}))


if __name__ == "__main__":
    main()
