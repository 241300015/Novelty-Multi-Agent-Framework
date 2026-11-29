"""Model dispatch with the same endpoint and inference settings as the frozen ablation."""
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from dotenv import dotenv_values

NEW = Path(__file__).resolve().parent
OLD = NEW.parent / "planner-group-ablation"
sys.path.insert(0, str(OLD))
import plan
from plan import load, save
from backend.env import ChatMessage, ModelCallOptions, ModelProfile, OpenAICompatibleChatClient


def configure(path=None):
    if path is None:
        return
    values = dotenv_values(path)
    for name in ("OPENAI_API_KEY", "LOCAL_VLLM_API_KEY"):
        if values.get(name):
            os.environ[name] = values[name]


def call(model, messages):
    local = model == "qwen"
    if model not in ("luna", "qwen"):
        raise ValueError(f"Unknown planner model {model}")
    cfg = plan.P
    alias = cfg["local_control"]["model"] if local else cfg["model"]
    endpoint = cfg["local_control"]["base_url"] if local else "https://api.openai.com/v1"
    key = (os.getenv("LOCAL_VLLM_API_KEY") or "local-no-auth") if local else os.environ["OPENAI_API_KEY"]
    effort = {} if local else {"reasoning_effort":cfg["reasoning_effort"]}
    profile = ModelProfile(alias=alias,model=alias,base_url=endpoint,api_key=key,supported_params=frozenset(effort))
    opts = ModelCallOptions(temperature=cfg["temperature"], max_tokens=cfg["max_completion_tokens"],
        timeout_seconds=180,response_format={"type":"json_object"},extra_body=effort)
    row = dict(calls=1, model=alias, endpoint=endpoint, started=datetime.now(timezone.utc).isoformat(),
               messages=messages, usage={}, valid=False, retries=0)
    start=time.monotonic()
    try:
        response=OpenAICompatibleChatClient(profile).complete([ChatMessage(**m) for m in messages],options=opts)
        row.update(raw_text=response.content,response=response.raw,usage=response.usage)
    except Exception as exc:
        row["error"] = {"type":type(exc).__name__, "message":str(exc)}
    row["seconds"] = round(time.monotonic()-start,3)
    return row
