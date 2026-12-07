# AGENTS.md — Novelty Multi-Agent Framework

This repository is a LangGraph-based academic paper novelty assessment backend + React frontend.
This file is the primary entrypoint for coding agents. Follow these invariants and consult `docs/agent/` on demand.

> **Do NOT read `docs/archive/` or `docs/experiments/` as current specifications.** They are historical records and may contain outdated contracts or links.

## 1. Hard Invariants (Do Not Break)

1. **Control Plane vs. Data Plane**
   - `LLM = Control Plane`, `Harness / Tool Runtime = Data Plane`.
   - Models choose `option_id` or intent arguments; the Harness injects trusted task scope, resolves persistent handles (`source_record_id`, `artifact_id`, `read_id`), enforces budgets, and returns minimal projections.
   - Never ask the LLM to carry raw tool payloads, file paths, or fabricate provenance offsets.

2. **Identity & Namespace Isolation**
   - A task's workflow identity is `(novelty_point_id, task_id)` — `task_id` is only unique within one `NoveltyPoint`.
   - Reference storage has two namespaces: `references` (retrieved candidates) and `subject_references` (target paper references). Every Reader/Validator/Artifact lookup MUST be namespace-aware; identical bare `artifact_id` values across namespaces are valid.
   - Never deduplicate `EvidenceCard`s by title or guess `Work` identity from titles.

3. **Retrieval & Provider Boundaries**
   - Default `search_planner.strategy_mode` is `fb4`: one LLM call generates 3 independent routes (`direct_precedent`, `similar_mechanism`, `similar_effect`), compiled deterministically. `legacy_tiers` remains opt-in compatibility only.
   - `QueryAdapter` is deterministic, LLM-free, and network-free.
   - Workflows, Agents, and domain Schemas must NOT branch on database provider names; providers plug in via `RetrievalSourceRegistry`.
   - Never call `SearchPlanner` from inside database retrieval tools.

4. **Harness Context, Status & Prompt Caching**
   - Harness status projection (`core/harness_status.py`, `core/harness_state.py`) is enabled by default. Researcher card-building status is **Work-scoped** (`core/research_harness_status.py`).
   - Keep Harness request prefixes immutable across turns so KV cache / prompt caching stays valid.
   - Keep GPT-6 Luna wire-protocol adaptations (strict `json_schema` result wrapper, cache breakpoints, `reasoning_effort=none`) isolated in `backend/env/luna_chat.py` — never leak provider quirks into domain schemas.

5. **Prompt Standardization & Language Boundary (Track B)**
   - Production prompts live in `backend/src/novelty_agent_framework/prompts/` and are written in standardized **English** instructions. Do not concatenate prompts inside routers or LangGraph nodes.
   - Retrieval queries follow `ResearchTask.language` (e.g., English for arXiv). Explanatory prose (summaries, comparisons, rationales) is enforced as **Simplified Chinese** at the model-call boundary by `response_language.py`. Never translate or mutate persisted historical artifacts during re-rendering.

6. **Integrity Gates, Provenance & Rendering**
   - `DefaultEvidenceValidator` verifies local file existence, SHA-256, character ranges, verbatim quotes, and local/external metadata. Production runs must NEVER disable `require_source_location`. Validator does NOT reject cards by confidence/relevance threshold.
   - `Gate A` (`validate_review_integrity`, node name `validate_synthesis_input`) splits Reviewer outputs into candidate vs. discarded pools and audits candidates without silently rewriting invalid references.
   - `Renderer` reads only sealed workspace files verified by `report-inputs.json` (run ID, SHA-256, stage dependency versions). Re-rendering must never call an LLM.

7. **Secrets & Budget Safety**
   - Never commit real API keys or write them into `.env.example`, configs, tests, or docs. `backend/.env` is gitignored.
   - Paid model fallback requires explicit user approval; unattended entrypoints must abort rather than auto-approve.

## 2. Code Map

