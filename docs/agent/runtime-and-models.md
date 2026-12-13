# Runtime, Config, Models & Testing (Agent Spec)

Reference for configuration precedence, model adapters (local Qwen / DeepSeek / GPT-6 Luna), budgets, diagnostics, and test execution.

## 1. Configuration Precedence & Profiles

- Composition root: `backend/src/novelty_agent_framework/config/` (`loader.py`, `schemas.py`, `factory.py`, `experiment.py`).
- Standard startup lifecycle: `load_application_config` → `preflight_config` → `prepare_startup` (writes startup snapshot with effective values, provenance, prompts, and dependencies).
- Precedence (low → high): schema defaults → config fragments (`settings.example.json`, `models.example.json`, `agents/*.example.json`) → profile (`NOVELTY_EXPERIMENT_PROFILE`) → supported env overrides (`NOVELTY_*_MODEL`) → explicit CLI/code overrides. Dicts deep-merge; lists replace wholesale.
- **Active profiles** (`config/profiles/`, details in [config/README.md](../../config/README.md)):
  - `local-workflow.json` (default): local OpenAI-compatible server (`http://127.0.0.1:8000/v1`, `LOCAL_VLLM_API_KEY=local`), MinerU PDF parser, `ocr_fallback_enabled=false`.
  - `local-dev-4b.json` / `local-dev-9b.json`: RTX 2080 Ti `llama.cpp` `DEV-4B` / `DEV-9B` (65,536 ctx, Reviewer output cap 2,048 tokens).
  - `cloud-workflow.json`: SiliconFlow (`SILICONFLOW_API_KEY`), OCR fallback enabled.
  - `private-cloud-workflow.json`: DeepSeek official API (`DEEPSEEK_API_KEY`), OCR fallback via SiliconFlow.
  - `openai-gpt6-luna.json`: OpenAI hosted `gpt-6-luna` (`OPENAI_API_KEY`, `reasoning_effort=none`).
  - Legacy experiment profiles (`local-baseline`, `remote-baseline`, `local-reader-reuse`, `local-harness-guarded`, `local-harness-closure`) explicitly keep legacy tool loops; do not use them as templates for new production features.

## 2. Model Client, Fallback & GPT-6 Luna Adaptation

- Modules: `backend/env/model_client.py`, `backend/env/model_switch.py`, `backend/env/luna_chat.py`, `diagnostics/llm_usage.py`.
- **Fallback chain**: Local → SiliconFlow → Private DeepSeek. Triggered only by connection/timeout/missing-credential/auth-quota/5xx errors; requires explicit user approval (Web UI prompt or CLI `[y/N]`); unattended entrypoints abort.
- **GPT-6 Luna (`backend/env/luna_chat.py`)**:
  - Detected for `https://api.openai.com/v1` + `gpt-6-luna`.
  - Wraps strict `json_schema` payloads containing `anyOf` into a Luna-compatible result wrapper (`needs_result_wrapper`) and unwraps on response, keeping wire schemas stable across rotating Harness menus (`14c258e65`).
  - Places cache breakpoints on stable history boundaries before the dynamic runtime tail (`764bac55c`).
  - Priced in `config/llm_pricing.json` (`fb5ff2502`); unknown prices are marked `UNPRICED`, never `0`.
- **Capability declarations**: `tool_calling`, `json_object`, and `vision` are never inferred automatically; model switching only substitutes text calls and never sends images to non-vision models.

## 3. Budgets & Isolation

- **Physical provider request budget** (`core/runtime_artifacts.py`, `config/schemas.py`):
  - Scoped **per stage invocation / concurrent task** (`budget_scope=stage_invocation_task`), NOT a single workflow-wide pool.
  - Concurrent research tasks, initial vs. supplement rounds, and Validator rounds each receive independent quotas; cached hits do not consume quota; failed HTTP requests do.
  - Current defaults (`settings.example.json`, raised in `9f78fb4c6`):
    - `max_model_calls = 600` (run-wide)
    - `max_physical_provider_requests = 120` (per stage/task default)
    - `provider_request_limits_by_stage`: `run_research_task = 32`, `validate_evidence = 160`
