# Architecture, Data Flow & Harness Contracts (Agent Spec)

Canonical technical reference for modifying workflow nodes, Agents, Harnesses, Gates, and persistence.
Source of truth for schemas is always `backend/src/novelty_agent_framework/schemas/`.

## 1. End-to-End Workflow Graph

Entrypoint: `backend/src/novelty_agent_framework/workflows/novelty.py`.

```text
START
→ extract_points                  # PointExtractor Harness (verified full paper by default, staged reading on fallback)
→ plan                            # Coordinator.plan → NoveltyBrief + scoped ResearchTasks
→ dispatch_planning_tasks         # Send one branch per (novelty_point_id, task_id)
→ plan_and_research               # Within each branch, plan_research_task → run_research_task
→ validate_evidence               # DefaultEvidenceValidator (local SHA-256/quote + optional external metadata)
→ review_evidence                 # EvidenceReviewer (per-card controlled reading → per-point card_choices_v3)
→ validate_synthesis_input        # Gate A: validate_review_integrity (candidate/discarded pools)
→ check_final_evidence_sufficiency
  ├─ plan_supplement              # Coordinator.plan_supplement → re-enters dispatch_planning_tasks
  └─ synthesize_report            # Coordinator.synthesize_draft + deterministic assemble_report → Gate B
→ render_report                   # Version-gated Renderer → default & concise Markdown
→ END
```

Key boundary rules:
- Downstream nodes in-process consume state objects; **Renderer** is strictly disk-read and gated by `report-inputs.json`.
- `review_reuse.py` reuses validated card/point reviews across recovery rounds when inputs are unchanged.
- `check_final_evidence_sufficiency` checks both minimum valid card counts and semantic sufficiency cutoff (`730e892a3` / `d2622ffcc`) so supplementation stops early once verified coverage is sufficient.

## 2. Stage-by-Stage Harness Contracts

### 2.1 PointExtractor (`core/extractor_harness.py`, `agents/point_extractor.py`)
- `point_extractor.harness.enabled` is strictly `true` (legacy non-harness extraction and `conservative_dedup` are removed).
- The default `point_extractor.harness.strategy=auto` projects every verified PaperInput body segment and available abstract/contribution fields into `prompts/extractor/full_paper.md`. The model receives only the title and short source handles with text. The Harness restores frozen source locations before constructing NoveltyPoints. No model-generated IDs are accepted.
- Full-paper extraction normally calls the model once. A contract failure permits one correction within the generation budget, retaining the system and paper messages as an immutable prefix. A successful draft has `exit_reason=contract_validated`, `semantic_review_passed=false` and pending coverage. It is never recorded as a semantic approval.
- When the read limits or context prevent full input, the Harness falls back to staged reading. An unavailable local counter also selects staged reading. Context failures do not grant extra generation calls. Transport errors and invalid corrections stop the extraction. Set `strategy=staged` to select the original reader, generation, semantic review and bounded repair prompts directly.
- The local DEV profiles set `full_paper_counter=llama_cpp` to check the rendered prompt and reserved output against the smaller of profile and slot windows. Other profiles use dispatch admission when enforced, otherwise a conservative request byte guard. This guard is not a token measurement. Custom clients without a fit check own admission.
- The run-specific reading snapshot is separate from the subject-reference bootstrap cache. Keep the frozen run ID, source hash and offsets in the trace and persisted claims, never in the full-paper model prefix.

### 2.2 SearchPlanner — FB4 Independent Routes (`agents/independent_search_planner.py`, `agents/search_plan_compiler.py`)
- Default `search_planner.strategy_mode = "fb4"` (prompt: `prompts/search_planner/routes.md`).
- Single LLM call per task produces 3 independent routes: `direct_precedent`, `similar_mechanism`, `similar_effect` (1–3 concept groups per route; AND across groups, OR within groups).
- Execution: 3-group routes query the first 2 groups first and append the 3rd group only if hits succeed; max 6 queries per source per search, max 8 hits/query, round-robin dedup capped at 8 candidates.
- `strategy_mode = "independent_routes"` runs Strategy A (1–2 groups, single pass); `"legacy_tiers"` preserves 3-tier (`strict`/`medium`/`broad`) compatibility.
- FB4 uses one bounded `plan_and_research` branch per task. Record planning and research separately. Start retrieval as soon as that task has a valid bound plan. Join once before evidence validation. A malformed FB4 JSON or schema draft fails its task and is disclosed in the report. If every initial plan fails, stop. Do not substitute a zero-hit result. Legacy planner repair remains separate.
- A nonempty initial task set may cover a subset of points. Disclose omissions. Reject unknown or duplicate identities and preserve explicit supplement decision bindings.

