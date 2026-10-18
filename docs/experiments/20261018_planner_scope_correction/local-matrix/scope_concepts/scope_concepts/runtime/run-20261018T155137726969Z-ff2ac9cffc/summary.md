# Runtime Summary

## Run

Paper ID: scope_concepts
Run ID: run-20261018T155137726969Z-ff2ac9cffc
Entrypoint: -
Input Identity: {}
Status: FAILED
Start: 2026-10-18T15:51:37.726994+00:00
End: 2026-10-18T15:51:54.475613+00:00
Duration: 16753 ms

## Environment

Git Branch: fix/planner-scope-correction
Git Commit: 5152ec93c5df8e9e7d1a744eeb05d325b5fd776b
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan_research_task | FAILED | 16730 ms |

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
Input tokens: 5511
Cached input tokens: 0
Output tokens: 634
Reasoning tokens: 0
Total tokens: 6145
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 3 | 5511 | 0 | 634 | 6145 | Unknown (priced subtotal 0.00000000) | 3 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- plan_research_task / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "model.output.schema_invalid", "failure_category": "invalid_model_output", "history": [{"action": "repair_output", "attempt": 1, "code": "planner.draft.too_many_concepts", "issues": [{"code": "planner.draft.too_many_concepts", "detail": "共 7 个概念（上限 6）", "fix": "合并或删除冗余概念，最多保留 6 个", "paths": [["concepts"]]}], "node": "compilation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "restrict_repair", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"strategies\", 0, \"level\"]]", "paths": [["strategies", 0, "level"]]}], "node": "repair_admission", "repair": {"actions": ["rebuild_concepts"], "allowed_paths": [["concepts"], ["strategies", 0, "focus_concepts"], ["strategies", 1, "focus_concepts"], ["strategies", 2, "focus_concepts"]], "changed_paths": [["concepts"], ["strategies", 0, "level"]], "fields": null, "option_id": "repair_58eb1afc09a31f78", "protocol_corrections": 0, "rejected_paths": [["strategies", 0, "level"]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 3, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "List should have at least 1 item after validation, not 0", "path": ["concepts"], "validation_type": "too_short"}], "node": "draft_validation", "repair": {"actions": ["rebuild_concepts"], "allowed_paths": [["concepts"], ["strategies", 0, "focus_concepts"], ["strategies", 1, "focus_concepts"], ["strategies", 2, "focus_concepts"]], "changed_paths": [["concepts"]], "fields": {"field_0": {"operation": "replace", "path": ["concepts"], "value_schema": {"items": {"$ref": "#/$defs/SearchConceptDraft"}, "minItems": 1, "title": "Concepts", "type": "array"}}, "field_1": {"operation": "replace", "path": ["strategies", 0, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}, "field_2": {"operation": "replace", "path": ["strategies", 1, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}, "field_3": {"operation": "replace", "path": ["strategies", 2, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}}, "option_id": "scoped_repair_58eb1afc09a31f78", "protocol_corrections": 1, "rejected_paths": [["strategies", 0, "level"]], "revalidation": "failed", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "attempt_limit"}], "last_error": "SearchPlanner 输出不符合 SearchPlanDraft schema", "novelty_point_id": "NP-1", "task_id": "T-live-scope_concepts", "terminal_reason": "attempt_limit"}
- - / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "model.output.schema_invalid", "failure_category": "invalid_model_output", "history": [{"action": "repair_output", "attempt": 1, "code": "planner.draft.too_many_concepts", "issues": [{"code": "planner.draft.too_many_concepts", "detail": "共 7 个概念（上限 6）", "fix": "合并或删除冗余概念，最多保留 6 个", "paths": [["concepts"]]}], "node": "compilation", "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "restrict_repair", "attempt": 2, "code": "planner.repair.scope_violation", "issues": [{"code": "planner.repair.scope_violation", "detail": "Repair changed unauthorized fields: [[\"strategies\", 0, \"level\"]]", "paths": [["strategies", 0, "level"]]}], "node": "repair_admission", "repair": {"actions": ["rebuild_concepts"], "allowed_paths": [["concepts"], ["strategies", 0, "focus_concepts"], ["strategies", 1, "focus_concepts"], ["strategies", 2, "focus_concepts"]], "changed_paths": [["concepts"], ["strategies", 0, "level"]], "fields": null, "option_id": "repair_58eb1afc09a31f78", "protocol_corrections": 0, "rejected_paths": [["strategies", 0, "level"]], "revalidation": "not_run", "stage": "failed"}, "retry_delay_seconds": 0.0, "terminal_reason": ""}, {"action": "stop", "attempt": 3, "code": "model.output.schema_invalid", "issues": [{"code": "model.output.schema_invalid", "detail": "List should have at least 1 item after validation, not 0", "path": ["concepts"], "validation_type": "too_short"}], "node": "draft_validation", "repair": {"actions": ["rebuild_concepts"], "allowed_paths": [["concepts"], ["strategies", 0, "focus_concepts"], ["strategies", 1, "focus_concepts"], ["strategies", 2, "focus_concepts"]], "changed_paths": [["concepts"]], "fields": {"field_0": {"operation": "replace", "path": ["concepts"], "value_schema": {"items": {"$ref": "#/$defs/SearchConceptDraft"}, "minItems": 1, "title": "Concepts", "type": "array"}}, "field_1": {"operation": "replace", "path": ["strategies", 0, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}, "field_2": {"operation": "replace", "path": ["strategies", 1, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}, "field_3": {"operation": "replace", "path": ["strategies", 2, "focus_concepts"], "value_schema": {"items": {"type": "string"}, "title": "Focus Concepts", "type": "array"}}}, "option_id": "scoped_repair_58eb1afc09a31f78", "protocol_corrections": 1, "rejected_paths": [["strategies", 0, "level"]], "revalidation": "failed", "stage": "failed"}, "retry_delay_seconds": 0, "terminal_reason": "attempt_limit"}], "last_error": "SearchPlanner 输出不符合 SearchPlanDraft schema", "novelty_point_id": "NP-1", "task_id": "T-live-scope_concepts", "terminal_reason": "attempt_limit"}

## Integrity Gates

- None

## Last Completed Stage

None
