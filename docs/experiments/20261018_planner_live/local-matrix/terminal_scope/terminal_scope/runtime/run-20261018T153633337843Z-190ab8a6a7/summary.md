# Runtime Summary

## Run

Paper ID: terminal_scope
Run ID: run-20261018T153633337843Z-190ab8a6a7
Entrypoint: -
Input Identity: {}
Status: FAILED
Start: 2026-10-18T15:36:33.337868+00:00
End: 2026-10-18T15:36:47.935082+00:00
Duration: 14602 ms

## Environment

Git Branch: experiment/planner-live-20261018
Git Commit: 86b3a5104ba5dbe57e0a1fee82d556c2df221a71
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan_research_task | FAILED | 14580 ms |

## Tool Calls

| Tool | Calls | Success | Failed | Empty |
|---|---:|---:|---:|---:|

## Runtime Diagnostics

| Diagnostic | Status | Calls | Failed | Primary finding | Detail |
|---|---|---:|---:|---|---|
| reader | INCOMPLETE | 0 | 0 | - | `diagnostics/reader.json` |
| reference_namespace | INCOMPLETE | 0 | 0 | - | `diagnostics/reference_namespace.json` |
| reviewer | INCOMPLETE | 0 | 0 | - | `diagnostics/reviewer.json` |

## Run Outcome

- None

## LLM Token Usage and Cost

Calls: 2
Input tokens: 3400
Cached input tokens: 0
Output tokens: 610
Reasoning tokens: 0
Total tokens: 4010
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 2 | 3400 | 0 | 610 | 4010 | Unknown (priced subtotal 0.00000000) | 2 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- plan_research_task / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 2, "code": "planner.repair.scope_violation", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "option_id": "repair_a7daaedf1a5deeb7", "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "novelty_point_id": "NP-1", "task_id": "T-live-terminal_scope", "terminal_reason": "non_retryable"}
- - / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 2, "code": "planner.repair.scope_violation", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "option_id": "repair_a7daaedf1a5deeb7", "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "novelty_point_id": "NP-1", "task_id": "T-live-terminal_scope", "terminal_reason": "non_retryable"}

## Integrity Gates

- None

## Last Completed Stage

None
