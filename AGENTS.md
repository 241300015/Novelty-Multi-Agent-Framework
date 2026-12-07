# AGENTS.md — Novelty Multi-Agent Framework (`experiment/agent-refactor`)

This worktree is the **experimental Standard Agent Architecture refactor** branch (`experiment/agent-refactor`).
All five roles default to `legacy`; the new `standard` loop is **opt-in / trial-only** (not yet approved for default release).
Follow these invariants and consult `docs/agent/` and `docs/agent-refactor/` on demand.

> **Do NOT read `docs/archive/` or `docs/experiments/` as current specifications.**

## 1. Hard Invariants (Do Not Break)

1. **Dual-Mode Separation (`legacy` default vs. opt-in `standard`)**
   - Role selection lives in `config/agent_modes.py` and is activated via `--agent-profile` / `NOVELTY_AGENT_PROFILE` (`config/profiles/agent-*.json`).
   - Role profiles may only set per-role `execution_mode` and `standard` options; explicit conflicts with legacy menus, legacy checkpoints, or legacy templates MUST be rejected at startup.
   - Never transfer active budgets, native state, receipts, or unconfirmed writes across `legacy` and `standard` modes.

2. **System-First Message Protocol & Source Attribution**
   - In `standard` mode, only message index `0` uses `system`; tools are supplied via native `tools`.
   - Runtime status and validation corrections MUST be sent as **source-attributed `user` context** (`core/runtime_messages.py`), never mutating tool bodies and always keeping `assistant` tool-call groups paired with every `tool` response.
   - `status_mode` defaults to `off`; `status_mode="replace"` requires explicit `allow_status_replace=true` and is incompatible with `compression.enabled=true`.

3. **Pre-Action Authorization, Evidence Receipts & Publication Timing**
   - Every tool call is authorized before execution; tool observations and finish proposals are verified separately (`core/standard_loop.py`, `core/standard_evidence.py`).
   - Submissions bind to issued read segments and active receipts; closing requires disposing every active receipt. Material grants are rechecked within tool batches and across every report dispatch (`core/report_receipts.py`).
   - Publication timing (`core/publication_timing.py`): label arXiv Atom dates as first submissions, compare normalized arXiv DOI values, and require independent confirmation of bound first editions.

4. **Trajectory Integrity, Resume & Compression**
   - Trajectory writers are locked and emit content-addressed, scoped immutable events (`core/trajectory.py`). Read-only replay (`scripts/replay_trajectory.py`) must never trigger external requests.
   - Checkpoint reopen/disposal requires authorization; revoked checkpoints must be quarantined (`core/runtime_resume.py`).
   - Oversized standard report inputs partition by full `NoveltyPoint` before dispatch (`core/report_partition.py`) without silently dropping citations. Multi-turn compression (`core/standard_compression.py`) archives complete tool groups and rebuilds verified public contexts without resetting task, tool, or evidence permissions.

5. **Unconditional Budget Enforcement & Usage Closure**
   - Run-level model, provider, token (`max_run_model_tokens`), RMB (`max_run_model_cost_rmb`), and wall-clock (`max_run_seconds`) limits are enforced **even when `runtime_debug` is disabled** (`backend/env/dispatch_limits.py`, `core/model_allowance.py`).
   - Account for verified local failures before transport without counting an API call. Reserve and reconcile usage under a single lock; pending, contradictory, or over-limit usage blocks formal report publication.

6. **Identity, Namespace & Retrieval Boundaries**
   - Workflow task identity is `(novelty_point_id, task_id)`. Reference lookups across `references` and `subject_references` MUST be namespace-aware. Never deduplicate `EvidenceCard`s by title.
   - Standard Planner automatically applies **FB4** when any route has 3 concept groups (2 groups first, 3rd only if hits succeed; max 6 logical requests). Standard Researcher distinguishes `observed_hit_count`, `returned_records`, mapping failures, and out-of-window records.

7. **Secrets & Study Hygiene**
   - Never commit `backend/.env` or real API keys. Never copy synthetic `trajectory=approved` settings into real-paper trials.
   - Treat frozen trial ledgers in `docs/agent-refactor/` as append/audit-controlled records; do not rewrite settled results silently.

