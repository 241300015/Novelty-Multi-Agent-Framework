# Runtime Summary

## Run

Paper ID: live-batch
Run ID: run-20261018T153754832246Z-28a28db0ea
Entrypoint: -
Input Identity: {}
Status: FAILED
Start: 2026-10-18T15:37:54.832276+00:00
End: 2026-10-18T15:38:09.183839+00:00
Duration: 14357 ms

## Environment

Git Branch: experiment/planner-live-20261018
Git Commit: 86b3a5104ba5dbe57e0a1fee82d556c2df221a71
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan | SUCCESS | 0 ms |
| plan_research_task | FAILED | 14314 ms |
| plan_research_task | SUCCESS | 7535 ms |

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

Calls: 3
Input tokens: 4688
Cached input tokens: 0
Output tokens: 932
Reasoning tokens: 0
Total tokens: 5620
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 3 | 4688 | 0 | 932 | 5620 | Unknown (priced subtotal 0.00000000) | 3 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- plan_research_task / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 2, "code": "planner.repair.scope_violation", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "option_id": "repair_01aac5661c81cb73", "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "novelty_point_id": "NP-1", "task_id": "T-1", "terminal_reason": "non_retryable"}
- - / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 2, "code": "planner.repair.scope_violation", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "option_id": "repair_01aac5661c81cb73", "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "novelty_point_id": "NP-1", "task_id": "T-1", "terminal_reason": "non_retryable"}

## Integrity Gates

- None

## Last Completed Stage

plan_research_task