### 2.3 TaskResearcherWorkflow & Work-Scoped Status (`workflows/research_task.py`, `core/research_card_harness.py`, `core/research_harness_status.py`)
- Default config: `guided_reading=true`, `text_choices=true`, prompt `prompts/research/choice_only.md`.
- Guided Researcher text menus with deferred card building may auto-select a single policy-authorized initial Reader action (last abstract or selected body). Recovery, pending Reader text, continuations, acquisition, stop/skip and all judgment choices stay model-driven. Automatic selections consume exploration turns and use the normal resolver, validation and tool budgets. Model turn counters exclude them.
- Trace links `harness/automatic_selection` to the Reader via `agent_tool_call_id`. There is no synthetic assistant message, parent model call or agent argument. A selection records intent only. Check the tool outcome separately.
- Incompatible with `enable_evidence_checkpoint=true` (rejected at config load).
- Planner route context is propagated into guided reading and card building.
- **Work-scoped Researcher status**: `core/research_harness_status.py` scopes card-stage status facts to the **current Work** being turned into an `EvidenceCard`, preventing cross-Work leakage in the status projection.
- **Full-text & card bounds**: guided full-text acquisition and card selection are bounded with audit receipts (`workflows/card_full_text.py`, `prompts/research/card_selection.md`).
- **EvidenceCardBuilder** (`tools/evidence_card_builder.py`): binds model-selected quote intervals against trusted `ReferenceReadResult`s from the current tool trace, producing verbatim `quote`, `work_id`, `artifact_id`, `namespace`, and `char_start..char_end`.

### 2.4 Harness Status & Immutable Prefix (`core/harness_state.py`, `core/harness_status.py`)
- Harness status is enabled by default (`HarnessStatusConfig`).
- Request prefixes remain immutable across turns (`c82f545d8`); dynamic runtime/status tail is appended after stable breakpoints so local KV cache and Luna prompt caching stay intact.
- `backend/env/context_admission.py` governs context admission (`off` / `observe` / `enforce`).

