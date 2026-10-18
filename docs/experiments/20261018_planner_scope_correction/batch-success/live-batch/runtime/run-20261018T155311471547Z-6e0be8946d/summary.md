# Runtime Summary

## Run

Paper ID: live-batch
Run ID: run-20261018T155311471547Z-6e0be8946d
Entrypoint: -
Input Identity: {}
Status: SUCCESS
Start: 2026-10-18T15:53:11.471576+00:00
End: 2026-10-18T15:53:26.740641+00:00
Duration: 15276 ms

## Environment

Git Branch: fix/planner-scope-correction
Git Commit: 5152ec93c5df8e9e7d1a744eeb05d325b5fd776b
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 15222 ms |
| plan_research_task | SUCCESS | 8955 ms |
| dispatch_research_tasks | SUCCESS | 5 ms |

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
Input tokens: 7127
Cached input tokens: 0
Output tokens: 896
Reasoning tokens: 0
Total tokens: 8023
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 4 | 7127 | 0 | 896 | 8023 | Unknown (priced subtotal 0.00000000) | 4 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- None

## Integrity Gates

- None

## Last Completed Stage

dispatch_research_tasks
