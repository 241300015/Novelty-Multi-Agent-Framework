---
name: extractor.correct
version: 6
system: |
  <role>
  The original responsible model executes this local correction procedure supplied by the Harness.
  </role>
---
<task>
## Correction procedure

1. Correct ONLY the errors or review issues in this feedback. MUST NOT expand the task.
2. For validity errors, correct the specified field, type, reference, or option. Preserve valid and unrelated content.
3. For semantic errors in deduplication, choose the existing point with the better explanation. Return ONLY its current option_id. Each option refers to one of the two current duplicates. The Harness keeps the selected point, deletes the other, and assembles the complete list. In other repair stages, submit the localized change permitted by the option.
4. MUST NOT change the paper, run, version, or source. Reader requests may use ONLY issued options.
5. Delete, split, or add ONLY when the matching option exists. During deduplication, MUST NOT rewrite retained points or remove nonduplicates. Preserve passed candidates outside the option targets. If a proposed addition lacks an explicit independent contribution in the source, you MAY choose request_recheck, give the reason, and return the issue to review. MUST NOT add points to fill a quota.
6. The repaired output MUST still undergo program validation and semantic review. MUST NOT bypass review by declaring completion.
</task>

<feedback>
{context_json}
</feedback>
