from datetime import date

import pytest
from pydantic import ValidationError

from novelty_agent_framework.schemas import BrowserToolArguments, WebSearchToolArguments


def test_web_search_dates_and_limits():
    value = WebSearchToolArguments(
        query="standards report", start_date=date(2025, 1, 1), end_date=date(2025, 2, 1)
    )
    assert value.max_results == 5
    for invalid in (
        {"query": "x", "start_date": "2025-01-01"},
        {"query": "x", "start_date": "2025-02-01", "end_date": "2025-01-01"},
        {"query": "x", "time_range": "week", "start_date": "2025-01-01", "end_date": "2025-02-01"},
        {"query": "x", "max_results": 11},
        {"query": "x" * 1501},
    ):
        with pytest.raises(ValidationError):
            WebSearchToolArguments.model_validate(invalid)


@pytest.mark.parametrize("domain", ["https://example.com", "127.0.0.1", "example.com:443", "*.example.com", "example.com/path"])
def test_domain_filters_reject_non_hostnames(domain):
    with pytest.raises(ValidationError):
        WebSearchToolArguments(query="x", include_domains=[domain])


def test_browser_actions_are_discriminated_and_bounded():
    args = BrowserToolArguments(
        source_record_id="src_1",
        actions=[
            {"action": "wait_for", "selector": "article"},
            {"action": "click", "selector": "button.more"},
            {"action": "scroll", "screens": 3},
        ],
    )
    assert [item.action for item in args.actions] == ["wait_for", "click", "scroll"]
    for invalid in (
        {"source_record_id": "src", "actions": [{"action": "goto", "url": "https://x"}]},
        {"source_record_id": "src", "actions": [{"action": "scroll", "screens": 4}]},
        {"source_record_id": "src", "actions": [{"action": "click", "selector": "x" * 501}]},
        {"source_record_id": "src", "actions": [{"action": "scroll"}] * 6},
        {"source_record_id": "src", "url": "https://example.com"},
    ):
        with pytest.raises(ValidationError):
            BrowserToolArguments.model_validate(invalid)


def test_llm_visible_models_have_no_scope_or_url_fields():
    web = set(WebSearchToolArguments.model_fields)
    browser = set(BrowserToolArguments.model_fields)
    forbidden = {"subject_paper_id", "paper_id", "run_id", "task_id", "novelty_point_id", "api_key", "url"}
    assert not web & forbidden
    assert not browser & forbidden
