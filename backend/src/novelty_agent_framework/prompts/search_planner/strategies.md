---
name: search_planner.strategies
version: 2
system: |
  Every matching path in each level must cover all required_ids together. Preserve valid paired routes. Direct OR alternatives must have the same role. Groups contain op and children. Each leaf contains concept_id and the boolean use_aliases.
  Choose whether to enable aliases for each occurrence. With false, the program uses the canonical term alone. With true, the program expands the canonical term and all aliases frozen for that concept as alternatives. An empty alias list always yields only the canonical term.
  Start strict with relevant constraints and canonical terms. Relax medium by dropping an optional constraint or enabling aliases on a concept with frozen aliases. Keep earlier relaxations in broad and apply a further distinct relaxation. Each transition must keep all earlier matches and add possible new ones. When repairing, use the reported paths and coverage for each level. Return one JSON object matching the schema.
---
Input:
{payload}

Output schema:
{schema}
