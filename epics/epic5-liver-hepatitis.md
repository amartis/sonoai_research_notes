# Epic 5: liver hepatitis

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-12-09, the first hepatitis count came in and the user accepted [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form) and [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) (epic 5 dataset preparation and split) in an assist session ([DIS-104](../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md)); before that 2026-12-03, the user accepted a consult session on the [liver disease continuum study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md) (literature on the labeler lbld01's comment that a diagnosis can lie between two diseases); before that 2026-12-01, consult session on the epic 5 mission ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)) |
| Mission DEC | [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) (mission of epic 5) |
| Terms file | [epic5-liver-hepatitis.md](../../docs/glossary/epic5-liver-hepatitis.md) |
| Board label | `epic5`; topic labels `topic-task`, `topic-data`, `topic-metrics`, `topic-model`, `topic-optim` ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic) |

## Goal and bar

A 2D B-mode model on dataset 261023 that gives one hepatitis score per image, as a reader's aid. The label is the reader's judgement of hepatitis signs on the image; the claim is agreement with readers on datasource groups not seen in training, not diagnosis ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rules 1 and 3). Hepatitis is the only class with a bar; a side class beside it is decided in the model task definition topic.

Samples whose hepatitis choice (choice pass) and hepatitis polygon (polygon pass) disagree are left out of epic 5; polygons of other diffuse diseases are not compared ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rule 4).

Provisional bar, per image on test groups, threshold fixed on validation: sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10; AUC with a 95% interval reported ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rule 6). Epic 3's numbers, the analyst's choice, not from literature. The metrics topic sets the final bar.

Stage 1 (the user, 2026-12-09): dataset 261023 only, 351 hepatitis positives and 15,181 negatives in 55 datasource groups; tested by cross-validation over five folds of whole datasource groups, so that every positive is tested once ([DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md), epic 5 dataset preparation and split). A public test benchmark with a hepatitis indication is a possible later stage; no such public set has been found.

## Serves and uses

- **Uses [epic 1](epic1-upper-abdomen-anatomy.md)** (upper-abdomen anatomy) and **[epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases): their questions and answers are the references of each topic ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md) Table 3), and their code and methods may be reused. Epic 5 does not depend on their verdicts ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md), consequences).
- No other relation is named. Whether [epic 4](epic4-public-ultrasound-datasets.md) (public ultrasound datasets) serves epic 5 is an open issue below.

## Topics

Five topics ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rule 7), each settled in its own consult session after the first count of the hepatitis data ([TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md), epic 5 hepatitis count). Each topic's task table is written by `scripts/epic_status.py` from the topic label, once [TASK-332](../../backlog/tasks/task-332%20-%20Epic-status-script-one-generated-task-table-per-topic-board-label-on-pages-with-topic-markers-other-pages-unchanged-DEC-140.md) (topic blocks in the script) is done; until then all epic 5 tasks are in the Tasks block.

| Topic | State | Records | Decision task |
|---|---|---|---|
| Model task definition | decided 2026-12-09 | [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form) | [TASK-333](../../backlog/tasks/task-333%20-%20Decide-epic-5-model-task-definition-target-form-image-level-head-pixel-target-read-as-an-image-score-as-in-epic-3-or-both-a-side-class-beside-hepatitis-targets-of-positives-without-a-polygon-DEC-139.md) |
| Dataset preparation and splitting | decided 2026-12-09; fold maker and fold file to do | [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) (epic 5 dataset preparation and split) | [TASK-334](../../backlog/tasks/task-334%20-%20Decide-epic-5-dataset-preparation-and-splitting-label-policies-and-their-order-which-negatives-count-and-their-report-parts-input-size-and-resize-mode-split-by-whole-datasource-groups-with-its-limits-reuse-of-the-epic-3-test-groups-DEC-139.md) |
| Metrics | decided 2026-12-09 | [DEC-184](../decisions/DEC-184-epic5-metrics-two-image-scores-pooled-fold-rotations-cirrhosis-bar.md) (epic 5 metrics) | [TASK-335](../../backlog/tasks/task-335%20-%20Decide-epic-5-metrics-image-score-threshold-rule-final-bar-values-and-a-specificity-bar-on-cirrhosis-or-steatosis-negatives-intervals-over-groups-checkpoint-selection-per-sample-record-DEC-139.md) |
| Training model choice | open | - | [TASK-336](../../backlog/tasks/task-336%20-%20Decide-epic-5-training-model-choice-backbone-and-head-recipes-to-compare-start-from-an-epic-1-or-epic-3-checkpoint-or-from-the-pretrained-backbone-DEC-139.md) |
| Optimisation | open | - | [TASK-337](../../backlog/tasks/task-337%20-%20Decide-epic-5-optimisation-balancing-loss-optimiser-augmentation-precision-run-length-and-machine-DEC-139.md) |

