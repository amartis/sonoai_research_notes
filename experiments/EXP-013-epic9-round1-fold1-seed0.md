---
id: EXP-013
title: Epic 9 round 1 - one run of fold 1 at seed 0 (DINOv3 ConvNeXt-B with U-Net decoder), validation on BUSI_WHU read first, then the first held-out result on BUS-BRA, one seed and no verdict
status: planned
created: 2026-12-10
from: [DEC-188]
related: [DEC-168, DEC-171, DEC-175, DEC-176, DEC-186, DEC-187, DEC-198, DEC-199, DEC-206, DIS-107, DIS-113]
---
# EXP-013: Epic 9 round 1 - fold 1 at seed 0, the first held-out result on BUS-BRA

Board task: [TASK-491 (epic 9 round 1: this record, then one RunPod run of fold 1 at seed 0)](../../backlog/tasks/task-491%20-%20Epic-9-round-1-experiment-record-before-the-run-then-one-RunPod-run-of-fold-1-at-seed-0-results-fetched-and-recorded-DEC-188-rule-6.md).

**Run finished on 2026-12-11; validation part and BUS-BRA part written; finding the lesion on BUS-BRA and BCMID are not done.** The lesion-present score was corrected on validation before any test value was opened ([below](#the-lesion-present-score-was-corrected-dec-206)). Rewritten on 2026-12-11 for [DEC-198](../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; accepted): two checkpoint pools, the public set BUS-UCLM as second validation split, lesion-free training images drawn more often. The recipe is merged ([TASK-501](../../backlog/tasks/task-501%20-%20Epic-9-recipe-v2-two-pools-lesion-free-sampling-DEC-198.md), epic 9 recipe with two pools) and the user approved the cost (up to 4.50 US dollars).

- Date: first written 2026-12-10, rewritten 2026-12-11 for DEC-198, both before any run started (the research_notes commits are the proof); run: 2026-12-11, 20 epochs
- Code commit: `8fbf6e34`
- Config: recipe `261211_e9_breast_dinov3_unet.fold1_s0` in `configs/train/recipes/seg_breast_v1/261211_e9_breast_dinov3_unet.py`; plan `261211_runpod_l40s_fold1_s0.py` in `configs/train/plans/seg_breast_v1/261211_e9_breast_dinov3_unet/` (the user approved the L40S on 2026-12-11). The older recipe `261210_e9_breast_dinov3_unet` is not run
- Runs: `261211_e9_breast_dinov3_unet.fold1_s0/261211_runpod_l40s_fold1_s0/261211-073622`
- Data: dataset version 261023 (enc1, the encrypted style, on RunPod) and public images, epic 9 sample file of fold 1, version 3 (SHA-256 `4b6b8f6500bedd9498b640842d926e598f3e8d35fa5b35993ac91d305b4eed48`), split by whole datasource groups

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).
Aggregates only: no images, file names, sample numbers or identifiers; the sets named are public sets.

**Terms used.** *Epic 9* = breast ultrasound diagnosis: a lesion outline and a malignancy score ([DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), epic 9 mission). *BUS-BRA* = the public set that is the test split of fold 1; *BUSI_WHU* = the public set that is its validation split. *Datasource group* = datasources joined because they share images; the letters A to J are those of the [fold record](../datasets/261023/breast_e9_folds.md). *Source class* = benign, malignant or normal as the datasource states it, not a label of this project's labelers. *Malignancy score* = the malignant share of the benign plus malignant probability over the predicted lesion (rule 1 of [DEC-186](../decisions/DEC-186-epic9-metrics.md), epic 9 metrics). *Lesion-present score* = the mean of the 50 highest values of the benign plus malignant lesion probability (rule 16 of DEC-186, finding the lesion, as point 1 of [DEC-206](../decisions/DEC-206-epic9-abscess-ignored-in-scores.md), abscess ignored in the scores, changed it on 2026-12-11). *AUC* = area under the receiver operating characteristic curve, malignant images as positives. *Malignancy pool* and *abnormal pool* = the two ways a run chooses a checkpoint (rule 1 of DEC-198, two checkpoint pools); *chosen checkpoint* without a pool named = the malignancy pool's. *BUS-UCLM* = the public set that is the second validation split; its *unmarked images* are those whose label file states no measurement marks. *BCMID* = the public set scored after training for normal against abnormal ([DEC-199](../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md), BCMID as a second test). *Case* = the patient grouping of BUS-BRA.

## Question / hypothesis

Round 1 of rule 6 (rounds) of [DEC-188](../decisions/DEC-188-epic9-optimisation.md) (epic 9 optimisation) asks the first two questions below of one run; DEC-198 (two checkpoint pools) adds the third:

1. **Does the recipe train?** Read on validation (BUSI_WHU) and on the training split.
2. **What is the first held-out result on BUS-BRA**, a biopsy-referenced public set no image of which is in training or validation?
3. **Does the lesion-present score separate lesion images from normal images** on BUS-UCLM, the second validation split?

**Kind of study: exploratory.** One seed, so **no verdict**: rule 4 of DEC-186 (seeds of the verdict) takes the median of seeds 0, 1 and 2. The levels of DEC-186 (AUC at least 0.85, test sensitivity at least 0.90, mean Dice at least 0.75) are printed beside the numbers as reference lines; none is called met or missed here.

## Setup

### Data

Counts copied from the [record of version 3](../datasets/261023/breast_e9_sample_table_v3.md) (epic 9 sample table and fold 1 sample file).

Table 1. Images per split and source class, fold 1 (n = 9,034). "No class": images of 261023 whose datasource states no source class; 70 normal images train as background.

| Split | Datasource groups | Benign | Malignant | Normal | No class | Images | Malignant share of benign plus malignant |
|---|---|---|---|---|---|---|---|
| train | A to G, J | 1,951 | 2,069 | 70 | 1,509 | 5,599 | 51.5% |
| validation | I (BUSI_WHU, 816 patients) | 560 | 367 | 0 | 0 | 927 | 39.6% |
| second validation | K (BUS-UCLM, 37 patient codes) | 153 | 70 | 410 | 0 | 633 | 31.4% |
| test | H (BUS-BRA, 1,064 cases) | 1,268 | 607 | 0 | 0 | 1,875 | 32.4% |

- **Origin.** Training: 2,583 images of 261023 and 3,016 public images. Both validation splits and test: public images only.
- **Abscess.** 140 training images are abscess-positive; every validation and test image has the abscess state "unknown".
- **Second validation split.** 515 of the 633 images are unmarked (79 benign, 35 malignant, 401 normal); only these choose a checkpoint (rule 3 of DEC-198, BUS-UCLM as second validation split).
- **Leaks.** No BUS-UCLM image has the pixel hash of an image of 261023 or of the five other public breast sets. BUS-BRA matches no image of 261023; the public set BUS-CoT holds copies of every BUS-BRA image, and these copies are dropped (rule 3 (admitted data) of [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md), epic 9 dataset preparation and splitting, admits only the TFUSL and TUHD datasources of BUS-CoT). The sealed public set BrEaST is in no split.
- **Reference.** BUS-BRA: biopsy, and the set's own masks. BUSI_WHU and BUS-UCLM: the class reference is not stated; the sets' own masks.

### Recipe and run

1. **Model** (rules 1 to 5 of [DEC-187](../decisions/DEC-187-epic9-training-model-choice.md), epic 9 training model choice): DINOv3 ConvNeXt-B from its pretrained weights, U-Net-style decoder, one softmax over background, benign lesion, malignant lesion and abscess; input 512 x 512, aspect ratio kept (fit-scale); no ultrasound-pretrained start.
2. **Optimisation** (rules 1 to 4 of DEC-188, epic 9 optimisation): cross-entropy 0.5 plus Dice 0.5; AdamW (head learning rate 1e-3, encoder 0.01 x head with layer factor 0.9, weight decay 1e-2, cosine, clipping 1.0); batch 32, bf16; 20 epochs of 174 steps (3,480 steps); encoder frozen for 500 steps, warmed up over 500 more; augmentation `us_bright_v1`, normalisation `percentile_v1`; repeat-factor sampling (t = 0.2), which in fold 1 repeats the 140 abscess images (about 2.8 times) and the 92 lesion-free images (about 3.5 times; rule 7 of DEC-198, more draws of lesion-free images). Seed 0.
3. **Machine.** One RunPod Secure Cloud L40S of 48 GB, micro-batch 32, no accumulation.
4. **Checks before the run counts as started.** The store check and the public-file check pass on the pod (runbook `deploy/runpod/README.md`), and the SHA-256 in the run folder's `sample_file.json` equals the one above; on a mismatch the run is stopped. The run is also stopped if the log says that the split `normal_abnormal` (BUS-UCLM) was not evaluated. Out of GPU memory: nothing is changed and the question goes to the user.

### Evaluation during the run, and the test looks

Every epoch is scored on both validation splits and on test, the training split (unaugmented) every 5 epochs (rule 9 of DEC-188, evaluation during a run; the per-epoch test scoring was added at the user's request on 2026-12-10).

- **The per-epoch test scores are watched only.** They choose no checkpoint, threshold, recipe value or number of epochs, and the best test epoch is not reported as the result.
- **Two checkpoints are chosen,** each on its own validation split (rule 1 of DEC-198, two checkpoint pools). *Malignancy pool:* among the epochs whose BUSI_WHU mean Dice is within 0.02 of the run's best, the one with the highest BUSI_WHU AUC (rule 13 of DEC-186, checkpoint selection). *Abnormal pool:* the epoch with the highest AUC of the lesion-present score on the unmarked BUS-UCLM images; the next two epochs are kept and reported, and choose nothing.

Table 2. List of test looks of this record (rule 14 of DEC-186, test looks). A later change of recipe is named as made after these looks.

| Look | Test split | Date | Recipe | What is scored |
|---|---|---|---|---|
| 1 | BUS-BRA | 2026-12-11 | `261211_e9_breast_dinov3_unet.fold1_s0` | every epoch of the run (20 scorings), watched; the result is the chosen checkpoint of each pool, with the last epoch next to it. Seen by accident during the run: the test loss and per-class scores of epoch 1. Opened for this record after the validation part was committed: epochs 11 and 20 only |
| 2 | BCMID | not scored yet | the same run | once, after training, with the chosen checkpoint of each pool (point 6 of DEC-199, scored after training only) |

### Reading order

Rule 7 of DEC-188 (order) lets round 2 start only after the validation result of this run was read. The validation part is therefore written and committed first, from the validation and training files of the run only; the test files are opened after that commit. The user may see per-epoch test values earlier, live; that is look 1 of Table 2.

1. **Run integrity:** sample file SHA-256, 20 epochs done, finite loss.
2. **Curves:** validation mean Dice, AUC and loss per epoch; the training split at epochs 5, 10, 15 and 20 beside them; the chosen epoch.
3. **Validation at the chosen checkpoint** (optimistic, because validation chose it): AUC; mean and median Dice and share below 0.5, per source class; images marked "no lesion predicted"; AUC of the lesion's share of the image alone.
4. **Thresholds, fitted on validation only:** operating point (sensitivity at least 0.95), the human reader's sensitivity (93.2%), the two zone thresholds (rules 5 and 7 of DEC-186), and the detection threshold (rule 16 of DEC-186, finding the lesion).
5. **Second validation split (BUS-UCLM), for the abnormal pool:** the chosen epoch and the two next; AUC of the lesion-present score; specificity at sensitivities of 0.90, 0.95 and 0.98 (rule 4 of DEC-198, scored at every epoch), and at the detection threshold; on the unmarked images, then on all 633. Intervals over patient codes. No pass level is set; the user chooses it after seeing these values.
6. **The proposed signs of Table 4** are checked and written down. Then the test split.

### Reported held-out numbers (BUS-BRA and BCMID; one seed, no verdict)

Malignancy pool's chosen checkpoint, unless an item says otherwise.

1. **Malignancy score:** AUC with its 95% confidence interval; the paired difference to the human reader's AUC on the same images.
2. **Operating point:** sensitivity and specificity at the threshold of 0.95 validation sensitivity, and at the one of 93.2%; marked "fitted on test, for diagnosis only", the specificity at a test sensitivity of 0.95 (rule 5 of DEC-186, the operating point). The 93.2% is the human reader's published sensitivity on BUS-BRA: it only sets this operating point and chooses no recipe value. The specificity difference to the reader's 77.6% is a paired bootstrap over cases. The three score zones (rule 7 of DEC-186).
3. **Outline:** Dice per image for benign and for malignant: mean, median, share below 0.5 (rule 10 of DEC-186, the outline score).
4. **Finding the lesion** (rule 16 of DEC-186), from the abnormal pool's chosen checkpoint with the malignancy pool's next to it (rule 5 of DEC-198): the share of lesion images called abnormal, for all and per source class; the same with a reference lesion also found; the share of reference lesions found, false alarms per image, mean Dice of images with a found lesion. No specificity: BUS-BRA has no normal image.
5. **Reported apart** (rule 12 of DEC-186), where BUS-BRA gives what the line needs: images marked "no lesion predicted" and the two AUC variants for them, the share of images with any predicted abscess pixel, the AUC of the lesion's share alone and its rank correlation with the score, the cuts by the human reader's category.
6. **Per test fold:** AUC on each of the five test folds that BUS-BRA ships, next to the reader (rule 3 of [DEC-176](../decisions/DEC-176-epic9-benchmark.md), epic 9 benchmark).
7. **The last epoch** next to the chosen checkpoint (rule 13 of DEC-186, checkpoint selection).
8. **Both checkpoints together,** as information: the share of malignant BUS-BRA images that the abnormal pool's checkpoint does not call abnormal (rule 6 of DEC-198).
9. **BCMID** (points 4 and 5 of DEC-199; 114 normal, 638 benign and 280 malignant images of 326 patients): specificity on normal images first, then sensitivity and specificity per patient, also by number of images; no bar, and no part of the benign-against-malignant claim.

**95% confidence intervals:** percentile bootstrap over cases of BUS-BRA, 2,000 replicates, seed 0 (rule 9 of DEC-186, intervals); for BUS-UCLM and BCMID over their patients.

### Lines they stand next to

Table 3. Reference lines, copied from the records named; none was made on the same task by the same method as ours. The human reader's line is on the same images, with a different input (one reading per case, from more than one image, as an ordinal category).

| Line | Value | Source |
|---|---|---|
| Human reader on BUS-BRA (BI-RADS category against biopsy; n = 1,875 images, 1,064 cases) | AUC 0.889 (95% confidence interval 0.871 to 0.907) | [reader line record](../datasets/public/breast_e9_busbra_reader_line.md) |
| The same reader at "category 4 or higher" | sensitivity 93.2% (case bootstrap 90.3 to 95.9), specificity 77.6% (74.5 to 80.7) | the same record, Tables 2 and 3 |
| Published models on breast sets not seen in training | mean AUC 0.719 (0.513 to 0.905 over pairs of sets); each trained on one set, none reported on BUS-BRA as the unseen set | fact K7 (literature for the bar) of [DIS-107](../discussions/DIS-107-epic9-metrics-model-optimisation-proposals.md), epic 9 proposals; DOI 10.3390/diagnostics16101537 |
| Published outlines on sets not seen in training | Dice 0.56 to 0.79 | fact K9 (outline in the literature) of DIS-107; arXiv 2511.15968 |
| This project's labeler against the public mask, on 261023 (533 images) | Dice below 0.5: 5.6% of benign, 20.3% of malignant images | [outline agreement record](../datasets/261023/breast_e9_outline_agreement.md) |

### What would count against the recipe (proposals, not accepted)

**Proposed by this record, binding nothing until the user accepts them.** DEC-188 (epic 9 optimisation) fixes gates for after rounds 2 and 3 (its rule 8) and none for round 1. All signs are read on validation and training values; no test value is used. 0.56 and 0.719 are the published values of Table 3, used here as a floor; the other numbers are our judgement.

Table 4. Proposed signs against the recipe.

| Sign on validation | Reading | Proposed action |
|---|---|---|
| 1. At the chosen checkpoint, mean Dice below 0.56 or AUC below 0.719 | the recipe does not train well enough | round 2 does not start; the user decides |
| 2. The chosen epoch is 6 or earlier (the encoder warm-up ends in epoch 6) | the encoder's training does not help | reported; round 2 may start |
| 3. Mean Dice at epoch 20 more than 0.05 below the run's best, while the training split's still rises | too long, overfitting | reported; round 2 may start |
| 4. The best validation mean Dice is at epoch 19 or 20 | too short | reported; round 2 may start |
| 5. The malignancy score's AUC is at most 0.02 above the AUC of the lesion's share of the image | the score may be lesion size only | reported; round 2 may start |
| 6. More than 10% of the 927 images marked "no lesion predicted" | lesions missed | reported; round 2 may start |

## Results

Validation first, then the test. Nothing below this line was known when the plan above was written.

**Deviation from the reading order.** During the run, a progress check of the session printed the test loss and per-class test scores of epoch 1, before the validation part was written. No choice was made from them.

### Validation part

Written on 2026-12-11 from the validation and training files only; the lesion-present score and the predicted regions are those of the rescored records (DEC-206, abscess ignored in the scores). Exploratory, one seed. Validation chose the checkpoints, so every value at a chosen epoch is optimistic.

**Method.** Values are recomputed from the per-image records with the functions of `src/sonoai/evaluation/epic9_report.py` (the epic 9 report). That report has no path without test records, so its validation functions were called one by one. All intervals are 95% confidence intervals by percentile bootstrap over patients (2,000 replicates, seed 0): 816 patients of BUSI_WHU, 37 patient codes of BUS-UCLM (36 on its unmarked images). Patient codes and measurement marks come from version 3 of the epic 9 sample table, read only, by the report's own join; no replicate was left out. With 36 or 37 codes the BUS-UCLM intervals are rough. A threshold from validation is kept fixed in every replicate, while the specificity at a sensitivity fits its threshold again.

#### Run integrity and curves

1. **Integrity:** the SHA-256 in the run folder equals that of version 3 of the sample file; 20 of 20 epochs (3,480 steps); all logged loss values that are not test values are finite; BUS-UCLM was scored at every epoch. The run folder names no code commit (the field is empty), so the commit in the header cannot be confirmed from it.
2. **Outline:** BUSI_WHU mean Dice rose from 0.703 to 0.862 at epoch 8, then stayed between 0.835 and 0.864.
3. **Class:** BUSI_WHU AUC reached 0.719 at epoch 2, then moved between 0.698 and 0.785 without a trend, while the training split's AUC rose from 0.903 (epoch 5) to 0.998 (epoch 20). BUSI_WHU loss was lowest at epoch 8.
4. **Chosen epochs:** malignancy pool epoch 11, the highest AUC of the 11 epochs with a mean Dice of at least 0.844 (best 0.864 minus 0.02). Epoch 9 has a higher AUC (0.785) but a Dice of 0.835, outside the margin. Abnormal pool, chosen again from the 8 kept epochs: epoch 9, then 7 and 12, as before.

Table 5. Validation and training values per epoch. "Lesion-present AUC": lesion against normal images on the 515 unmarked BUS-UCLM images, rescored under DEC-206 (abscess ignored in the scores), for the kept epochs only. Training split: unaugmented, every 5 epochs. "Training loss" is the mean of the logged step losses, with augmentation. M = chosen by the malignancy pool; A = chosen by the abnormal pool.

| Epoch | BUSI_WHU mean Dice (n = 927) | BUSI_WHU AUC (n = 927) | BUSI_WHU loss | BUS-UCLM lesion-present AUC (n = 515) | Training loss | Training split mean Dice (n = 5,367) | Training split AUC (n = 4,002) |
|---|---|---|---|---|---|---|---|
| 1 | 0.703 | 0.617 | 0.404 | not rescored | 0.479 | | |
| 2 | 0.764 | 0.719 | 0.358 | not rescored | 0.435 | | |
| 3 | 0.762 | 0.698 | 0.371 | not rescored | 0.426 | | |
| 4 | 0.807 | 0.735 | 0.340 | not rescored | 0.410 | | |
| 5 | 0.798 | 0.734 | 0.348 | not rescored | 0.395 | 0.741 | 0.903 |
| 6 | 0.830 | 0.732 | 0.331 | not rescored | 0.384 | | |
| 7 | 0.830 | 0.740 | 0.338 | 0.925 | 0.373 | | |
| 8 | 0.862 | 0.742 | 0.327 | 0.896 | 0.367 | | |
| 9 (A) | 0.835 | 0.785 | 0.337 | 0.944 | 0.361 | | |
| 10 | 0.848 | 0.743 | 0.351 | not rescored | 0.353 | 0.834 | 0.985 |
| 11 (M) | 0.861 | 0.769 | 0.331 | 0.913 | 0.348 | | |
| 12 | 0.858 | 0.721 | 0.345 | 0.923 | 0.343 | | |
| 13 | 0.864 | 0.712 | 0.358 | 0.920 | 0.339 | | |
| 14 | 0.841 | 0.722 | 0.359 | not rescored | 0.335 | | |
| 15 | 0.857 | 0.730 | 0.355 | not rescored | 0.333 | 0.881 | 0.998 |
| 16 | 0.859 | 0.757 | 0.349 | not rescored | 0.328 | | |
| 17 | 0.859 | 0.744 | 0.354 | not rescored | 0.329 | | |
| 18 | 0.861 | 0.742 | 0.349 | 0.917 | 0.327 | | |
| 19 | 0.861 | 0.736 | 0.355 | not rescored | 0.326 | | |
| 20 | 0.862 | 0.736 | 0.353 | 0.916 | 0.324 | 0.892 | 0.998 |

#### Malignancy pool: BUSI_WHU at epoch 11

Table 6. Malignancy score and outline on BUSI_WHU at epoch 11, with the 95% confidence interval (bootstrap over patients). Positives: malignant images.

| Measure | All (n = 927) | Benign (n = 560) | Malignant (n = 367) |
|---|---|---|---|
| AUC, malignancy score | 0.769 (0.729 to 0.808) | | |
| AUC, lesion's share of the image alone | 0.741 (0.703 to 0.777) | | |
| Difference of the two AUC (paired) | 0.029 (-0.021 to 0.079) | | |
| Rank correlation of score and share | 0.284 (0.228 to 0.342) | | |
| Mean Dice | 0.861 (0.853 to 0.868) | 0.862 (0.853 to 0.870) | 0.858 (0.844 to 0.872) |
| Median Dice | 0.887 (0.882 to 0.892) | 0.886 (0.879 to 0.891) | 0.889 (0.882 to 0.896) |
| Images with Dice below 0.5 | 14, 1.5% (0.7 to 2.4) | 5, 0.9% (0.2 to 1.8) | 9, 2.5% (0.9 to 4.3) |
| Images marked "no lesion predicted" | 3, 0.3% (0.0 to 0.8) | 3, 0.5% (0.0 to 1.2) | 0 |

#### Thresholds fitted on validation

Fitted on BUSI_WHU only, fixed before the test split is opened. They are stored in units of 1e-9, so nine decimals are exact.

Table 7. Thresholds of the malignancy score (epoch 11). An image is called malignant at or above the threshold. Sensitivity and specificity are on the images the threshold was fitted on (367 malignant, 560 benign), so each fitted one is given by construction.

| Threshold | Rule | Value | Sensitivity | Specificity |
|---|---|---|---|---|
| Operating point | sensitivity at least 0.95 | 0.016701562 | 95.1% (92.2 to 97.5) | 19.8% (16.5 to 23.1) |
| Human reader's sensitivity | sensitivity at least 0.932 | 0.022321172 | 93.5% (90.1 to 96.4) | 25.7% (22.2 to 29.4) |
| Lower zone | sensitivity at least 0.98 | 0.009085108 | 98.1% (96.4 to 99.5) | 5.7% (3.9 to 7.8) |
| Upper zone | specificity at least 0.95 | 0.973678243 | 34.3% (28.4 to 40.7) | 95.0% (93.1 to 96.8) |

The zones hold 39 images (low; 17.9% malignant, 5.3 to 32.4), 734 (uncertain, 79.2% of all; 31.9% malignant, 26.5 to 37.1) and 154 (high; 81.8% malignant, 75.3 to 87.7).

Table 8. Detection thresholds of the lesion-present score: the highest value at or above which at least 95% of the 927 BUSI_WHU lesion images lie (95.04% at each). Each checkpoint has its own.

| Checkpoint | Epoch | Detection threshold |
|---|---|---|
| Abnormal pool, chosen | 9 | 0.938761530 |
| Abnormal pool, second | 7 | 0.914981037 |
| Abnormal pool, third | 12 | 0.960115480 |
| Malignancy pool, chosen | 11 | 0.968469858 |

#### Abnormal pool: BUS-UCLM

Table 9. Lesion-present score on BUS-UCLM, with the 95% confidence interval (bootstrap over patient codes). "Unmarked": 114 lesion and 401 normal images; "all": 223 lesion and 410 normal. The specificity at a sensitivity is fitted on the same images, so it measures the ranking, not a threshold in use. At the detection threshold of Table 8: "detection rate" = lesion images called abnormal; "specificity" = normal images not called abnormal.

| Measure | Images | Epoch 9 (chosen) | Epoch 7 | Epoch 12 | Epoch 11 (malignancy pool) |
|---|---|---|---|---|---|
| AUC, lesion against normal | unmarked | 0.944 (0.918 to 0.966) | 0.925 (0.888 to 0.957) | 0.923 (0.885 to 0.953) | 0.913 (0.872 to 0.949) |
| Specificity at sensitivity 0.90 | unmarked | 80.8% (67.0 to 92.1) | 79.3% (65.3 to 89.9) | 80.8% (59.0 to 88.3) | 77.8% (61.4 to 87.6) |
| Specificity at sensitivity 0.95 | unmarked | 67.8% (54.6 to 82.7) | 67.1% (26.7 to 81.5) | 58.1% (18.9 to 81.3) | 61.8% (11.2 to 79.0) |
| Specificity at sensitivity 0.98 | unmarked | 58.4% (48.3 to 76.7) | 31.4% (1.6 to 72.8) | 22.4% (12.2 to 68.9) | 13.7% (2.7 to 64.8) |
| Specificity at the detection threshold | unmarked | 93.3% (90.9 to 95.4) | 90.8% (87.5 to 93.3) | 91.0% (87.8 to 93.8) | 90.0% (87.2 to 92.5) |
| Detection rate at the detection threshold | unmarked | 81.6% (73.7 to 89.9) | 78.9% (70.1 to 88.4) | 80.7% (72.6 to 88.4) | 79.8% (70.6 to 88.1) |
| ... benign | unmarked | 81.0% (71.7 to 91.8) | 77.2% (66.7 to 90.0) | 81.0% (69.8 to 90.9) | 81.0% (69.3 to 91.2) |
| ... malignant | unmarked | 82.9% (66.7 to 96.0) | 82.9% (68.5 to 96.6) | 80.0% (68.8 to 92.9) | 77.1% (60.0 to 92.3) |
| AUC, lesion against normal | all | 0.956 (0.940 to 0.970) | 0.940 (0.918 to 0.958) | 0.937 (0.912 to 0.956) | 0.933 (0.904 to 0.953) |
| Specificity at sensitivity 0.90 | all | 85.1% (79.0 to 94.2) | 82.9% (76.9 to 89.7) | 82.9% (72.7 to 89.8) | 82.7% (72.2 to 88.9) |
| Specificity at sensitivity 0.95 | all | 79.5% (65.1 to 83.7) | 75.6% (51.2 to 83.6) | 72.7% (56.2 to 82.2) | 66.1% (58.8 to 80.6) |
| Specificity at sensitivity 0.98 | all | 63.7% (51.0 to 79.6) | 49.5% (15.1 to 72.8) | 56.6% (16.2 to 72.5) | 58.0% (7.2 to 67.3) |
| Specificity at the detection threshold | all | 92.9% (90.7 to 94.9) | 90.5% (87.3 to 92.9) | 90.7% (87.5 to 93.5) | 89.5% (86.7 to 92.0) |
| Detection rate at the detection threshold | all | 86.1% (80.2 to 91.4) | 83.4% (78.0 to 88.7) | 83.9% (77.7 to 89.4) | 83.0% (76.1 to 88.9) |
| ... benign | all | 85.6% (79.3 to 92.0) | 83.0% (76.1 to 89.7) | 85.0% (77.3 to 91.1) | 85.0% (76.6 to 91.1) |
| ... malignant | all | 87.1% (73.2 to 96.8) | 84.3% (75.3 to 93.9) | 81.4% (70.5 to 92.3) | 78.6% (65.2 to 89.3) |

- **Unmarked images at the detection threshold, epoch 9:** 374 of 401 normal images were not called abnormal, and 93 of 114 lesion images were (64 of 79 benign, 29 of 35 malignant).
- **The detection threshold did not carry over:** fitted for 95.0% of the lesion images on BUSI_WHU, it called 86.1% of those of BUS-UCLM abnormal at epoch 9, and 81.6% of the unmarked ones.

Table 10. Finding each lesion (rule 16 of DEC-186, finding the lesion), with the 95% confidence interval (bootstrap over patients). A reference lesion is found when a predicted region overlaps it with an intersection over union of at least 0.1. False alarms: predicted regions that match no reference lesion.

| Images | Measure | Epoch 9 (abnormal pool) | Epoch 11 (malignancy pool) |
|---|---|---|---|
| BUSI_WHU (n = 927) | Reference lesions found | 919 of 981, 93.7% (92.2 to 95.1) | 929 of 981, 94.7% (93.2 to 96.1) |
| BUSI_WHU (n = 927) | False alarms per image | 0.074 (0.051 to 0.101) | 0.040 (0.026 to 0.055) |
| BUSI_WHU, images with a found lesion | Mean Dice | 0.852 (0.844 to 0.859), n = 908 | 0.866 (0.860 to 0.872), n = 921 |
| BUS-UCLM lesion images (n = 223) | Reference lesions found | 215 of 239, 90.0% (86.4 to 93.3) | 219 of 239, 91.6% (87.2 to 95.3) |
| BUS-UCLM lesion images (n = 223) | False alarms per image | 0.076 (0.033 to 0.134) | 0.184 (0.098 to 0.292) |
| BUS-UCLM normal images (n = 410) | False alarms per image | 0.256 (0.199 to 0.325) | 0.766 (0.669 to 0.870) |
| BUS-UCLM normal images (n = 410) | Images with no false alarm | 335, 81.7% (77.9 to 85.1) | 214, 52.2% (46.9 to 57.0) |

#### The lesion-present score was corrected (DEC-206)

The first validation reading found the old definition faulty: it counted every class but background, and the model predicts abscess on most of the image (a median of 73.7% of the pixels on BUSI_WHU at epoch 11). [DEC-206](../decisions/DEC-206-epic9-abscess-ignored-in-scores.md) (abscess ignored in the scores, accepted on 2026-12-11) counts benign and malignant lesion only and reports no abscess result. The change and the new choice of checkpoint were made on validation, before any test value of the chosen checkpoints was opened. Only the 8 kept epochs (7, 8, 9, 11, 12, 13, 18 and 20) could be rescored, so the abnormal pool chose among these and not among all 20. The malignancy score, the outline and the malignancy pool's choice did not change (BUSI_WHU AUC and mean Dice reproduced exactly).

#### The six signs of Table 4

Table 11. The proposed signs against the recipe (proposals, not accepted), checked at epoch 11. None uses the lesion-present score, so DEC-206 (abscess ignored in the scores) leaves them unchanged: none was seen.

| Sign | Value | Seen? |
|---|---|---|
| 1. Mean Dice below 0.56 or AUC below 0.719 | Dice 0.861, AUC 0.769 | no |
| 2. Chosen epoch 6 or earlier | epoch 11 (abnormal pool: 9) | no |
| 3. Dice at epoch 20 more than 0.05 below the best, training split still rising | 0.002 below (0.862 against 0.864); training split rising (0.881 at epoch 15, 0.892 at 20) | no |
| 4. Best mean Dice at epoch 19 or 20 | epoch 13 | no |
| 5. AUC of the score at most 0.02 above that of the lesion's share | 0.029 above (-0.021 to 0.079) | no, but the interval holds 0.02 and 0 |
| 6. More than 10% of images marked "no lesion predicted" | 3 of 927, 0.3% | no |

### Test part (BUS-BRA; BCMID not scored)

Written on 2026-12-11, after the validation part was committed. **One seed, no verdict; exploratory.** Nothing was chosen from these values.

**Method.** The lines of the epic 9 report, from the run's records of BUS-BRA at epoch 11 (malignancy pool) and epoch 20 (last epoch); each epoch uses thresholds fitted on its own BUSI_WHU records. All intervals are 95% confidence intervals by percentile bootstrap over the 1,064 cases (2,000 replicates, seed 0). Differences to the human reader are paired: same images, same draws. The reader's categories and the five shipped folds come from the set's own tables, read only. The reader's interval here differs slightly from Table 3, which used other draws.

Table 12. BUS-BRA (n = 1,875 images: 1,268 benign, 607 malignant). The human reader's call is "category 4 or higher". "At least 0.85", "0.90" and "0.75" are the reference levels of DEC-186 (epic 9 metrics).

| Measure | Epoch 11 (chosen) | Epoch 20 (last) | Human reader | Reference level |
|---|---|---|---|---|
| AUC | 0.857 (0.836 to 0.878) | 0.859 (0.837 to 0.878) | 0.889 (0.870 to 0.906) | 0.85 |
| AUC difference to the reader | -0.032 (-0.055 to -0.007) | -0.031 (-0.055 to -0.007) | | |
| **Threshold of 0.95 validation sensitivity** | | | | |
| Sensitivity | 91.6% (89.0 to 93.9) | 90.0% (87.1 to 92.6) | 93.2% (90.3 to 95.9) | 90% |
| Specificity | 51.1% (47.8 to 54.2) | 56.2% (53.0 to 59.2) | 77.6% (74.5 to 80.6) | |
| Specificity difference to the reader, percentage points | -26.5 (-30.4 to -22.6) | -21.5 (-25.5 to -17.7) | | |
| **Threshold of 0.932 validation sensitivity** | | | | |
| Sensitivity | 90.1% (87.4 to 92.7) | 89.6% (86.8 to 92.3) | 93.2% (90.3 to 95.9) | |
| Specificity | 58.7% (55.5 to 61.6) | 59.4% (56.3 to 62.3) | 77.6% (74.5 to 80.6) | |
| Specificity difference to the reader, percentage points | -18.9 (-22.8 to -15.3) | -18.2 (-22.1 to -14.4) | | |
| **Fitted on test, for diagnosis only** | | | | |
| Specificity at a test sensitivity of 0.95 | 42.4% | 44.9% | | |
| **Outline** | | | | |
| Mean Dice, all | 0.846 (0.837 to 0.854) | 0.849 (0.840 to 0.857) | | 0.75 |
| Mean Dice, benign | 0.851 (0.841 to 0.861) | 0.856 (0.846 to 0.865) | | |
| Mean Dice, malignant | 0.834 (0.817 to 0.850) | 0.834 (0.816 to 0.851) | | |
| Median Dice, benign | 0.894 (0.889 to 0.899) | 0.900 (0.895 to 0.904) | | |
| Median Dice, malignant | 0.892 (0.885 to 0.901) | 0.898 (0.892 to 0.904) | | |
| Dice below 0.5, benign | 3.7% (2.6 to 5.0) | 3.5% (2.4 to 4.7) | | |
| Dice below 0.5, malignant | 5.1% (3.1 to 7.2) | 5.6% (3.5 to 7.8) | | |

Table 13. The three score zones on BUS-BRA (rule 7 of DEC-186, score zones). Malignant share of all images: 32.4%.

| Zone | Epoch 11: share of images | Epoch 11: malignant in the zone | Epoch 20: share of images | Epoch 20: malignant in the zone |
|---|---|---|---|---|
| Low | 16.7% (14.7 to 18.5), n = 313 | 5.1% (2.4 to 8.1) | 19.6% (17.6 to 21.6), n = 368 | 3.3% (1.4 to 5.5) |
| Uncertain | 79.7% (77.7 to 81.8), n = 1,495 | 35.1% (32.1 to 38.3) | 77.8% (75.7 to 79.9), n = 1,458 | 37.7% (34.4 to 40.9) |
| High | 3.6% (2.7 to 4.6), n = 67 | 98.5% (95.1 to 100.0) | 2.6% (1.9 to 3.4), n = 49 | 93.9% (85.7 to 100.0) |

Table 14. Lines reported apart (rule 12 of DEC-186). No abscess line (point 3 of DEC-206, no abscess result). Every BUS-BRA image has one reference outline, so there is no cut by number of outlines.

| Line | Epoch 11 | Epoch 20 |
|---|---|---|
| Images marked "no lesion predicted" (benign + malignant) | 10 (5 + 5) | 5 (2 + 3) |
| AUC with the score of these images set to 0 | 0.852 (0.831 to 0.873) | 0.855 (0.832 to 0.876) |
| AUC on the images whose predicted lesion overlaps the mask | 0.859 (0.837 to 0.880), n = 1,855 | 0.860 (0.838 to 0.880), n = 1,857 |
| AUC of the lesion's share of the image alone | 0.662 (0.629 to 0.695) | 0.659 (0.626 to 0.693) |
| AUC of the score minus that of the share (paired) | 0.195 (0.159 to 0.232) | 0.200 (0.162 to 0.236) |
| Rank correlation of score and share | 0.183 (0.132 to 0.235) | 0.208 (0.159 to 0.260) |
| AUC inside the reader's category 4 (n = 693) | 0.763 (0.724 to 0.803) | 0.779 (0.738 to 0.819) |

Table 15. AUC on each of the five test folds that BUS-BRA ships. The folds only cut the test split; nothing was trained on them.

| Fold | Images (cases) | Epoch 11 | Epoch 20 | Human reader | Epoch 11 minus reader (paired) |
|---|---|---|---|---|---|
| 1 | 376 (212) | 0.876 (0.832 to 0.916) | 0.893 (0.856 to 0.927) | 0.909 (0.876 to 0.939) | -0.034 (-0.080 to 0.013) |
| 2 | 385 (213) | 0.860 (0.808 to 0.905) | 0.851 (0.798 to 0.899) | 0.922 (0.892 to 0.950) | -0.062 (-0.111 to -0.016) |
| 3 | 366 (213) | 0.853 (0.790 to 0.908) | 0.861 (0.805 to 0.909) | 0.858 (0.805 to 0.905) | -0.005 (-0.071 to 0.056) |
| 4 | 365 (214) | 0.832 (0.782 to 0.879) | 0.806 (0.752 to 0.860) | 0.885 (0.846 to 0.922) | -0.054 (-0.104 to -0.004) |
| 5 | 383 (212) | 0.864 (0.819 to 0.904) | 0.879 (0.837 to 0.916) | 0.871 (0.819 to 0.916) | -0.007 (-0.062 to 0.048) |

**Not done:**

- **Finding the lesion and both checkpoints together** (items 4 and 8 of the reported held-out numbers): needs a test rescore, not done. The run's test records hold the old lesion-present score.
- **BCMID** (item 9): not scored.

## Analysis

One seed, no verdict.

1. **The outline carries over to BUS-BRA; the class is below the human reader.** Mean Dice is 0.846. The AUC is 0.032 below the reader's (0.007 to 0.055), with the reader seeing more than one image per case. At the validation threshold for 0.95 sensitivity the model keeps 91.6% sensitivity and spares 51.1% of the benign images, against the reader's 77.6%.
2. **On validation, finding the lesion works better on normal images from the abnormal pool's checkpoint** (81.7% without a false alarm, against 52.2% for the malignancy pool's), at the same share of lesions found. Why the abscess class fills the background is read from the target rule in `src/sonoai/tasks/seg_breast.py` (an unknown abscess state allows background or abscess outside the outline), not tested.
3. **BUSI_WHU is a poor guide to BUS-BRA.** The AUC is 0.769 on validation and 0.857 on test, and the score beats the lesion's share alone by 0.195 on test against 0.029 (interval holds 0) on validation. Why is not tested; the class reference of BUSI_WHU is not stated. With a training AUC of 0.998, the training sets are learned almost fully.
4. **The thresholds lose sensitivity:** 95.1% on validation became 91.6% on test, and 93.5% became 90.1%. The zones leave 79.7% of BUS-BRA images "uncertain".
5. **The last epoch is close to the chosen one** (AUC 0.859 against 0.857), so the choice of checkpoint mattered little here.

## Limitations

Known before the run:

- **One seed, one test split.** No spread between seeds is known; BUS-BRA is one public set with its own case mix.
- **The first validation split and the BUS-BRA test split have no normal and no abscess image.** Specificity of finding a lesion comes only from BUS-UCLM, which also chooses the abnormal pool's checkpoint (so it is optimistic), and from BCMID; the abscess class cannot be scored; 140 abscess images, 108 of them from one datasource group, only train.
- **Thresholds are fitted on BUSI_WHU, whose class reference is not stated**, and whose malignant share (39.6%) differs from BUS-BRA's (32.4%). Thresholds fitted on validation did not hold on test in epic 3 (spot liver diseases; fact K12 of DIS-107, what the four epic 3 runs taught).
- **Validation chooses the checkpoint**, so validation values are optimistic.
- **The abnormal pool's choice is noisy:** 515 unmarked images from at most 37 patient codes, so epochs that are close are ranked partly by chance (DEC-198, consequences).
- **BCMID's malignant label follows the BI-RADS category,** with no biopsy result stated (point 2 of DEC-199).
- **The unit of the BUS-BRA interval is the case** (1,064 cases, 811 with two images); whether one case is exactly one person rests on the set's authors. The human reader's printed sensitivity and specificity intervals elsewhere are per image; Table 3 gives the case-based ones.
- **The human reader is no ceiling:** one reading per case, from more than one image, on cases that all went to biopsy.
- **Test values are visible during training.** They choose nothing, but whoever watched them is no longer blind to BUS-BRA; Table 2 lists it.
- **A BUS-BRA image in the web data behind the pretrained DINOv3 weights** cannot be ruled out (not checked).

Known after the run:

- **The score was changed after the run** (DEC-206, abscess ignored in the scores), on validation and for the 8 kept epochs only; the test lines that use it are missing.
- **The test split was seen at epoch 1 by accident** (Table 2); no choice was made from it.
- **Every value on normal images rests on 37 patient codes** of one public set (BUS-UCLM).

## Conclusion and next steps

First held-out numbers on BUS-BRA: AUC 0.857 (0.836 to 0.878), mean Dice 0.846, one seed and no verdict. Next: the test rescore for finding the lesion, and BCMID. Round 2 (the other six folds at seed 0) starts only after the validation part was read (rule 7 of DEC-188, order).

## Reporting checklist

To be completed with the results (CLAIM 2024, docs/writing.md).

- [x] Data: datasources, inclusion and exclusion, counts per class per split (Table 1)
- [x] Split by whole datasource groups; no overlap. The test split is scored every epoch, watched only (Table 2)
- [x] Reference standard: biopsy (BUS-BRA); not stated (BUSI_WHU, BUS-UCLM); BI-RADS category (BCMID)
- [x] Model and training: config, preprocessing, augmentation, seed
- [x] Metrics with 95% confidence interval (method named) next to the human and published lines
- [x] Operating point: threshold fitted on validation
- [x] Subgroups: source class; the five shipped test folds; the reader's category
- [x] Limitations; exploratory, one seed, no verdict
