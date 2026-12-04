"""Synthetic deployment evidence used only with intercepted Chat requests."""

from dataclasses import replace

from backend.env import ContextTokenMeasurement, ModelProfile, OpenAICompatibleChatClient


def with_chat(profile):
    return replace(profile, chat={
        "provider": profile.provider, "endpoint": profile.base_url, "model": profile.model,
        "tested_on": "2026-12-04", "source": "tests/standard_chat_fixture.py",
        "history_rule": "public", "multi_call": True, "user_followup": True,
        "legal_status_slot": "tool_tail", "status_replace": True,
        "prefix_bound": False, "prefix_rewrite_source": "tests/test_standard_compression.py (synthetic)",
    })


def count_tokens(payload):
    return ContextTokenMeasurement(64, "fixture")


def fixture_client():
    profile = ModelProfile(alias="fixture", model="fixture", api_key="synthetic",
                           defaults={"max_tokens": 128})
    return OpenAICompatibleChatClient(with_chat(profile), token_counter=count_tokens)
