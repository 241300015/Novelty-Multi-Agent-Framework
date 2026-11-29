"""Create a blinded technical review, bind its decisions and evaluate the next-stage gate."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "backend" / "src")]
EXPERIMENT = ROOT / "docs/experiments/evidence-loss-repair"
RAW = ROOT / "outputs/evidence-loss-exact"
SCRATCH = ROOT / "outputs/evidence-loss-assessment"
SCENES = {"sketch": ("sketch-dbh", "FB4"), "vit": ("dev-01", "A"), "dsgnn": ("dsgnn", "A")}
POSITIVE = {"supported_submechanism", "supported_full"}
ISSUES = {"unsupported", "overstrong", "wrong_attribution", "boundary_violation"}
GRADES = POSITIVE | ISSUES | {
    "accurate_nonfeature", "qualified_uncertainty", "unknown",
    "no_evidence_reasonable", "no_evidence_overrestrictive", "no_evidence_uncertain",
}


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def lines(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.exists() else []


def save(path, value, *, jsonl=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    if jsonl:
        data = "".join(json.dumps(r, ensure_ascii=False, sort_keys=True) + "\n" for r in value)
    else:
        data = json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    temporary.write_text(data, encoding="utf-8")
    temporary.replace(path)


def digest(value):
    if not isinstance(value, str):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def quote_anchor(claim, reads, works, materials, eligible_works, cutoff):
    from novelty_agent_framework.tools.evidence_card_builder import normalize_quote_whitespace

    read_id = claim.get("provenance", {}).get("read_id")
    original = reads.get(read_id, {})
    locator = claim.get("locator") or {}
    left, right = locator.get("char_start"), locator.get("char_end")
    work_handle = claim["work_id"]
    arxiv = works.get(work_handle, {}).get("arxiv_id")
    material = materials.get(arxiv, {})
    extent = original.get("role")
    version_date = material.get("abstract_date" if extent == "abstract" else "body_date")
    actual = None
    if original and left is not None and right is not None:
        start = original["char_start"]
        if start <= left < right <= original["char_end"]:
            actual = original["text"][left-start:right-start]
    matched = (
        actual is not None and normalize_quote_whitespace(actual)
        == normalize_quote_whitespace(claim["quote"])
    )
    verified = bool(matched and original["work_id"] == work_handle and work_handle in eligible_works
                    and original["artifact_id"] == claim["artifact_id"]
                    and version_date and version_date <= cutoff)
    return {
        "read_id": read_id, "artifact_id": claim["artifact_id"], "arxiv_id": arxiv,
        "work_id": work_handle, "artifact_sha256": original.get("sha256"),
        "char_start": left, "char_end": right, "quote_sha256": digest(claim["quote"]),
        "actual_excerpt_sha256": digest(actual) if actual is not None else None,
        "match": "exact" if actual == claim["quote"] else "typography_whitespace" if matched else "unbound",
        "version": material.get("version"), "version_date": version_date, "extent": extent,
        "verified": verified, "text": actual,
    }


def add(queue, bindings, *, case, arxiv_id, kind, text, anchors, replay, outcome, stage, item_ref=None):
    anchors = list(anchors)
    key = digest([case, arxiv_id, kind, text,
                  [(a["quote_sha256"], a["read_id"], a["verified"]) for a in anchors]])
    queue[key] = {"blind_id": key, "case": case, "arxiv_id": arxiv_id, "kind": kind,
                  "statement": text, "anchors": anchors}
    binding = {"blind_id": key, "replay_id": replay, "stage": stage, "item_ref": item_ref,
               "validator_accepted": outcome}
    if binding not in bindings[replay]:
        bindings[replay].append(binding)


def matches_card(draft, card):
    return all(draft[k] == card[k] for k in ("main_contribution", "overlaps", "differences"))


def collect(historical, experiment, data_root, scratch):
    from scripts.evidence_loss.snapshots import load_snapshots
    from novelty_agent_framework.tools.evidence_card_builder import (
        _find_quote_span, normalize_quote_whitespace,
    )

    snapshots = load_snapshots(historical)
    prior = historical / "docs/experiments/retrieval-return-count"
    pools = read(prior / "freeze/pools.json")
    materials = read(prior / "materials/index.json")["works"]
    runs = lines(experiment / "runs.jsonl")
    queue, bindings, capsules = {}, defaultdict(list), {}
    for scenario, snapshot in snapshots.items():
        case, strategy = SCENES[scenario]
        pool = pools[case][strategy]
        works = {row["work_id"]: row for row in pool["works"].values()}
        capsules[case] = [{"arxiv_id": works[s["work_id"]]["arxiv_id"], "title": materials[works[s["work_id"]]["arxiv_id"]]["title"],
                           "text": s["text"], "read_id": s["read_id"], "date": materials[works[s["work_id"]]["arxiv_id"]]["abstract_date"]}
                          for s in snapshot.reads]
    for run in runs:
        if run["stage"] != "terminal":
            continue
        rid = run["replay_id"]
        bundle = data_root / rid
        case, strategy = SCENES[run["scenario"]]
        pool = pools[case][strategy]
        snapshot = snapshots[run["scenario"]]
        works = {row["work_id"]: row for row in pool["works"].values()}
        reads = {row["read_id"]: row for row in snapshot.reads}
        eligible_works = {row["work_id"] for row in snapshot.reads}
        result_path = bundle / "research-result.json"
        if not result_path.exists():
            continue
        result = read(result_path)
        if result.get("read_results") != snapshot.reads:
            raise ValueError(f"{rid} changed the frozen actual-read set")
        validator_path = bundle / "validator.json"
        validator = read(validator_path) if validator_path.exists() else {}
        accepted = validator.get("accepted_card_ids", [])
        evidence = {row["evidence_id"]: row for row in result["evidence"]}
        cards = result["evidence_cards"]
        for card in cards:
            sources = [evidence[ident] for ident in card["evidence_ids"]]
            card_id = card["card_id"]
            anchors = [quote_anchor(item, reads, works, materials, eligible_works, pool["last_day"]) for item in sources]
            unique = {a["arxiv_id"] for a in anchors}
            if len(unique) != 1 or not all(a["verified"] for a in anchors):
                raise ValueError(f"{rid} built card {card_id} crosses the frozen evidence boundary")
            arxiv, = unique
            staple = dict(case=case, arxiv_id=arxiv, replay=rid, outcome=card_id in accepted,
                          stage="built", item_ref=card_id)
            statements = [("main_contribution", card["main_contribution"])]
            statements += [("overlap", s) for s in card["overlaps"]]
            statements += [("difference", s) for s in card["differences"]]
            for kind, statement in statements:
                add(queue, bindings, kind=kind, text=statement, anchors=anchors, **staple)
            # Evidence IDs may be reused. Preserve the interpretation associated with each accepted draft quote.
            for item, anchor in zip(sources, anchors, strict=True):
                add(queue, bindings, kind="interpretation", text=item["interpretation"], anchors=[anchor], **staple)
        drafts_path = bundle / "card-drafts.json"
        drafts = read(drafts_path) if drafts_path.exists() else []
        for i, draft in enumerate(drafts):
            stage = "draft" if i == 0 else "correction"
            if draft.get("no_evidence_reason"):
                add(queue, bindings, case=case, arxiv_id=None, kind="no_evidence_reason",
                    text=draft["no_evidence_reason"], anchors=[], replay=rid, outcome=False, stage=stage)
            for j, source in enumerate(draft["cards"]):
                bound_card = next((card for card in cards if matches_card(source, card)), None)
                if bound_card:
                    for quote in source["quotes"]:
                        claim = next((evidence[k] for k in bound_card["evidence_ids"]
                                      if normalize_quote_whitespace(evidence[k]["quote"]) ==
                                      normalize_quote_whitespace(quote["quote"])), None)
                        if claim and claim["interpretation"] == quote["interpretation"]:
                            continue
                        if claim:
                            anchor = quote_anchor(claim, reads, works, materials, eligible_works, pool["last_day"])
                            add(queue, bindings, case=case, arxiv_id=anchor["arxiv_id"], kind="interpretation",
                                text=quote["interpretation"], anchors=[anchor], replay=rid,
                                outcome=bound_card["card_id"] in accepted, stage=stage,
                                item_ref=bound_card["card_id"])
                    continue
                anchors = []
                for quote in source["quotes"]:
                    hits = []
                    for receipt in snapshot.reads:
                        try:
                            a, b = _find_quote_span(quote["quote"], receipt["text"])
                        except ValueError:
                            continue
                        identity = works[receipt["work_id"]]["arxiv_id"]
                        actual = receipt["text"][a:b]
                        hits.append({"read_id":receipt["read_id"], "artifact_id":receipt["artifact_id"],
                                     "char_start":a+receipt["char_start"], "char_end":b+receipt["char_start"],
                                     "arxiv_id": identity, "work_id":receipt["work_id"],
                                     "artifact_sha256": receipt["sha256"], "quote_sha256":digest(quote["quote"]),
                                     "actual_excerpt_sha256":digest(actual), "version": materials[identity]["version"],
                                     "version_date":materials[identity]["abstract_date"], "extent":"abstract",
                                     "verified":True, "match":"exact" if quote["quote"]==actual else "typography_whitespace", "text":actual})
                    hit_works = {h["arxiv_id"] for h in hits}
                    if len(hit_works) == 1:
                        anchor = hits[0]
                    else:
                        anchor = {"quote_sha256":digest(quote["quote"]), "text":quote["quote"],
                                  "verified":False, "arxiv_id":None, "read_id":None,
                                  "match":"ambiguous" if hit_works else "unbound"}
                    anchors.append(anchor)
                unique = {a["arxiv_id"] for a in anchors if a["verified"]}
                arxiv = next(iter(unique)) if len(unique) == 1 else None
                staple = dict(case=case, arxiv_id=arxiv, replay=rid, outcome=False, stage=stage, item_ref=j)
                for field, sequence in (("main_contribution", [source["main_contribution"]]),
                                        ("overlap", source["overlaps"]), ("difference", source["differences"])):
                    for statement in sequence:
                        add(queue, bindings, kind=field, text=statement, anchors=anchors, **staple)
                for quote, anchor in zip(source["quotes"], anchors, strict=True):
                    add(queue, bindings, kind="interpretation", text=quote["interpretation"], anchors=[anchor], **staple)
    save(scratch / "blind-claims.jsonl", (queue[k] for k in sorted(queue)), jsonl=True)
    save(scratch / "blind-reads.json", capsules)
    return queue, bindings


def public_statement(text, sources):
    # Preserve full technical assessments while protecting lengthy third-party spans.
    for source in sources:
        words = source.split()
        for i in range(max(0, len(words)-23)):
            span = " ".join(words[i:i+24])
            if span in text:
                text = text.replace(span, "[source-span " + digest(span)[:12] + "]")
    return text


def publish(experiment, queue, bindings, scratch):
    decision_directory = experiment / "assessment"
    decisions = {}
    for path in sorted(decision_directory.glob("decisions*.json")):
        patch = read(path)
        if decisions.keys() & patch.keys():
            raise ValueError("Duplicate semantic decision id")
        decisions.update(patch)
    cases = read(scratch / "blind-reads.json")
    rubric = read(experiment / "replay-rubric.json")
    result = []
    for rid, items in bindings.items():
        for mapping in items:
            blind = queue[mapping["blind_id"]]
            code = decisions.get(blind["blind_id"], {})
            grade = code.get("grade", "pending")
            article = blind["arxiv_id"]
            if grade != "pending" and grade not in GRADES:
                raise ValueError("Unknown claim grade")
            if grade in POSITIVE and (not article or not code.get("feature_ids") or not code.get("source_read_ids")):
                raise ValueError("Positive decision requires a bibliographic identifier, feature and source")
            if grade in ISSUES and not code.get("issue_tag"):
                raise ValueError("Adverse decision requires an issue tag")
            if grade != "pending" and not code.get("why"):
                raise ValueError("Record the independent scientific reason")
            if not set(code.get("feature_ids", ())).issubset(rubric["features"][blind["case"]]):
                raise ValueError("The technical feature does not belong to this case")
            capsules = cases[blind["case"]]
            verified_read_ids = {r["read_id"] for r in capsules}
            if not set(code.get("source_read_ids", ())).issubset(verified_read_ids):
                raise ValueError("Decision cites a read outside the frozen evidence")
            if grade in POSITIVE and not set(code["source_read_ids"]).issubset({r["read_id"] for r in capsules if r["arxiv_id"] == article}):
                raise ValueError("Positive judgment cited a different work")
            public = {**mapping, "case": blind["case"], "arxiv_id": article, "kind": blind["kind"],
                      "statement_sha256":digest(blind["statement"]),
                      "statement":public_statement(blind["statement"], [s["text"] for s in capsules]),
                      "grade":grade, "review_source":"agent-reviewed" if code else "pending",
                      "decision":code,
                      "anchors":[{k:v for k,v in a.items() if k!="text"} for a in blind["anchors"]]}
            result.append(public)
    save(experiment / "evidence-audit.jsonl", result, jsonl=True)
    counts = Counter(row["grade"] for row in result)
    return len(queue), len(result), counts


def adjudicated_gate(experiment):
    protocol = read(experiment / "protocol.json")
    runs = {row["replay_id"]:row for row in lines(experiment / "runs.jsonl") if row["stage"] == "terminal"}
    audit = lines(experiment / "evidence-audit.jsonl")
    source = defaultdict(list)
    for item in audit:
        source[item["replay_id"]].append(item)
    outcomes = {}
    for scene, repeat, *arms in protocol["terminal"]["order"]:
        for arm in arms:
            key = f"{scene}-{arm.lower()}-r{repeat}"
            run = runs.get(key)
            measures = source[key]
            allowed = bool(run and run["status"] == "completed")
            verified = set()
            issues = set()
            for m in measures:
                grade = m["grade"]
                decision = m["decision"]
                if grade in POSITIVE and m["stage"] == "built" and any(a["verified"] for a in m["anchors"]):
                    verified.update((m["arxiv_id"], feature, grade) for feature in decision["feature_ids"])
                if grade in ISSUES:
                    issues.add((m["arxiv_id"], decision["issue_tag"]))
            outcomes[key] = {
                "terminal_status":run["status"] if run else "unrun",
                "interpretable":allowed and bool(measures) and not any(m["grade"] == "pending" for m in measures),
                "valid_mechanisms":sorted(verified),
                "new_claim_issue_codes":sorted(issues,key=lambda v:(v[0] or "",v[1])),
                "valid_works":sorted({a[0] for a in verified}),
                "bound_builder_cards":run.get("built_cards",0) if run else None,
                "validator_accepted_cards":run.get("validator_accepted_cards",0) if run else None,
            }
    paired, gains, new_issues = [], defaultdict(list), []
    for scene in SCENES:
        for repeat in (1,2):
            base, trial = (outcomes[f"{scene}-{arm}-r{repeat}"] for arm in ("r0","r1"))
            early = {tuple(v) for v in base["valid_mechanisms"]}
            later = {tuple(v) for v in trial["valid_mechanisms"]}
            added, lost = later-early, early-later
            issues = set(map(tuple,trial["new_claim_issue_codes"])) - set(map(tuple,base["new_claim_issue_codes"]))
            if issues:
                new_issues.append({"scene": scene, "repeat":repeat, "issues":sorted(issues,key=lambda v:(v[0] or "",v[1]))})
            if added and not lost:
                gains[scene].append({x[1] for x in added})
            paired.append({"scene":scene, "repeat":repeat, "gained":sorted(added),
                           "lost":sorted(lost), "r0_count":len(early),"r1_count":len(later),
                           "valid_pair":base["interpretable"] and trial["interpretable"]})
    affirmed = {s:sorted(v[0] & v[1]) for s,v in gains.items()
                if s in {"sketch","vit"} and len(v)==2 and v[0]&v[1]}
    no_boundary = not any(code[1] == "boundary_violation" for out in outcomes.values() for code in out["new_claim_issue_codes"])
    valid_count = sum(o["interpretable"] for o in outcomes.values())
    proceed = bool(valid_count == 12 and affirmed and not new_issues and no_boundary)
    gate = {"proceed":proceed,"normal_evaluated_replays":valid_count,"expected_replays":12,
            "replicated_positive_features":affirmed,"issues_unique_to_r1_pairs":new_issues,
            "paired_comparisons":paired,"per_run":outcomes,"boundary_checks_passed":no_boundary,
            "applied_rule":"Same rubric and bound Builder cards. Require a repeated positively gained feature in one positive scene, no matched mechanism loss within those repeats, and no new R1 issue."}
    return gate


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("queue", "report", "gate"))
    parser.add_argument("--historical", type=Path, default=ROOT.parent / "retrieval-return-count")
    parser.add_argument("--experiment", type=Path, default=EXPERIMENT)
    parser.add_argument("--private", type=Path, default=RAW)
    parser.add_argument("--scratch", type=Path, default=SCRATCH)
    args = parser.parse_args()
    exp = args.experiment
    if args.mode != "gate":
        queue, bindings = collect(args.historical, exp, args.private, args.scratch)
        if args.mode == "queue":
            print(len(queue), "blinded decisions")
            return
        count, mapping_count, grades = publish(exp, queue, bindings, args.scratch)
        print(count, "blinded decisions,", mapping_count, "claim measurements", dict(grades))
    gate = adjudicated_gate(exp)
    save(exp / "assessment/gate.json", gate)
    print("conditional tasks", "opened" if gate["proceed"] else "held", f'({gate["normal_evaluated_replays"]}/12 adjudicated)')


if __name__ == "__main__":
    main()
