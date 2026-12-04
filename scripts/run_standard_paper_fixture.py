"""One paid GPT-6-Luna PaperInput run, using only a pinned synthetic fixture.

The local catalog checks whole token phrases in the single synthetic title or
abstract by default. An opt-in unordered index tests integration separately.
Its misses describe this fixture alone. No external search is made.
The output directory must be new. A failed run is never restarted automatically.
"""

from __future__ import annotations

import argparse
from collections import Counter
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import sys
import threading
from unittest.mock import patch
import urllib.request

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]

from backend.env.model_client import _load_dev_env
from novelty_agent_framework.config import factory, load_application_config
from novelty_agent_framework.config.experiment import prepare_startup
from novelty_agent_framework.core.trajectory import replay
from novelty_agent_framework.ports import SearchHit
from novelty_agent_framework.schemas import PaperInput
from novelty_agent_framework.tools.database_search import RetrievalSource, RetrievalSourceRegistry
from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
from novelty_agent_framework.tools.database_search.providers.arxiv_materials import ArxivMaterialProvider
from novelty_agent_framework.tools.database_search.providers.arxiv_web import ArxivWebSession
from scripts.run_agent_fixture import Catalog


MODEL = "gpt-6-luna"
ENDPOINT = "https://api.openai.com/v1/chat/completions"
LIMIT = 25
ROLES = ("point_extractor", "search_planner", "researcher", "reviewer", "coordinator")
FIXTURE = ROOT / "tests/fixtures/agent_legacy/input.json"
FIXTURE_SHA256 = "99396bf20be821168909e45ad865d0250c0a9eebe0325b6c38bee3050ea19feb"


def encode(row):
    return json.dumps(row, ensure_ascii=False)


def append(path, row):
    with path.open("a", encoding="utf-8") as handle:
        handle.write(encode(row) + "\n")


def sample(*, expanded=False):
    data = FIXTURE.read_bytes()
    if sha256(data).hexdigest() != FIXTURE_SHA256:
        raise ValueError("synthetic fixture changed")
    fixture = json.loads(data)
    source = fixture["paper"]
    sentence = source["full_text"].split("。", 1)[0] + "。"
    paper = PaperInput(paper_id="synthetic-graph", title=source["title"].split("与")[0],
                       abstract=sentence, full_text=sentence)
    material = fixture["materials"][0]
    if expanded:
        # Separate positive-path development fixture. Keep the original miss
        # reproducible and give the changed source its own identity.
        material = dict(material, id="2401.00991", title="Synthetic node frequency estimation in graph streams",
                        abstract="We use a frequency sketch to count node occurrences in a graph stream. "
                        "For each vertex, the sketch estimates its node frequency. The node count here "
                        "means the occurrence count of one node, not the number of distinct vertices. "
                        "This approximate counting method does not guarantee exact counts.")
    return paper, material


def phrase(text):
    words = re.findall(r"[^\W_]+", text.casefold())
    return " " + " ".join(words) + " " if words else ""


class LocalCatalog(ArxivQueryAdapter):
    """Keep the actual compiled route. Only independent AND-of-OR plans are supported."""

    source_id = "arxiv"

    def __init__(self, material, output, *, all_words=False):
        super().__init__()
        self.all_words = all_words
        self.material = material
        self.output = output
        self.groups = {}
        self.queries = Counter()
        self._article = Catalog(material).article

    def article(self, request):
        try:
            return self._article(request)
        except ValueError:
            self.queries["fixture_missing_article"] += 1
            append(self.output / "fixture-search.jsonl", {"outcome": "fixture_missing_article"})
            raise

    def compile(self, plan):
        compiled = super().compile(plan)
        concepts = {c.concept_id: c for c in plan.concepts}
        for route, query in zip(plan.strategies, compiled, strict=True):
            ids = route.expression.split(" AND ")
            if (not plan.is_independent_routes or not all(i in concepts for i in ids)
                    or any(concepts[i].role or concepts[i].alias or concepts[i].exclude for i in ids)):
                continue
            groups = [[phrase(term) for term in concepts[i].terms] for i in ids]
            if all(group and all(group) for group in groups):
                self.groups[query.query] = groups
        return compiled

    def search(self, query, *, limit):
        groups = self.groups.get(query)
        row = self.material
        fields = [phrase(row["title"]), phrase(row["abstract"])]
        if self.all_words:
            # Explicit development index. All words of one alternative per
            # concept must occur in the document, even across the two fields.
            words = set(" ".join(fields).split())
            matched = groups and all(any(set(term.split()) <= words for term in group) for group in groups)
        else:
            matched = groups and all(any(term in text for term in group for text in fields) for group in groups)
        outcome = "fixture_missing_query" if not groups else "fixture_match" if matched else "fixture_no_match"
        self.queries[outcome] += 1
        append(self.output / "fixture-search.jsonl", {
            "query": query, "index": "all_words" if self.all_words else "phrase",
            "outcome": outcome, "ids": [row["id"]] if matched and limit else [],
        })
        if not groups:
            raise ValueError("fixture_missing_query")
        if not matched:
            return []
        return [SearchHit(
            document_id=row["id"], external_id=row["id"] + "v1", source_id=self.source_id,
            title=row["title"], abstract=row["abstract"], year=2024,
            url=f'https://example.test/{row["id"]}', authors=("Synthetic Author",),
        )][:limit]


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


