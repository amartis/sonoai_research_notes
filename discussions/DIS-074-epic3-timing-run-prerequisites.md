---
id: DIS-074
title: Epic 3 timing run prerequisites and status page refresh
status: concluded
created: 2026-11-30
outcomes: [DEC-129]
related: [DEC-115, DEC-123, DEC-125]
---
# DIS-074: Epic 3 timing run prerequisites and status page refresh

## Question

The "Next" section of the epic 3 status page listed finished tasks as pending. What comes next, and
can the one-epoch timing run ([TASK-294](../../backlog/tasks/task-294%20-%20Epic-3-one-epoch-timing-run-on-RunPod-peak-memory-at-micro-batch-32-in-bf16-step-time-minutes-per-epoch-and-cost-of-the-stretch-recipe-DEC-115-rule-7.md)) report what it must?

## Options considered

- **A**: record peak GPU memory in the training loop first ([TASK-301](../../backlog/tasks/task-301%20-%20Record-peak-GPU-memory-per-epoch-in-the-training-loop-max-memory-reserved-and-allocated-so-the-epic-3-timing-run-can-report-it-DEC-115-rule-7.md)), and make the timing run wait
  for it. The run gets the number it has to report ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) rule 7).
- **B**: keep the timing run Parked. Only right if it had been parked for another reason.

## Conclusion

The user first agreed to A, then on the same day changed the plan: the aim is the first full run and
its checkpoint. No separate one-epoch timing run is wanted; epoch time is averaged over the epochs of
a full run. TASK-301 (peak GPU memory per epoch) and TASK-294 (one-epoch timing run) are Parked.
[DEC-129](../decisions/DEC-129-epic3-first-full-run-without-timing-run.md) (first full run without a timing run) replaces DEC-115 rule 7, and [TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md) is the run.
[TASK-295](../../backlog/tasks/task-295%20-%20Route-the-general-evaluation-entry-point-to-the-epic-3-spot-score-for-tasks-that-name-it.md), [TASK-297](../../backlog/tasks/task-297%20-%20Epic-3-contested-table-by-labeling-project-the-sample-file-names-no-project-that-gave-a-contested-label-DEC-103-rule-5.md) and [TASK-298](../../backlog/tasks/task-298%20-%20Epic-3-validation-AUC-for-checkpoint-selection-leaves-out-positives-without-an-outline-which-DEC-110-rule-4-scores-at-image-level.md) are Parked. For TASK-298, a count of the sample file (read with the
user's ok) gives 3 positives without an outline, all in test and none in validation (1 hemangioma,
2 hepatic cyst), so the selection AUC of the first run is not affected.

The user asked what supports 20 epochs (DEC-115 rule 6.1). The support is weak: Epic 1 DINOv3 runs
selected epochs 15, 17 and 19 of 30 (about 6,950 to 8,800 steps, against 7,080 steps in all for 20
epochs of epic 3), on another task and schedule; and the lower cost. On 2026-11-30 the user kept 20
for the first run.

## Open questions

TASK-295 is needed before a brightness
shift test of an epic 3 run.
