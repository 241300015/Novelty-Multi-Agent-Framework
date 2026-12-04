"""Offline USD list-price scenarios for explicitly selected GPT-6 Luna smoke files.

Frozen on 2026-12-04 from https://developers.openai.com/api/docs/models/gpt-6-luna
and https://developers.openai.com/api/docs/pricing. For short Standard text calls only.
Does not change runtime limits, account billing or the project's RMB catalog.
"""

import argparse
from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from novelty_agent_framework.core.trajectory import model_metering, replay

MODEL = "gpt-6-luna"


def observations(path):
    if path.is_file():
        raw = path.read_bytes()
        probe = json.loads(raw)
        if probe["model"] != MODEL:
            raise ValueError("unexpected probe model")
        for check in probe["checks"].values():
            for call in check["calls"]:
                # Early probe files have a returned model and usage but no marker.
                sent = call.get("transport_invoked")
                if sent is False:
                    continue
                if sent is not True and not (call.get("model") == MODEL and call.get("usage")):
                    raise ValueError("unconfirmed probe dispatch")
                if call.get("model") not in (None, MODEL):
                    raise ValueError("unexpected response model")
                if call.get("request", {}).get("service_tier") not in (None, "default", "auto"):
                    raise ValueError("unexpected service tier")
                yield call["call_id"], call.get("usage"), hashlib.sha256(raw).digest()
        return
    run, = path.glob("*/runtime/*/events.jsonl")
    events = list(replay(run.parent, run_id=run.parent.name, paper_id=run.parents[2].name))
    responses = {e["request_id"]: e["metrics"] for e in events if e["kind"] == "model.response"}
    refused = {e["request_id"] for e in events if e["kind"] == "model.not_dispatched"}
    sends = [e for e in events if e["kind"] == "model.transport_invoked" and e["request_id"] not in refused]
    calls = []
    for file in sorted((run.parent / "llm_calls").glob("*.json")):
        raw = file.read_bytes()
        call = json.loads(raw)
        if call["chat_transport_invoked"]:
            calls.append((call, hashlib.sha256(raw).digest()))
    if sorted(c["client_call_id"] for c, _ in calls) != sorted(e["request_id"] for e in sends):
        raise ValueError("dispatch identity differs from usage records")
    for call, digest in calls:
        body = call["request_payload"]
        if (call["model"] != MODEL or body["model"] != MODEL
                or body.get("service_tier") not in (None, "default", "auto")):
            raise ValueError("unexpected model or service tier")
        usage = call.get("provider_usage") or {}
        metrics = responses.get(call["client_call_id"])
        details = usage.get("prompt_tokens_details") or {}
        observed = {"input_tokens": usage.get("prompt_tokens"), "output_tokens": usage.get("completion_tokens"),
                    "cached_input_tokens": details.get("cached_tokens"),
                    "cache_write_input_tokens": details.get("cache_write_tokens")}
        # Older traces lack cache fields. Preserve their record digest separately.
        if metrics is None or any(metrics[k] != value for k, value in observed.items() if k in metrics):
            raise ValueError("provider usage differs from committed response")
        yield call["client_call_id"], usage, digest


def measure(usage):
    if not usage:
        return Counter(calls=1, missing=1)
    details = usage.get("prompt_tokens_details") or {}
    counts = (usage.get("prompt_tokens"), usage.get("completion_tokens"),
              details.get("cached_tokens"), details.get("cache_write_tokens"))
    if any(n is None for n in counts):
        return Counter(calls=1, missing=1)
    if any(type(n) is not int or n < 0 for n in counts):
        raise ValueError("invalid token count")
    inputs, outputs, reads, writes = counts
    total = usage.get("total_tokens")
    if total is not None and (type(total) is not int or total != inputs + outputs):
        raise ValueError("inconsistent total token count")
    if (inputs > 272000 or reads + writes > inputs or details.get("audio_tokens")
            or (usage.get("completion_tokens_details") or {}).get("audio_tokens")):
        raise ValueError("outside short text pricing assumptions")
    return Counter(calls=1, measured=1, input=inputs, output=outputs, cache_read=reads, cache_write=writes)


