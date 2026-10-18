# Runtime Summary

## Run

Paper ID: exclude
Run ID: run-20261018T153609753099Z-cc3a447e20
Entrypoint: -
Input Identity: {}
Status: SUCCESS
Start: 2026-10-18T15:36:09.753122+00:00
End: 2026-10-18T15:36:26.370289+00:00
Duration: 16622 ms

## Environment

Git Branch: experiment/planner-live-20261018
Git Commit: 86b3a5104ba5dbe57e0a1fee82d556c2df221a71
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan_research_task | SUCCESS | 16602 ms |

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
Input tokens: 3112
Cached input tokens: 0
Output tokens: 671
Reasoning tokens: 0
Total tokens: 3783
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 2 | 3112 | 0 | 671 | 3783 | Unknown (priced subtotal 0.00000000) | 2 |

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