- **Researcher Harness budgets**:
  - Under `guided_reading=true`, FB4 runs 1 discovery round; legacy 3-tier plans run up to 3 rounds with independent `per_tool_limits` per round and scaled task caps.
  - `candidate_limit_per_task` limits returned candidates per search call, distinct from tool-call counts.

## 4. Runtime Debug Artifacts & Browser Runtime

- **Runtime Debug** (`core/runtime_artifacts.py`): enabled by default (`project.runtime_debug.enabled=true`). Writes `outputs/<paper_id>/runtime/<run_id>/` with `manifest.json`, stage `meta.json`, `llm_calls/` (tokens, latency, RMB cost), `provider_budget/*.json`, `summary.json`, and `summary.md`.
- **Compact trace pilot** — set `project.runtime_debug.trace_mode=true` with recording enabled.
  The default remains false. The pilot skips stage I/O snapshots and the second workspace
  archive. Use a distinct output root for repeated experiments requiring immutable paper
  workspaces. Formal results, corrections, provider records and manifest/summary stay in place.
  Legacy scripts reading `llm_calls/`, `tools/` or stage snapshots need the default mode.
  Each stage invocation has `traces/stage_NNNN.jsonl` and unstaged events use
  `traces/workflow.jsonl`. Use the global sequence to merge streams, and parent stage ID
  plus point/task scope to navigate nesting. Agents sharing a stage share its stream.
  The request stores ordered references to stage-local definitions after secret redaction.
  A missing final newline denotes an incomplete write. A start without a completion indicates
  an unresolved operation, not a confirmed cause. Inspect one recorded call with
  `PYTHONPATH=backend/src:. python scripts/read_runtime_trace.py <stage.jsonl> --call llm_0001`.

- **Browser Runtime** (`tools/browser_runtime.py`, `diagnostics/browser_preflight.py`):
  - `PlaywrightBrowserBackend` requires `playwright` + Chromium (`python -m playwright install chromium`).
  - Supports offline/fixture vs. live network modes; run zero-model preflight before live browser runs.

## 5. Testing & Diagnostics Playbook

```bash
# 1. Full offline regression (must pass before finishing backend work)
PYTHONPATH=backend/src pytest -m "not live"

# 2. Focused suites by area
pytest tests/test_independent_search_routes.py tests/test_search_planner.py
pytest tests/test_harness_status_v03.py tests/test_research_card_harness.py
pytest tests/test_gpt6_luna_compat.py tests/test_prompt_library.py tests/test_response_language.py
pytest tests/test_integrity_gates.py tests/test_renderer.py tests/test_renderer_versions.py
pytest tests/test_provider_budget_scopes.py tests/test_api.py

# 3. Live smoke (explicit user request / credentials required)
pytest -m live tests/test_live_arxiv_tools.py -s

# 4. Read-only diagnostics on a workspace (never dumps raw quotes/body text)
python scripts/reviewer_diagnostics.py outputs/<paper_id>
python scripts/reference_namespace_diagnostics.py outputs/<paper_id>
python scripts/reader_failure_diagnostics.py outputs/<paper_id>

# 5. Local llama.cpp synthetic probe (text, image, JSON, tool calling, 64K ctx)
python3 deploy/llama-cpp/probe.py DEV-9B --base-url http://127.0.0.1:8000/v1
```

### Reviewer budget isolation

- Both workflow factories resolve `reviewer.read_window_chars` independently of Researcher. The checked-in agent fragment uses 8,000 characters and the Luna profile uses 16,000. The Reviewer-only reader supports up to 32,000.
- `reviewer.summary_budget_mode=independent` gives each point its own `summary_max_calls` allowance for the two-stage summary, including repairs. Shared mode restores the ordinary model-call cap. Independent calls still count toward monetary reservations and total usage. With runtime recording enabled the same point shares its allowance across rounds within a run. Report reserve and card guards still apply. See [configuration](../../config/README.md).
