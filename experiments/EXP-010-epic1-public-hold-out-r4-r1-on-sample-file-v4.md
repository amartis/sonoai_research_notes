---
id: EXP-010
title: Epic 1 public hold-out - R4 and R1 retrained on sample file v4, the liver outline scored against two independent human outlines on the AUL hold-out
status: planned
created: 2026-12-10
from: [DEC-193]
related: [EXP-005, EXP-009, DEC-190, DEC-076, DIS-111]
---
# EXP-010: Epic 1 public hold-out - R4 and R1 retrained on sample file v4, the liver outline against two independent human outlines

Board task: [TASK-483 (epic 1 public hold-out: this record, the encrypted copy of sample file v4 and the R4 and R1 runs on RunPod)](../../backlog/tasks/task-483%20-%20Epic-1-public-hold-out-experiment-record-EXP-010-with-the-levels-set-before-the-run-the-encrypted-copy-of-sample-file-v4-and-the-R4-and-R1-runs-on-RunPod-DEC-193.md).

- Date: plan, level and analysis written 2026-12-10, before any run of this record started (the research_notes commit and time of this version are noted on the board task as proof); runs: not started
- Code commit: to be filled at the run (`meta.json` of each run)
- Config: recipes `261210_epic1_v4.r4_dinov3_mlp` and `261210_epic1_v4.r1_transunet_in21k` in `configs/train/recipes/seg_anatomy_v2/261210_epic1_v4.py`; plans `configs/train/plans/seg_anatomy_v2/261210_epic1_v4/261210_runpod_a100_r4.py` and `261210_runpod_a100_r1.py` (made in [TASK-482 (recipe file for R4 and R1 on sample file v4)](../../backlog/tasks/task-482%20-%20Epic-1-public-hold-out-recipe-file-for-R4-and-R1-on-sample-file-v4-and-their-RunPod-plan-files-DEC-193.md))
- Runs: to be filled (expected names `261210_epic1_v4.r4_dinov3_mlp/261210_runpod_a100_r4/<time>` and `261210_epic1_v4.r1_transunet_in21k/261210_runpod_a100_r1/<time>`)
- Data: dataset version 261023 (enc1 on RunPod), epic 1 sample file v4 (sha256 `96908b90c4d9e5632586983a16f894a0a067a5122ef1ea28b225f2622563381d`), split by datasource group

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).
Aggregates only: no images, file names, sample numbers, datasource names or identifiers; the one name used is that of the public set, AUL, as in DEC-193 (epic 1 public hold-out).

**Terms used.** *Epic 1* = upper-abdomen anatomy segmentation (liver, kidney, stomach, gallbladder) on dataset 261023 ([DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md), epic 1 mission). *AUL* = a public liver ultrasound set whose images are exact copies of images in 261023, with liver outlines drawn by its own annotators ([DIS-111](../discussions/DIS-111-epic1-public-hold-out-retrain-with-aul-group-as-test.md), epic 1 public hold-out discussion). *Datasource group* = datasources joined because an image occurs under both (rule 2 of [DEC-044](../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), cirrhosis sample set). *Test part* (proposed term T481-1) = a named part of the test split reported apart and never pooled: "test, 11 groups" and "test, AUL hold-out". *Near image match* (proposed term T371-1) = two distinct images whose dHash (a 64-bit perceptual hash) differs by at most 4 bits. *Outline Dice* (proposed term T460-1) = Dice between two human outlines of one organ on the same image. *Our labeler* = the project's labeler, whose outlines are the training labels. *W1* = mean Dice over the samples where the organ is present ([DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), epic 1 metrics).

## Question / hypothesis

[DEC-193](../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) (epic 1 public hold-out, accepted by the user on 2026-12-10) moves the AUL datasource group out of train and val, so that a model can be scored on images it never saw against two human outlines drawn independently of each other: our labeler's and AUL's annotators'. The value case of epic 1 ([DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md), six value claims with reference lines) wants a number beside a line a reader already trusts; a second human outline of the same image is such a line.

Question: on the AUL hold-out, does the liver outline of R4 (DINOv3 ConvNeXt-B encoder, MLP decoder; the primary recipe), trained and selected without any AUL image, agree with AUL's annotators as well as our labeler agrees with AUL's annotators?

