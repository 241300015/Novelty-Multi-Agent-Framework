"""Verify exact call receipts privately and publish a portable redacted projection."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from decimal import Decimal
from pathlib import Path

from scripts.return_count.publish_traces import Publication, archive_path, descriptor, dump, lines, verify_strings


ROOT = Path(__file__).resolve().parents[2]
DEFAULT = ROOT/"docs/experiments/evidence-loss-repair"
LOCAL_RUNS = ROOT/"outputs/evidence-loss-exact"
PUBLIC_RECEIPTS = "model-receipts.jsonl.gz"
PUBLIC_OUTPUTS = "model-outputs.jsonl.gz"
INDEX = "model-receipts-manifest.json"
USAGE = "budget-reconciliation.json"
OUTPUTS = {"attempt.json","outcome.json","card-drafts.json","research-result.json",
           "validator.json","reviewer.json","adjudication.json"}


def _file_sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def wire_hash(body):
    return hashlib.sha256(json.dumps(body,ensure_ascii=False).encode("utf-8")).hexdigest()


def request_view(pub, data):
    safe = {}
    for key, value in data.items():
        if key != "messages":
            safe[key] = pub.clean(value, key)
            continue
        safe[key] = []
        for message in value:
            sanitized = pub.clean({k:v for k,v in message.items() if k!="content"})
            if "content" in message:
                content = message["content"]
                sanitized["content"] = descriptor(content,"exact_message_text_withheld") if content is not None else None
            safe[key].append(sanitized)
    return safe


def _calls_and_runs(root):
    calls = lines(root/"calls.jsonl")
    runs = {run["replay_id"]:run for run in lines(root/"runs.jsonl")}
    if len(calls) != len({call["call_id"] for call in calls}):
        raise ValueError("Duplicate call identifier in the official dispatch ledger")
    if any(call["physical_run_id"] not in runs for call in calls):
        raise ValueError("A model attempt lacks a completed operational journal row")
    return calls,runs


def _matches_frozen(root, calls, runs):
    """Check exact-draft wire pair, including transport failures with known request hashes."""
    truth = read(root/"replay-manifest.json")["scenes"]
    seen = set()
    for c in calls:
        run = runs[c["physical_run_id"]]
        if c["stage"]!="terminal" or c["phase"]!="draft":
            continue
        key = (run["scenario"],run["arm"],run["repeat"])
        if key in seen:
            raise ValueError("Terminal first draft replayed more than once")
        seen.add(key)
        scene = truth[run["scenario"]]
        expected=scene[f'{run["arm"]}_wire_sha256']
        if c["request_hash"] != expected or c["request_bytes"] != scene["wire_bytes"][run["arm"]]:
            raise ValueError(f"{c['call_id']} did not use its frozen first payload")
        if run.get("wire_request_sha256", expected) != expected:
            raise ValueError("Standalone workflow and wire journal fingerprints differ")
    return len(seen)


def _usage_summary(calls, runs, policy):
    """Reconcile published records once per actual attempt using Decimal money."""
    fields = ("input_tokens", "output_tokens", "cached_input_tokens",
              "cache_write_input_tokens", "reasoning_tokens")

    def aggregate(rows):
        sent = [row for row in rows if row["transport_invoked"]]
        priced = [row for row in sent if row["usage_estimated_charge"] is not None]
        planned = [row for row in sent if row["usage_estimated_charge"] is None]
        def cost(field, candidates):
            return str(sum((Decimal(str(row[field])) for row in candidates),Decimal(0)))

        return {
            "attempts":len(rows),"physical_dispatches":len(sent),"unpriced_dispatches":len(planned),
            "response_envelopes":sum(row["response_archive"] is not None for row in sent),
            "estimated_known_charge_rmb":cost("usage_estimated_charge",priced),
            "reserved_rmb":cost("reserved_charge",rows), "unpriced_dispatch_reserve_rmb":cost("reserved_charge",planned),
            "actual_bill_rmb":None,
            "token_fields":{field:{
                "reported_total":sum(row[field] for row in sent if row[field] is not None),
                "missing_dispatches":sum(row[field] is None for row in sent),
            } for field in fields},
        }

    all_stages = {key:aggregate([r for r in calls if r["stage"]==key]) for key in policy["stages"]}
    actual = aggregate(calls)
    remaining = Decimal(policy["active_reservation_cap"])-Decimal(actual["reserved_rmb"])
    return {
        "scope":"Current evidence-loss experiment only",
        "allocation_rmb":policy["active_reservation_cap"], "remaining_reservation_rmb":str(remaining),
        "user_cap":policy["user_cap"],"overall":actual,"stage":all_stages,
        "terminal_phases":{key:aggregate([r for r in calls if r["stage"]=="terminal" and r["phase"]==key])
                           for key in policy["stages"]["terminal"]["steps"]},
        "terminal_arms":{key:aggregate([r for r in calls if r["stage"]=="terminal" and runs[r["physical_run_id"]]["arm"]==key])
                         for key in ("R0","R1")},
        "request_service_tiers":dict(Counter(row["requested_service_tier"] for row in calls if row["transport_invoked"])),
        "response_service_tiers":dict(Counter(row["service_tier"] for row in calls
                                               if row["transport_invoked"] and row["response_archive"] is not None)),
        "historical_unknown_charge_recovery_call_id":policy["stages"]["reviewer_recovery"]["prior_unknown_call_id"],
        "historical_unknown_charge_included_in_current_cost":False,
    }


def publish(root, result_dir):
    calls,runs = _calls_and_runs(root)
    _matches_frozen(root,calls,runs)
    pub = Publication()
    private = root/".budget-runtime"
    captures = []
    for call in calls:
        request=archive_path(private,call["request_archive"],call["call_id"],"request")
        if wire_hash(request)!=call["request_hash"]:
            raise ValueError("Exact private request bytes differ from the ledger hash")
        for msg in request["messages"]:
            content=msg.get("content")
            if isinstance(content,str):
                pub.learn(content)
        response=archive_path(private,call["response_archive"],call["call_id"],"response") if call["response_archive"] else None
        captures.append((call,request,response))
    separate = []
    for run_id,run in runs.items():
        for path in sorted((result_dir/run_id).glob("*.json")):
            if path.name not in OUTPUTS:
                continue
            raw=read(path)
            pub.learn_sources(raw)
            source_hash=_file_sha(path)
            if path.name in run.get("private_file_sha256",{}) and run["private_file_sha256"][path.name]!=source_hash:
                raise ValueError(f"Local phase result changed since terminal: {run_id}, {path.name}")
            separate.append((run_id,path.name,source_hash,raw))
    receipts=[];outputs=[]
    for call,request,response in captures:
        receipts.append({"call_id":call["call_id"],"physical_run_id":call["physical_run_id"],
                         "wire_sha256":call["request_hash"],"wire_bytes":call["request_bytes"],
                         "response_archive_sha256":call["response_archive"]["uncompressed_sha256"] if call["response_archive"] else None,
                         "transport_invoked":call["transport_invoked"],"request":request_view(pub,request),
                         "response":pub.clean(response)})
    for run,name,digest,data in separate:
        outputs.append({"physical_run_id":run,"file":name,"private_file_sha256":digest,"result":pub.clean(data)})
    dump(root/PUBLIC_RECEIPTS,receipts)
    dump(root/PUBLIC_OUTPUTS,outputs)
    dump(root/USAGE,_usage_summary(calls,runs,read(root/"budget_protocol.json")))
    index={"calls":len(calls),"runs":len(runs),"sanitized_run_output_rows":len(outputs),
           "first_terminal_requests_matching_manifest":_matches_frozen(root,calls,runs),
           "transport_invocations":sum(call["transport_invoked"] for call in calls),
           "responses_with_preserved_envelopes":sum(row["response"] is not None for row in receipts),
           "verified_private_bodies_published_in_full":0,
           "files_sha256":{name:_file_sha(root/name) for name in (PUBLIC_RECEIPTS,PUBLIC_OUTPUTS,USAGE)},
           "redaction":"Exact request messages and Reader passages are retained privately; public rows preserve addressable digests, turns, responses, structured drafts and artifacts after source and credential redaction."}
    dump(root/INDEX,index)
    return verify(root)


def verify(root):
    calls,runs = _calls_and_runs(root)
    summary = read(root/INDEX)
    receipts=lines(root/PUBLIC_RECEIPTS)
    outputs=lines(root/PUBLIC_OUTPUTS)
    if len(receipts)!=len(calls) or len(outputs)!=summary["sanitized_run_output_rows"]:
        raise ValueError("Portable receipt count differs from the experiment journal")
    if summary["files_sha256"] != {name:_file_sha(root/name) for name in (PUBLIC_RECEIPTS,PUBLIC_OUTPUTS,USAGE)}:
        raise ValueError("Published redaction file digest changed")
    if summary["first_terminal_requests_matching_manifest"] != _matches_frozen(root,calls,runs):
        raise ValueError("The number of exact first-wire payload fixtures changed")
    invoked = sum(call["transport_invoked"] for call in calls)
    responses = sum(row["response"] is not None for row in receipts)
    if (summary["calls"],summary["runs"],summary["transport_invocations"],
            summary["responses_with_preserved_envelopes"]) != (len(calls),len(runs),invoked,responses):
        raise ValueError("Portable call, run, dispatch or response counts disagree")
    policy = read(root/"budget_protocol.json")
    if _usage_summary(calls,runs,policy) != read(root/USAGE):
        raise ValueError("Portable cost reconciliation differs from the per-call ledger")
    money = lambda x: Decimal(str(x))
    reserved = sum((money(call["reserved_charge"]) for call in calls),Decimal(0))
    if reserved > money(policy["active_reservation_cap"]):
        raise ValueError("Portable ledger exceeds the frozen combined reserve")
    physical = Counter(call["stage"] for call in calls if call["transport_invoked"])
    if any(count > policy["stages"][stage]["physical_calls"] for stage,count in physical.items()):
        raise ValueError("Portable ledger exceeded a physical stage cap")
    for call, receipt in zip(calls,receipts,strict=True):
        if (receipt["call_id"],receipt["physical_run_id"],receipt["wire_sha256"],receipt["wire_bytes"]) != (
                call["call_id"],call["physical_run_id"],call["request_hash"],call["request_bytes"]):
            raise ValueError("Portable receipt does not match a wire journal row")
        response_digest = call["response_archive"]["uncompressed_sha256"] if call["response_archive"] else None
        if receipt["response_archive_sha256"] != response_digest or (receipt["response"] is not None) != (call["response_archive"] is not None):
            raise ValueError("Portable response presence or digest differs from the usage journal")
        if receipt["transport_invoked"] != call["transport_invoked"]:
            raise ValueError("Portable dispatch indicator differs from the usage journal")
        for message in receipt["request"]["messages"]:
            if message.get("content") is not None and message["content"]["_omitted"]!="exact_message_text_withheld":
                raise ValueError("Private exact input leaked into public receipt")
        verify_strings(receipt,"model-receipts")
    seen = set()
    for row in outputs:
        key = (row["physical_run_id"],row["file"])
        if key in seen or key[0] not in runs or key[1] not in OUTPUTS:
            raise ValueError("Unexpected public run output")
        original = runs[key[0]].get("private_file_sha256",{}).get(key[1])
        if original and row["private_file_sha256"] != original:
            raise ValueError("Public run output digest differs from the experiment outcome")
        seen.add(key)
        verify_strings(row,"model-outputs")
    return summary


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root",type=Path,default=DEFAULT)
    parser.add_argument("--private-runs",type=Path,default=LOCAL_RUNS)
    parser.add_argument("--verify",action="store_true")
    args=parser.parse_args()
    result=verify(args.root) if args.verify else publish(args.root,args.private_runs)
    print(json.dumps(result,ensure_ascii=False))
