# Runtime, Profiles, Budgets & Evaluation (Agent Spec)

Operational reference for `experiment/agent-refactor`. Detailed trial procedures and rollback rules live in [docs/agent-refactor/operation.md](../agent-refactor/operation.md).

## 1. Configuration Precedence & Two-Layer Profiles

Precedence (low → high): schema defaults → bundled split configs → **deployment profile** (`--profile` / `NOVELTY_EXPERIMENT_PROFILE`) → **role profile** (`--agent-profile` / `NOVELTY_AGENT_PROFILE`) → env overrides → explicit CLI overrides.

- **Deployment profiles** (`config/profiles/`):
  - `local-workflow.json` (default), `local-dev-4b.json`, `local-dev-9b.json` (note: DEV-9B still pending endpoint acceptance on this branch)
  - `cloud-workflow.json` (SiliconFlow), `private-cloud-workflow.json` (DeepSeek official), `openai-gpt6-luna.json` (OpenAI hosted `gpt-6-luna`)
- **Role profiles** (`config/profiles/agent-*.json`):
  - *(omitted)* — all 5 roles use `legacy`
  - `agent-researcher.json` — only Researcher uses `standard`
  - `agent-standard.json` — all 5 roles use `standard` (status/TODO/compression off)
  - `agent-status.json` — `standard` + `status_mode=append` + Researcher TODO
  - `agent-compression.json` — `standard` + compression enabled for Researcher only

## 2. Unconditional Budgets & Usage Accounting

Implemented in `backend/env/dispatch_limits.py`, `backend/env/holdout_budget.py`, `core/model_allowance.py`, and `core/runtime_artifacts.py`.

- **Enforced even when `runtime_debug` is disabled**.
- **Run-level limits** (`project.runtime_debug`):
  - `max_run_model_tokens`: shared input + output token cap across all roles, repairs, summaries, and retries.
  - `max_run_model_cost_rmb`: RMB cap using `llm_pricing_path` (missing price blocks dispatch; mutually exclusive with `NOVELTY_RUN_MODEL_BUDGET_RMB`).
  - `max_run_seconds`: wall-clock deadline from runtime manager creation.
  - Enabling any of these three disables `public_resume_ttl_seconds`.
- **Reservation & reconciliation**: token and cost allowances reserve atomically under one lock before transport; confirmed pre-transport failures release reservations without counting an API call; timeouts/cancellations/missing usage do not auto-refund; contradictory or unresolved usage blocks formal report publication (`run.finished`).
- **Physical provider request budgets**: scoped per stage invocation / concurrent task (`budget_scope=stage_invocation_task`), plus optional run/stage/source totals.

## 3. Paired Study & Holdout Evaluation

- Modules: `experiments/{agent_study,agent_evaluation,agent_archive,holdout_study,holdout_study_close}.py`.
- Trial records and blind-review ledgers live in [docs/agent-refactor/README.md](../agent-refactor/README.md) (`holdout-protocol.md`, `holdout-result.md`, `evaluation.md`, `acceptance.md`).
- Release gate requires zero unauthorized actions, zero misattributed citations, reconciled usage/budgets, and non-negative precision/coverage lower bounds; current status remains **trial / opt-in only**.

## 4. Verification Commands

```bash
# Full offline regression
PYTHON_DOTENV_DISABLED=1 python -m pytest -o addopts= -q -rs

# Zero-model preflight for standard roles
PYTHONPATH=backend/src:. python scripts/inspect_config.py   --isolated-config --profile config/profiles/openai-gpt6-luna.json   --agent-profile config/profiles/agent-standard.json   --entrypoint paper_input --output outputs/refactor/inspect-standard.json

# Synthetic fixture smoke + read-only trajectory & prefix replay
python scripts/run_agent_fixture.py --profile config/profiles/openai-gpt6-luna.json   --mode standard --agent-profile config/profiles/agent-standard.json   --calls 8 --output outputs/refactor/smoke-test
python scripts/replay_trajectory.py <run_dir> --run-id synthetic --paper-id legacy-paper --prefix-summary

# Workspace read-only diagnostics
python scripts/reviewer_diagnostics.py outputs/<paper_id>
python scripts/reference_namespace_diagnostics.py outputs/<paper_id>
```