**Statement tested** (rule 6 of DEC-193, levels set before the run): "the model agrees with AUL's annotators as well as our labeler does" (liver). **Kind of study:** confirmatory for this one statement on R4, with the level and analysis fixed below before any run; every other number of this record is descriptive (exploratory). The level is no acceptance criterion of epic 1 and does not change the pass rule of DEC-076 (epic 1 metrics).

Why it matters: the val result of [TASK-470 (AUL val images, three-way liver comparison)](../../backlog/tasks/task-470%20-%20Epic-1-AUL-images-of-the-val-split-liver-the-model-against-our-labeler-and-against-AULs-annotators-beside-our-labeler-against-AULs-annotators.md) is an upper bound: its val images share a datasource with 567 train images and the checkpoint was selected on them (rule 9 of DEC-193, order; [anatomy_e1_aul_val_three_way.md](../datasets/261023/anatomy_e1_aul_val_three_way.md), section Limits).

## Setup

### Runs

1. **Recipes.** `261210_epic1_v4.r4_dinov3_mlp` (R4, primary) and `261210_epic1_v4.r1_transunet_in21k` (R1, TransUNet with ImageNet-21k weights, the baseline). Each is the 261120 recipe object of [EXP-005](EXP-005-epic1-six-recipes-seed0.md) (six epic 1 recipes at seed 0) with two entries replaced: the sample file and its sha256. Model, weights, loss, optimiser, schedule, augmentation, normalisation, evaluation, 30 epochs and seed 0 are those of EXP-005. Consequence, not a setting: 14,269 // 32 = 445 steps per epoch, 13,350 optimiser steps in total (13,890 on v3), so the schedules and the R4 encoder freeze run on that total (recipe file docstring).
2. **Machine.** One RunPod A100 80 GB, Secure Cloud, enc1 data only, micro-batch 32, no accumulation, as EXP-005. EXP-005 Table 1 gives R4 1.65 h and R1 1.68 h (cost estimate 3.6 and 3.7 US dollars at 2.19 US dollars per hour, pod setup excluded); DEC-193 rule 5 expects about 7.5 US dollars plus pod setup for both.
3. **Sample file check.** Before a run counts as started, the sha256 in the run folder's `sample_file.json` must equal the sha256 of sample file v4 above; on a mismatch the run is stopped (board note of TASK-483; the trainer does not compare it itself, [TASK-484 (trainer start: compare the recipe's sample file hash with the file read)](../../backlog/tasks/task-484%20-%20Trainer-start-compare-the-recipes-sample_file_sha256-with-the-hash-of-the-sample-file-it-reads-and-fail-early-on-a-mismatch.md)).
4. **Checkpoint.** Selected on val (rule 3 of DEC-076, epic 1 metrics), as in EXP-005. Val of v4 holds no AUL image, so neither training nor checkpoint selection sees one.

