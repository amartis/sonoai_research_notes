---
id: DEC-155
title: Epic 7 metrics - epic 3 scores and pass rule, the DEC-144 bar made final, the joint model kept on validation margins, tumor reported three ways
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-089]
related: [DEC-144, DEC-149, DEC-153, DEC-112, DEC-114, DEC-076]
superseded_by:
---
# DEC-155: Epic 7 metrics

## Context

[DIS-089](../discussions/DIS-089-epic7-metrics-epic3-scores-and-bar-joint-no-worse-on-validation.md)
(epic 7 metrics). Rule 6 is the user's answer of 2026-12-02; the other rules were decided by the
analyst under the user's instruction to lead and ask only important questions.

## Decision

1. **Image-level scores.** As [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md)
   rule 1 (epic 3 metrics): per spot class, the mean of the 50 highest class probabilities; for any
   spot class, the top-50 mean of the per-pixel sum of the three spot probabilities; for
   cholecystitis, the top-50 mean of its sigmoid output. Maximum and predicted area stored too.
2. **Pixel scores.** Dice on positives with an outline, the no-prediction score on negatives, unknown
   pairs not scored (DEC-112 rule 2). On a region outlined as both polyp and tumor
   ([DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md) rule
   2), a pixel predicted polyp or tumor counts as predicted for both. A stone predicted inside a polyp
   or tumor outline counts for that class as well (DEC-112 rule 3, DEC-149 rule 3).
3. **Bar** (the provisional bar of [DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md) rule 5
   becomes final): on test groups, at a threshold fixed on validation, for (a) any spot class and
   (b) cholecystitis: sensitivity at least 0.80; specificity at least 0.90 on negatives with the
   gallbladder visible ([DEC-153](DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)
   rule 3; for (a), samples negative for every known spot label); validation minus test at most 0.10.
   Threshold: the highest at which validation sensitivity is at least 0.80. Pass rule and intervals as
   DEC-112 rules 6 and 7 (point estimate; 95% bootstrap over datasource groups, 2,000 replicates,
   seed 0; fewer than 5 groups marked unreliable). The bar is not changed after a test result is seen.
4. **Reported without a bar.** AUC with interval per class and for any spot class; sensitivity and
   specificity per class; specificity on all known negatives; cholecystitis specificity on
   spot-positive negatives and any-spot specificity on cholecystitis-positive negatives; Dice per
   class, cholecystitis included; the class-by-class confusion matrix.
5. **Tumor three ways.** Tumor results on all tumor positives; without the samples outlined as both
   polyp and tumor; and, with polyp, sensitivity in thirds of lesion size relative to the gallbladder
   outline on the same sample (as gallbladder_e7_counts Table 8; samples without a gallbladder outline
   in their own row).
6. **Joint model kept** (the user, 2026-12-02) when, on validation, for any spot class, each spot class
   and cholecystitis, its image-level AUC is at most 0.02 below and its Dice on positives at most 0.05
   below the single model of that class (spot-only or diffuse-only). Test values and intervals are
   reported; the decision uses validation only.
7. **Checkpoint selection** as [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)
   (assessors: AUC; drawers: Dice; its floors, steps and thin-criterion rule). Weights: spot-only,
   polyp, stone and tumor 1/3 each; diffuse-only, cholecystitis 1; joint, cholecystitis 0.5 and each
   spot class 1/6.
8. **Per-sample record** as DEC-112 rule 9, from the first run, for both layers; the gallbladder
   outline's pixel count is joined from the sample file at report time for rule 5.

## Consequences

- The sample file ([TASK-367](../../backlog/tasks/task-367%20-%20Epic-7-split-on-261023-build-the-candidate-table-run-the-searched-whole-group-split-freeze-the-sample-file-and-its-enc1-copy-dataset-record-per-part-and-class-DEC-153.md), epic 7 split run) carries the gallbladder outline area and the
  outlined-both flag; the split code task ([TASK-366](../../backlog/tasks/task-366%20-%20Epic-7-split-code-candidate-table-of-the-four-gallbladder-labels-and-a-whole-group-split-search-with-minimum-counts-that-keeps-the-most-tumor-in-training-synthetic-tests-DEC-153.md)) adds them.
- A report module like epic 3's ([TASK-287](../../backlog/tasks/task-287%20-%20Epic-3-metrics-report-thresholds-fixed-on-validation-bar-and-cirrhosis-bar-verdicts-group-bootstrap-intervals-per-group-values-negatives-in-four-parts-contested-table-from-per-sample-records-synthetic-tests-DEC-112.md)) is new method work.
