---
id: DIS-106
title: Epic 5 metrics over five fold rotations - image score for a whole-organ target, thresholds, the bar, negatives with a harder diagnosis
status: concluded
created: 2026-12-09
outcomes: [DEC-184]
related: [DIS-104, DIS-105, DEC-139, DEC-182, DEC-183, DEC-112, DEC-114, DEC-155]
---
# DIS-106: Epic 5 metrics over five fold rotations

## Question

The metrics topic of epic 5 (liver hepatitis; mission [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md)), decision task [TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md) (epic 5 metrics
decision): which image score, which threshold rule, which bar, which confidence intervals and which
checkpoint rule, now that the task is a pixel target read as one image score ([DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md), epic 5 task form)
and the test is a cross-validation over five folds of whole datasource groups ([DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md), epic 5 dataset
preparation and split). Assist session with the user, 2026-12-09.

## What the records and the code give

- Only epic 3 (spot liver diseases; [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics) and epic 7 (gallbladder diseases; [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md),
  epic 7 metrics) have accepted metrics decisions; epic 7 took epic 3's rules unchanged. Epics 9 and 10
  have none yet.
- No record says how a threshold, a bar or a confidence interval works across several fold rotations;
  DEC-183 rule 8 left it to this topic.
- Epic 3's image score is the mean of the 50 highest pixel probabilities. A hepatitis positive region is
  the whole liver outline: about 18% of the crop (median, n = 348), about 48,000 pixels of a 512 x 512
  input, so 50 pixels are about 0.1% of it.
- The code stores, per sample, the mean of the top 50, the maximum and the predicted area
  (`src/sonoai/evaluation/spot_score.py`); the report code is written for one validation and one test
  split and for epic 3's classes (`src/sonoai/evaluation/epic3_report.py`).

## Options considered

**Image score.** The mean of the top 50 pixels (coded, comparable with epic 3; it may saturate near 1 and
does not see how much of the liver is called hepatitis); the mean of a top share of the input's pixels
(sees a liver-sized region; the share is a free choice); the mean over the pixels the model calls
hepatitis (undefined when none is called); the maximum (one pixel, noisy); the mean over all pixels
(follows the visible liver area most strongly). No record or number says which fits a whole-organ target.
Chosen: store two (top 50, top 5%) and fix the primary one on the first fold rotation's validation split,
before any test split is read. Not chosen: fixing epic 3's rule now.

**How the bar is read.** On the observed pooled values, as epics 3 and 7, with the 95% confidence interval
beside them (chosen); or the lower end of the 95% confidence interval must reach the bar (with 351
positives that needs an observed sensitivity of about 0.85 or more, before the widening from grouped
samples).

**Negatives with a harder diagnosis.** A specificity bar of 0.80 on cirrhosis negatives, as epic 3
(chosen); or all kinds of negatives reported without an extra bar, as epic 7. The count of [DIS-105](DIS-105-epic5-labeler-answers-liver-disease-scale-and-target.md) (the
labeler's answers and the epic 5 target) is the reason for the bar: where one labeling pass gives
hepatitis and the other disagrees, the other gives cirrhosis on 190 of 441 samples.

**Across fold rotations.** A threshold per fold rotation from its own validation split (chosen) or one
common threshold from the pooled validation scores (it assumes five models share a score scale); the gap
between validation and test on the pooled values (chosen) or per fold rotation (five gaps on about 70
positives each); the area under the ROC curve per fold rotation and their mean, the pooled value marked
approximate.

## Conclusion

The user said "ok" on 2026-12-09 to the defaults and the three recommendations: [DEC-184](../decisions/DEC-184-epic5-metrics-two-image-scores-pooled-fold-rotations-cirrhosis-bar.md) (epic 5 metrics),
accepted. Two method tasks carry it: the hepatitis task with both image scores, and the report over fold
rotations.

## Open questions

- The 5% share, the 0.01 tie margin and the 0.05 margin of the liver-area check are the analyst's numbers,
  with no data behind them yet; the first fold rotation's validation results will show whether they were
  sensible.
- A confidence interval that also carries the uncertainty of the five thresholds (a nested bootstrap) is
  not asked for in stage 1.
