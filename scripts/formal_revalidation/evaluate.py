"""Publish study measurements from private receipts and independent blinded decisions."""
import argparse
import collections
import json
import re
import subprocess
from functools import lru_cache
from hashlib import sha256
from pathlib import Path

from .receipts import ARXIV_VERSION, Receipts, calendar_date, digest, fold, jsonl, objects, read, sha
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[2]
WORKTREES = ROOT.parent
EXP = ROOT / "docs/experiments/formal-workflow-revalidation"
RETURN = WORKTREES / "retrieval-return-count/docs/experiments/retrieval-return-count"
DIAG = WORKTREES / "evidence-loss-diagnostics/docs/experiments/evidence-loss-repair"
PRIVATE = ROOT / "outputs/formal-workflow-revalidation/evaluation"
FROZEN = ROOT / "outputs/formal-revalidation/frozen"
P1 = ROOT / "outputs/formal-workflow-revalidation/p1/runs"
POSITIVE = {"full_support", "submechanism"}
RETURN_REVISION = "470da7c40117eaaa17e020bfbd9619af1c29b834"
DIAG_REVISION = "2b4800f5722bc79ecba32dff5c0c1a29a2077b2e"
NEGATIVE = {"overstrong", "unsupported", "contradiction"}


@lru_cache(maxsize=20)
def archive_bytes(revision, path):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT)


def historical_data(relative, *, diagnosis=False, lines=False):
    folder = "evidence-loss-repair" if diagnosis else "retrieval-return-count"
    rev = DIAG_REVISION if diagnosis else RETURN_REVISION
    value = archive_bytes(rev, f"docs/experiments/{folder}/{relative}")
    return [json.loads(line) for line in value.splitlines() if line] if lines else json.loads(value)


def work_once(path, values):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text("".join(json.dumps(v, ensure_ascii=False, sort_keys=True) + "\n" for v in values), encoding="utf-8")
    temporary.replace(path)


def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    temporary.replace(path)


def safe_id(value):
    if not value or Path(value).name != value or value in (".", ".."):
        raise ValueError("Unsafe artifact identifier")
    return value


def ids(data, name):
    return {r[name]: r for r in data if r.get(name)}


def collect_evidence(result, reviews):
    evidence = ids(result.get("evidence", ()), "evidence_id")
    for item in objects(reviews):
        if "exact_quote" in item and "evidence_id" in item:
            evidence[item["evidence_id"]] = item
    return evidence


def references_for_card(card, evidence):
    return [evidence[eid] for eid in card.get("evidence_ids", ()) if eid in evidence]


def row_key(anchor):
    return (anchor["work_id"], anchor["artifact_sha256"], anchor["char_start"], anchor["char_end"],
            anchor["quote_sha256"], anchor["version"], anchor["source_date"], anchor["verified"])


def extract(case, phase, receipts, cards, adopted, evidence, points, review_entries=()):
    claims = []
    anchor_cache = {}
    by_card = {}
    issues = []

    def add(handle, kind, claim, refs, path, is_adopted, point_id, card_id=None):
        anchors = []
        for eid in dict.fromkeys(refs):
            e = evidence.get(eid)
            if not e or handle and e["work_id"] != handle or e.get("novelty_point_id", point_id) != point_id:
                issues.append({"kind": "unavailable_or_mismatched_evidence", "evidence_id": eid, "path": path})
                continue
            if eid not in anchor_cache:
                anchor_cache[eid] = receipts.anchor(e)
            anchors.append(anchor_cache[eid])
        work = receipts.public_work(handle) if handle else None
        binding = any(anchor["verified"] for anchor in anchors)
        keys = [row_key({**a, "source_date": None}) if phase == "P1" else row_key(a) for a in anchors]
        key = digest((case, work, kind, claim, sorted(keys, key=repr)))
        claims.append({"key": key, "case_id": case, "work_id": work, "kind": kind, "claim": claim,
                       "locator_verified": any(anchor["locator_verified"] for anchor in anchors),
                       "binding_verified": binding, "anchors": anchors, "path": path, "adopted": is_adopted,
                       "point_id": point_id, "card_id": card_id})

    for card_id in adopted.difference(cards):
        issues.append({"kind": "unknown_adopted_card", "card_id": card_id})
    for card_id, card in cards.items():
        certs = references_for_card(card, evidence)
        handle = list(dict.fromkeys(e["work_id"] for e in certs))
        if len(handle) != 1:
            issues.append({"kind": "card_work_ambiguous", "card_id": card_id, "identities": len(handle)})
        by_card[card_id] = handle
        work_id = handle[0] if len(handle) == 1 else None
        for field, statements in (("card_contribution", [card.get("main_contribution")]),
                                  ("card_overlaps", card.get("overlaps", ())),
                                  ("card_differences", card.get("differences", ()))):
            for pos, statement in enumerate(statements):
                if statement:
                    add(work_id, field, statement, card.get("evidence_ids", ()), f"{card_id}:{field}:{pos}",
                        card_id in adopted, card["novelty_point_id"], card_id)
        if phase == "P1":
            record = receipts.work.get(("research_reference", work_id), {})
            for source_item in card.get("sources", ()):
                model_title = source_item.get("title") or card["document_title"]
                expected_title = record.get("title")
                year = source_item.get("publication_year") or source_item.get("year")
                expected_year = record.get("publication_year")
                authors = source_item.get("authors")
                expected_authors = record.get("authors")
                for field, got, expected in (("title", model_title, expected_title),
                                             ("year", year, expected_year), ("authors", authors, expected_authors)):
                    if got and expected and digest(got) != digest(expected):
                        issues.append({"kind": f"card_{field}_differs_from_work", "card_id": card_id})

    for review_entry in review_entries:
        review = review_entry.get("review") or {}
        if not review:
            continue
        origin = review_entry.get("card_id")
        for comparison in review.get("feature_comparisons", ()):
            add(comparison["work_id"], "card_reviewer_feature", comparison, comparison.get("evidence_refs", ()),
                f"{origin}:review-comparison", False, review_entry["novelty_point_id"], origin)

    for point in points:
        point_id = point["novelty_point_id"]
        point_work = set()
        point_refs = []
        for matter in point.get("highly_relevant_works", ()):
            handle, ref_ids = matter["work_id"], matter.get("evidence_ids", ())
            matter_cards = matter.get("card_ids", ())
            for card_id in matter_cards:
                if handle not in by_card.get(card_id, ()) or cards.get(card_id, {}).get("novelty_point_id") != point_id:
                    issues.append({"kind": "conclusion_card_work_or_point_mismatch", "card_id": card_id, "point_id": point_id})
            point_work.add(handle)
            point_refs.extend(ref_ids)
            add(handle, "retention_reason", matter["relevance_reason"], ref_ids, f"{point_id}:retention", True, point_id)
        for comparison in point.get("feature_comparisons", ()):
            handle = comparison["work_id"]
            ref_ids = comparison.get("evidence_refs", ())
            point_refs.extend(ref_ids)
            value = {k: comparison.get(k) for k in ("feature_id", "relation", "source_context", "reason")}
            add(handle, "feature_comparison", value, ref_ids,
                f"{point_id}:comparison:{comparison['feature_id']}", handle in point_work, point_id)
        for label in ("supporting_card_ids", "counter_card_ids"):
            for card_id in point.get(label, ()):
                if cards.get(card_id, {}).get("novelty_point_id") != point_id:
                    issues.append({"kind": "conclusion_card_point_mismatch", "card_id": card_id, "point_id": point_id})
        status = point.get("status", point.get("review_status"))
        reason = point.get("verdict_reason")
        if reason and (point_work or status == "reviewed"):
            add(None, "point_verdict", {"status": status, "verdict": point.get("verdict"), "reason": reason},
                point_refs, f"{point_id}:verdict", False, point_id)
        if phase == "P1" and point.get("summary") and point["summary"] != reason:
            add(None, "report_summary", point["summary"], point_refs, f"{point_id}:report-summary", False, point_id)
    return claims, issues