class Dispatch:
    """A second cap at the HTTP boundary, including failed attempts. Never log headers."""

    def __init__(self, output, send, *, limit):
        if type(limit) is not int or not 1 <= limit <= LIMIT:
            raise ValueError(f"fixture limit must be between 1 and {LIMIT}")
        self.limit = limit
        self.path = output / "dispatch.jsonl"
        self.send = send
        self.lock = threading.Lock()
        self.count = 0

    def __call__(self, request, **kwargs):
        if request.full_url != ENDPOINT or json.loads(request.data)["model"] != MODEL:
            raise ValueError("fixture refuses other endpoints and models")
        if str(ROOT).encode() in request.data:
            raise ValueError("unexpected worktree path in fixture request")
        with self.lock:
            if self.count >= self.limit:
                raise ValueError("fixture dispatch limit reached")
            self.count += 1
            append(self.path, {"attempt": self.count, "request_body_sha256": sha256(request.data).hexdigest()})
        return self.send(request, **kwargs)


def configuration(output, limit):
    profiles = ROOT / "config/profiles"
    config = load_application_config(
        profile_path=profiles / "openai-gpt6-luna.json", agent_profile_path=profiles / "agent-standard.json",
        environ={}, overrides={
            "project": {
                "workflow": {"metadata_verification_enabled": False, "max_concurrency": 1, "max_rounds": 1},
                "runtime_debug": {"enabled": True, "trajectory": "approved", "max_model_calls": limit,
                                  "output_root": str(output), "archive_root": str(output / "archive")},
            },
            "researcher": {"tools": {
                "web_search": {"enabled": False}, "browser": {"enabled": False},
                "database_search": {"active_source": "arxiv", "providers": {
                    "springer": {"enabled": False}, "sciencedirect": {"enabled": False},
                    "ieee_xplore": {"enabled": False}, "arxiv": {"enabled": True},
                }},
            }},
        },
    )
    profile = config.models[MODEL]
    if (profile.base_url + "/chat/completions" != ENDPOINT or profile.model != MODEL
            or profile.api_key_env != "OPENAI_API_KEY"
            or any(getattr(config, r).model.alias != MODEL or getattr(config, r).execution_mode != "standard"
                   for r in ROLES)):
        raise ValueError("fixture deployment changed")
    return config


def inspect_run(output, paper_id):
    workspace = output / paper_id
    runs = list((workspace / "runtime").glob("run-*"))
    if not runs:
        return {}
    runtime, = runs
    events = list(replay(runtime, run_id=runtime.name, paper_id=paper_id))
    responses = [e for e in events if e["kind"] == "model.response"]
    refused = {e["request_id"] for e in events if e["kind"] == "model.not_dispatched"}
    phases = [e for e in events if e["kind"] == "model.transport_invoked" and e["request_id"] not in refused]
    sent = {e["request_id"] for e in phases}
    measured = {e["request_id"]: e["metrics"] for e in responses if e["request_id"] in sent
                and all(e["metrics"].get(k) is not None for k in ("input_tokens", "output_tokens"))}
    admitted = [e["payload"] for e in events if e["kind"] == "model.context_admission"]
    logged = output / "dispatch.jsonl"
    attempts = [json.loads(line) for line in logged.read_text().splitlines()] if logged.exists() else []
    wire = Counter(e["payload"]["request_body_sha256"] for e in phases)
    observed = Counter(row["request_body_sha256"] for row in attempts)
    summary = {
        "run_id": runtime.name, "terminal_event": events[-1]["kind"], "run_status": events[-1]["status"],
        "events": len(events), "roles_rendered": sorted({e["actor"] for e in events if e["kind"] == "prompt.rendered"}),
        "wire_hashes_match": wire == observed,
        "requests_by_stage": dict(Counter(e.get("stage_name", "unknown") for e in phases)),
        "admissions": dict(Counter(e.get("code", "unknown") for e in admitted)),
        "measurement": sorted({e.get("measurement") or "unknown" for e in admitted}),
        "tokens_observed": {key: sum(row[key] for row in measured.values()) if measured else None
                            for key in ("input_tokens", "output_tokens")},
        "missing_usage": len(sent - measured.keys()),
        "loop_stops": [e["payload"]["reason"] for e in events if e["kind"] == "loop.finish"],
        "failure_codes": sorted({e["code"] for e in events if e.get("code")}),
        "planner_stops": [
            {k: e["payload"]["payload"].get(k) for k in ("code", "failure_category", "terminal_reason")}
            for e in events if e["kind"] == "planner.verify" and e["payload"].get("step") == "planning_terminated"
        ],
    }
    report_path = workspace / "report.json"
    if report_path.exists():
        from novelty_agent_framework.report_inputs import load_verified_report_inputs

        index, files = load_verified_report_inputs(workspace)
        if not index["require_gate_b"] or index["run_id"] != runtime.name:
            raise ValueError("report is not approved for this run")
        report = json.loads(files["report.json"])
        summary.update(
            gates={g: json.loads(files[f"integrity/gate-{g}.json"])["validation_passed"]
                   for g in ("a", "b")},
            cards=len(report["sources"]["cards"]),
            adopted_cards=len({cid for point in report["conclusions"]
                               for cid in point["supporting_card_ids"] + point["counter_card_ids"]}),
            reviews=[{"point": c["novelty_point_id"], "status": c["review_status"], "verdict": c["verdict"]}
                     for c in report["conclusions"]],
            report_failures=[f["code"] for f in report["execution_failures"]],
        )
    return summary


