# Dual-Mode & Standard Agent Architecture (Agent Spec)

Technical specification for the `experiment/agent-refactor` branch.
Schema source of truth: `backend/src/novelty_agent_framework/schemas/`.

## 1. Dual-Mode Execution Model (`config/agent_modes.py`)

Every role defaults to `execution_mode="legacy"` (existing Harness). Opting into `standard` via `--agent-profile` / `NOVELTY_AGENT_PROFILE` binds fixed contracts (`CONTRACTS` in `config/agent_modes.py`):

| Role | Legacy Default | Standard Contract (`prompts/standard/`) |
| --- | --- | --- |
| `point_extractor` | `extractor_harness` | `core/standard_extractor.py` (`extractor_generate`, `extractor_review`, `extractor_correct`) |
| `search_planner` | Single-call / legacy tiers | Single-call `planner_routes`; auto-applies FB4 when any route has 3 concept groups |
| `researcher` | `guided_reading` + `text_choices` menu | `core/standard_loop.py` + `standard/researcher` (native tools, `guided_reading=False`, `text_choices=False`, `enable_evidence_checkpoint=False`) |
| `reviewer` | `controlled_reading=True` | `agents/reviewer_standard.py` (`reviewer_card`, `reviewer_summary`, `controlled_reading=False`) |
| `coordinator` | `coordinator_harness` | `core/coordinator_standard.py` (`coordinator_supplement`, `coordinator_synthesize`, point partitioning) |

Outer workflow invariants remain shared across both modes (`workflows/novelty.py`):
- Planning batch barrier, dynamic `(novelty_point_id, task_id)` fan-out/fan-in, `DefaultEvidenceValidator`, `Gate A` (`validate_synthesis_input`), sufficiency check & supplement loop, `Gate B`, and version-gated `Renderer` (`report-inputs.json`).

## 2. Standard Agent Loop (`core/standard_loop.py`)

- **Frozen role context**: per-role prompt templates, filtered Skill metadata (`load_skill` on demand), tool definitions, and output schemas are frozen before loop start (`core/standard_prompts.py`, `core/request_prefix.py`).
- **Pre-action authorization**: every tool call in an assistant response is checked for scope/permission/budget in original order before execution; rejected/failed calls still emit paired `tool` observations.
- **System-first message order** (`core/runtime_messages.py`, `backend/env/chat_history.py`):
  - Message `0` is the only `system` message.
  - Task inputs, retrieved materials, runtime status (`core/standard_status.py`), and validation corrections use `user` messages with explicit source attribution (real user text cannot spoof runtime authority).
  - Tool observations carry read text directly once; runtime status is appended only after a full tool-call group completes.
- **Status & TODO controls**:
  - `status_mode` defaults to `"off"`. `"append"` appends attributed runtime status; `"replace"` requires `allow_status_replace=True` and is forbidden when `compression.enabled=True`.
  - `todos_enabled` allows Researcher TODO updates, which never grant permissions or alter completion/citation gates. Restricted recovery hides `load_skill` / `todos` unless explicitly enabled in `standard.recovery_auxiliary_tools`.

## 3. Evidence Receipts, Publication Timing & Report Partitioning

- **Receipts (`core/standard_evidence.py`, `core/evidence_bindings.py`, `core/evidence_log.py`)**:
  - Reader issues verified read segments; Researcher submits, revises, or withdraws per-Work cards against active receipts.
  - Loop termination requires disposing every active receipt (or explaining zero-card completion).
  - Material grants are rechecked within tool batches and across every report dispatch (`core/report_receipts.py`, `core/reviewer_publication.py`).
- **Publication timing (`core/publication_timing.py`)**:
  - Uses explicit, consistent target metadata years and verifiable source records; arXiv Atom dates are labeled as first submissions; normalized arXiv DOI values are compared; bound first editions require independent confirmation.
- **Oversized report synthesis (`core/report_partition.py`)**:
  - Standard synthesis attempts whole-paper input first; on local admission overflow or verified provider context-overflow rejection, partitions cleanly by full `NoveltyPoint`, validates each partition, and merges without dropping citations.

## 4. Trajectory, Resume & Compression

- **Trajectory (`core/trajectory.py`)**: locked writers persist content-addressed immutable scoped events (requests, tool calls, receipts, budget deductions, `run.finished`). Replay via `scripts/replay_trajectory.py` is strictly read-only.
- **Resume (`core/runtime_resume.py`)**: reopening or disposing public checkpoints verifies authorization and quarantines revoked checkpoints. `public_resume_ttl_seconds` cannot be combined with run-level token/RMB/time limits.
- **Compression (`core/standard_compression.py`, `core/context_*.py`)**: disabled by default (`standard.compression.enabled=false`). When enabled, triggers at high-water mark, archives complete tool groups (keeping rejected replies paired with corrections), and can rebuild verified public contexts on overflow without resetting task, tool, or evidence permissions.

## 5. Integrity Gates & Sealed Rendering

- **Validator (`validate_evidence`)**: local file existence, SHA-256, character range, verbatim quote, and local/external metadata verification.
- **Gate A (`validate_synthesis_input`)**: candidate vs. discarded pool separation and citation/verdict closure; invalid point reviews degrade to `insufficient_evidence` (`technical_error`).
- **Publication gate**: when any `standard` role is active, formal report publication also requires reconciled usage/allowance closure and verified adopted task receipts & reviewer grants.
- **Renderer**: reads only sealed workspace files verified by `report-inputs.json` (`default` and `concise` Markdown).
