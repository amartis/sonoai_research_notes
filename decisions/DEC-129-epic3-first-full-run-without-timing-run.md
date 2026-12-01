---
id: DEC-129
title: Epic 3 first full run without a separate timing run
status: accepted
area: [training]
created: 2026-11-30
from: [DIS-074]
related: [DEC-115, DEC-125]
superseded_by:
---
# DEC-129: Epic 3 first full run without a separate timing run

## Context

[DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation) rule 7 asks for a one-epoch timing run before the first
full run. The user wants a trained checkpoint first; epoch time can be averaged over the epochs of
a full run.

## Decision

Accepted by the user on 2026-11-30. Replaces DEC-115 rule 7 only; its other rules stand.

1. No separate timing run. The first run is the full run of the stretch recipe: sample file
   version 1, label policy strict_v1, seed 0.
2. Epoch time is the mean over the run's epochs. The train evaluation time, for [DEC-125](DEC-125-per-sample-confusion-records-every-train-epoch.md) (per-sample
   records) rule 2, is read from the same run; until the user decides, train stays every 5 epochs.
3. If micro-batch 32 does not fit in memory, nothing else is changed: the question goes back to
   the user.

## Consequences

- A memory failure may show only after step 1,000, when the encoder unfreezes (third epoch).
- Peak GPU memory is not recorded.
- Board: [TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md) (first full run); [TASK-294](../../backlog/tasks/task-294%20-%20Epic-3-one-epoch-timing-run-on-RunPod-peak-memory-at-micro-batch-32-in-bf16-step-time-minutes-per-epoch-and-cost-of-the-stretch-recipe-DEC-115-rule-7.md) (timing run) and [TASK-301](../../backlog/tasks/task-301%20-%20Record-peak-GPU-memory-per-epoch-in-the-training-loop-max-memory-reserved-and-allocated-so-the-epic-3-timing-run-can-report-it-DEC-115-rule-7.md) (peak memory) are Parked.