**Change note, 2026-12-10, before any run.** The card is one RunPod L40S 48 GB, Secure Cloud, instead of the A100 80 GB of point 2 (the user's choice on 2026-12-10; price 1.09 US dollars per hour). The plans are `261210_runpod_l40s_r4.py` and `261210_runpod_l40s_r1.py`, beside the A100 plans; recipe, micro-batch 32 and no accumulation are unchanged, so the run folders are named after the L40S plans. The speed of these two recipes on the L40S is not measured. The question, the level (rule 6 of DEC-193, epic 1 public hold-out) and the analysis are unchanged. Two consequences: (i) the comparison with EXP-005 (six epic 1 recipes at seed 0, on an A100) now also includes a change of GPU, whose effect is not measured; (ii) the trainer scores the whole test split after every epoch, so its log holds a number that pools the two test parts. That number is not used for any choice and is not reported; the checkpoint is selected on val only.

### Data: sample file v4

Counts copied from the dataset record [anatomy_e1_split_v4.md](../datasets/261023/anatomy_e1_split_v4.md) (epic 1 sample file v4, Tables 1, 3 and 4).

Table 1. Samples per split of sample file v4 and v3. n = 20,011 samples in both.

| Split | v3 | v4 |
|---|---|---|
| train | 14,836 | 14,269 |
| val | 3,007 | 2,906 |
| test, 11 groups | 2,168 | 2,168 |
| test, AUL hold-out | 0 | 668 |

Table 2. Organ-present / organ-absent samples per organ in the two test parts of v4 (other states are unknown and not scored).

| Organ | Test, 11 groups (= the v3 test split) | Test, AUL hold-out |
|---|---|---|
| liver | 1,617 / 543 | 668 / 0 |
| kidney | 1,063 / 718 | 53 / 0 |
| stomach | 367 / 1,512 | 157 / 0 |
| gallbladder | 268 / 1,495 | 79 / 0 |

The AUL hold-out holds no organ-absent sample, so it gives outline scores only: no false positive rate, no specificity and no W2 (share of organ-absent samples with 0 predicted pixels). Leak check of the dataset record: 0 exact copies of an AUL-group image in other datasource groups; 11 of the 668 hold-out images have a near image match to a train or val sample of another datasource group (Table 2 of the dataset record).

### The two test parts, reported apart

"Test, 11 groups" (n = 2,168, the test split of sample file v3, comparable with EXP-005 and [EXP-009](EXP-009-epic1-test-split-axis-boundary-detection.md), epic 1 test split measurements with levels set in advance) and "test, AUL hold-out" (n = 668) are reported in separate tables. **No number of this record pools them** (rule 2 of DEC-193, the two test parts reported apart).

### Primary analysis: three-way liver comparison on the AUL hold-out (R4)

The method repeats that of the val comparison of TASK-470 ([anatomy_e1_aul_val_three_way.md](../datasets/261023/anatomy_e1_aul_val_three_way.md), section Setup), pointed at the new run and the AUL hold-out; the scoring itself is step 5 of DEC-193 (a data task).

1. **Images.** The AUL hold-out images that carry both human liver outlines. n is fixed by the data and reported; expected 665 (564 former train images and 101 former val images with both outlines in the TASK-470 record (three-way liver comparison on AUL val images); 3 former train images lack AUL's outline). Images without both outlines are counted and left out.
2. **Three pairs, per image, on one grid.** Liver Dice of (a) the model against our labeler, (b) the model against AUL's annotators, (c) our labeler against AUL's annotators (outline Dice). Leading grid: crop pixels of the labeling task (here the whole image); the model's 224 x 224 liver map is put back on the crop by nearest-neighbour resize (the inverse of the recipes' stretch resize). The model's liver = pixels whose argmax class is liver. A model image with no liver pixel scores Dice 0 and is counted.
3. **Level (rule 6 of DEC-193, the level set before the run).** Paired difference per image, **(b) minus (c)**: model against AUL's annotators minus our labeler against AUL's annotators. The statement "the model agrees with AUL's annotators as well as our labeler does" counts as **supported** when the 95% confidence interval of the mean paired difference lies wholly above **-0.02 Dice**. The 0.02 is our choice, not taken from literature. Verdicts, fixed now: *supported* (lower bound above -0.02); *not supported, interval crosses -0.02* (point value above -0.02, lower bound at or below it); *not supported* (point value at or below -0.02). The level is judged on R4 only.
4. **95% confidence interval.** Percentile bootstrap over images, 2,000 resamples, seed 0 (`numpy.random.default_rng`), the same resampled images for all pairs. AUL has no patient key (TASK-470 record (three-way liver comparison on AUL val images), section "What AUL tells about patients"), so images of one patient may sit in several resamples and every interval may be too narrow; a bootstrap by patient or datasource is not possible (one datasource).
5. **Scored once.** The hold-out is scored once with the checkpoint selected on val. No choice (checkpoint, grid, image set, threshold) is made or changed after a hold-out number is seen. A rerun only for a proven code error, reported with both results.
6. **Also reported, descriptive:** mean of each pair (a), (b), (c) with 95% confidence interval; median; share of images with Dice at least 0.80 and at least 0.90; the paired differences (a) minus (c) and (a) minus (b); the same by AUL image class (normal, benign, malignant), as Tables 2 to 5 of the TASK-470 record.
7. **Checks before any number is used.** (i) The outline Dice (c) does not depend on the model: on the 101 former val images it must equal 0.9135 and on the 564 former train images 0.9052 (TASK-470 record (three-way liver comparison on AUL val images), Table 1) within 0.005. (ii) The model-against-labeler mean on the input grid must equal the trainer's per-sample test records of the same images within 0.001. A failed check is reported and the task returns to the lead before the verdict is stated.

### Sensitivity analyses, fixed in advance

1. **Without the 11 near-matched images.** Every number of the primary analysis again without the hold-out images that have a near image match to a train or val sample of another datasource group (11 images in the dataset record; n of those among the images with both outlines is reported). The verdict of the level is stated for both image sets; the primary verdict is the one on all images.
2. **R1 as the secondary model.** The same three pairs, differences and verdict rule for R1; descriptive, not the tested statement.
3. **Input grid.** The three pairs again with both human outlines resized to the 224 x 224 input grid (nearest), as Table 6 of the TASK-470 record (three-way liver comparison on AUL val images).

### Secondary analysis: "test, 11 groups" beside EXP-005 (descriptive, no level)

What moving 567 training samples (and 101 val samples) changed on the unchanged test part:

1. W1 per organ (all four organs) of the retrained R4 and R1 on "test, 11 groups", beside EXP-005 Table 2: R4 liver 0.907, kidney 0.910, stomach 0.618, gallbladder 0.838; R1 liver 0.891, kidney 0.879, stomach 0.605, gallbladder 0.734 (n 1,617, 1,063, 367 and 268). W2 (share of organ-absent samples with 0 predicted pixels) per organ beside EXP-005 Table 3 likewise.
2. Paired difference per organ, retrained run minus EXP-005 run of the same recipe, on the same samples, with the 95% confidence interval (percentile bootstrap) of a cluster bootstrap over the 11 datasource groups (2,000 replicates, seed 0, the same drawn groups for both runs), as point 5 of Fixed analysis choices of EXP-009. Also retrained R4 minus retrained R1.
3. Rule 7 of DEC-193 (which model the value report describes): if a W1 point value of the retrained R4 on "test, 11 groups" is lower than EXP-005's by more than 0.01, this record says so and the user decides which model is kept.
4. W1 per organ against our labeler on the AUL hold-out (liver 668, kidney 53, stomach 157, gallbladder 79 organ-present samples; percentile bootstrap over images), descriptive, in its own table.

### What would count against the statement

- The 95% confidence interval of (b) minus (c) reaches -0.02 or below (the verdict rule above, the level of rule 6 of DEC-193, epic 1 public hold-out).
- The verdict holds on all images but not without the 11 near-matched images: then the statement is reported only with that caveat.
- A check of point 7 fails, or the run's sample file sha256 is not that of v4: no verdict.
- Large drops on "test, 11 groups" (rule 7 of DEC-193, which model the value report describes) do not count against the statement but are reported beside it.

## Results

To be filled after the runs. Nothing below this line was known when the plan above was written.

## Analysis

To be filled after the runs.

## Limitations

Known before the run:

- **One public set, one organ.** Only AUL publishes outlines among the public sets with copies in 261023 (DIS-111, epic 1 public hold-out discussion); the statement is about the liver only.
- **Liver present on every hold-out image:** no false positive rate, no specificity on the hold-out.
- **Annotators of one site.** AUL is one datasource; how many annotators drew, with which instructions, is unknown (TASK-470 record (three-way liver comparison on AUL val images), Limits); AUL's liver outline includes the mass area.
- **No patient key:** bootstrap over images, so intervals may be too narrow; whether a hold-out patient also has images in another datasource group of train or val cannot be checked (0 exact copies; 11 hold-out images with a near image match, sensitivity analysis 1).
- **Single seed** (seed 0) per recipe; R1 was selected at its last epoch in EXP-005 (possibly undertrained).
- **Training labels are our labeler's:** the model may agree more with our labeler's style; that is why the level compares against AUL's annotators.
- **Departure from the split rules:** test share 14.2%, above the 13% limit of [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md) (epic 1 split values), accepted for v4 only in rule 3 of DEC-193.

## Conclusion and next steps

To be filled after the runs.

## Reporting checklist

To be completed with the results (CLAIM 2024, docs/writing.md).

- [x] Data: datasources, inclusion and exclusion, counts per class per split (Tables 1 and 2)
- [x] Split by datasource group; the AUL hold-out out of train and val; test parts untouched until the final evaluation
- [ ] Reference standard: two human outlines (our labeler; AUL's annotators), drawn independently
- [x] Model and training: as EXP-005 except the sample file
- [ ] Metrics with 95% confidence interval (method named) next to the human reference line
- [x] Operating point: none chosen on test (argmax class map)
- [ ] Subgroups: AUL image class; without near-matched images
- [x] Limitations, and whether the result is exploratory or confirmatory (confirmatory for one statement)
