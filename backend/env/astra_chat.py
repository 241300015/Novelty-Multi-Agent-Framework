"""GPT-6.3 Astra Chat Completions. No Luna cache breakpoints."""
from .luna_chat import prepare_strict_format


def is_astra_chat(base_url: str, model: str) -> bool:
    return base_url.rstrip("/") == "https://api.openai.com/v1" and model == "gpt-6.3-astra"


def prepare_astra_payload(payload: dict) -> dict:
    if "max_tokens" in payload:
        payload["max_completion_tokens"] = payload.pop("max_tokens")
    payload.setdefault("reasoning_effort", "low")
    for key in ("temperature", "top_p", "stop"):
        payload.pop(key, None)
    if not payload.get("tools"):
        payload.pop("tool_choice", None)
    return prepare_strict_format(payload, stable_menu=False)
