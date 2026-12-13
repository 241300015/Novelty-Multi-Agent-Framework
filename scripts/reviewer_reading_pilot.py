"""Shadow comparison only. No output from this pilot can enter a sealed report."""
import argparse
import hashlib
import json
from decimal import Decimal
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from pydantic import BaseModel
from backend.env.model_client import ChatMessage, ModelCallOptions, set_model_call_budget, reset_model_call_budget
from novelty_agent_framework.config.factory import build_model_registry
from novelty_agent_framework.config.loader import load_application_config
from novelty_agent_framework.core.runtime_artifacts import RuntimeArtifactManager, RuntimeDebugConfig
from novelty_agent_framework.persistence import reference_store_for_artifact_namespace
from novelty_agent_framework.response_language import with_chinese_explanations
from novelty_agent_framework.runtime_trace import read_trace
from novelty_agent_framework.schemas import ArtifactNamespace
from novelty_agent_framework.services.model_budget import RunModelBudget

PROMPTS = Path("backend/src/novelty_agent_framework/prompts/reviewer")


class Observation(BaseModel):
    feature: Literal["F1", "F2", "F3"]
    reason: str
    segments: list[str]


class Note(BaseModel):
    observations: list[Observation]


class Selection(BaseModel):
    segments: list[str]


class Assessment(Observation):
    paper: str
    relation: Literal["supported", "partial", "contradicted", "unknown"]


class Decision(BaseModel):
    assessments: list[Assessment]
    reasoning: str
    verdict: Literal["novel", "partially_novel", "not_novel", "insufficient_evidence"]


def load(path):
    return json.loads(path.read_text())


def save(path, data):
    with path.open("x") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def digest(s):
    return hashlib.sha256(s.encode()).hexdigest()