def stages(result, adjudication, receipts, cards):
    traces = collections.defaultdict(lambda: {"read_ids": [], "observed_windows": [], "built_card_ids": [],
                                               "valid_card_ids": [], "adopted_card_ids": [], "identity_blocks": [],
                                               "validator_outcomes": [], "draft_status": [], "builder_codes": [],
                                               "reviewer_outcomes": []})
    accepted = set(adjudication.get("validator", {}).get("accepted_card_ids", ()))
    accepted.update(card["card_id"] for card in adjudication.get("validator_accepted_cards", ()))
    adopted = set(adjudication.get("metrics", {}).get("gate_accepted_adopted_card_ids", ()))
    for (namespace, rid), read_receipt in receipts.reads.items():
        w = receipts.public_work(read_receipt["work_id"], namespace)
        if not w:
            continue
        traces[w]["read_ids"].append(rid)
        rr, window, artifact, _ = receipts.observed(namespace, rid)
        if window is not None:
            traces[w]["observed_windows"].append({
                "read_id": rid, "artifact_sha256": artifact["sha256"], "char_start": rr["char_start"],
                "char_end": rr["char_end"], "window_sha256": sha(window), "role": artifact["role"],
            })
    link = {}
    evidence_lookup = ids(result.get("evidence", ()), "evidence_id")
    for card in cards.values():
        works = {receipts.public_work(e["work_id"]) for e in references_for_card(card, evidence_lookup)}
        if len(works) == 1:
            link[card["card_id"]] = works.pop()
    for card_id, work in link.items():
        traces[work]["built_card_ids"].append(card_id)
        if card_id in accepted:
            traces[work]["valid_card_ids"].append(card_id)
        if card_id in adopted:
            traces[work]["adopted_card_ids"].append(card_id)
    for row in result.get("card_generation_audit", ()):
        handle = row.get("work_id")
        if not handle:
            continue
        work = receipts.public_work(handle)
        for key in ("status", "outcome", "classification", "stage", "draft_status"):
            if row.get(key):
                traces[work]["draft_status"].append(row[key])
        for subrecord in [row, *row.get("compiler_rejections", ()), *row.get("excluded_reads", ())]:
            if subrecord.get("code"):
                traces[work]["builder_codes"].append(subrecord["code"])
    for event in adjudication.get("validator_failure_events", adjudication.get("validator", {}).get("failure_events", ())):
        for card_id in (event.get("card_id"), (event.get("scope") or {}).get("card_id"), *event.get("card_ids", ())):
            work = link.get(card_id) or receipts.public_work(event.get("work_id"))
            if work:
                code = event.get("code") or event.get("reason_code") or "recorded_validator_event"
                traces[work]["validator_outcomes"].append(code)
                if code in {"validator.metadata.identity_mismatch", "validator.metadata.no_match"}:
                    traces[work]["identity_blocks"].append(code)
    for row in adjudication.get("review_card_results", ()):
        card_id = row.get("card_id")
        work = link.get(card_id)
        if work:
            review = row.get("review") or {}
            for key in ("status", "support_status"):
                value = review.get(key, row.get(key))
                if value:
                    traces[work]["reviewer_outcomes"].append(f"{key}={value}")
    return {work: {key: sorted(values, key=lambda r: r["read_id"]) if key == "observed_windows" else sorted(set(values))
                   for key, values in trace.items()} for work, trace in traces.items()}

