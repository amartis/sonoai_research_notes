---
id: DIS-086
title: Epic 3 organisation point - seeds, loose labels, record layout
status: concluded
created: 2026-12-02
outcomes: [DEC-151, DEC-152]
related: [DEC-100, DEC-109, DEC-114, DEC-115, DEC-129, DEC-134]
---
# DIS-086: Epic 3 organisation point - seeds, loose labels, record layout

## Question

[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation) rule 8 left open the run plan after the first full run:
seeds, strict_v1 against loose_v1 labels, the number of epochs and the experiment record layout. Asked
now so a next run can start on the same RunPod L40S pod when the fit-scale run ([TASK-356](../../backlog/tasks/task-356%20-%20Epic-3-second-full-run-on-RunPod-fit-scale-strict_v1-seed-0-L40S-L40S-fit-plan-fetch-checkpoints-mean-epoch-time-EXP-record-compared-with-the-stretch-run.md)) ends.

What the first run ([TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md), stretch, strict_v1, seed 0) showed, as aggregates: the [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) pair
checkpoint was epoch 11; test image-level AUC 0.79 to 0.92 over the four selection labels; validation
loss flat after epoch 6 while train scores kept rising; validation has 19 to 31 positive images for
three of the four selection labels, so one seed may not separate the two resize modes.

## Options considered

- **Seeds**: seed 1 of both modes now (two seeds per mode, about $3.60); seeds 1 and 2 of both now
  (about $7.20, past the end of the day's AWS sign-in); or wait for the fit-scale result first and
  terminate the pod in between.
- **Loose labels**: create the data task and the run task now; or park them until the seed runs are in.
- **Record layout**: one EXP record per run plus one comparison record per question; or one record per
  question only.

## Conclusion

The user chose seed 1 of both modes, parking the loose labels, and records per run plus a comparison
record, with 20 epochs kept: None (epic 3 run plan). Board: [TASK-362](../../backlog/tasks/task-362%20-%20Epic-3-seed-1-runs-on-RunPod-stretch-and-fit-scale-strict_v1-L40S-seed-1-recipe-variants-and-plans-two-runs-fetch-EXP-record-per-run.md) (seed 1 runs),
[TASK-363](../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md) (comparison record), [TASK-364](../../backlog/tasks/task-364%20-%20Decide-the-epic-3-loose_v1-label-runs-loose-train-labels-in-a-new-sample-file-version-and-its-enc1-copy-then-runs-on-the-chosen-resize-mode-seeds-0-and-1.md) (loose labels, Parked).

Train evaluation: the user chose every epoch for runs after the seed series and kept every 5 epochs
for the four runs of the series, so they stay comparable: [DEC-152](../decisions/DEC-152-epic3-train-evaluation-every-epoch-after-the-seed-1-series.md); board [TASK-365](../../backlog/tasks/task-365%20-%20Epic-3-recipe-train-evaluation-every-epoch-for-runs-after-the-seed-1-series-existing-variants-unchanged-DEC-152.md) (recipe change).

## Open questions

- Seed 2, decided from the comparison record ([DEC-151](../decisions/DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md) rule 2).
- The loose_v1 runs ([TASK-364](../../backlog/tasks/task-364%20-%20Decide-the-epic-3-loose_v1-label-runs-loose-train-labels-in-a-new-sample-file-version-and-its-enc1-copy-then-runs-on-the-chosen-resize-mode-seeds-0-and-1.md)).
- A shorter schedule than 20 epochs.
