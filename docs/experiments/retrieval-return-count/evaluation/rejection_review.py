"""Evaluate explicit post-reading rejections against the locked independent support sample."""
from collections import defaultdict
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
POSITIVE = {"full_support", "submechanism"}

def load(path, default=None):
    return json.loads(path.read_text()) if path.exists() else default

def rows(path):
    return [json.loads(line) for line in path.read_text().splitlines() if line.strip()]

def sha(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

def write(path, records):
    text = "".join(json.dumps(item, ensure_ascii=False, sort_keys=True)+"\n" for item in records)
    tmp = path.with_suffix(path.suffix+".part")
    tmp.write_text(text)
    tmp.replace(path)

def events(run, case, selected, support, decisions):
    raw_dir = ROOT / "raw" / run
    res = load(raw_dir/"research-result.json")
    if res is None:
        return [], []
    aliases = {}
    for bundle in res["research_bundles"]:
        for work in bundle["works"]:
            ids = {i["value"].split("v")[0] for i in work["identifiers"] if i["namespace"]=="arxiv"}
            if len(ids)==1:
                aliases[work["work_id"]] = ids.pop()
    audited = {i:support[case,i] for i in selected if (case,i) in support}
    reads = defaultdict(list)
    for r in res["read_results"]:
        if r["char_end"]>r["char_start"]:
            reads[aliases.get(r["work_id"],r["work_id"])].append({
                "role":"researcher","read_id":r["read_id"],"content":r["role"],
                "char_start":r["char_start"],"char_end":r["char_end"]})
    evidence = {e["evidence_id"]:aliases.get(e["work_id"],e["work_id"]) for e in res["evidence"]}
    cards = {c["card_id"]:{evidence[e] for e in c["evidence_ids"]} for c in res["evidence_cards"]}
    outcome = load(raw_dir/"outcome.json",{})
    failures = [f["code"] for f in res.get("execution_failures",[])]
    if outcome.get("status") not in (None,"completed"):
        failures = list(dict.fromkeys([*failures,outcome["status"]]))
    ad = load(raw_dir/"adjudication.json",{})
    validation = ad.get("validator") or load(raw_dir/"validator.json",{})
    review = ad.get("review_card_results")
    if review is None:
        review = load(raw_dir/"reviewer.json",{}).get("review_card_results",[])
    observed = set()
    for row in review:
        for r in (row.get("review") or {}).get("reader_observations",[]):
            if r["read_id"] in observed or r["char_end"]<=r["char_start"]:
                continue
            observed.add(r["read_id"])
            reads[aliases.get(r["work_id"],r["work_id"])].append({
                "role":"reviewer","read_id":r["read_id"],"content":"artifact",
                "char_start":r["char_start"],"char_end":r["char_end"]})
    read_by_id={r["read_id"]:r for r in res["read_results"]}
    def active_grounding(card_id,work):
        card=next((c for c in res["evidence_cards"] if c["card_id"]==card_id),None)
        if card is None:return []
        matched=[]
        for e in res["evidence"]:
            if e["evidence_id"] not in card["evidence_ids"] or evidence[e["evidence_id"]]!=work:
                continue
            pr=e["provenance"]; read=read_by_id.get(pr.get("read_id"))
            if not read or read["work_id"]!=e["work_id"] or read["artifact_id"]!=e["artifact_id"]:continue
            begin,end=pr["quote_char_start"],pr["quote_char_end"]
            if read["char_start"]<=begin<end<=read["char_end"] and read["text"][begin-read["char_start"]:end-read["char_start"]]==e["quote"]:
                matched.append(dict(evidence_id=e["evidence_id"],read_id=read["read_id"],artifact_id=e["artifact_id"],
                                    char_start=begin,char_end=end,quote_sha256=hashlib.sha256(e["quote"].encode()).hexdigest()))
        return matched
    output=[]
    def add(works, stage, anchor, statement, category, incorrect, reason):
        for w in sorted(works & set(audited)):
            if not reads[w]:
                continue
            key=sha([run,w,stage,anchor,statement])
            record=dict(physical_run_id=run,case_id=case,work_id=w,stage=stage,anchor=anchor,
                        statement=statement,category=category,incorrect=incorrect,audit_reason=reason,
                        decision_key=key,confirmed_technical_false_exclusion=None,read_ids=[r["read_id"] for r in reads[w]],
                        version=audited[w]["version"],source_grade=audited[w]["grade"],
                        source_passages=audited[w]["passages"])
            decision=decisions.get(key)
            if decision:
                record.update({n:decision[n] for n in ("category","incorrect","audit_reason","review_source","confirmed_technical_false_exclusion")})
                if record["confirmed_technical_false_exclusion"]:
                    record["supported_card_citations"]=active_grounding(anchor,w)
                    if not record["supported_card_citations"]:
                        raise ValueError("An operational false exclusion needs a verified cited passage")
            output.append(record)
    for row in validation.get("rejected_cards",[]):
        card_id = row["card_id"]
        add(cards.get(card_id,set()),"validator",card_id," | ".join(row["reasons"]),
            "card_field_or_provenance_rejection",False,
            "Field, provenance, and bibliographic checks concern this card. They make no technical irrelevance judgment about its paper.")
    for row in review:
        decision=row.get("review") or {}
        if decision.get("status")=="reviewed" and decision.get("support_status")=="unusable":
            card=row["card_id"]
            add(cards.get(card,set()),"reviewer_card",card,decision["support_reason"],"specific_card_unusable_pending_review",None,
                "Review the claim, read range, source passage and stated grounds before deciding whether an actionable feature was incorrectly denied.")
    # Only discard actions recorded by the point harness are explicit. A card
    # absent from the final subset has no implied discard reason.
    for point in ad.get("point_reviews_before_gate",[]):
        state=point.get("summary_harness_state") or {}
        for card in state.get("discarded_card_ids",[]):
            add(cards.get(card,set()),"reviewer_summary",card,
                point.get("verdict_reason") or "Explicit summary discard without an individual reason",
                "explicit_summary_discard_pending_review",None,
                "Discarding a card does not alone establish an incorrect claim about the paper.")
    # Individual prose decisions are coded only after an unambiguous paper scope
    # and exact statement are verified. A global empty-card reason is insufficient.
    draft=load(raw_dir/"card-drafts.json",[])
    annotation=load(HERE/"rejection-prose.json",{}).get(run,[])
    for line in annotation:
        if line["work_id"] not in audited:raise ValueError("annotation outside independent sample")
        statement=line["statement"]
        if not any(statement in (d.get("no_evidence_reason") or "") for d in draft):
            raise ValueError("prose decision has no exact source")
        add({line["work_id"]},"researcher","no_evidence_reason",statement,line["category"],line["incorrect"],line["audit_reason"])
    final = {aliases.get(w,w) for w in ad.get("metrics",{}).get("gate_accepted_adopted_work_ids",[])}
    grouped=defaultdict(list)
    for e in output:grouped[e["work_id"]].append(e)
    inventory=[]
    for w in sorted(audited):
        if grouped[w]:state="explicit_rejection_reviewed" if all(x["incorrect"] is not None for x in grouped[w]) else "explicit_rejection_pending"
        elif w in final:state="adopted_without_explicit_rejection"
        elif failures:state="technical_interruption_after_read" if reads[w] else "technical_interruption_before_read"
        elif not reads[w]:state="no_observed_read"
        elif not ad:state="observed_read_without_complete_adjudication"
        else:state="observed_read_without_explicit_rejection"
        inventory.append(dict(physical_run_id=run,case_id=case,work_id=w,status=state,reads=reads[w],
                         technical_failures=failures, researcher_status=res["status"],
                         semantic_rejection_count=sum(e["incorrect"] is True for e in grouped[w]),
                         explicit_rejection_count=len(grouped[w]),adopted=w in final,
                         card_ids=[k for k,v in cards.items() if w in v],
                         global_no_card_reasons=[d["no_evidence_reason"] for d in draft if d.get("no_evidence_reason")]))
    return output,inventory

def main():
    support={(r["case_id"],r["work_id"]):r for r in rows(HERE/"support.jsonl") if r["audited"] and r["grade"] in POSITIVE}
    decisions=load(HERE/"rejection-decisions.json",{})
    seen={}
    observed_runs=rows(ROOT/"runs.jsonl") if (ROOT/"runs.jsonl").is_file() else []
    # Recovery may move a nominal cell onto a new physical attempt while the
    # original failure and any reads it recorded remain part of the audit.
    for cell in [*observed_runs,*rows(ROOT/"cells.jsonl")]:
        key=cell["physical_run_id"]; value=(cell["case_id"],cell["selected_ids"])
        if seen.setdefault(key,value)!=value:raise ValueError("duplicate physical input conflict")
    rejected=[]; inventory=[]
    for run,(case,selection) in seen.items():
        events_for_run,coverage=events(run,case,selection,support,decisions)
        rejected.extend(events_for_run);inventory.extend(coverage)
    write(HERE/"rejection-audit.jsonl",rejected)
    write(HERE/"rejection-coverage.jsonl",inventory)
    print(len(rejected),"post-read explicit events,",len(inventory),"sampled-positive run/works with archived research results")

if __name__=="__main__":
    main()