def frozen_analysis(cell, raw, workspace, pools, mats, parsers):
    result = read(raw / "research-result.json", {})
    adj = read(raw / "adjudication.json", {})
    if not result and not adj:
        return [], [], {}, False, {}
    pool = pools.get(cell["case_id"], {}).get(cell["strategy"], {})
    receipts = Receipts(workspace, mats, parsers, pool.get("last_day"))
    receipts.index(result.get("read_results", ()))
    receipts.index_trace(raw / "tools.jsonl.gz")
    receipts.index(adj.get("point_reviews", ()))
    receipts.index(adj.get("point_reviews_before_gate", ()))
    receipts.index(adj.get("review_card_results", ()))
    evidence = collect_evidence(result, adj)
    cards = ids(result.get("evidence_cards", ()), "card_id")
    cards.update(ids(adj.get("validator_accepted_cards", ()), "card_id"))
    adopted = set(adj.get("metrics", {}).get("gate_accepted_adopted_card_ids", ()))
    points = adj.get("point_reviews", ())
    claims, issues = extract(cell["case_id"], cell["phase"], receipts, cards, adopted, evidence, points,
                             adj.get("review_card_results", ()))
    reviewer = adj.get("metrics", {}).get("reviewer_adoption_status")
    complete = reviewer == "complete"
    status = {"researcher": result.get("status"), "reviewer": reviewer,
              "reviewer_incomplete_reason": adj.get("metrics", {}).get("reviewer_incomplete_reason"),
              "validator_accepted_card_count": adj.get("metrics", {}).get("validator_accepted_cards"),
              "point_statuses": [p.get("status") for p in points], "adopted_card_ids": sorted(adopted)}
    work_stage = stages(result, adj, receipts, cards)
    card_to_work = {card_id: work for work, trace in work_stage.items() for card_id in trace["built_card_ids"]}
    configuration = read(raw / "effective-config.json", {}).get("reviewer", {})
    limits = {key: configuration[key] for key in ("max_steps", "max_tool_calls", "max_total_read_chars",
                                                  "summary_max_calls", "summary_max_rechecks", "summary_max_recheck_chars")
              if type(configuration.get(key)) is int}
    local_limits, above_original = [], []
    for row in adj.get("review_card_results", ()):
        review = row.get("review") or {}
        counters = review.get("harness_state") or {}
        item = {"card_id": row["card_id"], "work_id": card_to_work.get(row["card_id"]),
                **{key: counters.get(key) for key in ("remaining_read_chars", "remaining_tool_calls", "model_calls_used", "model_call_limit")}}
        if review.get("incomplete_reason") == "budget_exhausted":
            local_limits.append(item)
        char_limit = limits.get("max_total_read_chars")
        tool_limit = limits.get("max_tool_calls")
        chars_left, tools_left = item["remaining_read_chars"], item["remaining_tool_calls"]
        used_chars = char_limit - chars_left if char_limit is not None and type(chars_left) is int else None
        used_tools = tool_limit - tools_left if tool_limit is not None and type(tools_left) is int else None
        if (item["model_calls_used"] or 0) > 14 or (used_chars or 0) > 96000 or (used_tools or 0) > 12:
            above_original.append({**item, "read_chars_used": used_chars, "tool_calls_used": used_tools})
    status["reviewer_configured_limits"] = limits
    status["reviewer_card_budget_exhaustions"] = local_limits
    status["reviewer_cards_exceeding_original_allowance"] = above_original
    unexpected_works = set(work_stage).difference(cell.get("selected_ids") or ())
    if unexpected_works and cell.get("selected_ids") is not None:
        issues.append({"kind": "observed_work_outside_frozen_prefix", "work_ids": sorted(unexpected_works)})
    broken_anchors = {a["evidence_id"] for row in claims if row["adopted"]
                      for a in row["anchors"] if not a["verified"]}
    for evidence_id in sorted(broken_anchors):
        issues.append({"kind": "adopted_original_anchor_not_verified", "evidence_id": evidence_id})
    return claims, issues, work_stage, complete, status


def link_identity(value):
    if not value:
        return None
    if value.startswith("10.") or value.startswith("doi:"):
        return "doi", value.removeprefix("doi:").casefold()
    parts = urlsplit(value)
    host, path = parts.hostname, parts.path.strip("/")
    if host in {"doi.org", "dx.doi.org"}:
        return "doi", path.casefold()
    if host in {"arxiv.org", "www.arxiv.org", "export.arxiv.org"}:
        return "arxiv", path.partition("/")[2].removesuffix(".pdf")
    return "url", parts._replace(query="", fragment="").geturl()


