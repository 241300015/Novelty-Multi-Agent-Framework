# Interfaces, Providers & Error Codes (Agent Spec)

Source-of-truth index for cross-module contracts. Always verify exact field definitions in the linked Python modules rather than duplicating large tables.

## 1. Database Provider Boundary

- Implementation root: `backend/src/novelty_agent_framework/tools/database_search/`.
- Every structured database plugs in via `RetrievalSource` (`ports/` + `tools/database_search/retrieval_sources.py`) and registers in `RetrievalSourceRegistry` (`tools/database_search/factory.py`).
- Active source is selected by `retrieval.active_source`. Workflow, Agents, Reader, and domain schemas must remain provider-agnostic.
- **Current providers**:
  - `arxiv` — enabled by default; default transport is `web` (`search_transport: "web"`), opt-in `"api"`. Both share process-level rate limiting, retry, and circuit breaking.
  - `sciencedirect` — disabled by default; requires Elsevier API key; offline contract-tested.
  - `springer` — disabled by default; Springer Nature Meta API + Open Access JATS (TDM full text requires separate license).
  - `ieee_xplore` — disabled by default; Metadata API + Open Access full text only.
  - `null_catalog` — testing-only Null Object returning empty results; never use for production novelty assessment.
  - `chinaxiv` — **paused / unregistered** (no stable public keyword API or accessible OAI-PMH endpoint; do not scrape HTML as formal support).

### Adding a New Provider
1. Implement `QueryAdapter` (deterministic, LLM-free, network-free), `SearchTool`, optional `MetadataTool` / `FullTextTool` under `tools/database_search/providers/<name>/`.
2. Register in `tools/database_search/factory.py` and declare schema/defaults in `config/schemas.py` & `config/settings.example.json` (disabled by default unless explicitly approved).
3. Add offline contract tests under `tests/test_<name>_provider.py` covering query compilation, error vs. zero-result separation (`FAILED` vs. `ZERO_RESULT`), and rate-limit/timeout handling.

## 2. Provider–Reader Interface v1

- Schemas: `schemas/materials.py` and `schemas/reader.py`.
- Implementation: `material_store.py`, `tools/material_reader.py`, `tools/full_text_reader.py`, `tools/record_reader.py`, `tools/reader.py`, `tools/reference_reader.py`.
- Core rules:
  - Provider returns `MaterialAcquisitionResult` containing persisted handles (`work_id`, `source_record_id`, `artifact_id`, `namespace`, format, SHA-256).
  - Reader consumes `artifact_id` + `namespace` (never bare filesystem paths from the LLM), reads bounded character/segment slices, and emits `ReferenceReadResult` with exact `char_start`, `char_end`, and `sha256`.
  - Both `references` and `subject_references` namespaces share the same Reader contract; cross-namespace bare ID collisions are expected and must be disambiguated by `namespace`.
  - Test-enforced v1 JSON contract fixture (do not move): [docs/provider-reader-interface-v1.example.json](../provider-reader-interface-v1.example.json) (validated by `tests/test_material_schemas.py`).

## 3. Validator Metadata Verification & Author-Name Matching

- Modules: `core/metadata_verification.py`, `tools/metadata_retrieval.py`, `core/author_names.py`, `agents/evidence_validator.py`.
- External metadata verification is optional/injected via `metadata_retrieval` (supports Crossref / DataCite / OpenAlex style sources; DOI is optional—title/author/year lookup is supported).
- External matches may fill missing local identifiers during the check, but **never mutate persisted manifests** or bypass local SHA-256 / quote / range checks.
- Every execution status and failure reason is recorded in `integrity.metadata_authenticity` using unified `FailureCode`s (distinguishing no-match, missing-fields, ambiguity, conflict, and technical failure).
- **Author-name normalization (`core/author_names.py`)**:
  - Supports `Charlotte E. Lee` (given-first) and `Lee, Charlotte E.` (family-first with single comma).
  - Comparison keys preserve family/given boundary (so `Lee, Charlotte E.` != `E. Lee, Charlotte`); inputs with >1 comma or empty side fall back to raw text comparison.
  - Author lists compare positionally in original order.
  - **Known limitations (do not assume handled)**: comma-less family-first names, multi-word surnames (`de la Cruz`), initials vs. full names, diacritics/transliteration, suffixes/titles, and organizational names (which may be mis-parsed as personal names because structured `nameType`/`givenName`/`familyName` fields are not yet propagated).

## 4. Failure Codes & Recovery Actions

- **Single source of truth**: `backend/src/novelty_agent_framework/core/errors.py`, `core/failure_classification.py`, `schemas/failures.py`.
- **Test-enforced catalog (do not move)**: [docs/error-and-supplement-codes.md](../error-and-supplement-codes.md) — `tests/test_correction_trace.py` asserts every `FailureCode` in code is documented here.
- Error taxonomy separates **layer**, **detecting node**, **category code**, and **specific cause code** (`FailureCode`), plus bounded **recovery actions** (`RecoveryAction`).
- Design rules when adding or handling codes:
  - Never mask provider HTTP/network failures (`FAILED` / `PROVIDER_FAILED`) as empty search results (`ZERO_RESULT`).
  - A recommended `RecoveryAction` is a structured fact, not proof that recovery executed or succeeded.
  - All local repair/correction attempts must emit structured audit events (`core/correction_trace.py`) and respect existing attempt/model budgets.
  - Context-length rejections, schema/format errors, and budget exhaustion must **never** trigger paid cloud model fallback.
