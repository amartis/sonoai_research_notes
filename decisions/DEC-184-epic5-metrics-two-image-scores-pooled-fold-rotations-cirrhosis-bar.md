---
id: DEC-184
title: Epic 5 metrics - two stored image scores with the primary one fixed on validation, thresholds per fold rotation, the bar on pooled test results, a specificity bar on cirrhosis negatives
status: accepted
area: [training]
created: 2026-12-09
from: [DIS-106]
related: [DEC-139, DEC-182, DEC-183, DEC-112, DEC-114, DEC-125, DEC-126, DEC-108, DEC-155]
superseded_by:
---
# DEC-184: Epic 5 metrics

## Context

[DIS-106](../discussions/DIS-106-epic5-metrics-over-five-fold-rotations.md) (epic 5 metrics over five fold
rotations). The metrics topic of epic 5 (liver hepatitis; mission
[DEC-139](DEC-139-epic5-mission-liver-hepatitis.md), rule 7) and its decision task [TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md) (epic 5
metrics decision). The user said "ok" on 2026-12-09 to the proposed defaults and to the three
recommendations (rules 1, 4 and 5). The 0.01 tie margin of rule 1, the 0.05 margin of rule 10 and the
choice of the 5% share are the analyst's own numbers.

A fold is one of the five parts of [DEC-183](DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md)
(epic 5 dataset preparation and split), made of whole datasource groups; a fold rotation is one of the
five arrangements with one test fold, one validation fold and three training folds.

## Decision

1. **Two image scores, one primary.** Every run stores two image scores per sample, both from the pixel
   probabilities of hepatitis ([DEC-182](DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md),
   epic 5 task form): the mean of the 50 highest (epic 3's rule,
   [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) rule 1, epic 3 metrics) and
   the mean of the highest 5% of the input's pixels (13,107 of 262,144 at 512 x 512). The maximum and the
   predicted area are stored as information. The primary score is fixed together with the recipe on the
   validation split of the first fold rotation: the score with the higher area under the ROC curve; within
   0.01, epic 3's rule. It is fixed before any test split is read and is the same in all five fold
   rotations.
2. **Threshold per fold rotation.** The highest threshold with a sensitivity of at least 0.80 on that fold
   rotation's validation split (DEC-112 rule 4), applied to its test split.
3. **Pooled results.** The test predictions of the five fold rotations are pooled, each sample judged
   with the threshold of its own fold rotation; sensitivity and specificity are computed on the pool. The
   pooled validation results are formed the same way.
4. **The bar, final.** On the observed pooled test values: sensitivity at least 0.80 and specificity at
   least 0.90, and pooled validation minus pooled test at most 0.10 for each. The 95% confidence interval
   is reported beside each value; a result whose confidence interval reaches below the bar is reported as
   "passed, the confidence interval includes values below the bar". This replaces the provisional bar of
   DEC-139 rule 6 and is set before any test result exists.
5. **A bar on cirrhosis negatives.** Pooled test specificity on the cirrhosis negatives (1,341 samples) is
   at least 0.80. The other three kinds of negatives of DEC-183 rule 4 (other diffuse disease, none, not
   known) are reported without a bar; negatives that are precirrhosis positive are reported beside them.
6. **Confidence intervals.** A 95% percentile bootstrap over datasource groups, 2,000 replicates, seed 0
   (DEC-112 rule 7), on the pooled results. Values per fold rotation are shown beside the pooled ones; a
   value that rests on fewer than 5 datasource groups with a positive is marked unreliable.
7. **Area under the ROC curve.** Reported per fold rotation and as their mean. The value over the pooled
   scores is reported too and marked approximate, because five models do not share one score scale.
8. **Checkpoint selection.** Per fold rotation, by the image-level area under the ROC curve on its
   validation split, with the floor and step of the assessor rule of
   [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint selection).
   Overlap with the outline (Dice) is stored as information and selects nothing.
9. **Per-sample records.** As epic 3, from the first run (DEC-112 rule 9;
   [DEC-125](DEC-125-per-sample-confusion-records-every-train-epoch.md), per-sample confusion records),
   with both image scores; confusion matrices are 2 x 2 in the layout of
   [DEC-126](DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (rows ground truth).
10. **Check that the score does not follow the visible liver area** (DEC-182 rule 6). On the validation
    split of the first fold rotation, with the primary score: among negatives, the Spearman rank
    correlation of the score with the liver polygon's share of the crop; and the area under the ROC curve
    within thirds of that share. If the mean of the three is more than 0.05 below the overall area under
    the ROC curve, the target form comes back to the user before the other four fold rotations run.

## Consequences

- The evidence for rule 5 is in [DIS-105](../discussions/DIS-105-epic5-labeler-answers-liver-disease-scale-and-target.md)
  (the labeler's answers and the epic 5 target): 190 of the 441 left-out samples carry hepatitis in one
  labeling pass and cirrhosis in the other. A failure of this bar may reflect the label as much as the
  model, and is reported as such.
- With 351 positives the pooled sensitivity has a 95% confidence interval of about plus or minus 0.04
  before the widening from grouped samples (Wilson score, samples treated as independent); the bar of
  rule 4 is read on the observed value for that reason, as in epics 3 and 7 ([DEC-155](DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md), epic 7 metrics).
- In two folds only 2 and 3 datasource groups hold a positive (fold sample file, [TASK-445](../../backlog/tasks/task-445%20-%20Epic-5-fold-file-on-261023-five-folds-of-whole-datasource-groups-for-hepatitis-sample-file-with-its-enc1-copy-and-dataset-record-with-counts-per-fold-DEC-183.md), epic 5 fold
  file): the sensitivity of those fold rotations is marked unreliable by rule 6.
- Code: the image score of the top share and the task for DEC-182 (a method task); a report over fold
  rotations with thresholds, pooling, the bootstrap and the check of rule 10 (a method task). The liver
  polygon's share for rule 10 is joined at report time, as epic 7 joins its outline area (DEC-155 rule 8).
- Whether the epoch count of the first fold rotation is reused in the others, the run plan and the
  machine belong to the optimisation topic ([TASK-337](../../backlog/tasks/task-337%20-%20Decide-epic-5-optimisation-balancing-loss-optimiser-augmentation-precision-run-length-and-machine-DEC-139.md), epic 5 optimisation decision).
