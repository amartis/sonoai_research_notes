---
id: DIS-104
title: Epic 5 model task definition and dataset preparation and splitting - pixel target as epic 3, five folds of whole datasource groups, 261023 only in stage 1
status: concluded
created: 2026-12-09
outcomes: [DEC-182, DEC-183]
related: [DIS-077, DEC-139, DEC-100, DEC-103, DEC-108, DEC-109, DEC-110, DEC-112, DEC-153, DEC-175]
---
# DIS-104: Epic 5 model task definition and dataset preparation and splitting

## Question

Two of the five topics of epic 5 (liver hepatitis; mission [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md)): what the model predicts
([TASK-333](../../backlog/tasks/task-333%20-%20Decide-epic-5-model-task-definition-target-form-image-level-head-pixel-target-read-as-an-image-score-as-in-epic-3-or-both-a-side-class-beside-hepatitis-targets-of-positives-without-a-polygon-DEC-139.md), epic 5 model task definition decision) and which samples it uses and how they are split
([TASK-334](../../backlog/tasks/task-334%20-%20Decide-epic-5-dataset-preparation-and-splitting-label-policies-and-their-order-which-negatives-count-and-their-report-parts-input-size-and-resize-mode-split-by-whole-datasource-groups-with-its-limits-reuse-of-the-epic-3-test-groups-DEC-139.md), epic 5 dataset preparation and splitting decision). Both waited for the first count of the
hepatitis data, [hepatitis_e5_counts.md](../datasets/261023/hepatitis_e5_counts.md) ([TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md), epic 5
hepatitis count), which came in on 2026-12-09. The session was an assist session ([DEC-167](../decisions/DEC-167-assist-session-type-research-assistant.md), the assist
session type) with the user; the counts below are aggregates over project dataset 261023, sample-label
index v2, presence policy strict_v1.

## What the counts say

| Fact | Value | Where from |
|---|---|---|
| Hepatitis positive / negative samples | 351 / 15,181 | count record, Table 1 |
| Samples left out by DEC-139 rule 4 (the choice pass and the polygon pass disagree) | 441, exactly the strict_v1 contested positives | count record, Table 3 |
| Positives with a hepatitis polygon | 348 of 351 | count record, Table 10 |
| Hepatitis polygon area as a share of the liver polygon of the same labeling task | median 102.4% (n = 280; 25th to 75th percentile 101.4% to 103.5%) | count record, Table 10 |
| Datasource groups with a known hepatitis state / with a positive | 55 / 24 | counted 2026-12-09 |
| Groups with positives and negatives / positives only / negatives only | 24 / 0 / 31 | counted 2026-12-09 |
| Share of positives inside a group with a positive | minimum 0.6%, quartiles 2.0%, 4.4%, 17.2%, maximum 36.6% | counted 2026-12-09 |
| Positives in a random 15% test split by whole groups | median 58 (5th to 95th percentile 1 to 143; 2,000 draws) | count record, Table 9 |

Table 1. The facts both decisions rest on; "counted 2026-12-09" is a script count of this session on
the three tables TASK-331 was approved to read, not yet in a dataset record.

Positives per labeling project (a sample counts in each project that gave its label): project 14:
280 positives and 9,475 negatives; project 7: 31 and 4,041; project 36: 37 and 1,758; project 35: 40
and 0. The best rule that predicts hepatitis from the labeling project alone has sensitivity 0.798 and
specificity 0.376, so neither the datasource group nor the labeling project gives the label away.

| Folds | Positives per fold | Negatives per fold | Largest group's share of a fold's positives | Half-width of the 95% confidence interval at an observed sensitivity of 0.80, smallest fold |
|---|---|---|---|---|
| 3 | 117 / 117 / 117 | 5,058 to 5,062 | 38% to 46% | 0.072 |
| 4 | 87 / 88 / 88 / 88 | 3,790 to 3,799 | 39% to 62% | 0.083 |
| 5 | 70 / 71 / 70 / 70 / 70 | 2,848 to 3,641 | 37% to 77% | 0.093 |

Table 2. Folds of whole datasource groups (all 55 groups; greedy search, 20,000 tries, seed 0, most
equal positives first, then negatives). Confidence intervals by the Wilson score method with samples
treated as independent; all 351 positives pooled give a half-width of 0.042. The true uncertainty is
wider, because samples of one datasource group are alike and six groups hold 65.0% of the positives.

