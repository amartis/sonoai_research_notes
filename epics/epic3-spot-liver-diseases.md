# Epic 3: spot liver diseases

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-12-01, consult session on epic 5 ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)): link to the epic 5 page added; 2026-11-30, consult session on the first full run and "Next" ([DIS-074](../discussions/DIS-074-epic3-timing-run-prerequisites.md)); 2026-11-30, consult session on confusion matrices ([DIS-048](../discussions/DIS-048-epic1-confusion-matrix-for-label-set-targets.md)); 2026-11-26, consult session on [TASK-305](../../backlog/tasks/task-305%20-%20Epic-status-pages-for-epics-1-2-and-3-in-research_notes-epics-from-their-records-and-the-board-epic-3-from-the-2026-11-26-hand-over-note-brought-up-to-date-DEC-123.md) (epic status pages); 2026-11-30, link to the epic 4 page added ([TASK-307](../../backlog/tasks/task-307%20-%20Epic-status-page-for-epic-4-public-ultrasound-datasets-from-DEC-117-and-the-epic-4-records-links-from-the-epic-1-and-epic-3-pages-DEC-123.md), epic 4 status page) |
| Mission DEC | [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) (mission of epic 3) |
| Terms file | [epic3-spot-liver-diseases.md](../../docs/glossary/epic3-spot-liver-diseases.md) |
| Board label | `epic3` |

## Goal and bar

A 2D B-mode model on dataset 261023 that outlines spot liver diseases and scores each per image, as a reader's aid. The claim is agreement with readers on datasource groups not seen in training, not diagnosis ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md)). Spot classes: hepatoma, hemangioma, hepatic cyst, hepatic stone; ascites is a side class.

Bar, per image on test groups, threshold fixed on validation, for "any spot class" and for hepatoma: sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10 ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md)). The final bar, including a separate one for cirrhosis negatives (samples with cirrhosis and no hepatoma), is in [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics). The numbers are the project's own choice, not from literature.

## Serves and uses

- **Served by [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) (epic 4 mission) says it downloads public datasets that can support epic 3. Nothing is downloaded until its storage rule is decided. [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md) (epic 3 data: 261023 only) postpones public liver sets, possibly to epic 4.
- **Uses [epic 1](epic1-upper-abdomen-anatomy.md)** methods: its allowed-class sets ([DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md), task form) and its loss, optimiser and augmentation settings ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), model). It does not start from an epic 1 checkpoint ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md)), and does not depend on epic 1's verdict ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md)).
- **Used by [epic 5](epic5-liver-hepatitis.md)** (liver hepatitis): its questions and answers are references for the epic 5 topics ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md), epic 5 mission discussion); epic 5 does not depend on this epic's verdict ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md), epic 5 mission).

## Points

| Point | State | Record |
|---|---|---|
| Labels and index | decided | [DEC-101](../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), [DEC-102](../decisions/DEC-102-quality-skips-other-organ-projects-index-v2.md) |
| Negatives and contested labels | decided | [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) |
| Split by whole datasource groups | decided, sample file frozen | [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) |
| More data | decided: 261023 only | [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md) |
| Data preparation: 512 px, two resize modes | decided | [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) |
| Task form | decided | [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) |
| Metrics and checkpoint selection | decided | [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) |
| Confusion matrices: layout, six kinds, per-sample records | decided: [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (layout and six kinds), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md) (probability sums; train every epoch is decided after a measured time) | [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md) |
| Model and optimisation | decided | [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) |
| Brightness shift test with the fit-scale resize mode | decided | [DEC-116](../decisions/DEC-116-shift-test-fit-scale-levels-on-crop-pixels-grid-name-kept.md) |
| Organisation: run plan, seeds, experiment record layout | decided | [DEC-151](../decisions/DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md) (seed 1 of both resize modes; records per run and per comparison; loose labels parked) |