def report_receipt_issues(workspace, report, manifest, cards, evidence, raw_evidence, receipts):
    issues = []
    artifacts = read(workspace / "report-inputs.json", {}).get("artifacts", {})
    report_entry = artifacts.get("report.json", {})
    dependencies = report_entry.get("dependencies", {})
    scope = workspace.resolve()
    checked_files = {}
    for name, expected in {"report.json": report_entry.get("sha256"), **dependencies}.items():
        path = (workspace / name).resolve()
        checked_files[name] = bool(expected and path.is_relative_to(scope) and path.is_file()
                                   and sha256(path.read_bytes()).hexdigest() == expected)
    if not all(checked_files.values()) or report_entry.get("run_id") != manifest.get("runtime_run_id"):
        issues.append({"kind": "report_input_receipt_unverified"})
    accepted = ids(raw_evidence.get("accepted_evidence_cards", ()), "card_id")
    if not accepted:
        accepted = ids(raw_evidence.get("validator_accepted_cards", ()), "card_id")
    card_lookup = report.get("sources", {}).get("card_work_ids", {})
    counts = collections.Counter()
    for card_id, card in cards.items():
        refs = references_for_card(card, evidence)
        if card_id not in accepted or digest(card) != digest(accepted[card_id]):
            issues.append({"kind": "report_card_not_equal_to_accepted_receipt", "card_id": card_id})
        handles = {ref.get("work_id") for ref in refs}
        reported = card_lookup.get(card_id)
        if reported and handles != (set(reported) if isinstance(reported, list) else {reported}):
            issues.append({"kind": "report_citation_points_to_wrong_work", "card_id": card_id})
        for source in card.get("sources", ()):
            counts["citations_checked"] += 1
            linked = link_identity(source.get("doi") or source.get("url"))
            for e in refs:
                anchor = receipts.anchor(e)
                if not source.get("quote") or anchor["quote_sha256"] != sha(source["quote"]):
                    continue
                counts["citations_with_matching_quote"] += 1
                location = f"artifact {anchor['artifact_id']} chars:{anchor['char_start']}-{anchor['char_end']}"
                matching_location = source.get("location") == location
                counts["citations_with_verified_locator"] += int(anchor["locator_verified"] and matching_location)
                if not matching_location:
                    issues.append({"kind": "report_printed_locator_differs_from_bound_range", "card_id": card_id})
                _, _, record = receipts.document(anchor["namespace"], anchor["artifact_id"])
                metadata = receipts.work.get((anchor["namespace"], e["work_id"]), {})
                if record.get("title") and metadata.get("title"):
                    counts["bibliography_titles_compared"] += 1
                    counts["bibliography_titles_agree"] += int(fold(record["title"]).casefold() == fold(metadata["title"]).casefold())
                if record.get("authors") and metadata.get("authors"):
                    counts["bibliography_bylines_compared"] += 1
                    names = lambda authors: [tuple(sorted(re.findall(r"\w+", str(n).casefold()))) for n in authors]
                    counts["bibliography_bylines_agree"] += int(names(record["authors"]) == names(metadata["authors"]))
                if anchor["source_date"] and record.get("publication_year"):
                    counts["bibliography_version_years_compared"] += 1
                    counts["bibliography_version_years_agree"] += int(str(record["publication_year"]) == anchor["source_date"][:4])
                counts["citations_with_displayed_authors"] += int(bool(source.get("authors")))
                counts["citations_with_displayed_year"] += int(bool(source.get("publication_year") or source.get("year")))
                credible = {link_identity(link) for link in (record.get("landing_url"), record.get("full_text_url")) if link}
                credible.update((item["namespace"], item["value"].casefold()) for item in record.get("identifiers", ()))
                linked_edition = ARXIV_VERSION.fullmatch(linked[1]) if linked and linked[0] == "arxiv" else None
                same_work = bool(linked_edition and linked_edition[1] == anchor["work_id"])
                if linked and (linked in credible or same_work):
                    counts["citations_with_matching_work_link"] += 1
                    if same_work and linked[1] == anchor["version"]:
                        counts["citations_with_matching_edition_link"] += 1
                elif linked:
                    issues.append({"kind": "report_citation_link_differs_from_bound_record", "card_id": card_id})
                if not anchor["locator_verified"]:
                    issues.append({"kind": "report_citation_claim_has_unverified_range", "card_id": card_id})
                break
            else:
                issues.append({"kind": "report_citation_without_bound_quote", "card_id": card_id})
    rendered = {}
    for role, spelling in (manifest.get("rendered_report_paths") or {}).items():
        path = Path(spelling).resolve()
        if not path.is_relative_to(scope.parent) or not path.is_file():
            continue
        rendered[role] = sha256(path.read_bytes()).hexdigest()
        if role in {"full", "default"} and path.suffix == ".md":
            content = fold(path.read_text(encoding="utf-8"))
            for card in cards.values():
                checks = (card["card_id"], card["document_title"], card["novelty_point_id"])
                if not all(fold(s) in content for s in checks):
                    issues.append({"kind": "rendered_report_reference_missing", "card_id": card["card_id"]})
    return issues, {"checked_report_files": checked_files, "rendered_report_sha256": rendered, **counts}


