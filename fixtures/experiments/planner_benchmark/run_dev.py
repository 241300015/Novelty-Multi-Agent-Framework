"""Run the production independent-route planner on the public development cases."""

import argparse
import asyncio
from datetime import datetime, timedelta, timezone
import hashlib
from itertools import zip_longest
import json
from pathlib import Path
import sys

from leaderboard import fingerprint
from score import TOP_K, work_id


BENCHMARK = Path(__file__).resolve().parent
ROOT = BENCHMARK.parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]
PROTOCOL = {
    "transport": "arxiv-web",
    "date_filter": "arxiv_v1_before_utc_cutoff_day",
    "sort": "-announced_date_first",
    "rank_merge": "round_robin_by_strategy",
    "query_budget_per_case": 8,
    "per_query_limit": 8,
    "full_text_budget_per_case": 0,
    "web_page_size": 25,
}


def now():
    return datetime.now(timezone.utc)


def planner_metadata(config):
    from backend.env.prompt_library import parse_front_matter
    from novelty_agent_framework.config.factory import PROMPTS_ROOT

    stages = config.stage_prompts
    prompts = {}
    for stage in ("translate", "routes"):
        name = getattr(stages, stage)
        source = (PROMPTS_ROOT / f"{name}.md").read_bytes()
        metadata, _ = parse_front_matter(source.decode("utf-8"))
        prompts[stage] = {
            "name": name, "version": metadata.get("version"), "sha256": hashlib.sha256(source).hexdigest()
        }
    return {"strategy_mode": config.strategy_mode, "prompts": prompts}


def save(path, data):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temp.replace(path)


class HistoricalSearch:
    def __init__(self, session, cutoff):
        self.session = session
        day = datetime.fromisoformat(cutoff.replace("Z", "+00:00")).date()
        self.last_day = (day - timedelta(days=1)).isoformat()
        self.params = None

    def get(self, url, *, params):
        self.params = {
            **params,
            "date-filter_by": "date_range",
            "date-from_date": "1991-01-01",
            "date-to_date": self.last_day,
            "date-date_type": "submitted_date_first",
        }
        if params["size"] != PROTOCOL["web_page_size"] or params["order"] != PROTOCOL["sort"]:
            raise ValueError("arXiv page size or sort differs from the leaderboard protocol")
        return self.session.get(url, params=self.params)


def use_luna_request_fields(client):
    # Match the successful v1 Luna run. The model and generation limits stay the same.
    build_payload = client._build_payload

    def build_luna_payload(messages, options):
        payload = build_payload(messages, options)
        if "max_tokens" in payload:
            payload["max_completion_tokens"] = payload.pop("max_tokens")
        if not payload.get("tools") and payload.get("tool_choice") == "none":
            payload.pop("tool_choice")
        return payload

    client._build_payload = build_luna_payload


async def plan_case(case, planner, adapter):
    from novelty_agent_framework.schemas.domain import (
        INITIAL_LITERATURE_DESCRIPTION, NoveltyPoint, ResearchTask,
    )
    from novelty_agent_framework.schemas.plan_reader import bind_plan
    from novelty_agent_framework.schemas.planner_v1 import SearchPlanRoutes

    case_id = case["case_id"]
    point = NoveltyPoint(point_id=case_id, claim=case["novelty_point"])
    task = ResearchTask(task_id="T-1", novelty_point_id=case_id, task_type="literature_search",
                        language="en", description=INITIAL_LITERATURE_DESCRIPTION)
    detail = {"cutoff_utc": case["cutoff_utc"], "queries": [], "full_text_reads": 0}
    try:
        plan = bind_plan(await planner.aplan(point, task), task)
        if not isinstance(plan, SearchPlanRoutes):
            raise ValueError("expected an independent-route plan")
        detail["plan"] = plan.model_dump(mode="json")
        queries = adapter.compile(plan)
        if len(queries) != 3:
            raise ValueError("expected three compiled queries")
        detail["queries"] = [
            {"strategy_id": q.strategy_id, "level": q.level, "query": q.query}
            for q in queries
        ]
        print(case_id, "planned", len(queries), "queries", flush=True)
    except Exception as error:
        detail["planning_error"] = type(error).__name__
        print(case_id, "planning failed", detail["planning_error"], flush=True)
    return case_id, detail