def run(output, *, send, limit, live=False, expanded=False, all_words=False):
    output = output.resolve()
    output.mkdir(parents=True, exist_ok=False)
    paper, material = sample(expanded=expanded)
    catalog = LocalCatalog(material, output, all_words=all_words)
    dispatch = Dispatch(output, send, limit=limit)
    completed = False
    summary = {"model": MODEL, "live": live, "limit": limit,
               "index": "all_words" if all_words else "phrase",
               "catalog": "expanded synthetic record" if expanded else "one synthetic record", "metadata_verified": False}
    try:
        config = configuration(output, limit)
        prepare_startup(config, output_root=output, entrypoint="paper_input", input_contents={
            "paper.json": paper.model_dump_json().encode(), "material.json": encode(material).encode(),
        }, runtime_controls={"fixture_sha256": FIXTURE_SHA256, "live": live,
                             "external_search": False, "request_cap": limit, "expanded_fixture": expanded,
                             "fixture_index": summary["index"]})
        with httpx.Client(transport=httpx.MockTransport(catalog.article)) as client:
            session = ArxivWebSession(client=client, min_interval=0, max_retries=0)
            registry = RetrievalSourceRegistry()
            registry.register("arxiv", lambda _: RetrievalSource(
                source_id="arxiv", query_adapter=catalog, search_tool=catalog,
                material_provider_factory=lambda store: ArxivMaterialProvider(store, session=session),
            ))
            graph = factory.build_standard_full_workflow(config, output_root=output, source_registry=registry)
            with patch.object(urllib.request, "urlopen", dispatch):
                graph.run(paper)
        completed = True
    except Exception as exc:
        summary["error_type"] = type(exc).__name__
        frame = exc.__traceback__
        while frame.tb_next:
            frame = frame.tb_next
        summary["error_at"] = [Path(frame.tb_frame.f_code.co_filename).name, frame.tb_lineno]
    finally:
        summary.update(dispatches=dispatch.count, fixture_queries=dict(catalog.queries))
        try:
            summary.update(inspect_run(output, paper.paper_id))
        except Exception as exc:
            summary["inspection_error_type"] = type(exc).__name__
        summary["report_with_card"] = bool(
            completed and "inspection_error_type" not in summary
            and summary.get("terminal_event") == "run.finished" and summary.get("run_status") == "SUCCESS"
            and summary.get("adopted_cards")
            and summary["wire_hashes_match"] and all(summary["gates"].values())
            and not any(key.startswith("fixture_missing_") for key in catalog.queries)
        )
        (output / "summary.json").write_text(encode(summary) + "\n", encoding="utf-8")
    return summary


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--expanded", action="store_true",
                        help="Use the separate expanded synthetic development record. Never pool with original runs.")
    parser.add_argument("--all-words", action="store_true",
                        help="Use a local unordered word index. This does not emulate arXiv phrase semantics.")
    parser.add_argument("--live", action="store_true", required=True, help="Allow one paid run")
    parser.add_argument("--calls", type=int, choices=range(1, LIMIT + 1), required=True,
                        help="Remaining model-call allowance for this run, including failed attempts")
    args = parser.parse_args()
    # Load the project reference independently of any inherited shell credential.
    os.environ.pop("OPENAI_API_KEY", None)
    _load_dev_env()
    if not os.environ.get("OPENAI_API_KEY"):
        parser.error("The worktree model credential is unavailable")
    summary = run(args.output, send=urllib.request.build_opener(NoRedirect()).open, limit=args.calls, live=True,
                  expanded=args.expanded, all_words=args.all_words)
    print(encode(summary))
    return int(not summary["report_with_card"])


if __name__ == "__main__":
    raise SystemExit(main())
