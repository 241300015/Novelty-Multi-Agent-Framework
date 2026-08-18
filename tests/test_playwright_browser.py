import importlib.util

import pytest

from novelty_agent_framework.tools.playwright_browser import (
    PlaywrightBrowserClient,
    PlaywrightBrowserConfig,
    _requires_human,
)


def test_playwright_configuration_is_safely_bounded():
    config = PlaywrightBrowserConfig()
    assert config.headless is True
    assert config.same_origin_navigation is True
    assert {"image", "media", "font"} <= set(config.block_resource_types)


def test_human_gate_detection():
    assert _requires_human("Please verify you are human", "Page")
    assert _requires_human("Sign in to continue", "Article")
    assert not _requires_human("Public article body", "Article")


def test_missing_playwright_has_actionable_error():
    if importlib.util.find_spec("playwright") is not None:
        pytest.skip("Playwright package is installed in this environment")
    with pytest.raises(RuntimeError, match="playwright install chromium"):
        PlaywrightBrowserClient()


@pytest.mark.browser
def test_real_chromium_integration_is_explicit_only():
    pytest.skip("requires an explicitly started test-only HTTP server and Chromium")