def retrieve(case_id, detail, session, provider, checkpoint):
    from novelty_agent_framework.tools.database_search.providers.arxiv_web import build_arxiv_web_search_tool

    historical = HistoricalSearch(session, detail["cutoff_utc"])
    search = build_arxiv_web_search_tool(provider, session=historical)
    groups = []
    for query in detail["queries"]:
        historical.params = None
        query["started_utc"] = now().isoformat()
        try:
            hits = search.search(query["query"], limit=PROTOCOL["per_query_limit"])
            query["hits"] = [
                {"rank": rank, "arxiv_id": work_id(hit.document_id),
                 "returned_id": hit.external_id, "title": hit.title}
                for rank, hit in enumerate(hits, 1)
            ]
            groups.append([hit["arxiv_id"] for hit in query["hits"]])
            print(case_id, query["strategy_id"], len(hits), "hits", flush=True)
        except Exception as error:
            query["error"] = type(error).__name__
            print(case_id, query["strategy_id"], "retrieval failed", query["error"], flush=True)
        query["web_parameters"] = historical.params
        checkpoint()
    interleaved = (paper for row in zip_longest(*groups) for paper in row if paper)
    detail["ranking"] = list(dict.fromkeys(interleaved))[:TOP_K]
    checkpoint()


async def run(args):
    if args.env_file:
        from dotenv import load_dotenv

        if not args.env_file.is_file():
            raise FileNotFoundError(args.env_file)
        load_dotenv(args.env_file, override=True)
    from novelty_agent_framework.config.factory import build_workflow
    from novelty_agent_framework.config.loader import load_application_config
    from novelty_agent_framework.tools.database_search.providers.arxiv import ArxivQueryAdapter
    from novelty_agent_framework.tools.database_search.providers.arxiv_web import build_arxiv_web_session

    config = load_application_config(profile_path=args.profile, overrides={
        "search_planner": {"strategy_mode": "independent_routes"},
    })
    model = config.models[config.search_planner.model.alias].model
    cases = json.loads((BENCHMARK / "dev/cases.json").read_text(encoding="utf-8"))
    start = now()
    run_id = f"{start:%Y%m%dT%H%M%S%fZ}-{args.profile.stem}-routes"
    output = ROOT / "outputs/planner_benchmark" / run_id
    output.mkdir(parents=True, exist_ok=False)
    metadata = planner_metadata(config.search_planner)
    routes = metadata["prompts"]["routes"]
    revision = f"v{routes['version']}" if routes["version"] else routes["sha256"][:12]
    record = {"started_utc": start.isoformat(), "model": model, "planner": f"独立检索路线 {revision}",
              "planner_config": metadata,
              "source_run": output.relative_to(ROOT).as_posix(), "cases_sha256": fingerprint(cases),
              "protocol": PROTOCOL, "cases": {}}

    def checkpoint():
        save(output / "run.json", record)

    checkpoint()
    print(model, record["source_run"], flush=True)
    planner = build_workflow(config, output_root=output / "workflow").services.search_planner
    if model == "gpt-6-luna":
        use_luna_request_fields(planner._client())
    provider = config.researcher.tools.database_search.providers["arxiv"]
    adapter = ArxivQueryAdapter(render_v2=bool(provider.get("render_v2", True)), web_transport=True)
    planned = await asyncio.gather(*(plan_case(case, planner, adapter) for case in cases))
    record["cases"] = dict(planned)
    checkpoint()
    session = build_arxiv_web_session(provider)
    for case_id, detail in planned:
        retrieve(case_id, detail, session, provider, checkpoint)
    if any("planning_error" in detail or any("error" in q for q in detail["queries"])
           for _, detail in planned):
        print("Incomplete attempt saved to", record["source_run"], flush=True)
        return 2
    save(output / "rankings.json", {case_id: detail["ranking"] for case_id, detail in planned})
    archive = BENCHMARK / "runs/dev" / f"{run_id}.json"
    save(archive, record)
    print("Archived", archive.relative_to(ROOT), flush=True)
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, type=Path, help="application model profile JSON")
    parser.add_argument("--env-file", type=Path, help="explicit dotenv file to load before configuration")
    raise SystemExit(asyncio.run(run(parser.parse_args())))
