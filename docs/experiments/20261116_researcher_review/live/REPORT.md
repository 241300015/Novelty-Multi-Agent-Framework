# Fixed-material local ResearchCardHarness review — 2026-11-16

Three real local cases completed: EDI produced one Card with three exactly bound quotations; HERALD and ABC returned protocol-valid `no_evidence`. The source-binding checks passed, but technical-quality concerns remain. Business code, production prompts, frozen outputs and source artifacts were not changed.

## Scope and provenance

Target worktree: `/home/lya3106643285/projects/Novelty-Multi-Agent-Framework-researcher`, HEAD `832f9a9a…`. The real `ReferenceStore` reread EDI (1,881 characters), HERALD (1,488) and ABC (1,216) using their original ranges. Complete reads, read_ids, artifact hashes, works, roles and text matched the frozen NP-1/NP-2 `attempt-1.json` records. Original stages 0013/0015/0020 supplied novelty points and tasks; run-task inputs 0008/0009 supplied matching search plans and target identity. Plans also matched `retrieval-plans.json`. Only run_ids identify the fixed-material replay.

The unchanged production `research/card_selection` prompt, `ResearchCardHarness` and `EvidenceCardBuilder` were used. Retrieval was bypassed only because exact original reads were supplied; no search or reader-tool model loop was run. Each case retained the native allowance of one protocol correction, but none was needed. Only current-source options were available; tools were absent and `tool_choice=none`. No fake model, fallback profile, relaxed identity/index check or modified prompt was used.

Profile: local `http://127.0.0.1:8000/v1`, `qwen2.5-7b-instruct`, temperature 0, max_tokens 4096, timeout 90 seconds, context window 32768. Counting retained `enforce/vllm/v0_8_5_kwargs`, rejecting unavailable measurements. Server version was `0.8.5.post1`.

## Actual calls and cost

The first attempt completed three local measurement requests and then stopped before generation with `model.config.credential_missing`. Its files remain untouched at the live-directory root. Continuation used the repository-documented unauthenticated local placeholder `LOCAL_VLLM_API_KEY=local` (`backend/env/README.md:24`, `backend/.env.example:9`), with separate outputs under `documented-local-key/`.

| Case | Generation requests | Prompt tokens | Completion tokens | Total tokens | Result |
|---|---:|---:|---:|---:|---|
| EDI | 1 | 1,035 | 534 | 1,569 | 1 Card, 3 quotations |
| HERALD | 1 | 890 | 48 | 938 | no_evidence |
| ABC | 1 | 803 | 34 | 837 | no_evidence |
| Total | **3** | **2,728** | **616** | **3,344** | No correction calls |

Across both attempts: **15 HTTP requests = 3 generation + 12 measurement** (four each to `/openapi.json`, `/version`, `/tokenize`), 0 retrieval requests, 0 paid API requests. The initial 1,032-token measurement is not generation usage. All three actual generation calls had exact tokenizer counts matching provider prompt-token usage. All recorded original-input hashes remained unchanged. Local compute and tokenization are not claimed free.

## Protocol versus technical quality

**Protocol/source binding:** All three responses passed the actual result schema on their first attempt and contained no tool calls. Every request exposed only the current candidate's original quotation options. EDI's three selected options compiled to the current work/artifact/read with exact source ranges `[0,790)`, `[791,1587)`, `[1588,1881)`; all quoted bytes/text matched their persisted source slices. HERALD/ABC produced no evidence, so quotation-binding checks are not applicable to them rather than successful by vacuity.

**EDI:** The historical subject/object reversal was not observed in this sample: candidate EDI/AURORA and target GSAERU were assigned correctly. However, the final difference claims “待评估论文的数据集包括动态图数据” and classifies the candidate datasets as static. Neither supplied comparison-target fields nor the candidate abstract establishes those dataset properties. This is unsupported semantic elaboration despite successful source binding. The abstract supports the core EDI-constrained aggregation contribution; it does not justify converting the target's claim into independently verified experimental results.

**HERALD:** The narrow rejection recurred. The model said the candidate did not mention graph summarization or GSAERU implementation details and did not directly compare performance to GSAERU. The supplied abstract explicitly describes constructing a small surrogate graph preserving node-classification performance, with heterophily-aware condensation and experiments. Requiring the named target model or a direct target comparison discards material that can support partial overlap/difference analysis. The protocol accepts this reason; it does not verify its adequacy.

**ABC:** The narrow rejection also recurred: “未找到关于基于图摘要技术的分布式图神经网络训练框架的相关信息”. The abstract explicitly supplies distributed GNN training, lossless communication reduction, vertex-cut versus edge-cut and dynamic-graph partition relevance. Absence of the complete target mechanism does not erase these partial similarities. Graph summarization and other unmentioned target details should remain unknown rather than making all evidence unavailable.

These are three single-sample local outcomes. They support concrete examples, not failure rates or a general claim that an issue is fixed or universal. Exact option identifiers are intentionally randomized by the production Harness, so token counts and outputs need not reproduce byte-for-byte.

## Artifacts

- `aggregate-summary.json`: combined machine-readable accounting, protocol checks and human technical adjudication.
- `documented-local-key/model-events.jsonl`: actual payloads, admission, responses, raw provider envelope and usage; no credential values recorded.
- `documented-local-key/{edi,herald,abc}-result.json`: unmodified production Harness results.
- `documented-local-key/preflight.json` and `*-input.json`: original file hashes and exact source scopes/reads.
- `summary.json`, `model-events.jsonl`, `edi-result.json`, `REPORT-first-attempt.md`: preserved first attempt with zero generations.
- `run_fixed_material.py` and the identical continuation copy: experiment-only runner; exclusive start markers prevent duplicate execution.
