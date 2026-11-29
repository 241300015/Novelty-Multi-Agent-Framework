# Runtime Summary

## Run

Paper ID: MF2033k6lC
Run ID: run-c07185a673e741039e3ee9056c10facb
Entrypoint: paper_input
Input Identity: {"paper_json": "outputs/workflow-test-20261123/mf2033k6lc-live.cPFOa6/inputs/MF2033k6lC/paper-input/others/paper.json", "paper_sha256": "64fe474835da5f36d71066728bcec727d2f3aa4547d7925b4dcd3a2676798180", "novelty_point_id": null, "task_id": null, "search_plan_id": null}
Status: FAILED
Start: 2026-11-23T02:03:26.006210+00:00
End: 2026-11-23T02:04:47.428261+00:00
Duration: 81455 ms

## Environment

Git Branch: feature/planner-minimal-loop
Git Commit: 12d27f168cab157e108084e7745e15040dd34c5d
Model: openai_compatible / qwen2.5-7b-instruct
Python: 3.11.16

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| extract_points | SUCCESS | 59570 ms |
| plan | SUCCESS | 0 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | FAILED | 21765 ms |
| plan_research_task | FAILED | 21750 ms |
| plan_research_task | FAILED | 21754 ms |
| dispatch_research_tasks | NOT_RUN | - ms |
| run_research_task | NOT_RUN | - ms |
| validate_evidence | NOT_RUN | - ms |
| review_evidence | NOT_RUN | - ms |
| validate_synthesis_input | NOT_RUN | - ms |
| check_final_evidence_sufficiency | NOT_RUN | - ms |
| plan_supplement | NOT_RUN | - ms |
| synthesize_report | NOT_RUN | - ms |
| validate_report_integrity | NOT_RUN | - ms |
| persist_report | NOT_RUN | - ms |
| render_report | NOT_RUN | - ms |

## Tool Calls

| Tool | Calls | Success | Failed | Empty |
|---|---:|---:|---:|---:|

## Runtime Diagnostics

| Diagnostic | Status | Calls | Failed | Primary finding | Detail |
|---|---|---:|---:|---|---|
| reader | INCOMPLETE | 0 | 0 | - | `diagnostics/reader.json` |
| reference_namespace | OK | 0 | 0 | - | `diagnostics/reference_namespace.json` |
| reviewer | ERROR | 0 | 0 | - | `diagnostics/reviewer.json` |

## Run Outcome

- None

## LLM Token Usage and Cost

Calls: 12
Input tokens: 72332
Cached input tokens: 0
Output tokens: 3446
Reasoning tokens: 0
Total tokens: 75778
Estimated API cost (RMB): Unknown (priced subtotal 0.00000000)
Cost completeness: PARTIAL

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| qwen2.5-7b-instruct | 12 | 72332 | 0 | 3446 | 75778 | Unknown (priced subtotal 0.00000000) | 10 |

## Final Evidence Sufficiency Checks

- None

## Reviewer Information Adjudication

- None

## Errors

- plan_research_task / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "planner.compile.invalid", "failure_category": "generate_strategies", "history": [{"attempt": 2, "issues": [{"code": "required_coverage", "message": "All paths must cover ['C1', 'C2', 'C3', 'C4']", "path": "/strategies/1/root"}], "stage": "generate_strategies"}, {"attempt": 3, "issues": [{"code": "required_coverage", "message": "All paths must cover ['C1', 'C2', 'C3', 'C4']", "path": "/strategies/1/root"}], "stage": "generate_strategies"}], "last_error": "[{'stage': 'generate_strategies', 'attempt': 3, 'issues': [{'code': 'required_coverage', 'path': '/strategies/1/root', 'message': \"All paths must cover ['C1', 'C2', 'C3', 'C4']\"}]}]", "novelty_point_id": "NP-2", "task_id": "T-1", "terminal_reason": "attempt_limit"}
- plan_research_task / -: CancelledError: 
- plan_research_task / -: CancelledError: 
- - / -: SearchPlannerExhaustedError: SearchPlanner failed: {"attempts": 3, "code": "planner.compile.invalid", "failure_category": "generate_strategies", "history": [{"attempt": 2, "issues": [{"code": "required_coverage", "message": "All paths must cover ['C1', 'C2', 'C3', 'C4']", "path": "/strategies/1/root"}], "stage": "generate_strategies"}, {"attempt": 3, "issues": [{"code": "required_coverage", "message": "All paths must cover ['C1', 'C2', 'C3', 'C4']", "path": "/strategies/1/root"}], "stage": "generate_strategies"}], "last_error": "[{'stage': 'generate_strategies', 'attempt': 3, 'issues': [{'code': 'required_coverage', 'path': '/strategies/1/root', 'message': \"All paths must cover ['C1', 'C2', 'C3', 'C4']\"}]}]", "novelty_point_id": "NP-2", "task_id": "T-1", "terminal_reason": "attempt_limit"}

## Integrity Gates

- None

## Last Completed Stage

dispatch_planning_tasks
