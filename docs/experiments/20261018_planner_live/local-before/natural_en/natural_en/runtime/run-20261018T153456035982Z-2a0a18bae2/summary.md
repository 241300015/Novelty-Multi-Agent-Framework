# Runtime Summary

## Run

Paper ID: natural_en
Run ID: run-20261018T153456035982Z-2a0a18bae2
Entrypoint: -
Input Identity: {}
Status: SUCCESS
Start: 2026-10-18T15:34:56.036011+00:00
End: 2026-10-18T15:35:03.117656+00:00
Duration: 7088 ms

## Environment

Git Branch: experiment/planner-live-20261018
Git Commit: 86b3a5104ba5dbe57e0a1fee82d556c2df221a71
Model: None / None
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| plan_research_task | SUCCESS | 7064 ms |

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

Calls: 1
Input tokens: 1465
Cached input tokens: 0
Output tokens: 289
Reasoning tokens: 0
Total tokens: 1754
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 1 | 1465 | 0 | 289 | 1754 | Unknown (priced subtotal 0.00000000) | 1 |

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
