---
id: DEC-151
title: "Epic 3 run plan: seed 1 of both resize modes, records per run and comparison"
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-086]
related: [DEC-100, DEC-109, DEC-114, DEC-115, DEC-129, DEC-134]
superseded_by:
---
# DEC-151: Epic 3 run plan: seed 1 of both resize modes, records per run and comparison

## Context

[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation) rule 8 left the run plan to the organisation point: stretch
against fit-scale resize ([DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md), epic 3 input and resize modes), strict_v1 then loose_v1 labels
([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 3), seeds, and the experiment record layout. The first full run ([TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md), stretch,
seed 0) finished on 2026-12-02 on one RunPod L40S in about 98 min; the fit-scale seed 0 run ([TASK-356](../../backlog/tasks/task-356%20-%20Epic-3-second-full-run-on-RunPod-fit-scale-strict_v1-seed-0-L40S-L40S-fit-plan-fetch-checkpoints-mean-epoch-time-EXP-record-compared-with-the-stretch-run.md))
was training during this session. Each 20-epoch run costs about $1.80 on the L40S.

## Decision

Accepted by the user on 2026-12-02. Fills DEC-115 rule 8; its other rules stand.

1. **Seeds.** Seed 1 of both resize modes, on the same recipe otherwise (strict_v1 labels, 20 epochs,
   one L40S 48 GB, [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md)): stretch seed 1 first, then fit-scale seed 1. With seed 0 of each,
   that makes two seeds per mode ([TASK-362](../../backlog/tasks/task-362%20-%20Epic-3-seed-1-runs-on-RunPod-stretch-and-fit-scale-strict_v1-L40S-seed-1-recipe-variants-and-plans-two-runs-fetch-EXP-record-per-run.md)).
2. **Seed 2 only if needed.** If the gap between the two modes is not larger than the gap between
   seeds, a seed 2 of both modes is proposed to the user; otherwise no seed 2.
3. **Record layout.** One EXP record per run, plus one comparison EXP record per question, citing the
   per-run records and giving the spread between seeds: first stretch against fit-scale ([TASK-363](../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md)),
   later strict_v1 against loose_v1. 20 epochs for every run, so all runs stay comparable.
4. **Loose labels parked.** The loose_v1 runs need data work first (the loose train labels in a new
   sample file version and its encrypted copy). They wait for the comparison record ([TASK-364](../../backlog/tasks/task-364%20-%20Decide-the-epic-3-loose_v1-label-runs-loose-train-labels-in-a-new-sample-file-version-and-its-enc1-copy-then-runs-on-the-chosen-resize-mode-seeds-0-and-1.md),
   Parked, needs a decision).

## Consequences

- Four strict_v1 runs in total, about $7.20 on the L40S; the seed 1 runs need recipe variants with
  seed 1 and two plan files.
- The number of epochs is not shortened, although the first run's validation scores peaked near epoch
  11; a shorter schedule is a later question.
- The checkpoint selection settings may still be changed once ([DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) rule 10); not done here.