Table: state of the five epic 5 topics; references from epics 1 and 3 for each question are in [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md) Table 3.

### Model task definition

State: decided 2026-12-09 in [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form): hepatitis only; a pixel target with background and hepatitis, read as one image score, as epic 3; the 3 positives without a polygon get no pixel loss and are scored. The hepatitis polygon is in practice the whole liver outline, so the image score rule is left to the metrics topic, and an image-level head comes back if the score only follows the visible liver area. The questions were: target form (an image-level head, a pixel target read as an image score as in epic 3, or both); a side class beside hepatitis (the user, 2026-12-01: decide later); targets of positives without a polygon. References: [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) (epic 1 task), [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) (epic 3 task form). Records: none yet.

<!-- epic-status:topic-task:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-333 (Decide: epic 5 model task definition - target form (image-level head, pixel target read as an image score as in epic 3, or both), a side class beside hepatitis, targets of positives without a polygon (DEC-139)) | Review | the user's review |
| TASK-451 (Epic 5 task seg_hepatitis_v1: softmax over background and hepatitis with allowed-class sets, two image scores (top 50 mean and mean of the top 5% of pixels) in the per-sample record; synthetic tests (DEC-182, DEC-184)) | Review | the user's review |

*Table: the 2 board tasks with labels epic5 and topic-task, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-task:end -->

### Dataset preparation and splitting

State: open; the first count, [TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md) (epic 5 hepatitis count), came in on 2026-12-09 ([hepatitis_e5_counts.md](../datasets/261023/hepatitis_e5_counts.md)). Decided the same day in [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) (epic 5 dataset preparation and split): 261023 only in stage 1; strict_v1; every known negative, reported in four parts; five folds of whole datasource groups in five rotations (test fold, validation fold, three training folds); the recipe chosen on the first rotation's validation split, then five runs of the chosen recipe; 512 x 512 input; independent of epic 3's split. The questions were: label policies and their order; which negatives count and their report parts; input size and resize mode; split by whole datasource groups and its limits; whether epic 3's test groups stay out of epic 5 training. References: [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives), [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) (epic 3 split), [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) (epic 3 input), [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md) (epic 3 more data), [DEC-069](../decisions/DEC-069-epic1-data-preparation.md) and [DEC-071](../decisions/DEC-071-epic1-splitting-parameterised-split-method.md) (epic 1 data preparation and split). Records: none yet.

| Item (index v1, strict_v1; index v2 to be counted) | Value |
|---|---|
| Hepatitis positive / negative / unknown samples | 336 / 13,883 / 11,176 |
| The same on index v2 (TASK-331, epic 5 hepatitis count, 2026-12-09): positive / negative | 351 / 15,181 |
| Contested positives (the passes disagree; unknown in strict_v1) | 441 |
| Choice pass against polygon pass: both / choice only / polygon only; Cohen's kappa | 37 / 335 / 108; 0.055 |

Table: what the records say about the hepatitis label before the epic 5 count; sources in [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md) Table 1.

<!-- epic-status:topic-data:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-331 (Epic 5 hepatitis count on 261023: positives, negatives and left-out samples (the two labeling passes disagree) per datasource group, labeling project and policy, co-labels with other diffuse diseases; dataset record (DEC-139)) | Review | the user's review |
| TASK-334 (Decide: epic 5 dataset preparation and splitting - label policies and their order, which negatives count and their report parts, input size and resize mode, split by whole datasource groups with its limits, reuse of the epic 3 test groups (DEC-139)) | Review | the user's review |
| TASK-444 (Epic 5 fold maker: five folds of whole datasource groups with the most equal positives and minimum counts per fold, five rotations, hepatitis candidate table; synthetic tests (DEC-183)) | Review | the user's review |
| TASK-445 (Epic 5 fold file on 261023: five folds of whole datasource groups for hepatitis, sample file with its enc1 copy and dataset record with counts per fold (DEC-183)) | Review | the user's review |