## Options considered

**Target form.**
- **A, chosen: a pixel target read as one image score, as epic 3** (spot liver diseases; [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md), epic 3
  task form). 348 of 351 positives have a polygon; model, training and scoring code are reused; no
  image-level classification head exists in `src/sonoai/models/`. Against it: the hepatitis polygon is
  the whole liver outline (Table 1), so the pixels say "this liver shows hepatitis", not where; epic 3's
  image score rule (mean of the top 50 pixels; [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics) was made for spots.
- **B: an image-level head, one score per image.** The cleanest match to the mission's "one hepatitis
  score per image", but new model code before any run. It stays the alternative if form A's score only
  follows how much liver is visible.

**More data.** The user asked for more data from epic 2 (Roboflow Universe scraping) and epic 4 (public
ultrasound datasets), with the plan to train and validate on all of 261023 and test on public sets.
No public or scraped set with a hepatitis indication was found: the liver reports of the public
Chinese image-report set hold no disease word in 1,394 entries (template wording on liver texture only;
word and clause counts of 2026-12-09, the session's own word lists, unchecked by a reader of Chinese
ultrasound reports); the other downloaded liver sets carry fibrosis stage, fatty liver or focal-lesion
labels; 0 of 216 projects in the Roboflow Universe index have a hepatitis word (journal of [TASK-392](../../backlog/tasks/task-392%20-%20Epic-4-public-hepatitis-ultrasound-dataset-search-and-follow-up-with-its-journal-records-of-the-nearest-liver-sets-Kaggle-liver-fibrosis-severity-upload-F0-F4-dedup-Chinese-report-set-DEC-142.md),
epic 4 public hepatitis dataset search). The user then decided: stage 1 uses 261023 only. A request
text for epic 2 and epic 4 was written in the session and not posted.

**Split.**
- **One 15% test split by whole datasource groups, as epic 3** ([DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md), epic 3 split): a median of 58
  test positives; at an observed sensitivity of 0.80 the 95% confidence interval is 0.68 to 0.88
  (Wilson score). Too few for the bar of DEC-139 rule 6 (sensitivity at least 0.80).
- **Chosen: cross-validation over whole datasource groups**, so that every positive is tested once.
  It multiplies training runs by the number of folds; the user accepted limiting this by choosing the
  recipe on one rotation and cross-validating only the chosen recipe.
- **Fold count.** Five folds, rotated (one test fold, one validation fold, three training folds), keep
  about 211 positives in training; four folds mean fewer runs and larger folds, but only half of the
  positives in training. The user chose five.

## Conclusion

The user said "ok" on 2026-12-09 to the proposed defaults and to both recommendations (pixel target as
epic 3; five folds). The decisions:

- [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form): hepatitis only, a pixel target with background and hepatitis, read as one
  image score.
- [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) (epic 5 dataset preparation and cross-validation split): 261023 only in stage 1, strict_v1,
  every known negative, five folds of whole datasource groups in five rotations, recipe chosen on the
  first rotation's validation split.

Board tasks that carry them are named in the two decisions' consequences.

## Open questions

- The image score rule for a whole-organ target, the threshold rule over five rotations, the final bar
  and the bootstrap over datasource groups: metrics topic ([TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md), epic 5 metrics decision).
- Starting from an epic 3 checkpoint would mean that the images of every test fold were seen in epic 3
  training, with other labels: model choice topic ([TASK-336](../../backlog/tasks/task-336%20-%20Decide-epic-5-training-model-choice-backbone-and-head-recipes-to-compare-start-from-an-epic-1-or-epic-3-checkpoint-or-from-the-pretrained-backbone-DEC-139.md), epic 5 training model choice decision).
- Whether the 441 left-out samples come back for training waits for the labeler's answers to the six
  questions of the [liver disease continuum study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md), Section 7.
- A public test benchmark with a hepatitis indication (about 250 to 300 positives would be needed for a
  95% confidence interval that stays above 0.80 at an observed sensitivity of 0.85; the session's
  calculation, Wilson score) is a possible later stage; nothing is decided.
- Why the positives rose from 336 on index v1 to 351 on index v2 was not traced.