def p1_analysis(case, workspace, manifest=None):
    report = read(workspace / "report.json", {})
    raw_evidence = read(workspace / "evidence-cards.json", {})
    stored_reviews = read(workspace / "novelty-reviews.json", {})
    if not report and not raw_evidence and not stored_reviews:
        return [], [], {}, False, {}
    paper_input = read(workspace / "paper-input/others/paper.json", {})
    cutoff = calendar_date(paper_input.get("metadata") or {}, "cutoff_date", "cutoff",
                           "novelty_cutoff", "novelty_cutoff_date")
    receipts = Receipts(workspace, cutoff=cutoff)
    rounds = [read(file, {}) for file in sorted((workspace / "research-runs").rglob("attempt-*.json"))]
    result = {key: [r for item in rounds for r in item.get(key, ())]
              for key in ("read_results", "evidence", "card_generation_audit", "candidate_audit")}
    receipts.index(result["read_results"])
    receipts.index(stored_reviews)
    receipts.index(report)
    for directory in (workspace / "reviewer", workspace / "reviewer-checkpoints"):
        for file in directory.rglob("*.json"):
            receipts.index(read(file, {}))
    evidence = collect_evidence(result, report if report else stored_reviews)
    sources = report.get("sources", {})
    cards = ids(sources.get("cards", ()), "card_id")
    receipts.index_versions(raw_evidence.get("validator_sources_history", ()))
    runtime_id = (manifest or {}).get("runtime_run_id")
    validator_events = []
    if runtime_id:
        for stage_file in (workspace / "runtime" / safe_id(runtime_id) / "stages").glob("*_validate_evidence/output.json"):
            integrity = read(stage_file, {}).get("evidence_integrity", {})
            receipts.index_versions(integrity)
            validator_events.extend(integrity.get("failure_events", ()))
    if not report:
        reviews = stored_reviews.get("reviews", ())
        review_data = read(workspace / "reviewer/card-reviews.json", {}).get("card_reviews", ())
        approved = raw_evidence.get("validator_accepted_cards", ())
        interim_cards = ids(raw_evidence.get("raw_evidence_cards", ()), "card_id")
        interim_cards.update(ids(approved, "card_id"))
        review_ids = {e["evidence_id"] for review in reviews for e in review.get("review_evidence", ())}
        card_evidence_ids = {eid for card in approved for eid in card.get("evidence_ids", ())}
        link_ids = review_ids | card_evidence_ids
        anchors = [receipts.anchor(evidence[eid]) for eid in sorted(link_ids) if eid in evidence]
        status = {"report_emitted": False, "cutoff_day": cutoff, "partial_workflow_evidence_available": True,
                  "provisional_cards_built": len(interim_cards), "provisional_validator_accepted": len(approved),
                  "provisional_rejected_count": len(raw_evidence.get("rejected_evidence", ())),
                  "provisional_review_statuses": {p["novelty_point_id"]: p.get("status") for p in reviews},
                  "provisional_anchor_count": len(link_ids),
                  "provisional_anchors_bound": sum(a["locator_verified"] for a in anchors),
                  "provisional_anchors_exact": sum(a["match"] == "exact" for a in anchors),
                  "provisional_gate_a_passed": read(workspace / "integrity/gate-a.json", {}).get("validation_passed")}
        adjudication = {"validator_accepted_cards": approved, "validator_failure_events": validator_events,
                        "review_card_results": review_data}
        return [], [], stages(result, adjudication, receipts, interim_cards), False, status
    conclusions = report.get("conclusions", ())
    adopted = {cid for point in conclusions for w in point.get("highly_relevant_works", ()) for cid in w.get("card_ids", ())}
    known = ids(read(workspace / "novelty-points.json", {}).get("novelty_points", ()), "point_id")
    claims, issues = extract(case, "P1", receipts, cards, adopted, evidence, conclusions, sources.get("card_reviews", ()))
    excluded_ids = {row["card_id"] for row in raw_evidence.get("rejected_evidence", ())}
    rejected_cards = {card["card_id"]: card for card in raw_evidence.get("raw_evidence_cards", ())
                      if card["card_id"] in excluded_ids and card["card_id"] not in cards}
    rejected_claims, rejected_issues = extract(case, "P1", receipts, rejected_cards, set(), evidence, ())
    for claim in rejected_claims:
        claim["exclusion_scope"] = "validator_rejected_before_final_report"
    claims.extend(rejected_claims)
    for point in conclusions:
        if known and point["novelty_point_id"] not in known:
            issues.append({"kind": "report_unknown_point", "point_id": point["novelty_point_id"]})
    citation_issues, audit = report_receipt_issues(workspace, report, manifest or {}, cards, evidence, raw_evidence, receipts)
    issues.extend(citation_issues)
    audit.update({"point_attributions_checked": len(conclusions),
                  "point_attributions_valid": sum(point["novelty_point_id"] in known for point in conclusions)})
    for claim in claims:
        point = known.get(claim["point_id"], {})
        claim["target_features"] = point.get("technical_features_en") or point.get("technical_features", ())
    if report.get("paper_id") != case:
        issues.append({"kind": "report_paper_identity_mismatch"})
    covered = {p["novelty_point_id"] for p in conclusions if p.get("review_status") == "reviewed"}
    complete = bool(covered) and (covered == set(known) if known else len(covered) == len(conclusions))
    status = {"report_emitted": True, "cutoff_day": cutoff, "point_count": len(conclusions),
              "reviewed_points": len(covered), "adopted_card_ids": sorted(adopted),
              "partial_card_review_count": len(report.get("partial_card_reviews", ())),
              "execution_failure_count": len(report.get("execution_failures", ())),
              "citation_issue_count": len(report.get("citation_issues", ())),
              "missing_references_count": len(report.get("missing_references", ())), "report_audit": audit,
              "rejected_cards_with_audit": sorted(rejected_cards),
              "rejected_card_structural_issues": rejected_issues}
    adj = {"validator_accepted_cards": list(cards.values()), "metrics": {"gate_accepted_adopted_card_ids": sorted(adopted)},
           "review_card_results": sources.get("card_reviews", ()), "validator_failure_events": validator_events}
    return claims, issues, stages(result, adj, receipts, {**rejected_cards, **cards}), complete, status


def claim_signature(item):
    return digest((item["case_id"], item["work_id"], item["kind"], item["claim"],
                   sorted(((a.get("artifact_sha256"), a["char_start"], a["char_end"], a["quote_sha256"],
                            str(a["version"]).removeprefix(str(a.get("work_id") or item.get("work_id"))), a["source_date"]) for a in item["anchors"]), key=repr)))


def historical_grades():
    grades = {}
    translations = {"supported_component": "submechanism", "supported_full": "full_support"}
    for item in historical_data("evidence-audit.jsonl", lines=True):
        # Historical decisions without dated bound evidence cannot certify a new anchor.
        if item.get("review_source") != "agent-reviewed" or not item["anchors"] or not all(a["verified"] for a in item["anchors"]):
            continue
        status = item["audit_status"]
        grades[claim_signature(item)] = {
            "grade": translations.get(status, status), "supported_features": item.get("supported_features", ()),
            "partial_features": item.get("partial_features", ()), "reason": item["reason"], "source": "identical_historical_claim",
        }
    return grades


def assessments(directory, protocol):
    decisions = {}
    for file in sorted(directory.glob("decisions*.json")):
        group = read(file, {})
        for key, item in group.items():
            if key in decisions:
                raise ValueError(f"Duplicate independent decision {key}")
            if item.get("grade") not in protocol["judgments"]["claim_grade"] or not item.get("reason"):
                raise ValueError(f"Invalid independent decision {key}")
            source = "anchored_identical_cross_scope_assessment" if item.get("reused_from_exact_scope") else "independent_blinded_assessment"
            decisions[key] = {**item, "source": source}
    return decisions


