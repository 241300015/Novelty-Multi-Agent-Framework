# Interfaces, Retrieval & Error Codes (Agent Spec)

Source-of-truth index for cross-module contracts on `experiment/agent-refactor`. Verify exact fields in `backend/src/novelty_agent_framework/schemas/` and `core/errors.py`.

## 1. Database Provider Boundary & Conditional FB4

- Providers register via `RetrievalSourceRegistry` (`tools/database_search/factory.py`) and implement deterministic, LLM-free, network-free `QueryAdapter`s.
- Active providers: `arxiv` (default enabled, `web` transport default), `sciencedirect` / `springer` / `ieee_xplore` (disabled by default), `null_catalog` (testing only), `chinaxiv` (paused/unregistered).
- **Conditional FB4 (`agents/independent_search_planner.py`, `tools/database_search/structured_retrieval.py`)**:
  - Automatically applied when any standard search route contains **3 concept groups** (queries first 2 groups; appends 3rd only if hits succeed; max 6 logical requests per search).
  - Standard Researcher separates `observed_hit_count`, `returned_records`, mapping failures, and out-of-window candidate limits so normal truncation is never confused with retrieval failure or zero hits.

## 2. Provider–Reader Interface v1 & Nested Addresses

- Schemas: `schemas/materials.py`, `schemas/reader.py`; implementation: `material_store.py`, `tools/reader.py`, `tools/reference_reader.py`, `tools/material_reader.py`.
- Supports compound/nested candidate addresses and pagination (`artifact_id` + `namespace` across `references` and `subject_references`); mixed Reader arguments are rejected with explicit nested-address guidance.
- Existing observations are reused only when original permissions and parameters re-match.
- Test-enforced v1 JSON fixture (do not move): [docs/provider-reader-interface-v1.example.json](../provider-reader-interface-v1.example.json).

## 3. Validator Metadata, Publication Timing & Author Names

- Modules: `core/metadata_verification.py`, `core/publication_timing.py`, `core/author_names.py`, `agents/evidence_validator.py`.
- External metadata verification (Crossref / DataCite / OpenAlex style) is optional/injected, never mutates persisted manifests, and never bypasses local SHA-256 / quote checks.
- Author-name normalization supports `Charlotte E. Lee` and `Lee, Charlotte E.` (single comma) with family/given boundary preservation; comma-less family-first names, multi-word surnames, initials/diacritics, and organizational names remain known limitations.
- arXiv Atom dates are labeled as first submissions; arXiv DOI comparisons normalize version suffixes; bound first editions require independent confirmation.

## 4. Failure Codes & Recovery Rules

- Single source of truth: `core/errors.py`, `core/failure_classification.py`, `schemas/failures.py`.
- Test-enforced catalog (do not move): [docs/error-and-supplement-codes.md](../error-and-supplement-codes.md).
- Never mask provider HTTP/network failures (`FAILED` / `PROVIDER_FAILED`) as `ZERO_RESULT`.
- Pre-transport local validation/admission failures are recorded without consuming an API call allowance.
- Context-length rejections, schema/format errors, and budget exhaustion never trigger paid cloud model fallback.
