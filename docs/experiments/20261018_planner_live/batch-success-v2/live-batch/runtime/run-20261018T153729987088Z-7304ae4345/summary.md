# Runtime Summary

## Run

Paper ID: live-batch
Run ID: run-20261018T153729987088Z-7304ae4345
Entrypoint: -
Input Identity: {}
Status: SUCCESS
Start: 2026-10-18T15:37:29.987115+00:00
End: 2026-10-18T15:37:37.888445+00:00
Duration: 7907 ms

## Environment

Git Branch: experiment/planner-live-20261018
Git Commit: 86b3a5104ba5dbe57e0a1fee82d556c2df221a71
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 6976 ms |
| plan_research_task | SUCCESS | 7822 ms |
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

Calls: 2
Input tokens: 2749
Cached input tokens: 0
Output tokens: 616
Reasoning tokens: 0
Total tokens: 3365
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 2 | 2749 | 0 | 616 | 3365 | Unknown (priced subtotal 0.00000000) | 2 |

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
