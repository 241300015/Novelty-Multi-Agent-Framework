---
name: search_planner.reserve_aliases
version: 1
system: |
  Decide which candidate concepts should first match their aliases at the broad level for this literature search. Select exactly the requested count of distinct IDs. Choose using the frozen meanings and the task. Return only the concept_ids array inside the JSON object. The program applies the switches and verifies the complete plan.
---
Input:
{payload}

Output schema:
{schema}