Table: points of epic 3; the order of the later points is [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 7.

| Item | Value |
|---|---|
| Samples in the epic 3 sample file | 16,176 in 55 datasource groups |
| Train / validation / test samples (groups) | 11,329 (30) / 2,426 (14) / 2,421 (11) |
| Test positives: hepatoma / hemangioma / cyst / stone | 257 / 79 / 33 / 83 |
| Cirrhosis negatives: train / validation / test | 305 / 60 / 105 |
| Contested samples ([DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) rule 4): train / validation / test | 112 / 0 / 191 |
| Median lesion width at 512 px: hepatoma / hemangioma / cyst / stone | 85 / 39 / 40 / 19 px |

Table: key counts, from the [split record](../datasets/261023/spot_e3_split.md) and, for lesion width, [DIS-064](../discussions/DIS-064-epic3-data-preparation-task-form-more-data.md) (data preparation).

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-319 (Epic 3 first full run on RunPod (stretch, strict_v1, seed 0): readiness check, fetch checkpoints, mean epoch time, EXP record) | In Progress | its work |
| TASK-356 (Epic 3 second full run on RunPod (fit-scale, strict_v1, seed 0, L40S): L40S fit plan, fetch checkpoints, mean epoch time, EXP record compared with the stretch run) | In Progress | its work |
| TASK-362 (Epic 3 seed 1 runs on RunPod (stretch and fit-scale, strict_v1, L40S): seed 1 recipe variants and plans, two runs, fetch, EXP record per run) | In Progress | its work |
| TASK-321 (Epic 3 RunPod machine profiles and stretch plans for 48 GB cards (L40S, RTX 6000 Ada, A40); run.sh takes the machine from the plan) | Review | the user's review |
| TASK-363 (Epic 3 comparison record: stretch against fit-scale resize over seeds 0 and 1 (four runs), seed spread and the gap between modes) | To Do | dependency TASK-319 is In Progress; dependency TASK-356 is In Progress; dependency TASK-362 is In Progress; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-359; touches overlap In Progress TASK-362; touches overlap In Progress TASK-483; touches overlap In Progress TASK-491 |
| TASK-365 (Epic 3 recipe: train evaluation every epoch for runs after the seed 1 series, existing variants unchanged (DEC-152)) | To Do | dependency TASK-362 is In Progress; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362 |
| TASK-396 (Epic 3: reader review of the train negatives that all four runs flag (Label Studio project of kind spot_review on machine01-host, pull the result, dataset record)) | To Do | touches overlap In Progress TASK-032; touches overlap In Progress TASK-505 |
| TASK-283 (Epic 3 sigmoid comparison run, after the first softmax results: one sigmoid per class with an unknown class masked on the sample, on the chosen recipe (DEC-110 rule 7)) | Parked | a decision to unpark it; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-359; touches overlap In Progress TASK-362; touches overlap In Progress TASK-483; touches overlap In Progress TASK-491; touches overlap In Progress TASK-505 |
| TASK-290 (Decide whether to try a two-head model for epic 3: segmentation plus an image-level classification head, as a comparison run after the first one-head run (DIS-065 idea A)) | Parked | a decision to unpark it; label needs-decision |
| TASK-291 (Decide whether to try box detection plus segmentation (one score and one mask per lesion) for the epic 3 spot classes (DIS-065 idea B)) | Parked | a decision to unpark it; label needs-decision |
| TASK-294 (Epic 3 one-epoch timing run on RunPod: peak memory at micro-batch 32 in bf16, step time, minutes per epoch and cost of the stretch recipe (DEC-115 rule 7)) | Parked | a decision to unpark it; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362 |
| TASK-295 (Route the general evaluation entry point to the epic 3 spot score for tasks that name it) | Parked | a decision to unpark it; touches overlap In Progress TASK-508 |
| TASK-297 (Epic 3 contested table by labeling project: the sample file names no project that gave a contested label (DEC-103 rule 5)) | Parked | a decision to unpark it |
| TASK-298 (Epic 3 validation AUC for checkpoint selection leaves out positives without an outline, which DEC-110 rule 4 scores at image level) | Parked | a decision to unpark it |
| TASK-301 (Record peak GPU memory per epoch in the training loop (max memory reserved and allocated) so the epic 3 timing run can report it (DEC-115 rule 7)) | Parked | a decision to unpark it; touches overlap In Progress TASK-359; touches overlap In Progress TASK-392; touches overlap In Progress TASK-505; touches overlap In Progress TASK-508; touches overlap In Progress TASK-509 |
| TASK-364 (Decide the epic 3 loose_v1 label runs: loose train labels in a new sample file version and its enc1 copy, then runs on the chosen resize mode (seeds 0 and 1)) | Parked | a decision to unpark it; label needs-decision |
| TASK-262 (Labeling-group skip (group_skip) in the fact relations config, the sample-label index and the policies' shared reading; index tag in presence table names; tests on synthetic tables (DEC-101)) | Done | - |
| TASK-263 (Decide: epic 3 points 5 and 6 - which negatives count, contested labels of projects 35 and 36, and whether quality skips of other organs' projects (R19) set aside liver labels (DIS-056)) | Done | - |
| TASK-264 (Build the 261023 sample-label index v2 (labeling-group skip) and the strict_v1 and loose_v1 presence tables on it; dataset record with counts per class and state against v1 (DEC-101)) | Done | - |
| TASK-269 (Second fact relations config of 261023: quality skips of the 23 labeling projects of other organs become task skips; test and docs (DEC-102)) | Done | - |
| TASK-270 (Decide: epic 3 point 7 - one datasource-group split for every policy, with enough cirrhosis negatives in test (DIS-056)) | Done | - |
| TASK-278 (Split method: validation by whole test units as a spec option, and the epic 3 table of samples to split with its sonoai-data command; synthetic tests (DEC-108)) | Done | - |
| TASK-279 (Epic 3 split on 261023: build the table of samples to split, run the feasibility report, freeze the sample file with the DEC-108 limits and its enc1 copy; dataset record per split and class (DEC-108)) | Done | - |
| TASK-281 (Epic 3 task seg_spot_v1: one softmax over background, four spot classes and ascites, allowed-class-set target with the stone taking its overlap with a mass; synthetic tests (DEC-110)) | Done | - |
| TASK-282 (Fit-scale resize mode in the sample reader: aspect kept, longer side fills the input, centred padding with image 0 and the target fill; stretch stays the default; synthetic tests (DEC-109)) | Done | - |
| TASK-284 (Decide: epic 3 metrics - image-level score from the pixel probabilities, scoring of a stone inside a mass outline, the cirrhosis specificity bar from the test counts, interval method (DEC-100 rules 4 and 5, DEC-103 rule 3, DEC-110)) | Done | - |
| TASK-285 (Brightness shift test with fit-scale reads: level change and input normalisation on the crop pixels only, padding kept at image 0 (rule 5 of DEC-109: every read uses the run's resize mode)) | Done | - |
| TASK-286 (Epic 3 evaluation for seg_spot_v1: top-50 image score, pixel scores with the stone counted for its mass, per-sample record, validation AUC and Dice measures; synthetic tests (DEC-112)) | Done | - |
| TASK-287 (Epic 3 metrics report: thresholds fixed on validation, bar and cirrhosis bar verdicts, group bootstrap intervals, per-group values, negatives in four parts, contested table, from per-sample records; synthetic tests (DEC-112)) | Done | - |
| TASK-288 (Checkpoint selection mode in two groups (assessors by image-level AUC, drawers by Dice) that keeps several checkpoints per group and removes the beaten ones, names one pair on validation, set by the recipe; synthetic tests (DEC-114)) | Done | - |
| TASK-292 (Repeat-factor sampler for the segmentation trainer: per-sample weight max(1, sqrt(t / f)) over named state classes, draws with replacement per epoch, set by the recipe, factors and shares in the run; synthetic tests (DEC-115 rule 2)) | Done | - |
| TASK-293 (Epic 3 recipes for seg_spot_v1 and RunPod plans: DINOv3 U-Net-style decoder, repeat-factor sampling, bf16, 20 epochs, DEC-114 selection, stretch and fit-scale, one-epoch timing plan; load test (DEC-115)) | Done | - |
| TASK-311 (Epic 3 per-sample record also stores softmax probability sums per label set (DEC-125 rule 1)) | Done | - |
| TASK-312 (Faster epic 3 spot scoring: count the per-sample record on the GPU so a train evaluation costs less (DEC-125 rule 2)) | Done | - |
| TASK-313 (Epic 3 metrics report: class-by-class confusion matrices, rows ground truth and columns prediction, six kinds (DEC-112 rule 8, DEC-126)) | Done | - |

*Table: the 35 board tasks labelled epic3, 16 open and 19 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-319 (Epic 3 first full run on RunPod (stretch, strict_v1, seed 0): readiness check, fetch checkpoints, mean epoch time, EXP record) | dev02 | claude/dev01/consult-t319-l40s | 2026-12-01 00:02 | yes, not local | no board note yet |
| TASK-319 (Epic 3 first full run on RunPod (stretch, strict_v1, seed 0): readiness check, fetch checkpoints, mean epoch time, EXP record) | dev02 | claude/dev01/exp-t319-first-run | 2026-12-01 12:23 | yes, differs from local | no next step in the last note; it begins: [dev02/exp-t319-first-run] Take-over: from dev01 at commit b6f8c0e; claim moved (forced release when it was held); conti... |
| TASK-356 (Epic 3 second full run on RunPod (fit-scale, strict_v1, seed 0, L40S): L40S fit plan, fetch checkpoints, mean epoch time, EXP record compared with the stretch run) | dev01 | none found | - | - | - |
| TASK-362 (Epic 3 seed 1 runs on RunPod (stretch and fit-scale, strict_v1, L40S): seed 1 recipe variants and plans, two runs, fetch, EXP record per run) | dev01 | claude/dev01/exp-t362-seed1-runs | 2026-12-02 13:28 | yes, not local | no board note yet |
| TASK-321 (Epic 3 RunPod machine profiles and stretch plans for 48 GB cards (L40S, RTX 6000 Ada, A40); run.sh takes the machine from the plan) | @infra | none found | - | - | - |

*Table: work in progress on epic 3, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. The fit-scale seed 0 run ([TASK-356](../../backlog/tasks/task-356%20-%20Epic-3-second-full-run-on-RunPod-fit-scale-strict_v1-seed-0-L40S-L40S-fit-plan-fetch-checkpoints-mean-epoch-time-EXP-record-compared-with-the-stretch-run.md)), then the seed 1 runs of both resize modes ([TASK-362](../../backlog/tasks/task-362%20-%20Epic-3-seed-1-runs-on-RunPod-stretch-and-fit-scale-strict_v1-L40S-seed-1-recipe-variants-and-plans-two-runs-fetch-EXP-record-per-run.md)), on one RunPod L40S ([DEC-151](../decisions/DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md), epic 3 run plan).
2. One experiment record per run ([TASK-319](../../backlog/tasks/task-319%20-%20Epic-3-first-full-run-on-RunPod-stretch-strict_v1-seed-0-readiness-check-fetch-checkpoints-mean-epoch-time-EXP-record.md), TASK-356, TASK-362), then the comparison record of stretch against fit-scale over two seeds ([TASK-363](../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md)); a seed 2 only if the gap between modes is not larger than the gap between seeds (DEC-151 rule 2).
3. The user's decision on the loose_v1 label runs ([TASK-364](../../backlog/tasks/task-364%20-%20Decide-the-epic-3-loose_v1-label-runs-loose-train-labels-in-a-new-sample-file-version-and-its-enc1-copy-then-runs-on-the-chosen-resize-mode-seeds-0-and-1.md), Parked) after the comparison record, and on evaluating train every epoch.
4. After the first softmax results: [TASK-283](../../backlog/tasks/task-283%20-%20Epic-3-sigmoid-comparison-run-after-the-first-softmax-results-one-sigmoid-per-class-with-an-unknown-class-masked-on-the-sample-on-the-chosen-recipe-DEC-110-rule-7.md) (comparison run with one sigmoid per class).

## Open issues

- Few positives: validation has 22 hemangioma and 19 cyst positives from few groups; test hemangioma and cyst positives each come from fewer than 5 groups. These classes have no bar ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md)).
- [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) rule 1 and [DIS-063](../discussions/DIS-063-epic3-split-by-datasource-groups.md) (split discussion) say 57 datasource groups; the data has 55. The split record reads 57 as a slip; the two records are not corrected.
- Ascites positives differ: [DIS-064](../discussions/DIS-064-epic3-data-preparation-task-form-more-data.md) counts 122, [DEC-102](../decisions/DEC-102-quality-skips-other-organ-projects-index-v2.md) gives 136. Not reconciled.
- [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) rule 10 lets the checkpoint selection settings be set once more after the first run's validation values.
- The cost of a run is an estimate in [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) until the timing run measures it.

## Scope map

Read in this order.

1. Mission: [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md).
2. Accepted decisions: [DEC-101](../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), [DEC-102](../decisions/DEC-102-quality-skips-other-organ-projects-index-v2.md), [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md), [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md), [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md), [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md), [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md), [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md), [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), [DEC-116](../decisions/DEC-116-shift-test-fit-scale-levels-on-crop-pixels-grid-name-kept.md), [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md), [DEC-129](../decisions/DEC-129-epic3-first-full-run-without-timing-run.md).
3. Dataset records: [sample-label index v2](../datasets/261023/sample_label_index_v2.md), [split](../datasets/261023/spot_e3_split.md).
4. Terms: [epic 3 terms](../../docs/glossary/epic3-spot-liver-diseases.md).
5. Code and configs: `src/sonoai/data/spot_e3_candidates.py`, `src/sonoai/tasks/seg_spot.py`, `src/sonoai/evaluation/spot_score.py`, `src/sonoai/evaluation/epic3_report.py`, `configs/data/spot_e3.yaml`, `configs/data/splits/spot_e3.yaml`, `configs/train/recipes/seg_spot_v1/`, `configs/train/plans/seg_spot_v1/`.