## 2. Code Map (`experiment/agent-refactor`)

| Subsystem | Key Paths |
| --- | --- |
| Dual-mode config & audit | `backend/src/novelty_agent_framework/config/agent_modes.py`, `config/context_options.py`, `config/execution_audit.py`, `config/schemas.py`, `config/factory.py` |
| Standard Agent Loop & prompts | `core/standard_loop.py`, `core/standard_prompts.py`, `core/standard_status.py`, `core/standard_single.py`, `prompts/standard/` |
| Standard role implementations | `core/standard_extractor.py`, `agents/reviewer_standard.py`, `agents/reviewer_standard_history.py`, `agents/reviewer_standard_tools.py`, `core/coordinator_standard.py`, `core/coordinator_standard_binding.py`, `core/coordinator_standard_reader.py` |
| Evidence, receipts & publication | `core/standard_evidence.py`, `core/evidence_bindings.py`, `core/evidence_log.py`, `core/evidence_sources.py`, `core/reviewer_publication.py`, `core/report_receipts.py`, `core/publication_timing.py`, `core/report_partition.py` |
| Context, prefix & compression | `core/request_prefix.py`, `core/runtime_messages.py`, `core/context_projection_standard.py`, `core/context_views.py`, `core/context_archive.py`, `core/context_handoff.py`, `core/standard_compression.py`, `backend/env/chat_history.py`, `backend/env/context_admission.py` |
| Trajectory, resume & budgets | `core/trajectory.py`, `core/runtime_resume.py`, `core/runtime_trace.py`, `core/runtime_artifacts.py`, `core/model_allowance.py`, `backend/env/dispatch_limits.py`, `backend/env/holdout_budget.py`, `backend/env/model_client.py` |
| Workflows & legacy Harness | `workflows/novelty.py`, `workflows/research_task.py`, `core/tool_call_harness.py`, `core/extractor_harness.py`, `core/research_card_harness.py`, `core/coordinator_harness.py`, `core/integrity_gates.py` |
| Paired study & evaluation | `experiments/agent_study.py`, `experiments/agent_evaluation.py`, `experiments/agent_archive.py`, `experiments/holdout_study.py`, `experiments/holdout_study_close.py` |
| Schemas, tools & Renderer | `schemas/`, `tools/database_search/`, `tools/reader.py`, `tools/renderer.py`, `report_inputs.py`, `templates/markdown/` |
| Profiles & trial docs | `config/profiles/agent-*.json`, [config/README.md](config/README.md), [docs/agent-refactor/README.md](docs/agent-refactor/README.md) |

## 3. On-Demand Agent Specs

- [docs/agent/architecture-and-harness.md](docs/agent/architecture-and-harness.md) — Dual-mode architecture, Standard Agent Loop, message/prefix rules, evidence receipts, trajectory/resume, compression, and Gate A/B.
- [docs/agent/contracts-and-codes.md](docs/agent/contracts-and-codes.md) — Provider boundaries, FB4 conditional 3-group retrieval, Provider–Reader v1, metadata/timing verification, and FailureCode rules.
- [docs/agent/runtime-and-models.md](docs/agent/runtime-and-models.md) — Deployment + role profile matrix, unconditional run/token/RMB/time budgets, trajectory replay, and verification commands.
- [docs/agent-refactor/operation.md](docs/agent-refactor/operation.md) — Trial operation, rollback, and smoke-test instructions.

## 4. Standard Verification Commands

```bash
# Offline regression (blocks local .env overrides)
PYTHON_DOTENV_DISABLED=1 python -m pytest -o addopts= -q -rs

# Zero-model config & role preflight
PYTHONPATH=backend/src:. python scripts/inspect_config.py   --isolated-config --profile config/profiles/openai-gpt6-luna.json   --agent-profile config/profiles/agent-standard.json   --entrypoint paper_input --output outputs/refactor/inspect-standard.json

# Read-only trajectory replay & prefix audit
python scripts/replay_trajectory.py <run_dir> --run-id <run_id> --paper-id <paper_id> --prefix-summary
```