def split_text(text, size):
    start = 0
    while start < len(text):
        end = min(start + size, len(text))
        if end < len(text):
            cut = text.rfind("\n", start + size // 2, end)
            if cut >= 0:
                end = cut + 1
        yield start, end
        start = end


def original(root, loc):
    store = reference_store_for_artifact_namespace(ArtifactNamespace(loc["namespace"]), output_root=root)
    part = store.read_document_slice(loc["paper_id"], artifact_id=loc["artifact_id"],
                                    char_start=loc["start"], max_chars=loc["end"] - loc["start"])
    if (part.work_id != loc["work_id"] or part.sha256 != loc["artifact_hash"]
            or digest(part.text) != loc["sha256"] or part.char_end != loc["end"]):
        raise ValueError("source identity or content mismatch")
    return part.text


def index_card(root, paper_id, row, size):
    key = "D" + str(row["index"])
    index, texts = {}, {}
    for ev in row["review"]["review_evidence"]:
        if ev["origin_card_id"] != row["card_id"] or ev["novelty_point_id"] != row["novelty_point_id"]:
            raise ValueError("cross-card origin")
        loc = {k: ev[k] for k in ("work_id", "source_record_id", "artifact_id", "namespace",
                                    "artifact_hash", "read_id", "origin_card_id", "novelty_point_id")}
        loc.update(paper_id=paper_id, start=ev["char_start"], end=ev["char_end"], sha256=digest(ev["exact_quote"]))
        text = original(root, loc)
        for a, b in split_text(text, size):
            ref = f"{key}-S{len(index)+1}"
            texts[ref] = text[a:b]
            index[ref] = dict(loc, start=loc["start"]+a, end=loc["start"]+b, sha256=digest(text[a:b]))
    if not texts:
        raise ValueError("no reads")
    return index, texts


def check_features(items, allowed, paper=None):
    if sorted(x.feature for x in items) != ["F1", "F2", "F3"]:
        raise ValueError("missing or duplicate feature")
    for x in items:
        if not x.reason.strip() or not set(x.segments) <= allowed or (paper and x.paper != paper):
            raise ValueError("missing reason or unbound citation")
        if not x.segments and getattr(x, "relation", None) != "unknown":
            raise ValueError("missing source")


def prior_outputs(directory, cfg):
    """Reuse only an identical, completed, validated call from a recorded stage."""
    if directory is None:
        return {}, Decimal(0)
    if load(directory / "settings.json") != cfg:
        raise ValueError("changed pilot settings")
    previous = {}
    for path in directory.glob("*/runtime/*/traces/stage_*.jsonl"):
        requests = {}
        for event in read_trace(path):
            d = event["data"]
            if event["type"] == "model.request":
                requests[d["client_call_id"]] = d["request_payload"]
            elif event["type"] == "model.response" and d["status"] == "SUCCESS":
                tag = d["stage_name"]
                file = directory / f"{tag}.json"
                if file.exists():
                    stored = load(file)
                    if stored["result"] != json.loads(d["response"]["content"]):
                        raise ValueError("prior response was changed")
                    previous[tag] = requests[d["client_call_id"]], stored
    return previous, Decimal(str(load(directory/"ledger.json")["reserved_total_rmb"]))


def run(args, cfg):
    out = args.output
    out.mkdir(parents=True, exist_ok=False)
    save(out/"settings.json", cfg)
    rows = load(args.group/args.paper/"reviewer/card-reviews.json")["card_reviews"]
    points = load(args.points)["novelty_points"]
    data = {}
    for point in points:
        pid = point["point_id"]
        if pid not in cfg["points"]:
            continue
        bundle = dict(features=point["technical_features"], papers={})
        index = {}
        for row in rows:
            if row["novelty_point_id"] != pid:
                continue
            key = "D" + str(row["index"])
            idx, raw = index_card(args.group, args.paper, row, cfg["segment_chars"])
            index.update(idx)
            review = row["review"]
            bundle["papers"][key] = dict(raw=raw, advice=dict(support=review["support_status"],
                relations={x["feature_id"]: x["relation"] for x in review["feature_comparisons"]}))
        if len(bundle["papers"]) != 2:
            raise ValueError("expected two frozen cards")
        save(out/f"{pid}-index.json", index)
        data[pid] = bundle, index
    if set(data) != set(cfg["points"]):
        raise ValueError("missing point")
    if not args.live:
        return
    load_dotenv("backend/.env")
    app = load_application_config(profile_path=cfg["profile"], environ={})
    alias = app.reviewer.model.alias
    if alias != "gpt-6-luna" or app.models[alias].model != alias:
        raise ValueError("unexpected model")
    client = build_model_registry(app).client_for(alias)
    previous, spent = prior_outputs(args.resume_from, cfg)
    ledger = RunModelBudget(out/"ledger.json", cap_rmb=Decimal(str(cfg["cap_rmb"])) - spent, max_attempts=cfg["max_calls"])
    runtime = RuntimeArtifactManager(args.paper, config=RuntimeDebugConfig(output_root=out, trace_mode=True,
                                      max_model_calls=cfg["max_calls"]))

    def call(tag, task, payload, schema):
        prompt = (PROMPTS/f"pilot_{task}.md").read_text()
        messages = [ChatMessage("system", with_chinese_explanations(prompt)),
                    ChatMessage("user", json.dumps(payload, ensure_ascii=False))]
        fmt = dict(type="json_schema", json_schema=dict(name=task, strict=True, schema=schema.model_json_schema()))
        if tag in previous:
            request, saved = previous[tag]
            if (request["model"] != alias or request["messages"] !=
                    [{"role": m.role, "content": m.content} for m in messages]):
                raise ValueError("prior model or prompt changed")
            result = schema.model_validate(saved["result"])
            save(out/f"{tag}.json", dict(saved, reused=True))
            return result
        handle = runtime.start_stage(tag, {})
        try:
            response = client.complete(messages, options=ModelCallOptions(temperature=0, max_tokens=cfg["max_tokens"],
                                        response_format=fmt, extra_body={"reasoning_effort":"none"}))
            result = schema.model_validate_json(response.content)
            save(out/f"{tag}.json", dict(result=result.model_dump(), usage=response.usage))
            print(tag, getattr(result, "verdict", "ok"), flush=True)
        except BaseException as exc:
            runtime.fail_stage(handle, exc)
            raise
        runtime.finish_stage(handle, {})
        return result

    with runtime:
        token = set_model_call_budget(ledger)
        try:
            for pid, (bundle, index) in data.items():
                features = bundle["features"]
                papers = bundle["papers"]
                notes = {}
                for key, doc in papers.items():
                    note = call(f"{pid}-{key}", "extract", dict(features=features, passages=doc["raw"]), Note)
                    check_features(note.observations, set(doc["raw"]))
                    notes[key] = note.model_dump()
                for group in cfg["groups"]:
                    materials, allowed = {}, {}
                    for key, doc in papers.items():
                        raw = group == "raw"
                        materials[key] = dict(passages=doc["raw"]) if raw else dict(notes=notes[key])
                        if group != "blind":
                            materials[key]["advice"] = doc["advice"]
                        allowed[key] = set(doc["raw"]) if raw else {
                            s for item in notes[key]["observations"] for s in item["segments"]}
                    payload = dict(features=features, papers=materials)
                    if group == "reread":
                        ranges = {k:[next(iter(v["raw"])), next(reversed(v["raw"]))] for k,v in papers.items()}
                        choice = call(f"{pid}-select", "select", dict(**payload, ranges=ranges,
                                      limit=cfg["max_rereads"]), Selection)
                        refs = choice.segments
                        if len(refs)>cfg["max_rereads"] or len(set(refs))!=len(refs) or not set(refs)<=set(index):
                            raise ValueError("invalid selection")
                        payload["originals"] = {ref:original(args.group, index[ref]) for ref in refs}
                        for key in papers:
                            allowed[key].update(set(refs) & set(papers[key]["raw"]))
                    result = call(f"{pid}-{group}", "decide", payload, Decision)
                    if {x.paper for x in result.assessments} != set(papers):
                        raise ValueError("paper coverage mismatch")
                    for key in papers:
                        check_features([x for x in result.assessments if x.paper == key], allowed[key], key)
        except BaseException as exc:
            runtime.finish_run("FAILED", error=exc)
            raise
        else:
            runtime.finish_run("SUCCESS")
        finally:
            reset_model_call_budget(token)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("group", type=Path)
    parser.add_argument("points", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--paper", default="MF2033k6lC")
    parser.add_argument("--resume-from", type=Path)
    parser.add_argument("--live", action="store_true")
    args = parser.parse_args()
    run(args, load(Path("config/profiles/reviewer-reading-pilot.json")))
