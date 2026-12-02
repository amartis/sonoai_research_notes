---
id: DEC-152
title: Epic 3 train evaluation every epoch after the seed 1 series
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-086]
related: [DEC-115, DEC-125, DEC-129, DEC-151]
superseded_by:
---
# DEC-152: Epic 3 train evaluation every epoch after the seed 1 series

## Context

[DEC-125](DEC-125-per-sample-confusion-records-every-train-epoch.md) (per-sample records) rule 2 leaves to the user, after one measured train
evaluation on RunPod, whether train is evaluated at every epoch. The first full run ([TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md), stretch,
seed 0, one L40S) measured it: an epoch with the train evaluation took about 400 s, against about 220 s
without it (about 75% longer per evaluated epoch). [DEC-151](DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md) (epic 3 run plan) runs four strict_v1 runs that
must stay comparable.

## Decision

Accepted by the user on 2026-12-02. Amends [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) rule 6.2 and fills DEC-125 rule 2.

1. **Train is evaluated at every epoch** in epic 3 runs, with per-sample records, as val and test.
2. **Not in the current series.** The four runs of DEC-151 rule 1 (stretch and fit-scale, seeds 0
   and 1: TASK-319, [TASK-356](../../backlog/tasks/task-356%20-%20Epic-3-second-full-run-on-RunPod-fit-scale-strict_v1-seed-0-L40S-L40S-fit-plan-fetch-checkpoints-mean-epoch-time-EXP-record-compared-with-the-stretch-run.md), [TASK-362](../../backlog/tasks/task-362%20-%20Epic-3-seed-1-runs-on-RunPod-stretch-and-fit-scale-strict_v1-L40S-seed-1-recipe-variants-and-plans-two-runs-fetch-EXP-record-per-run.md)) keep train every 5 epochs and after the last, so they stay
   comparable. Every epic 3 run planned after that series evaluates train every epoch ([TASK-365](../../backlog/tasks/task-365%20-%20Epic-3-recipe-train-evaluation-every-epoch-for-runs-after-the-seed-1-series-existing-variants-unchanged-DEC-152.md)).

## Consequences

- Each evaluated epoch takes about 180 s more. A 20-epoch run goes from about 98 min (4 train
  evaluations) to about 140 min (20), about $0.75 more on the L40S (an estimate from one run).
- The recipe value `train_eval_every` changes from 5 to 1 as its own variant or recipe version, so the
  runs of the current series stay reproducible.