*Table: the 4 board tasks with labels epic5 and topic-data, 4 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-data:end -->

### Metrics

State: decided 2026-12-09 in [DEC-184](../decisions/DEC-184-epic5-metrics-two-image-scores-pooled-fold-rotations-cirrhosis-bar.md) (epic 5 metrics): two image scores stored in every run (the mean of the top 50 pixels as epic 3, and the mean of the top 5% of the input's pixels), the primary one fixed on the first fold rotation's validation split before any test split is read; a threshold per fold rotation; the final bar on the observed pooled test values (sensitivity at least 0.80, specificity at least 0.90, pooled validation minus pooled test at most 0.10) with the 95% confidence interval beside them; a specificity bar of 0.80 on cirrhosis negatives; bootstrap over datasource groups; checkpoint selection per fold rotation; a check that the score does not follow the visible liver area. Discussion: [DIS-106](../discussions/DIS-106-epic5-metrics-over-five-fold-rotations.md). The questions were: image score; threshold rule; final bar values, and whether the positives allow a bar; own specificity bars on negatives with other diffuse disease; intervals over groups; checkpoint selection; per-sample record and confusion matrices. References: [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (epic 1 metrics), [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics), [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint selection), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md) and [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (per-sample records, confusion matrices). Records: none yet.

<!-- epic-status:topic-metrics:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-452 (Epic 5 report over fold rotations: threshold per fold rotation, pooled test results with a bootstrap over datasource groups, the bar and the cirrhosis bar, the liver-area check; synthetic tests (DEC-184)) | In Progress | its work |
| TASK-335 (Decide: epic 5 metrics - image score, threshold rule, final bar values and a specificity bar on cirrhosis or steatosis negatives, intervals over groups, checkpoint selection, per-sample record (DEC-139)) | Review | the user's review |

*Table: the 2 board tasks with labels epic5 and topic-metrics, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-metrics:end -->

### Training model choice

State: open. To decide: backbone and head; recipes to compare; start from an epic 3 checkpoint or from the pretrained backbone. References: [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 six recipes), [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation). Records: none yet.

<!-- epic-status:topic-model:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-336 (Decide: epic 5 training model choice - backbone and head, recipes to compare, start from an epic 1 or epic 3 checkpoint or from the pretrained backbone (DEC-139)) | Parked | a decision to unpark it; dependency TASK-333 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic5 and topic-model, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-model:end -->

### Optimisation

State: open. To decide: balancing; loss and optimiser; augmentation and the brightness test; precision, epochs and machine; run plan and seeds. References: [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) (epic 1 optimisation), [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md) (epic 1 brightness), [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation), [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md) (48 GB RunPod cards). Records: none yet.

<!-- epic-status:topic-optim:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-337 (Decide: epic 5 optimisation - balancing, loss, optimiser, augmentation, precision, run length and machine (DEC-139)) | Parked | a decision to unpark it; dependency TASK-336 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic5 and topic-optim, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-optim:end -->

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-332 (Epic status script: one generated task table per topic board label on pages with topic markers; other pages unchanged (DEC-140)) | Review | the user's review |

*Table: the 1 board tasks with the label epic5 and no topic label of a topic block on this page, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-452 (Epic 5 report over fold rotations: threshold per fold rotation, pooled test results with a bootstrap over datasource groups, the bar and the cirrhosis bar, the liver-area check; synthetic tests (DEC-184)) | dev02 | none found | - | - | - |
| TASK-331 (Epic 5 hepatitis count on 261023: positives, negatives and left-out samples (the two labeling passes disagree) per datasource group, labeling project and policy, co-labels with other diffuse diseases; dataset record (DEC-139)) | @data | claude/dev02/data-t331-hepatitis-counts | 2026-12-09 06:59 | yes, not local | no next step in the last note; it begins: [dev02/data-t331-hepatitis-counts] Follow-up: polygon table read (added by the coordinator, DEC-167). Median hepatitis p... |
| TASK-332 (Epic status script: one generated task table per topic board label on pages with topic markers; other pages unchanged (DEC-140)) | - | claude/dev02/coord-t332-topic-blocks | 2026-12-09 06:56 | yes, not local | no next step in the last note; it begins: [dev02/coord-t332-topic-blocks] Done: topic blocks in scripts/epic_status.py, 3 new tests, workflow.md section. check.sh... |
| TASK-333 (Decide: epic 5 model task definition - target form (image-level head, pixel target read as an image score as in epic 3, or both), a side class beside hepatitis, targets of positives without a polygon (DEC-139)) | - | none found | - | - | - |
| TASK-334 (Decide: epic 5 dataset preparation and splitting - label policies and their order, which negatives count and their report parts, input size and resize mode, split by whole datasource groups with its limits, reuse of the epic 3 test groups (DEC-139)) | - | none found | - | - | - |
| TASK-335 (Decide: epic 5 metrics - image score, threshold rule, final bar values and a specificity bar on cirrhosis or steatosis negatives, intervals over groups, checkpoint selection, per-sample record (DEC-139)) | - | none found | - | - | - |
| TASK-444 (Epic 5 fold maker: five folds of whole datasource groups with the most equal positives and minimum counts per fold, five rotations, hepatitis candidate table; synthetic tests (DEC-183)) | @method | claude/dev02/method-t444-fold-maker | 2026-12-09 09:30 | yes, not local | no next step in the last note; it begins: [dev02/method-t444-fold-maker] Step 5 (review points of the coordinator): done. Range accepted as the 'most equal' measu... |
| TASK-445 (Epic 5 fold file on 261023: five folds of whole datasource groups for hepatitis, sample file with its enc1 copy and dataset record with counts per fold (DEC-183)) | @data | claude/dev02/data-t445-fold-file | 2026-12-09 11:48 | yes, not local | no next step in the last note; it begins: [dev02/data-t445-fold-file] Steps 4 and 5: done. Fold file read back: 15532 samples, 351 positives, 15181 negatives, 55 ... |
| TASK-451 (Epic 5 task seg_hepatitis_v1: softmax over background and hepatitis with allowed-class sets, two image scores (top 50 mean and mean of the top 5% of pixels) in the per-sample record; synthetic tests (DEC-182, DEC-184)) | @method | claude/dev02/method-t451-seg-hepatitis | 2026-12-09 12:39 | yes, not local | review by the lead. |

*Table: work in progress on epic 5, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. Done on 2026-12-09: the fold maker ([TASK-444](../../backlog/tasks/task-444%20-%20Epic-5-fold-maker-five-folds-of-whole-datasource-groups-with-the-most-equal-positives-and-minimum-counts-per-fold-five-rotations-hepatitis-candidate-table-synthetic-tests-DEC-183.md), epic 5 fold maker) is merged and the fold sample file, version 1, is written and verified ([TASK-445](../../backlog/tasks/task-445%20-%20Epic-5-fold-file-on-261023-five-folds-of-whole-datasource-groups-for-hepatitis-sample-file-with-its-enc1-copy-and-dataset-record-with-counts-per-fold-DEC-183.md), epic 5 fold file; record [hepatitis_e5_folds_v1.md](../datasets/261023/hepatitis_e5_folds_v1.md)): five folds of 70 or 71 positives; the enc1 copy waits for the user's confirmation. Next code: [TASK-451](../../backlog/tasks/task-451%20-%20Epic-5-task-seg_hepatitis_v1-softmax-over-background-and-hepatitis-with-allowed-class-sets-two-image-scores-top-50-mean-and-mean-of-the-top-5-of-pixels-in-the-per-sample-record-synthetic-tests-DEC-182-DEC-184.md) (epic 5 task seg_hepatitis_v1), then [TASK-452](../../backlog/tasks/task-452%20-%20Epic-5-report-over-fold-rotations-threshold-per-fold-rotation-pooled-test-results-with-a-bootstrap-over-datasource-groups-the-bar-and-the-cirrhosis-bar-the-liver-area-check-synthetic-tests-DEC-184.md) (epic 5 report over fold rotations).
2. The count did come back to the user ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md), consequences): a 15% test split would hold a median of 58 positives. The user kept the mission on 2026-12-09, with cross-validation over five folds and dataset 261023 only in stage 1.
3. Consult sessions on the two open topics: training model choice (TASK-336, epic 5 training model choice decision; it takes up that an epic 3 checkpoint has seen the images of every test fold), then optimisation (TASK-337, epic 5 optimisation decision: run plan, machine, whether the epoch count of the first fold rotation is reused). Metrics is decided ([DEC-184](../decisions/DEC-184-epic5-metrics-two-image-scores-pooled-fold-rotations-cirrhosis-bar.md) (epic 5 metrics)).
4. Done on 2026-12-09: the labeler lbld01 answered the six questions of the [liver disease continuum study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md), Section 7, and the session is recorded in [DIS-105](../discussions/DIS-105-epic5-labeler-answers-liver-disease-scale-and-target.md) (the labeler's answers, the other pass on the 441 left-out samples, options for the target). The user kept the target "hepatitis"; rule 4 of [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) (epic 5 mission: disagreeing samples left out) stands. The study also serves [epic 6](epic6-hepatic-steatosis.md) (hepatic steatosis), whose grading variability topic uses the same evidence.

## Open issues

- Hepatitis alone is a risky class: fewest positives of the diffuse liver labels, more contested positives than given ones, and the lowest pass agreement in the data ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md), said once by the analyst).
- Settled by the count of TASK-331 (epic 5 hepatitis count): the 441 samples left out by [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) rule 4 are exactly the contested positives of strict_v1. Why the positives rose from 336 (index v1) to 351 (index v2) was not traced.
- [Epic 4](epic4-public-ultrasound-datasets.md) (public ultrasound datasets) and [epic 2](epic2-roboflow-universe-scraping.md) (Roboflow Universe scraping) do not serve epic 5 in stage 1: no public or scraped set with a hepatitis indication was found ([DIS-104](../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md), options considered). A request text for both epics was written on 2026-12-09 and not posted; a public test benchmark is a possible later stage.
- A side class beside hepatitis (for example cirrhosis, reported without a bar): left for the model task definition topic by the user.
- "Exactly hepatitis" is a weakly reproducible label on 261023 ([DIS-105](../discussions/DIS-105-epic5-labeler-answers-liver-disease-scale-and-target.md)): of the 441 left-out samples, 249 carry cirrhosis or precirrhosis in the other pass; where both passes are present they agree on hepatitis in 10.0% (n = 370) and 25.5% (n = 145) of cases; 311 of the 351 positives come from one pass only. The labeler confirms one scale (normal, hepatitis, precirrhosis, cirrhosis; steatosis separate) and that the harder step was marked for an in-between image. The user kept the target "hepatitis" on 2026-12-09; a target "hepatitis or harder" (about 2,155 positives) was the analyst's recommendation and stays a possible later stage.

