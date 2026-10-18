# Runtime Summary

## Run

Paper ID: scope_extra
Run ID: run-20261018T155133036137Z-0b4bd9e34e
Entrypoint: -
Input Identity: {}
Status: SUCCESS
Start: 2026-10-18T15:51:33.036164+00:00
End: 2026-10-18T15:51:49.356152+00:00
Duration: 16325 ms

## Environment

Git Branch: fix/planner-scope-correction
Git Commit: 5152ec93c5df8e9e7d1a744eeb05d325b5fd776b
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan_research_task | SUCCESS | 16306 ms |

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
Input tokens: 5672
Cached input tokens: 0
Output tokens: 628
Reasoning tokens: 0
Total tokens: 6300
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 3 | 5672 | 0 | 628 | 6300 | Unknown (priced subtotal 0.00000000) | 3 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- None

## Integrity Gates

- None

## Last Completed Stage

plan_research_task
