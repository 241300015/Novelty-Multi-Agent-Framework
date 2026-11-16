# Fixed-material local ResearchCardHarness review — 2026-11-16

Outcome: stopped before the first generation request. The production ModelClient reported `model.config.credential_missing` because `LOCAL_VLLM_API_KEY` was not configured. No placeholder credential, fallback model, weakened validation, or extra generation was used. HERALD and ABC were not dispatched.

The target was the read-only worktree `Novelty-Multi-Agent-Framework-researcher`, HEAD `832f9a9a…`. All experiment files are in this separate review workspace. Original output files remain in place; recorded input hashes were unchanged after the attempt.

## Frozen inputs and production path

Three short materials were prepared: EDI (1,881 characters), HERALD (1,488), and ABC (1,216). Each was reread through the real `ReferenceStore` from the original manifest and artifact, using exactly its original character range. The resulting complete `ReferenceReadResult`, including text, hash, read_id, role, work, artifact and range, matched the frozen record exactly. No retrieval was executed.

Original `research_card` stages 0013, 0015 and 0020 supplied the novelty points and research tasks. Original `run_research_task` inputs 0008 and 0009 supplied the corresponding search plans, target identity and recovery state. Each search plan also matched `retrieval-plans.json`. Only run_id was changed to explicitly identify fixed-material retesting.

The experiment used the real `ResearchCardHarness`, real `EvidenceCardBuilder`, and unmodified production `research/card_selection` system prompt. Its native maximum of one protocol correction per source remained intact. The local profile specified `http://127.0.0.1:8000/v1`, `qwen2.5-7b-instruct`, temperature 0, max_tokens 4096, timeout 90 seconds, context window 32768, and strict `enforce` / `vllm` / `v0_8_5_kwargs` counting with unavailable measurements rejected. There were no fallback profiles.

## Request and token accounting

- Model START events: 1 (EDI only).
- Generation HTTP requests: **0**.
- Measurement HTTP requests: **3** — GET `/openapi.json`, GET `/version`, POST `/tokenize`.
- Total experiment HTTP requests: **3**; all targeted the local service.
- Retrieval requests: **0**. Paid API requests: **0**.
- Provider generation prompt/completion/total tokens consumed: **0 / 0 / 0**; no completion was requested.
- EDI tokenizer measured **1,032 input tokens**, with 4,096 reserved output tokens, total reservation 5,128 within the 32,768 server/profile window. This is a preflight count, not generation usage.
- Server version: `0.8.5.post1`. Admission was exact and allowed. No completion existed to cross-check measured count against provider usage.

Zero paid API calls does not mean local computation is free; tokenizer work still used local resources.

## Protocol and technical conclusions

EDI's generated request payload contained only its current candidate and original quotation options; tools were absent and `tool_choice` was `none`. Source admission and exact local preflight passed. Because credential validation stopped before transport, there is **no model output** to assess for result protocol, selection validity, compiled evidence binding, or technical quality. The empty evidence result must not be treated as a successful binding test.

The historical EDI subject/object reversal and HERALD/ABC narrow reasons are **not retested** by this run. No conclusion about their recurrence or resolution is supported. Even a successful single-sample replay would not justify generalization.

## Evidence files

`preflight.json` records input paths and hashes. `edi-input.json`, `herald-input.json` and `abc-input.json` preserve exact request scopes and original reads. `model-events.jsonl` contains the real request payload, measurement requests, admission result and credential failure. `edi-result.json` contains the unmodified harness result. `summary.json` contains machine-readable accounting; `review-summary.json` adds adjudication status for unrun cases. `run_fixed_material.py` is the experiment runner; an exclusive `live-started.json` prevents accidental duplicate execution.
