---
id: DEC-182
title: Epic 5 task form - hepatitis only, a pixel target with background and hepatitis read as one image score, as epic 3
status: accepted
area: [training]
created: 2026-12-09
from: [DIS-104]
related: [DEC-139, DEC-110, DEC-112, DEC-100]
superseded_by:
---
# DEC-182: Epic 5 task form

## Context

[DIS-104](../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md) (epic 5 model task
definition and dataset preparation and splitting). The model task definition topic of epic 5 (liver
hepatitis; mission [DEC-139](DEC-139-epic5-mission-liver-hepatitis.md), rule 7) and its decision task
[TASK-333](../../backlog/tasks/task-333%20-%20Decide-epic-5-model-task-definition-target-form-image-level-head-pixel-target-read-as-an-image-score-as-in-epic-3-or-both-a-side-class-beside-hepatitis-targets-of-positives-without-a-polygon-DEC-139.md) (epic 5 model task definition decision). Rules 1 and 2 are the user's "ok" of 2026-12-09 to the
analyst's recommendation; rules 3 to 6 are the analyst's, following epic 3 (spot liver diseases), under
the same "ok" to the proposed defaults.

## Decision

1. **Classes.** Hepatitis is the only disease class of stage 1. No side class (DEC-139 rule 2; the user
   on 2026-12-01: decide later).
2. **Target form.** A pixel target read as one image score per image, as epic 3
   ([DEC-110](DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md), epic 3 task form):
   one softmax per pixel over background and hepatitis. An image-level classification head is the
   alternative of rule 6.
3. **Pixels of a positive with a hepatitis polygon** (348 of 351 positives): inside the polygon the
   target is hepatitis, outside it background. The polygon is in practice the whole liver outline
   (median 102.4% of the liver polygon, n = 280), so the pixels say that this liver shows hepatitis, not
   where.
4. **Pixels of a negative** (a sample with a known "no hepatitis" under the presence policy of
   [DEC-183](DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md), epic 5 dataset
   preparation and split): every pixel is background.
5. **Positives without a polygon** (3 of 351, from the choice pass only): no pixel loss in training (the
   allowed-class set of every pixel is background and hepatitis); they are scored in validation and
   test. As DEC-110 rule 4.
6. **When the form is reopened.** If the first full run shows that the image score follows the visible
   liver area and not the label (checked by the metrics topic, [TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md), epic 5 metrics decision), the
   image-level head comes back to the user as a new decision.

## Consequences

- The image score rule is not decided here. Epic 3's rule, the mean of the top 50 pixels
  ([DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics), was made
  for spots; the metrics topic (TASK-335) sets the rule for a whole-organ target.
- The task code is a new task beside epic 3's `seg_spot` task (a method task, to be written after the
  metrics topic fixes the score rule); models, trainer and per-sample records of epic 3 are reused.
- With one disease class, cirrhosis and steatosis livers are plain negatives: the model must separate
  hepatitis from them without being told what they are (57.9% of the negatives carry another diffuse
  disease, 8.8% cirrhosis).