def comparison_signature(row):
    fields = tuple(row["claim"].get(field) for field in ("feature_id", "relation", "reason", "source_context"))
    return digest((row["case_id"], row["point_id"], row["work_id"], fields, sorted(map(row_key, row["anchors"]), key=repr)))


def evaluate_claims(run, claims, issues, stage, complete, status, protocol, history, decisions, queue):
    public = []

    def independent_grade(claim):
        if claim["key"] in decisions:
            return decisions[claim["key"]]
        if claim["anchors"] and all(a["verified"] for a in claim["anchors"]):
            return history.get(claim_signature(claim))
        return None

    repeated_comparisons = {
        comparison_signature(claim): (claim["key"], grade)
        for claim in claims if claim["kind"] == "feature_comparison"
        if (grade := independent_grade(claim))
    }
    for claim in claims:
        key = claim["key"]
        grade = independent_grade(claim)
        if not grade and claim["kind"] == "card_reviewer_feature":
            proxy = repeated_comparisons.get(comparison_signature(claim))
            if proxy:
                known_key, known_grade = proxy
                grade = {**known_grade, "source": "same_run_exactly_repeated_comparison",
                         "independently_assessed_key": known_key}
        if grade and grade["grade"] in POSITIVE and not claim["binding_verified"]:
            if run.get("phase") == "P1" and claim["locator_verified"]:
                grade = {**grade, "content_only": True}
            else:
                raise ValueError(f"Positive independent assessment lacks verified identity/range/date {key}")
        if not grade and not claim["binding_verified"] and claim["anchors"] and (
                run.get("phase") != "P1" or not claim["locator_verified"]):
            reason = "Exact source locator verified but version/date unavailable or beyond cutoff." if claim["locator_verified"] else "Generated evidence could not be matched to the exact source and recorded read."
            grade = {"grade": "unknown", "reason": reason, "source": "receipt_validation", "supported_features": []}
        if not grade:
            queue[key] = {k: claim[k] for k in ("key", "case_id", "kind", "claim", "binding_verified", "anchors")}
            queue[key]["target_features"] = claim.get("target_features") or protocol["frozen_case_features"].get(claim["case_id"], {})
            grade = {"grade": "pending", "source": "pending", "supported_features": []}
        p = {k: v for k, v in claim.items() if k not in {"claim", "anchors", "target_features"}}
        p.update(grade)
        if run.get("phase") == "P1":
            p["claim_sha256"] = digest(claim["claim"])
        else:
            p["claim"] = claim["claim"]
        p["anchors"] = [{k: v for k, v in a.items() if k not in {"context", "quote"}} for a in claim["anchors"]]
        p.update({"physical_run_id": run["physical_run_id"], "phase": run.get("phase")})
        public.append(p)
    required = [p for p in public if p["adopted"] or p["kind"] in {"point_verdict", "report_summary", "feature_comparison"}]
    pending = [p for p in required if p["grade"] == "pending"]
    positive = [p for p in required if p["adopted"] and p["grade"] in POSITIVE and p["binding_verified"]]
    wrong = [p for p in required if p["grade"] in NEGATIVE]
    unbound = [p for p in required if p["anchors"] and not p["locator_verified"]]
    quality_ready = complete and not pending and not issues
    audited_artifact_present = bool(status.get("reviewer") or status.get("report_emitted") or public)
    by_card = collections.defaultdict(list)
    for row in public:
        if row["kind"].startswith("card_") and row["kind"] != "card_reviewer_feature" and row["card_id"]:
            by_card[row["card_id"]].append(row)
    point_grades = collections.defaultdict(collections.Counter)
    for row in required:
        point_grades[row["point_id"]][row["grade"]] += 1
    valid_card_grades = POSITIVE | {"accurate_nonfeature", "qualified_uncertainty"}
    fully_correct_built = [cid for cid, rows in by_card.items()
                           if all(r["grade"] in valid_card_grades and r["binding_verified"] for r in rows)]
    adopted_cards = set(status.get("adopted_card_ids", ()))
    fully_correct_adopted = adopted_cards.intersection(fully_correct_built)
    metrics = {
        "claim_review_complete": quality_ready,
        "workflow_review_complete": complete,
        "required_claim_count": len(required) if audited_artifact_present else None,
        "pending_count": len(pending) if audited_artifact_present else None,
        "semantic_wrong_count": len(wrong) if quality_ready else None,
        "semantic_unknown_count": sum(p["grade"] == "unknown" for p in required) if required else None,
        "binding_failure_count": len(unbound) if audited_artifact_present else None,
        "dated_binding_unavailable_count": (sum(p["locator_verified"] and not p["binding_verified"] for p in required)
                                           if audited_artifact_present else None),
        "source_date_verified_claim_count": sum(any(a["source_date"] and a["locator_verified"] for a in p["anchors"])
                                                for p in required) if audited_artifact_present else None,
        "content_assessed_count": sum(p["grade"] != "pending" for p in required) if audited_artifact_present else None,
        "content_grade_counts": dict(collections.Counter(p["grade"] for p in required)) if audited_artifact_present else None,
        "point_content_grade_counts": {point: dict(grades) for point, grades in point_grades.items()},
        "semantic_errors_observed_count": len(wrong) if audited_artifact_present else None,
        "content_supported_work_ids_observed": sorted({p["work_id"] for p in required if p["adopted"] and p["work_id"]
                                                      and p["locator_verified"] and p["grade"] in POSITIVE}),
        "verified_adopted_work_ids": sorted({p["work_id"] for p in positive if p["work_id"]}) if quality_ready else None,
        "verified_adopted_work_ids_observed": sorted({p["work_id"] for p in positive if p["work_id"]}),
        "supported_features": sorted({f for p in positive for f in p.get("supported_features", [])}) if quality_ready else None,
        "partial_features": sorted({f for p in positive for f in p.get("partial_features", [])}) if quality_ready else None,
        "fully_correct_card_ids": sorted(fully_correct_adopted) if quality_ready else None,
        "fully_correct_built_card_ids_observed": sorted(fully_correct_built),
        "structural_issues": issues, "by_work": stage, "stages": status,
    }
    if run.get("phase") == "P1":
        metrics["report_audit_status"] = ("not_emitted" if not status.get("report_emitted") else
                                          "structural_issue" if issues else "structurally_checked_semantic_pending"
                                          if pending else "structurally_checked")
        metrics["report_audit"] = status.get("report_audit")
    return public, metrics


