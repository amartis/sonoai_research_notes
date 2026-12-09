---
id: DEC-183
title: Epic 5 dataset preparation and split - 261023 only in stage 1, strict_v1, every known negative, five folds of whole datasource groups in five rotations
status: accepted
area: [datasets, training]
created: 2026-12-09
from: [DIS-104]
related: [DEC-139, DEC-182, DEC-103, DEC-108, DEC-109, DEC-153, DEC-071, DEC-053]
superseded_by:
---
# DEC-183: Epic 5 dataset preparation and split

## Context

[DIS-104](../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md) (epic 5 model task
definition and dataset preparation and splitting). The dataset preparation and splitting topic of epic 5
(liver hepatitis; mission [DEC-139](DEC-139-epic5-mission-liver-hepatitis.md), rule 7) and its decision
task [TASK-334](../../backlog/tasks/task-334%20-%20Decide-epic-5-dataset-preparation-and-splitting-label-policies-and-their-order-which-negatives-count-and-their-report-parts-input-size-and-resize-mode-split-by-whole-datasource-groups-with-its-limits-reuse-of-the-epic-3-test-groups-DEC-139.md) (epic 5 dataset preparation and splitting decision). Rules 1, 5, 6 and 7 are the user's
words of 2026-12-09 (stage 1 on 261023 only; cross-validation over whole datasource groups; the recipe
chosen on one fixed split; five folds). The other rules are the analyst's defaults, accepted by the
user's "ok" of the same day; the minimum counts of rule 5 and the fallback of rule 9 are the analyst's
own numbers and choices.

## Decision

1. **Stage 1 uses project dataset 261023 only.** No public or scraped set is added. A public test
   benchmark with a hepatitis indication is a possible later stage and needs its own decision.
2. **Samples.** The samples of 261023 with a known hepatitis state under presence policy strict_v1 on
   sample-label index v2: 351 positives and 15,181 negatives in 55 datasource groups, 24 of them with a
   positive (2026-12-09). The 441 samples whose choice pass and polygon pass disagree stay out (DEC-139
   rule 4); strict_v1 already gives them as unknown.
3. **Labels.** strict_v1 is the truth for training, validation and test. loose_v1 is a later training
   option (optimisation topic, [TASK-337](../../backlog/tasks/task-337%20-%20Decide-epic-5-optimisation-balancing-loss-optimiser-augmentation-precision-run-length-and-machine-DEC-139.md), epic 5 optimisation decision); it adds no positive and 1,738
   negatives.
4. **Negatives.** Training uses every known negative. Results are reported on all negatives and in the
   four parts of [DEC-103](DEC-103-epic3-negatives-and-contested-labels.md) rule 2 (epic 3 negatives):
   cirrhosis, other diffuse disease, none, not known (1,341 / 8,784 / 4,605 / 451).
5. **Five folds of whole datasource groups.** Every datasource group of rule 2 goes to exactly one of
   five folds. Search with seed 0 and 20,000 tries, as [DEC-108](DEC-108-epic3-split-test-and-validation-by-whole-groups.md)
   rule 4 (epic 3 split): the most equal positives per fold first, then the most equal negatives. Each
   fold holds at least 60 positives and 2,000 negatives. If no assignment fits, nothing is written and
   the closest options go to the user ([DEC-071](DEC-071-epic1-splitting-parameterised-split-method.md)
   rule 1, epic 1 split method).
6. **Five rotations.** In rotation i the test split is fold i, the validation split is the next fold
   (fold 1 after fold 5), and the three other folds train. Validation and test are whole datasource
   groups in every rotation; no group is in two splits of a rotation.
7. **Recipe choice, then cross-validation.** Recipes are compared on the validation split of rotation 1
   only. No test split is read before the recipe is fixed. The chosen recipe is then trained in all five
   rotations, and the test predictions of the five rotations are pooled: every sample is tested once, by
   a model that did not see its datasource group.
8. **Confidence intervals.** Pooled results get a 95% confidence interval from a bootstrap over
   datasource groups (as DEC-108 rule 6); results per rotation are reported beside the pooled ones. The
   threshold rule over the rotations and the final bar belong to the metrics topic ([TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md), epic 5
   metrics decision).
9. **Input.** 512 x 512, no minimum crop side
   ([DEC-109](DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) rules 1 and 2, epic 3 input).
   One resize mode: the one that [TASK-363](../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md) (epic 3 comparison of stretch against fit-scale) favours; if
   that comparison is not done when the first epic 5 run is set up, stretch.
10. **Independent of epic 3's split.** Epic 3's test groups are not held back, as epic 7 decided for
    itself ([DEC-153](DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)
    rule 4, epic 7 split).
11. **Output.** One sample file under `derived/` with a new versioned name
    ([DEC-053](DEC-053-table-naming-and-preservation.md), tables are not changed once written) and its
    enc1 copy, with the fold number of every sample and the state and outline columns the task of
    [DEC-182](DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form) reads.
    Its dataset record gives, per fold: samples, positives, negatives in the four parts, datasource
    groups with a positive and the largest group's share of the fold's positives.

## Consequences

- For epic 5 this replaces the single test and validation split of DEC-108 (15% each); DEC-139 rule 6
  (the provisional bar, with the threshold fixed on validation) holds per rotation until the metrics
  topic says otherwise.
- The feasibility count of 2026-12-09 found folds of 70 or 71 positives and 2,848 to 3,641 negatives;
  in one fold a single datasource group holds 77% of the positives. Results per rotation will therefore
  differ more than the pooled confidence interval suggests.
- The code has a leave-one-datasource-group-out fold maker (epic 9, [TASK-436](../../backlog/tasks/task-436%20-%20Epic-9-fold-maker-leave-one-datasource-group-out-validation-on-a-whole-named-datasource-group-duplicate-groups-kept-whole-a-minimum-per-class-for-a-test-split-synthetic-tests-DEC-175-rules-8-to-11-13.md)) and no fold maker with
  several datasource groups per fold: a method task adds it; a data task then writes the fold file.
  Writing that table needs the user's ok on the task's table list.
- A model started from an epic 3 checkpoint has seen the images of every test fold in epic 3 training,
  with other labels: the model choice topic ([TASK-336](../../backlog/tasks/task-336%20-%20Decide-epic-5-training-model-choice-backbone-and-head-recipes-to-compare-start-from-an-epic-1-or-epic-3-checkpoint-or-from-the-pretrained-backbone-DEC-139.md), epic 5 training model choice decision) takes this
  up.
- Five runs for the chosen recipe; the run plan and machine belong to the optimisation topic (TASK-337).