### 2.5 Reviewer (`agents/evidence_reviewer.py`, `agents/reviewer_card.py`, `workflows/reviewer_reading_policy.py`, `workflows/reviewer_summary_policy.py`)
- Default `controlled_reading=true`, per-card prompt `prompts/reviewer/review_support.md`.
- Per-card flow: initial material check → reading decision → Reader execution → re-evaluation → card-level support output (no point-level verdict/confidence at card stage).
- After a read, one menu offers further authorized reads and four explicit stop-and-rate options. The selected rating is recorded in the reassessment history before drafting. When no reads remain, reassessment is still mandatory. If no read is possible at the initial decision, the Harness records `reading_decision=unavailable` and proceeds to the draft without claiming a voluntary skip.
- Point-level synthesis uses `card_choices_v3` (`prompts/reviewer/summarize_reviews.md`): model selects which card judgments to adopt/discard, optionally performs targeted re-reads, and writes point-level conclusions.
- Raw outputs persist to `reviewer/card-reviews.json` and `reviewer/point-reviews.json`.
- **Point-level decision (prompt v8).** The normal finish action opens a draft without selecting a verdict. The wire schema puts verdict_reason first. Unresolved conflicts and empty adoption still require insufficient evidence. After a successful feature-level check, the point reviewer can withhold the checked card/Work/feature comparison while keeping other comparisons from that card. Preserve the original card and record this choice in the summary state.
- Work-only citations use a separate recheck action. It permits keeping or discarding the card, never withholding a feature. Both scopes share request and character limits. Withheld comparisons stay outside subsequent feature menus and cannot become Work-only citations through withholding.
- Readers sharing a ReferenceStore can reuse immutable decoded text after integrity verification. Each read still verifies current files, bindings and source maps, constructs a fresh range and charges the requesting role’s own budget.
- **Deferred optimization.** Task-specific semantic compression and cross-agent note reuse remain isolated experiments. The production workflow and benchmark baseline need no extra extraction call. Preserve independent access to authorized sources. See [decision, measurements and restart criteria](../reviewer-reason-first-20261214.md#暂缓上下文语义压缩与跨-agent-复用).

### 2.6 Coordinator Supplement & Report Assembly (`agents/coordinator.py`, `core/coordinator_harness.py`, `core/report_*.py`)
- Supplement planning receives structured `SupplementPlanningInput` (`core/supplement_input.py`) with trigger facts (insufficient cards, failure/recovery reasons) and emits `RecoveryDecision` / follow-up `ResearchTask`s.
- Report synthesis (`core/report_partition.py`, `core/report_binding.py`, `core/report_adoption.py`, `core/report_projection.py`):
  - Prompts are bounded and partitioned by `NoveltyPoint` with reserved synthesis model calls (`331587135`) and tightened excerpts (`f1d3d5277`).
  - `assemble_report` deterministically binds verified Reviews, source snapshots, and execution facts into `NoveltyReport`.

## 3. Integrity Gates & Rendering

Execution order (`core/integrity_gates.py`, `report_inputs.py`, `tools/renderer.py`):

1. **Validator (`validate_evidence`)**: checks schema, Card ID uniqueness, task/point ownership, local file existence, SHA-256, `char_start`/`char_end`, verbatim quote match, and local/external metadata alignment. Writes accepted + rejected records to `evidence-cards.json`.
2. **Gate A (`validate_synthesis_input` → `validate_review_integrity`)**: splits Reviewer outputs into `reviewer/candidates.json` and `reviewer/discarded.json`, validates candidate references/verdict rules (e.g., `not_novel` requires one Work supporting all claimed features with citations), writes `novelty-reviews.json` and `integrity/gate-a.json`. Invalid point reviews degrade to `insufficient_evidence` (`incomplete_reason=technical_error`).
3. **Gate B (`validate_report_integrity`)**: audits `NoveltyReport` against stage artifacts and writes `integrity/gate-b.json` (audit-only, non-blocking; full report displays audit status).
4. **Renderer Version Gate (`report_inputs.py`)**: verifies `run_id`, file SHA-256, and dependency versions in `report-inputs.json` before rendering `default` (`<paper_id>-report.md`) and `concise` (`<paper_id>-concise.md`). Any mismatch blocks rendering and preserves existing reports.

## 4. Workspace Directory Layout

```text
outputs/<paper_id>/
├── paper-input/                     # full.md, content-list.json, images/, others/paper.json
├── references/                      # Retrieved candidate manifest (list.json) + documents/<work_id>/
├── subject_references/              # Target paper reference manifest (list.json) + documents/
├── novelty-points.json
├── retrieval-plans.json             # research_tasks, search_plans, executed_queries, query_plan
├── candidate-audit.json
├── research-runs/<point_id>/<task_id>/attempt-<n>.json
├── evidence-cards.json
├── reviewer/                        # card-reviews.json, point-reviews.json, candidates.json, discarded.json
├── novelty-reviews.json             # Formal Gate A-approved reviews
├── integrity/                       # gate-a.json, gate-b.json
├── recovery/<run_id>/               # Per-round supplement gating & Coordinator planning audit
├── runtime/<run_id>/                # Runtime Debug artifacts & llm_calls/ usage logs
├── report.json
├── report-inputs.json               # Sealing manifest for Renderer version gate
└── report/
    ├── <paper_id>-report.md         # Full audit report (templates/markdown/default.md)
    └── <paper_id>-concise.md        # Presentation report (templates/markdown/concise.md)
```