def p1_runs(root):
    native = {path.parent: read(path, {}) for path in sorted(root.glob("*/run.json"))}
    for sample in read(EXP / "p1-inputs.json", {}).get("samples", ()):
        paper = sample["paper_id"]
        initial = root / f'{sample["run_number"]:04d}'
        deferred = [p for p, row in native.items() if p != initial and row.get("paper_id") == paper]
        for attempt, directory in enumerate([initial, *deferred], 1):
            manifest = native.get(directory, {})
            key = sample["physical_run_id"] if attempt == 1 else f'p1-{sample["sample_id"]}-{attempt:02d}'
            workspace = directory / paper
            result = read(directory / "result.json", {})
            runtime_id = manifest.get("runtime_run_id")
            runtime = read(workspace / "runtime" / safe_id(runtime_id) / "summary.json", {}) if runtime_id else {}
            status = {"run_state": manifest.get("status", "not_started"), "report_emitted": False,
                      "last_completed_stage": runtime.get("last_completed_stage"),
                      "result_available": bool(result), "attempt": attempt,
                      "execution_failure_count": len(runtime.get("errors", ())) if runtime else None}
            yield {"phase": "P1", "case_id": paper, "physical_run_id": key}, workspace, status, manifest

def archive_event_mappings(cells, metrics):
    old_nominal = {r["nominal_cell_id"]: (r["case_id"], r["strategy"], r["requested_K"], r["downstream_repeat"])
                   for r in historical_data("cells.jsonl", lines=True)}
    new_nominals = collections.defaultdict(list)
    for row in cells:
        address = (row["case_id"], row["strategy"], row["requested_K"], row["downstream_repeat"])
        new_nominals[address].append(row)
    count = collections.Counter()
    for old in historical_data("failure-chains.jsonl", diagnosis=True, lines=True):
        event = old["event_source"]
        count[event] += 1
        work = old["work_id"]
        exact_history = [(r["artifact_sha256"], span) for r in old["read_receipts"] for span in r["support"]
                         if span["binding"] == "exact" and isinstance(span["char_start"], int)]
        mapped = collections.defaultdict(list)
        for nominal in old["nominal_cell_ids"]:
            for replacement in new_nominals[old_nominal[nominal]]:
                mapped[replacement["physical_run_id"]].append(replacement)
        run_evaluations = []
        for key, rows in sorted(mapped.items()):
            metric = metrics.get(key, {})
            selected = any(work in row.get("selected_ids", ()) for row in rows)
            trace = metric.get("by_work", {}).get(work, {})
            passed = bool(trace.get("valid_card_ids"))
            adopted = bool(trace.get("adopted_card_ids"))
            verified = work in (metric.get("verified_adopted_work_ids_observed") or ())
            counterfactual = None
            if not selected:
                disposition = "not_in_frozen_head"
            elif not metric.get("stages") or metric["stages"].get("run_state") is None and not trace:
                disposition = "awaiting_run_or_receipts"
            elif not trace and metric["stages"].get("run_state") != "completed":
                disposition = "interrupted_without_work_stage_evidence"
            elif verified:
                disposition = "independently_verified_adoption" if metric["stages"].get("run_state") == "completed" else "verified_partial_gate_retention"
            elif adopted:
                disposition = "adopted_independent_grade_pending_or_not_supported"
            elif passed:
                disposition = "validated_not_finally_adopted"
            elif trace.get("built_card_ids"):
                disposition = "built_not_validated"
            elif trace.get("read_ids"):
                disposition = "read_without_built_card"
            else:
                disposition = "no_read_observation"
            if old["classification"] == "drafted_builder_rejected":
                counterfactual = ("Bound replacements may be admitted by the new exact-quotation protocol. The old invalid "
                                  "coordinates remain invalid. A new run must actually issue a bound card.")
            elif old["classification"] == "built_identity_block":
                counterfactual = ("Version-aware identity separates latest discovery metadata from cited version. A matched "
                                  "historical source and its bound read must still pass independently.")
            matches = sorted({span["quote_sha256"] for artifact_hash, span in exact_history
                              for current in trace.get("observed_windows", ())
                              if current["artifact_sha256"] == artifact_hash
                              and current["char_start"] <= span["char_start"] < span["char_end"] <= current["char_end"]})
            run_evaluations.append({"physical_run_id": key, "phase": rows[0]["phase"],
                                    "nominal_cell_ids": sorted(row["nominal_cell_id"] for row in rows),
                                    "selected": selected, "disposition": disposition, "stage_evidence": trace,
                                    "historical_exact_support_seen": matches if metric.get("stages") else None,
                                    "counterfactual_limit": counterfactual})
        anchors = [{k: r.get(k) for k in ("artifact_id", "artifact_sha256", "read_id", "char_start", "char_end", "role")}
                   for r in old["read_receipts"]]
        yield {"old_physical_run_id": old["physical_run_id"], "old_nominal_cell_ids": old["nominal_cell_ids"],
               "case_id": old["case_id"], "work_id": work, "event_source": event, "classification": old["classification"],
               "mechanism": old["mechanism"], "historical_support": old["independent_support"],
               "historical_version": old["material_version"], "historical_cutoff": old["cutoff"],
               "historical_exact_support_anchor_count": len(exact_history), "historical_read_anchors": anchors,
               "is_distdgl": old["case_id"] == "dsgnn" and work == "2010.05337", "current_run_evaluations": run_evaluations}
    if count != {"no_successful_card": 35, "identity_audit": 7}:
        raise ValueError(f"Historical event count drifted {dict(count)}")


