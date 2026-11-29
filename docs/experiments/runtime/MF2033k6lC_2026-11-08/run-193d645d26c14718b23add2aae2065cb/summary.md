# Runtime Summary

## Run

Paper ID: MF2033k6lC
Run ID: run-193d645d26c14718b23add2aae2065cb
Entrypoint: paper_input
Input Identity: {"paper_json": "/home/lya3106643285/projects/Novelty-Multi-Agent-Framework/outputs/MF2033k6lC/paper-input/others/paper.json", "paper_sha256": "89fcc578efcc840daa9c4e0698943314f794e096e176c067dbbd6e603d42ea66", "novelty_point_id": null, "task_id": null, "search_plan_id": null}
Status: SUCCESS
Start: 2026-11-08T14:59:02.622272+00:00
End: 2026-11-08T15:07:32.040487+00:00
Duration: 509455 ms

## Environment

Git Branch: refactor/reviewer-rebuild-from-main
Git Commit: 7ff63dd061db0470cd15462e85d20ae3af40c180
Model: openai_compatible / qwen2.5-7b-instruct
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| extract_points | SUCCESS | 49107 ms |
| plan | SUCCESS | 0 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 6223 ms |
| plan_research_task | SUCCESS | 5817 ms |
| plan_research_task | SUCCESS | 5371 ms |
| dispatch_research_tasks | SUCCESS | 0 ms |
| run_research_task | SUCCESS | 88903 ms |
| run_research_task | SUCCESS | 155629 ms |
| run_research_task | SUCCESS | 84004 ms |
| validate_evidence | SUCCESS | 7014 ms |
| review_evidence | SUCCESS | 26958 ms |
| validate_synthesis_input | SUCCESS | 3 ms |
| check_final_evidence_sufficiency | SUCCESS | 2 ms |
| plan_supplement | SUCCESS | 16949 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 7352 ms |
| plan_research_task | SUCCESS | 6140 ms |
| plan_research_task | SUCCESS | 6140 ms |
| dispatch_research_tasks | SUCCESS | 0 ms |
| run_research_task | SUCCESS | 186105 ms |
| run_research_task | SUCCESS | 85292 ms |
| run_research_task | SUCCESS | 91217 ms |
| validate_evidence | SUCCESS | 6984 ms |
| review_evidence | SUCCESS | 26936 ms |
| validate_synthesis_input | SUCCESS | 4 ms |
| check_final_evidence_sufficiency | SUCCESS | 2 ms |
| synthesize_report | SUCCESS | 18724 ms |
| validate_report_integrity | SUCCESS | 0 ms |
| persist_report | SUCCESS | 7 ms |
| render_report | SUCCESS | 14 ms |

## Tool Calls

| Tool | Calls | Success | Failed | Empty |
|---|---:|---:|---:|---:|
| database_search | 8 | 8 | 0 | 3 |
| reader | 27 | 27 | 0 | 0 |

## Runtime Diagnostics

| Diagnostic | Status | Calls | Failed | Primary finding | Detail |
|---|---|---:|---:|---|---|
| reader | OK | 27 | 0 | - | `diagnostics/reader.json` |
| reference_namespace | ERROR | 27 | 0 | - | `diagnostics/reference_namespace.json` |
| reviewer | WARNING | 0 | 0 | - | `diagnostics/reviewer.json` |

## Run Outcome

- None

## LLM Token Usage and Cost

Calls: 80
Input tokens: 624651
Cached input tokens: 0
Output tokens: 9421
Reasoning tokens: 0
Total tokens: 634072
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 80 | 624651 | 0 | 9421 | 634072 | Unknown (priced subtotal 0.00000000) | 80 |

## Final Evidence Sufficiency Checks

### Round 1

Configured cut: 1
Stage status: SUCCESS
Check status: INSUFFICIENT
Input final valid Cards: 1
Ignored Cards: 0
Output matches calculation: True
Round limit allows supplement: True
Actual next stage: plan_supplement

| Novelty Point | Valid Cards | Required Cards | Status |
|---|---:|---:|---|
| NP-1 | 1 | 1 | PASS |
| NP-2 | 0 | 1 | INSUFFICIENT |
| NP-3 | 0 | 1 | INSUFFICIENT |

### Round 2

Configured cut: 1
Stage status: SUCCESS
Check status: INSUFFICIENT
Input final valid Cards: 1
Ignored Cards: 0
Output matches calculation: True
Round limit allows supplement: False
Actual next stage: synthesize_report

| Novelty Point | Valid Cards | Required Cards | Status |
|---|---:|---:|---|
| NP-1 | 1 | 1 | PASS |
| NP-2 | 0 | 1 | INSUFFICIENT |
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
| NP-1 | reviewed | partially_novel | 1 | False |
| NP-2 | insufficient_evidence | - | 0 | True |
| NP-3 | insufficient_evidence | - | 0 | True |

### Stage stage_0025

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
| NP-1 | reviewed | partially_novel | 1 | False |
| NP-2 | insufficient_evidence | - | 0 | True |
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