def report(counts):
    result = {k: counts[k] for k in ("calls", "measured", "missing", "input", "output", "cache_read", "cache_write")}
    if counts.get("failed_before_transport"):
        result["failed_before_transport"] = counts["failed_before_transport"]
    ordinary = counts["input"] - counts["cache_read"] - counts["cache_write"]
    for label, rate in (("30m", "0.125"), ("12h", "0.25")):
        cost = (ordinary * Decimal("0.10") + counts["output"] * Decimal("0.50")
                + counts["cache_read"] * Decimal("0.01") + counts["cache_write"] * Decimal(rate))
        result[f"measured_usd_if_{label}"] = format(cost / 1_000_000, "f") if counts["measured"] else None
    return result


def metered_observations(path):
    """Numbered PaperInput runs only. Standard tier and text modality are operator assumptions."""
    outer = json.loads((path / "run.json").read_bytes())
    index, = path.glob("*/runtime/*/events.jsonl")
    if (outer.get("runtime_run_id") != index.parent.name
            or outer.get("status") not in {"SUCCESS", "FAILED", "INTERRUPTED"}):
        raise ValueError("expected one finalized numbered run")
    sent, responses, refused = {}, {}, set()
    for event in model_metering(index.parent, run_id=index.parent.name, paper_id=outer["paper_id"]):
        key = event["request_id"]
        if not key:
            raise ValueError("missing metering request identifier")
        if event["kind"] == "model.not_dispatched":
            refused.add(key)
        elif event["kind"] == "model.transport_invoked":
            if key in sent or event["actor"] != MODEL:
                raise ValueError("duplicate dispatch or unexpected model")
            sent[key] = event
        elif event.get("failed_before_transport"):
            if event["actor"] != MODEL:
                raise ValueError("unexpected model on local failure")
            raw = json.dumps(event, sort_keys=True, allow_nan=False).encode()
            # None is distinct from a dispatched call with missing usage metrics.
            yield key, None, hashlib.sha256(raw).digest()
        else:
            if key not in sent or key in responses or event["actor"] != MODEL:
                raise ValueError("unexpected metered response")
            responses[key] = event
    if refused & responses.keys():
        raise ValueError("response recorded for a refused request")
    for key, dispatch in sent.items():
        if key in refused:
            continue
        reply = responses.get(key)
        m = reply["metrics"] if reply else {}
        usage = {"prompt_tokens": m.get("input_tokens"), "completion_tokens": m.get("output_tokens"),
                 "prompt_tokens_details": {"cached_tokens": m.get("cached_input_tokens"),
                                           "cache_write_tokens": m.get("cache_write_input_tokens")}}
        raw = json.dumps([dispatch, reply], sort_keys=True, allow_nan=False).encode()
        yield key, usage, hashlib.sha256(raw).digest()


def estimate(paths, *, metadata=False):
    rows, seen, total = [], set(), Counter()
    for path in paths:
        counts = Counter()
        records = hashlib.sha256()
        for key, usage, digest in (metered_observations if metadata else observations)(path):
            if not key or key in seen:
                raise ValueError("missing or repeated call identifier")
            seen.add(key)
            records.update(digest)
            if metadata and usage is None:
                counts["failed_before_transport"] += 1
            else:
                counts.update(measure(usage))
        if not counts:
            raise ValueError("no recorded dispatch")
        total.update(counts)
        source = path if path.is_file() else next(path.glob("*/runtime/*/events.jsonl"))
        group = f"{path.parent.name}/{path.name}/{source.parent.name}" if metadata else path.name
        rows.append(dict(group=group, index_or_probe_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                         ordered_record_hashes_sha256=records.hexdigest(), **report(counts)))
    basis = "2026-12-04 Standard short text, two write scenarios, measured calls only"
    if metadata:
        basis += ". Journal metrics only. Service tier, modality and provider bill independently unverified."
    return {"model": MODEL, "basis": basis,
            "account_bill": None, "groups": rows, "selected": report(total)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--metadata", action="store_true",
                        help="Use only journal metering from numbered PaperInput runs, including failed ones")
    parser.add_argument("paths", type=Path, nargs="+")
    args = parser.parse_args()
    print(json.dumps(estimate(args.paths, metadata=args.metadata), indent=2))
