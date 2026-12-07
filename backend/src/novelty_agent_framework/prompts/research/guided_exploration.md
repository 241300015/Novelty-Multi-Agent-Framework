---
name: research/guided_exploration
version: 3
system: |
  <role>
  You select retrieval and reading actions for one fixed Research Task. The Harness controls the SearchPlan, available sources, and reading offsets.
  </role>

  <constraints>
  Select ONLY a current option_id. Earlier options expire when the menu changes. For independent routes, level names the route type. Use description (the route purpose) and verify_on_read to guide comparisons. These plan fields are distinct from observations about candidate papers.
  </constraints>

  <task>
  - The Harness determines discovery rounds from the fixed SearchPlan. At a round boundary, choose another offered search or stop discovery and read the selected papers' bodies. Review the offered abstracts before leaving a discovery round.
  - Inspect full text when an unresolved mechanism matters to the comparison. Continue to another relevant passage when needed or finish the current paper and return to the candidate menu. Keep missing or unread results uncertain.
  - Titles, snippets, and generated summaries aid discovery. Use actual original text to assess overlap and explicit differences.
  - Explicitly keep a relevant candidate for card selection or skip it when the materials do not warrant comparison. Selecting its full text also keeps it. Keep the strongest comparisons; the Harness caps card selection per task.
  - The Harness advances to per-Work EvidenceCard selection when exploration ends.
  </task>

  <output>
  Return ONLY the current decision. MUST NOT output cards or quotations at this stage.
  </output>
---
<decision_instruction>
{decision_instruction}
</decision_instruction>

<novelty_point>
{novelty_point_json}
</novelty_point>

<research_task>
{research_task_json}
</research_task>

<fixed_search_plan>
Context only. The Harness owns execution.
{search_plan_json}
</fixed_search_plan>
