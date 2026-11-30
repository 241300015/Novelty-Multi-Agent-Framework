"""Resolve the P3 model overlay against an existing WSL loopback deployment."""

from __future__ import annotations

from ipaddress import ip_address
import json
import os
from pathlib import Path
from urllib.parse import urlsplit

MODEL_ID = "novelty-qwen3:8b-ctx8k"
MODEL_ALIAS = "formal-qwen3-8b-ctx8k"
ENDPOINT_ENV = "NOVELTY_QWEN_BASE_URL"
PROFILE = (
    Path(__file__).resolve().parents[2]
    / "docs/experiments/formal-workflow-revalidation/qwen-profile.json"
)


def resolve_qwen_overlay(
    profile_path: str | Path = PROFILE, *, endpoint: str | None = None
) -> dict:
    """Return a fresh typed-config overlay with an explicitly local endpoint."""
    configured = endpoint if endpoint is not None else os.environ.get(ENDPOINT_ENV)
    error = ValueError(f"{ENDPOINT_ENV} requires a literal loopback HTTP /v1 endpoint")
    if not configured:
        raise error
    try:
        parsed = urlsplit(configured)
        loopback = ip_address(parsed.hostname or "").is_loopback
        port = parsed.port
    except ValueError as exc:
        raise error from exc
    if (
        not loopback
        or parsed.scheme not in {"http", "https"}
        or not port
        or parsed.path not in {"/v1", "/v1/"}
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
        or any(char.isspace() for char in configured)
    ):
        raise error

    with Path(profile_path).open(encoding="utf-8") as handle:
        overlay = json.load(handle)
    profile = overlay["models"][MODEL_ALIAS]
    if profile["model"] != MODEL_ID or profile["base_url"] != "${" + ENDPOINT_ENV + "}":
        raise ValueError("P3 profile must name the frozen local model and endpoint placeholder")
    profile["base_url"] = f"{parsed.scheme}://{parsed.netloc}/v1"
    return overlay
