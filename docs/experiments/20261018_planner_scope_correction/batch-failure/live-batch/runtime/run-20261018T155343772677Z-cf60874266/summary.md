# Runtime Summary

## Run

Paper ID: live-batch
Run ID: run-20261018T155343772677Z-cf60874266
Entrypoint: -
Input Identity: {}
Status: FAILED
Start: 2026-10-18T15:53:43.772703+00:00
End: 2026-10-18T15:53:57.246403+00:00
Duration: 13480 ms

## Environment

Git Branch: fix/planner-scope-correction
Git Commit: 5152ec93c5df8e9e7d1a744eeb05d325b5fd776b
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan | SUCCESS | 0 ms |
| plan_research_task | FAILED | 13435 ms |
| plan_research_task | SUCCESS | 7522 ms |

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

Calls: 4
Input tokens: 7225
Cached input tokens: 0
Output tokens: 887
Reasoning tokens: 0
Total tokens: 8112
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 4 | 7225 | 0 | 887 | 8112 | Unknown (priced subtotal 0.00000000) | 4 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- plan_research_task / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "harness.decision.schema_invalid", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "restrict_repair", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "paths": [["concepts", 0, "terms", 0]]}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "fields": null, "option_id": "repair_27910a8e53f165fc", "protocol_corrections": 0, "rejected_paths": [["concepts", 0, "terms", 0]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 3, "code": "harness.decision.schema_invalid", "issues": [{"code": "harness.decision.schema_invalid", "detail": "Only program-issued field IDs are allowed in updates"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [], "fields": {"field_0": {"operation": "replace", "path": ["concepts", 0, "importance"], "value_schema": {"default": 2, "maximum": 3, "minimum": 1, "title": "Importance", "type": "integer"}}}, "option_id": "scoped_repair_27910a8e53f165fc", "protocol_corrections": 1, "rejected_paths": [["concepts", 0, "terms", 0]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Only program-issued field IDs are allowed in updates", "novelty_point_id": "NP-1", "task_id": "T-1", "terminal_reason": "non_retryable"}
- - / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "harness.decision.schema_invalid", "failure_category": "repair_protocol_error", "history": [{"action": "repair_output", "attempt": 1, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "Input should be less than or equal to 3", "path": ["concepts", 0, "importance"], "validation_type": "less_than_equal"}], "node": "draft_validation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "restrict_repair", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"concepts\", 0, \"terms\", 0]]", "paths": [["concepts", 0, "terms", 0]]}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [["concepts", 0, "importance"], ["concepts", 0, "terms", 0]], "fields": null, "option_id": "repair_27910a8e53f165fc", "protocol_corrections": 0, "rejected_paths": [["concepts", 0, "terms", 0]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 3, "code": "harness.decision.schema_invalid", "issues": [{"code": "harness.decision.schema_invalid", "detail": "Only program-issued field IDs are allowed in updates"}], "node": "repair_admission", "repair": {"actions": ["repair_schema_fields"], "allowed_paths": [["concepts", 0, "importance"]], "changed_paths": [], "fields": {"field_0": {"operation": "replace", "path": ["concepts", 0, "importance"], "value_schema": {"default": 2, "maximum": 3, "minimum": 1, "title": "Importance", "type": "integer"}}}, "option_id": "scoped_repair_27910a8e53f165fc", "protocol_corrections": 1, "rejected_paths": [["concepts", 0, "terms", 0]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "non_retryable"}], "last_error": "Only program-issued field IDs are allowed in updates", "novelty_point_id": "NP-1", "task_id": "T-1", "terminal_reason": "non_retryable"}

## Integrity Gates

- None

## Last Completed Stage

plan_research_task
