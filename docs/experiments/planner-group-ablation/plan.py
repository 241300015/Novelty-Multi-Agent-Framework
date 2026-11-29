"""Run the randomized planner-only experiment. One dispatch per observation."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from typing import Annotated
import json
import os
import random
import sys
import time

from dotenv import dotenv_values
from pydantic import Field, create_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT), str(ROOT / "backend/src")]
from backend.env import ChatMessage, ModelCallOptions, ModelProfile, OpenAICompatibleChatClient, PromptLibrary
from novelty_agent_framework.agents.independent_search_planner import IndependentSearchPlannerAgent
from novelty_agent_framework.schemas import ResearchTask
from novelty_agent_framework.schemas.search_routes import ConceptGroup, RouteDraft, RouteDraftSet

def load(path):
    return json.loads(path.read_text())

def save(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(obj, ensure_ascii=False, indent=2) + "\n")
    tmp.replace(path)

P = load(HERE / "protocol.json")
CASES = load(HERE / "inputs/fixed.json")

def contract(cap):
    if cap == 2:
        return RouteDraftSet
    groups = Annotated[tuple[ConceptGroup, ...], Field(min_length=1, max_length=cap)]
    route = create_model("RouteDraft", __base__=RouteDraft, concepts=(groups, ...))
    routes = Annotated[tuple[route, ...], Field(min_length=3, max_length=3)]
    return create_model("RouteDraftSet", __base__=RouteDraftSet, routes=(routes, ...))

def task_for(case):
    return ResearchTask(task_id="T-1", novelty_point_id=case, **CASES[case]["payload"]["task"])

def prompt(arm, case):
    cap = P["caps"][arm]
    schema = contract(cap).model_json_schema()
    rendered = PromptLibrary(ROOT/"backend/src/novelty_agent_framework/prompts").render(
        "search_planner/routes", payload=json.dumps(CASES[case]["payload"], ensure_ascii=False),
        schema=json.dumps(schema, ensure_ascii=False))
    instruction = "Use one or two concept groups per route."
    assert rendered.system.count(instruction) == 1
    clause = {2:instruction, 3:"Use one to three concept groups per route.",
              4:"Use one to four concept groups per route.",
              None:"Use one or more concept groups per route."}[cap]
    return [ChatMessage(role="system", content=rendered.system.replace(instruction, clause)),
            ChatMessage(role="user", content=rendered.user)]

def schedule():
    rng = random.Random(P["shuffle_seed"])
    for rep in range(1, P["repetitions"]+1):
        block = [(case, arm, rep) for case in CASES for arm in P["caps"]]
        rng.shuffle(block)
        yield from block

def run(job, output, local):
    case, arm, rep = job
    path = output/"plans"/f"{case}-{arm}-{rep}.json"
    if path.exists():
        return
    messages = prompt(arm, case)
    model = P["local_control"]["model"] if local else P["model"]
    endpoint = P["local_control"]["base_url"] if local else "https://api.openai.com/v1"
    effort = {} if local else {"reasoning_effort":P["reasoning_effort"]}
    key = (os.getenv("LOCAL_VLLM_API_KEY") or "local-no-auth") if local else os.environ["OPENAI_API_KEY"]
    profile = ModelProfile(alias=model, model=model, base_url=endpoint, api_key=key,
                           supported_params=frozenset(effort))
    options = ModelCallOptions(temperature=P["temperature"], max_tokens=P["max_completion_tokens"],
        timeout_seconds=180, response_format={"type":"json_object"}, extra_body=effort)
    row = dict(case=case, arm=arm, replicate=rep, model=model, endpoint=endpoint,
               started=datetime.now(timezone.utc).isoformat(),
               messages=[{"role":m.role,"content":m.content} for m in messages], repairs=0, valid=False)
    start = time.monotonic()
    try:
        response = OpenAICompatibleChatClient(profile).complete(messages, options=options)
        row["response"] = response.raw
        row["usage"] = response.usage
        obj = IndependentSearchPlannerAgent._parse_model_response(response)
        row["draft"] = obj
        row["plan"] = contract(P["caps"][arm]).model_validate(obj).bind(task_for(case)).model_dump(mode="json")
        row["valid"] = True
    except Exception as exc:
        row["error"] = {"type": type(exc).__name__, "message": str(exc)}
    row["seconds"] = round(time.monotonic()-start,3)
    save(path,row)
    print(case,arm,rep,row["valid"],flush=True)

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=HERE/"data")
    parser.add_argument("--env-file",type=Path)
    parser.add_argument("--local",action="store_true")
    args=parser.parse_args()
    if args.local and args.output == HERE/"data":
        args.output=HERE/"local-data"
    if args.env_file:
        name="LOCAL_VLLM_API_KEY" if args.local else "OPENAI_API_KEY"
        key=dotenv_values(args.env_file).get(name)
        if key: os.environ[name]=key
    if not args.local and not os.getenv("OPENAI_API_KEY"):
        parser.error("Set OPENAI_API_KEY or pass --env-file")
    base=contract(2).model_json_schema()
    for cap in P["caps"].values():
        other=contract(cap).model_json_schema()
        field=other["$defs"]["RouteDraft"]["properties"]["concepts"]
        assert field.get("maxItems")==cap
        field["maxItems"]=2
        assert other==base
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda job: run(job,args.output,args.local),schedule()))
