## Summary

```text
Planner route type, expression, purpose and reading checks
├── guided Researcher exploration
└── per-work card selection
    ├── trusted search result joins source record → work_bound
    └── no reliable join → task_reference
```

Integrates the approved patch from `bd7aa3e08d5974abefdbe8db77a8c5b697caf7b9`. The release diff consists of four production files and two existing test files.

## Evidence

- **Before** Guided exploration received the route expression alone. The card request had no route context.
- **After** The formal workflow test checks all three route types and their reading instructions. A separate test delivers different real result references to each work and checks the task-level fallback. The card harness test tries to select Planner text and verifies that the original read remains the only selectable evidence.
- The compatibility test checks the expression-only legacy input. The focused WSL offline suite passed 219 tests.
- The complete WSL offline suite passed 2,434 tests. It skipped 5 and deselected 8 live tests.

## Merge Danger

**Door** Two-way. Revert the merge commit to restore the release code from `c2578f46236a8cc4290ec4d898a7cc7cabe9292b`.

**Blast Radius** Guided Researcher and its per-work card prompts. Quote provenance stays with the existing Harness and Reader binding flow.
