---
id: DEC-130
title: Epic 1 seeds 1 and 2 are not run
status: accepted
area: [training]
created: 2026-11-30
from: []
related: [DEC-080, DEC-077]
superseded_by:
---
# DEC-130: Epic 1 seeds 1 and 2 are not run

## Context

[DEC-080](DEC-080-epic1-optimisation-strategy.md) (epic 1 optimisation strategy) rule 5.2 asks for seeds 1 and 2 of the recipe with the highest
val mean W1 at seed 0. The six seed-0 runs are done ([EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md)).

## Decision

Said by the user on 2026-11-30. Amends DEC-080 rule 5.2 only.

1. Seeds 1 and 2 are not run. [TASK-197](../../backlog/tasks/task-197%20-%20Epic-1-runs-on-RunPod-R1-to-R6-at-seed-0-then-seeds-1-and-2-of-the-best-recipe-shift-test-EXP-record-with-the-DEC-076-verdict-per-recipe-DEC-080.md) (epic 1 runs on RunPod) ends with the six seed-0 runs. The
   verdict of each recipe stays that of seed 0, as DEC-080 rule 5.1 says.

## Consequences

- Run-to-run variation of these recipes stays unknown; EXP-005 states it as a limitation.
