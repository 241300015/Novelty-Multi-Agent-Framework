# Runtime Summary

## Run

Paper ID: MF2033k6lC
Run ID: run-a5f3f6d939694764a8306d8b48626ab8
Entrypoint: paper_input
Input Identity: {"paper_json": "outputs/MF2033k6lC/paper-input/others/paper.json", "paper_sha256": "89fcc578efcc840daa9c4e0698943314f794e096e176c067dbbd6e603d42ea66", "novelty_point_id": null, "task_id": null, "search_plan_id": null}
Status: SUCCESS
Start: 2026-11-14T17:51:09.194921+00:00
End: 2026-11-14T17:57:19.267888+00:00
Duration: 370098 ms

## Environment

Git Branch: refactor/reviewer
Git Commit: f60436e2bf9e24e362d271b31007c49a3a5064bf
Model: openai_compatible / qwen2.5-7b-instruct
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| extract_points | SUCCESS | 50831 ms |
| plan | SUCCESS | 0 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 5484 ms |
| plan_research_task | SUCCESS | 5827 ms |
| plan_research_task | SUCCESS | 5419 ms |
| dispatch_research_tasks | SUCCESS | 0 ms |
| run_research_task | SUCCESS | 86641 ms |
| run_research_task | SUCCESS | 101245 ms |
| run_research_task | SUCCESS | 129943 ms |
| validate_evidence | SUCCESS | 13 ms |
| review_evidence | SUCCESS | 41377 ms |
| validate_synthesis_input | SUCCESS | 3 ms |
| check_final_evidence_sufficiency | SUCCESS | 2 ms |
| plan_supplement | SUCCESS | 13607 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 5268 ms |
| dispatch_research_tasks | SUCCESS | 0 ms |
| run_research_task | SUCCESS | 81123 ms |
| validate_evidence | SUCCESS | 15 ms |
| review_evidence | SUCCESS | 35949 ms |
| validate_synthesis_input | SUCCESS | 3 ms |
| check_final_evidence_sufficiency | SUCCESS | 2 ms |
| synthesize_report | SUCCESS | 5542 ms |
| synthesize_point | SUCCESS | 4619 ms |
| synthesize_point | SUCCESS | 5392 ms |
| synthesize_point | SUCCESS | 5514 ms |
| validate_report_integrity | SUCCESS | 4 ms |
| persist_report | SUCCESS | 6 ms |
| render_report | SUCCESS | 17 ms |

## Tool Calls

| Tool | Calls | Success | Failed | Empty |
|---|---:|---:|---:|---:|
| database_search | 6 | 6 | 0 | 4 |
| reader | 10 | 10 | 0 | 0 |

## Runtime Diagnostics

| Diagnostic | Status | Calls | Failed | Primary finding | Detail |
|---|---|---:|---:|---|---|
| reader | OK | 10 | 0 | - | `diagnostics/reader.json` |
| reference_namespace | ERROR | 10 | 0 | - | `diagnostics/reference_namespace.json` |
| reviewer | WARNING | 0 | 0 | - | `diagnostics/reviewer.json` |

## Run Outcome

- None

## LLM Token Usage and Cost

Calls: 62
Input tokens: 338777
Cached input tokens: 0
Output tokens: 10167
Reasoning tokens: 0
Total tokens: 348944
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 62 | 338777 | 0 | 10167 | 348944 | Unknown (priced subtotal 0.00000000) | 62 |

## Final Evidence Sufficiency Checks

### Round 1

Configured cut: 1
Stage status: SUCCESS
Check status: INSUFFICIENT
Input final valid Cards: 3
Ignored Cards: 0
Output matches calculation: True
Round limit allows supplement: True
Actual next stage: plan_supplement

| Novelty Point | Valid Cards | Required Cards | Status |
|---|---:|---:|---|
| NP-1 | 2 | 1 | PASS |
| NP-2 | 1 | 1 | PASS |
| NP-3 | 0 | 1 | INSUFFICIENT |

### Round 2

Configured cut: 1
Stage status: SUCCESS
Check status: INSUFFICIENT
Input final valid Cards: 3
Ignored Cards: 0
Output matches calculation: True
Round limit allows supplement: False
Actual next stage: synthesize_report

| Novelty Point | Valid Cards | Required Cards | Status |
|---|---:|---:|---|
| NP-1 | 2 | 1 | PASS |
| NP-2 | 1 | 1 | PASS |
| NP-3 | 0 | 1 | INSUFFICIENT |


## Reviewer Information Adjudication

### Stage stage_0012

Stage status: SUCCESS
Cards preserved: True
Supplement requests control route: False
Missing reviews: []
Unexpected reviews: []
Duplicate reviews: []
Unresolved Evidence IDs: []
Actual next stage: validate_synthesis_input

| Novelty Point | Status | Verdict | Relevant Works | Supplement |
|---|---|---|---:|---|
| NP-1 | reviewed | novel | 2 | False |
| NP-2 | reviewed | novel | 1 | False |
| NP-3 | insufficient_evidence | - | 0 | True |

### Stage stage_0021

Stage status: SUCCESS
Cards preserved: True
Supplement requests control route: False
Missing reviews: []
Unexpected reviews: []
Duplicate reviews: []
Unresolved Evidence IDs: []
Actual next stage: validate_synthesis_input

| Novelty Point | Status | Verdict | Relevant Works | Supplement |
|---|---|---|---:|---|
| NP-1 | reviewed | novel | 2 | False |
| NP-2 | reviewed | novel | 1 | False |
| NP-3 | insufficient_evidence | - | 0 | True |


## Errors

- None

## Integrity Gates

- validate_evidence: PASS
- validate_synthesis_input: PASS
- validate_evidence: PASS
- validate_synthesis_input: PASS
- validate_report_integrity: PASS

## Last Completed Stage

render_report
