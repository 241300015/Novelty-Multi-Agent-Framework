"""Count visible Chat layouts and native reply pairs in a closed, authorized run."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from novelty_agent_framework.core.trajectory import replay


def groups(messages):
    """Inspect only the contiguous tool replies to a particular native call."""
    i = 0
    while i < len(messages):
        item = messages[i]
        calls = item.get("tool_calls")
        i += 1
        if not calls:
            if item.get("role") == "tool":
                yield None, "orphan"
            continue
        ids = [c.get("id") for c in calls]
        replies = []
        while i < len(messages) and messages[i].get("role") == "tool":
            replies.append(messages[i].get("tool_call_id"))
            i += 1
        if (item.get("role") != "assistant" or not all(isinstance(k, str) and k.strip() for k in ids)
                or len(set(ids)) != len(ids) or Counter(ids) != Counter(replies)):
            result = "broken"
        else:
            result = "ordered" if ids == replies else "reordered"
        yield tuple(ids), result


def audit(events):
    # Count actual sends, including paid retries. A withdrawn request is local.
    sent, bodies, replies = set(), {}, {}
    for event in events:
        kind, key = event["kind"], event.get("request_id")
        if kind == "model.transport_invoked":
            sent.add(key)
        elif kind == "model.not_dispatched":
            sent.discard(key)
        elif kind in {"model.request", "model.response_parsed"}:
            store = bodies if kind == "model.request" else replies
            if not key or key in store:
                raise ValueError("ambiguous request identity")
            scope = (event.get("stage_id"), event.get("invocation_id"))
            payload = event.get("payload") or {}
            if store is bodies:
                messages = payload.get("messages")
                view = None if messages is None else ([m["role"] for m in messages], list(groups(messages)))
            else:
                message = payload.get("message")
                view = (tuple(c.get("id") for c in message.get("tool_calls") or ())
                        if isinstance(message, dict) else None)
            store[key] = (event["seq"], scope, view)
    counts = Counter(sent=len(sent), unavailable_requests=0, late_system_requests=0,
                     without_initial_system=0, user_after_tools=0, orphan=0, broken=0,
                     ordered=0, reordered=0, unavailable_replies=0, native_replies=0)
    # A retained group can appear in many later requests. Count each original
    # response only once below. Never infer a pairing for an unsent final turn.
    observed, originals = defaultdict(list), defaultdict(list)
    for key in sent:
        if key not in bodies or not bodies[key][2]:
            counts["unavailable_requests"] += 1
        else:
            seq, scope, (roles, batches) = bodies[key]
            counts["without_initial_system"] += roles[:1] != ["system"]
            counts["late_system_requests"] += "system" in roles[1:]
            counts["user_after_tools"] += sum(a == "tool" and b == "user" for a, b in zip(roles, roles[1:]))
            for ids, verdict in batches:
                counts[verdict] += 1
                if ids is not None:
                    observed[scope, ids].append((seq, verdict))
        if key not in replies or replies[key][2] is None:
            counts["unavailable_replies"] += 1
            continue
        seq, scope, ids = replies[key]
        if ids:
            counts["native_replies"] += 1
            originals[scope, ids].append(seq)
    per_response = Counter(ambiguous=0, unseen=0, paired=0, broken=0)
    for key, starts in originals.items():
        if len(starts) != 1 or not any(key[0]) or len(set(key[1])) != len(key[1]) or not all(key[1]):
            per_response["ambiguous"] += len(starts)
            continue
        matches = [v for seq, v in observed[key] if seq > starts[0]]
        verdict = "broken" if "broken" in matches else "paired" if matches else "unseen"
        per_response[verdict] += 1
    complete = not (counts["unavailable_requests"] or counts["unavailable_replies"] or counts["orphan"]
                    or observed.keys() - originals.keys()
                    or per_response["unseen"] or per_response["ambiguous"])
    return {"wire": dict(counts), "by_response": dict(per_response),
            "observed_pairing_error_fraction": ([per_response["broken"], counts["native_replies"]]
                                                if complete and counts["native_replies"] else None)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run", type=Path)
    parser.add_argument("--paper", required=True)
    args = parser.parse_args()
    print(json.dumps(audit(replay(args.run, run_id=args.run.name, paper_id=args.paper)), sort_keys=True))


if __name__ == "__main__":
    main()