| Subsystem | Key Paths |
| --- | --- |
| Main LangGraph workflow & state | `backend/src/novelty_agent_framework/workflows/novelty.py`, `workflows/state.py` |
| Task Researcher & reading/review policies | `workflows/research_task.py`, `workflows/research_reading_policy.py`, `workflows/reviewer_reading_policy.py`, `workflows/reviewer_summary_policy.py`, `workflows/review_reuse.py` |
| Agents | `agents/point_extractor.py`, `agents/coordinator.py`, `agents/independent_search_planner.py`, `agents/search_planner.py`, `agents/search_plan_compiler.py`, `agents/research.py`, `agents/evidence_validator.py`, `agents/evidence_reviewer.py`, `agents/reviewer_card.py` |
| Harness, status & recovery | `core/tool_call_harness.py`, `core/harness_state.py`, `core/harness_status.py`, `core/research_harness_status.py`, `core/extractor_harness.py`, `core/planner_repair.py`, `core/research_card_harness.py`, `core/coordinator_harness.py`, `core/recovery_policy.py` |
| Validation, gates & errors | `core/integrity_gates.py`, `core/metadata_verification.py`, `core/author_names.py`, `core/errors.py`, `core/failure_classification.py` |
| Report assembly & rendering | `core/report_binding.py`, `core/report_adoption.py`, `core/report_partition.py`, `core/report_projection.py`, `report_inputs.py`, `tools/renderer.py`, `tools/renderer_sections.py`, `templates/markdown/` |
| Retrieval, Reader & Browser | `tools/database_search/`, `tools/reader.py`, `tools/reference_reader.py`, `tools/material_reader.py`, `tools/full_text_reader.py`, `tools/browser.py`, `tools/browser_runtime.py` |
| Schemas (source of truth) | `backend/src/novelty_agent_framework/schemas/` |
| Prompts & language enforcement | `backend/src/novelty_agent_framework/prompts/`, `response_language.py` |
| Model client, Luna & context admission | `backend/env/model_client.py`, `backend/env/luna_chat.py`, `backend/env/model_switch.py`, `backend/env/context_admission.py`, `backend/env/prompt_library.py` |
| Config & profiles | `backend/src/novelty_agent_framework/config/`, `config/profiles/`, [config/README.md](config/README.md) |
| PDF processing | `backend/src/novelty_agent_framework/processing/` |
| FastAPI & services | `main.py`, `routers/`, `services/workflow_service.py`, `services/jobs.py`, `services/model_budget.py` |
| Frontend (React + Vite + pnpm) | `frontend/` |
| Multi-GPU `llama.cpp` ops | `deploy/llama-cpp/` |

## 3. On-Demand Agent Specs

Read only the spec relevant to your task:

- [docs/agent/architecture-and-harness.md](docs/agent/architecture-and-harness.md) — Workflow stages, FB4 routing, Harness state/status (including Work-scoped Researcher), Extractor/Reviewer/Coordinator contracts, Gate A/B, and workspace persistence.
- [docs/agent/contracts-and-codes.md](docs/agent/contracts-and-codes.md) — Database Provider boundaries, Provider–Reader v1 contract, Validator metadata verification & author-name rules, and FailureCode / RecoveryAction conventions.
- [docs/agent/runtime-and-models.md](docs/agent/runtime-and-models.md) — Config precedence, profile matrix, local Qwen / DeepSeek / GPT-6 Luna wire & pricing rules, request budget isolation, Runtime Debug artifacts, Browser runtime, and test/diagnostic commands.

## 4. Standard Verification Commands

Run in the `Novelty` Conda environment from repo root:

```bash
# Full offline regression suite (default gate before finishing any backend change)
PYTHONPATH=backend/src pytest -m "not live"

# Targeted API / workflow checks
pytest tests/test_api.py tests/test_workflow.py tests/test_workflow_reviewer.py

# Zero-model config inspection
PYTHONPATH=backend/src:. python scripts/inspect_config.py \
  --profile config/profiles/local-workflow.json \
  --isolated-config --entrypoint paper_input --output /tmp/novelty-config.json

# Read-only workspace diagnostics
python scripts/reviewer_diagnostics.py outputs/<paper_id>
python scripts/reference_namespace_diagnostics.py outputs/<paper_id>

# Frontend verification
cd frontend && pnpm test && pnpm build
```