def sample_candidates(cells):
    old_support = {(r["case_id"], r["work_id"]): r for r in historical_data("evaluation/support.jsonl", lines=True)}
    ranks = collections.defaultdict(dict)
    for row in cells:
        if row.get("phase") != "P2" or row["downstream_repeat"] != 1:
            continue
        for rank, work in enumerate(row.get("selected_ids", ()), 1):
            case = row["case_id"]
            ranks[case][work] = min(rank, ranks[case].get(work, rank))
    sample = []
    for case, choices in sorted(ranks.items()):
        for left, right in ((1, 4), (5, 8), (9, 16)):
            ordered = sorted((w for w, rank in choices.items() if left <= rank <= right),
                             key=lambda w: sha(f"{case}\0{w}"))
            for w in ordered[:2]:
                old = old_support.get((case, w), {})
                sample.append({"case_id": case, "work_id": w, "min_historical_rank": choices[w], "rank_band": [left, right],
                               "historical_source_grade": old.get("grade"), "historical_source_reviewed": bool(old.get("audited")),
                               "historical_source_support": old.get("supported_features"), "historical_partial_features": old.get("partial_features"),
                               "version": old.get("version"), "evaluation_status": "frozen_historical_grade" if old.get("audited") else "unknown"})
    return sample


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cells", type=Path, default=EXP / "cells.jsonl")
    parser.add_argument("--runs", type=Path, default=EXP / "runs.jsonl")
    parser.add_argument("--skip-p1", action="store_true", help="Audit only the selected frozen matrix")
    parser.add_argument("--p1-root", type=Path, default=P1)
    parser.add_argument("--frozen-root", type=Path, default=FROZEN)
    parser.add_argument("--publication", type=Path, default=EXP / "evaluation")
    parser.add_argument("--private", type=Path, default=PRIVATE)
    args = parser.parse_args()
    global_history = read(EXP / "evaluation/protocol.json")
    cells = list(jsonl(args.cells))
    groups = {row["physical_run_id"]: row for row in cells}
    completed_runs = {row["physical_run_id"]: row for row in jsonl(args.runs) if row["physical_run_id"] in groups}
    for item in global_history["provenance_sources"]:
        if sha(archive_bytes(item["commit"], item["path"]).decode("utf-8")) != item["sha256"]:
            raise ValueError("Frozen assessment archive digest has drifted")
    pools = historical_data("freeze/pools.json")
    mats = historical_data("materials/index.json")["works"]
    parsers = historical_data("materials/reader-verification.json")
    decisions = assessments(args.publication, global_history)
    history = historical_grades()
    queue, metrics, audits = {}, {}, []

    def register(row, analysis):
        publication, metric = evaluate_claims(row, *analysis, global_history, history, decisions, queue)
        audits.extend(publication)
        metrics[row["physical_run_id"]] = metric

    for key, row in sorted(groups.items()):
        run_root = args.frozen_root / safe_id(key)
        store = run_root / "store"
        workspaces = [path.parent.parent for path in sorted(store.glob("*/references/list.json"))]
        native = completed_runs.get(key)
        if len(workspaces) > 1:
            register(row, ([], [{"kind": "ambiguous_formal_read_store"}], {}, False, {}))
            continue
        try:
            claims, issues, stage, complete, status = frozen_analysis(
                row, run_root / "raw", workspaces[0] if workspaces else None, pools, mats, parsers)
        except (OSError, EOFError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            register(row, ([], [{"kind": "unreadable_raw_receipt", "error_type": type(exc).__name__}], {},
                           False, {"run_state": (native or {}).get("status")}))
            continue
        if native:
            status["run_state"] = native.get("status")
        elif status.get("reviewer"):
            status["run_state"] = "raw_adjudication_available_awaiting_run_receipt"
        complete = bool(native and native.get("status") == "completed" and complete)
        register(row, (claims, issues, stage, complete, status))
    for run, workspace, native_status, manifest in (() if args.skip_p1 else p1_runs(args.p1_root)):
        terminal = native_status["run_state"] in ("SUCCESS", "FAILED", "INTERRUPTED")
        try:
            claims, issues, stage, complete, analysis_status = p1_analysis(run["case_id"], workspace, manifest) if terminal else ([], [], {}, False, {})
        except (OSError, json.JSONDecodeError, UnicodeDecodeError) as exc:
            register(run, ([], [{"kind": "unreadable_report_receipt", "error_type": type(exc).__name__}], {},
                           False, native_status))
            continue
        register(run, (claims, issues, stage, complete, {**native_status, **analysis_status}))
    args.private.mkdir(parents=True, exist_ok=True, mode=0o700)
    work_once(args.private / "blinded-claims.jsonl", (queue[key] for key in sorted(queue)))
    work_once(args.publication / "claim-audit.jsonl", audits)
    write(args.publication / "metrics.json", metrics)
    work_once(args.publication / "historical-events.jsonl", archive_event_mappings(cells, metrics))
    write(args.publication / "frozen-source-sample.json", sample_candidates(cells))
    observed = sum(bool(r["stages"].get("reviewer") or r["stages"].get("report_emitted")) for r in metrics.values())
    print(f"Audited final artifacts in {observed}/{len(metrics)} runs. "
          f"Independent blinded queue has {len(queue)} unique pending assertions across {len(audits)} recorded claims.")


if __name__ == "__main__":
    main()