## Scope map

Read in this order.

1. Mission: [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md); discussion [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md).
2. Accepted decisions of the epic: [DEC-182](../decisions/DEC-182-epic5-task-form-pixel-target-hepatitis-image-score.md) (epic 5 task form), [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) (epic 5 dataset preparation and split), [DEC-184](../decisions/DEC-184-epic5-metrics-two-image-scores-pooled-fold-rotations-cirrhosis-bar.md) (epic 5 metrics); discussions [DIS-105](../discussions/DIS-105-epic5-labeler-answers-liver-disease-scale-and-target.md), [DIS-106](../discussions/DIS-106-epic5-metrics-over-five-fold-rotations.md) and [DIS-104](../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md). Page layout: [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md).
3. Dataset records: [fold sample file v1 for epic 5](../datasets/261023/hepatitis_e5_folds_v1.md), [hepatitis counts for epic 5](../datasets/261023/hepatitis_e5_counts.md), [sample-label index v2](../datasets/261023/sample_label_index_v2.md), [labeling QA measures](../datasets/261023/labeling_qa_measures.md), [choice against polygon check](../datasets/261023/choice_polygon_check.md).
4. Terms: [epic 5 terms](../../docs/glossary/epic5-liver-hepatitis.md).
5. Code and configs: none yet; epic 3's are the starting point (its page, Scope map point 5).
