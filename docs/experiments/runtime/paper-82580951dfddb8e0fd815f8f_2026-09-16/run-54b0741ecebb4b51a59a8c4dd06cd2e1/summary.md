# Runtime Summary

## Run

Paper ID: paper-82580951dfddb8e0fd815f8f
Run ID: run-54b0741ecebb4b51a59a8c4dd06cd2e1
Entrypoint: web_pdf
Input Identity: {}
Status: SUCCESS
Start: 2026-09-16T18:25:19.797816+00:00
End: 2026-09-16T18:28:42.360024+00:00
Duration: 202629 ms

## Environment

Git Branch: frontend
Git Commit: 0d9841f97c90147a43c917f3bf6d830353038b99
Model: openai_compatible / deepseek-ai/DeepSeek-V4-Flash
Python: 3.11.15

## Stage Status

| Stage | Status | Duration |
|---|---|---:|
| extract_points | SUCCESS | 7186 ms |
| plan | SUCCESS | 0 ms |
| dispatch_planning_tasks | SUCCESS | 0 ms |
| plan_research_task | SUCCESS | 3495 ms |
| plan_research_task | SUCCESS | 2632 ms |
| plan_research_task | SUCCESS | 7006 ms |
| dispatch_research_tasks | SUCCESS | 0 ms |
| run_research_task | SUCCESS | 90733 ms |
| run_research_task | SUCCESS | 109722 ms |
| run_research_task | SUCCESS | 142493 ms |
| validate_evidence | SUCCESS | 2 ms |
| review_evidence | SUCCESS | 25606 ms |
| validate_synthesis_input | SUCCESS | 12 ms |
| check_final_evidence_sufficiency | SUCCESS | 0 ms |
| synthesize_report | SUCCESS | 13675 ms |
| validate_report_integrity | SUCCESS | 0 ms |
| persist_report | SUCCESS | 0 ms |
| render_report | SUCCESS | 5 ms |
| plan_supplement | NOT_RUN | - ms |

## Tool Calls

| Tool | Calls | Success | Failed | Empty |
|---|---:|---:|---:|---:|
| reference_search | 9 | 8 | 1 | 0 |
| database_search | 11 | 5 | 6 | 0 |
| reader | 23 | 20 | 3 | 0 |

## Runtime Diagnostics

| Diagnostic | Status | Calls | Failed | Primary finding | Detail |
|---|---|---:|---:|---|---|
| reader | WARNING | 23 | 0 | INCOMPLETE_RECORD | `diagnostics/reader.json` |
| reference_namespace | ERROR | 23 | 0 | - | `diagnostics/reference_namespace.json` |
| reviewer | WARNING | 0 | 0 | - | `diagnostics/reviewer.json` |

reader classifications: INCOMPLETE_RECORD=12

## Run Outcome

- None

## LLM Token Usage and Cost

Calls: 62
Input tokens: 683750
Cached input tokens: 90624
Output tokens: 22486
Reasoning tokens: 385
Total tokens: 706236
Cost: RMB 1.00446960
Cost completeness: COMPLETE

| Model | Calls | Input | Cached | Output | Total | Cost (RMB) | Unpriced |
|---|---:|---:|---:|---:|---:|---:|---:|
| deepseek-ai/DeepSeek-V4-Flash | 62 | 683750 | 90624 | 22486 | 706236 | 1.00446960 | 0 |

## Final Evidence Sufficiency Checks

### Round 1

Configured cut: 1
Stage status: SUCCESS
Check status: PASS
Input final valid Cards: 4
Ignored Cards: 0
Output matches calculation: True
Round limit allows supplement: False
Actual next stage: synthesize_report

| Novelty Point | Valid Cards | Required Cards | Status |
|---|---:|---:|---|
| NP-1 | 1 | 1 | PASS |
| NP-2 | 2 | 1 | PASS |
| NP-3 | 1 | 1 | PASS |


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
| NP-1 | insufficient_evidence | - | 0 | True |
| NP-2 | insufficient_evidence | - | 2 | True |
| NP-3 | insufficient_evidence | - | 1 | True |


## Errors

- run_research_task / tool_0007: HarnessPolicyError: reader required after database_search returned artifact_ids
- run_research_task / tool_0009: HarnessPolicyError: reader required after database_search returned artifact_ids
- run_research_task / tool_0016: HarnessPolicyError: reader required after database_search returned artifact_ids
- run_research_task / tool_0017: ValidationError: 1 validation error for ConfiguredReaderCall8000_16000
  Value error, batch offsets and limits belong inside each reads item [type=value_error, input_value={'max_chars': 8000, 'read...f', 'max_chars': 8000}]}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.13/v/value_error
- run_research_task / tool_0019: HarnessPolicyError: reader required after database_search returned artifact_ids
- run_research_task / tool_0020: ValidationError: 1 validation error for ConfiguredReaderCall8000_16000
  Value error, batch offsets and limits belong inside each reads item [type=value_error, input_value={'max_chars': 8000, 'read...f', 'max_chars': 8000}]}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.13/v/value_error
- run_research_task / tool_0022: ValidationError: 1 validation error for ConfiguredReaderCall8000_16000
  Value error, batch offsets and limits belong inside each reads item [type=value_error, input_value={'max_chars': 8000, 'read...f', 'max_chars': 8000}]}, input_type=dict]
    For further information visit https://errors.pydantic.dev/2.13/v/value_error
- run_research_task / tool_0025: ToolExecutionError: all 1 search executions failed
- run_research_task / tool_0027: ToolExecutionError: all 1 search executions failed
- run_research_task / tool_0033: ToolExecutionError: all 1 search executions failed

## Integrity Gates

- validate_synthesis_input: PASS
- validate_report_integrity: PASS

## Last Completed Stage

render_report
