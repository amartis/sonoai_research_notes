---
id: EXP-013
title: Epic 9 round 1 - one run of fold 1 at seed 0 (DINOv3 ConvNeXt-B with U-Net decoder), validation on BUSI_WHU read first, then the first held-out result on BUS-BRA, one seed and no verdict
status: planned
created: 2026-12-10
from: [DEC-188]
related: [DEC-168, DEC-171, DEC-175, DEC-176, DEC-186, DEC-187, DEC-198, DEC-199, DIS-107, DIS-113]
---
# EXP-013: Epic 9 round 1 - fold 1 at seed 0, the first held-out result on BUS-BRA

Board task: [TASK-491 (epic 9 round 1: this record, then one RunPod run of fold 1 at seed 0)](../../backlog/tasks/task-491%20-%20Epic-9-round-1-experiment-record-before-the-run-then-one-RunPod-run-of-fold-1-at-seed-0-results-fetched-and-recorded-DEC-188-rule-6.md).

**Run finished on 2026-12-11; results not written yet.** Rewritten on 2026-12-11 for [DEC-198](../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; accepted): two checkpoint pools, the public set BUS-UCLM as second validation split, lesion-free training images drawn more often. The recipe is merged ([TASK-501](../../backlog/tasks/task-501%20-%20Epic-9-recipe-v2-two-pools-lesion-free-sampling-DEC-198.md), epic 9 recipe with two pools) and the user approved the cost (up to 4.50 US dollars).

- Date: first written 2026-12-10, rewritten 2026-12-11 for DEC-198, both before any run started (the research_notes commits are the proof); run: 2026-12-11, 20 epochs
- Code commit: `8fbf6e34`
- Config: recipe `261211_e9_breast_dinov3_unet.fold1_s0` in `configs/train/recipes/seg_breast_v1/261211_e9_breast_dinov3_unet.py`; plan `261211_runpod_l40s_fold1_s0.py` in `configs/train/plans/seg_breast_v1/261211_e9_breast_dinov3_unet/` (the user approved the L40S on 2026-12-11). The older recipe `261210_e9_breast_dinov3_unet` is not run
- Runs: `261211_e9_breast_dinov3_unet.fold1_s0/261211_runpod_l40s_fold1_s0/261211-073622`
- Data: dataset version 261023 (enc1, the encrypted style, on RunPod) and public images, epic 9 sample file of fold 1, version 3 (SHA-256 `4b6b8f6500bedd9498b640842d926e598f3e8d35fa5b35993ac91d305b4eed48`), split by whole datasource groups

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).
Aggregates only: no images, file names, sample numbers or identifiers; the sets named are public sets.

**Terms used.** *Epic 9* = breast ultrasound diagnosis: a lesion outline and a malignancy score ([DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), epic 9 mission). *BUS-BRA* = the public set that is the test split of fold 1; *BUSI_WHU* = the public set that is its validation split. *Datasource group* = datasources joined because they share images; the letters A to J are those of the [fold record](../datasets/261023/breast_e9_folds.md). *Source class* = benign, malignant or normal as the datasource states it, not a label of this project's labelers. *Malignancy score* = the malignant share of the benign plus malignant probability over the predicted lesion (rule 1 of [DEC-186](../decisions/DEC-186-epic9-metrics.md), epic 9 metrics). *Lesion-present score* = the mean of the 50 highest values of 1 minus the background probability (rule 16 of DEC-186, finding the lesion). *AUC* = area under the receiver operating characteristic curve, malignant images as positives. *Malignancy pool* and *abnormal pool* = the two ways a run chooses a checkpoint (rule 1 of DEC-198, two checkpoint pools); *chosen checkpoint* without a pool named = the malignancy pool's. *BUS-UCLM* = the public set that is the second validation split; its *unmarked images* are those whose label file states no measurement marks. *BCMID* = the public set scored after training for normal against abnormal ([DEC-199](../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md), BCMID as a second test). *Case* = the patient grouping of BUS-BRA.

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
| 1 | BUS-BRA | to be filled | `261211_e9_breast_dinov3_unet.fold1_s0` | every epoch of the run (20 scorings), watched; the result is the chosen checkpoint of each pool, with the last epoch next to it |
| 2 | BCMID | to be filled | the same run | once, after training, with the chosen checkpoint of each pool (point 6 of DEC-199, scored after training only) |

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

To be filled after the run, validation first. Nothing below this line was known when the plan above was written.

**Deviation from the reading order.** During the run, a progress check of the session printed the test loss and per-class test scores of epoch 1, before the validation part was written. No choice was made from them.

## Analysis

To be filled after the run.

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

## Conclusion and next steps

To be filled after the run. Round 2 (the other six folds at seed 0) starts only after the validation part was read (rule 7 of DEC-188, order).

## Reporting checklist

To be completed with the results (CLAIM 2024, docs/writing.md).

- [x] Data: datasources, inclusion and exclusion, counts per class per split (Table 1)
- [x] Split by whole datasource groups; no overlap. The test split is scored every epoch, watched only (Table 2)
- [x] Reference standard: biopsy (BUS-BRA); not stated (BUSI_WHU, BUS-UCLM); BI-RADS category (BCMID)
- [x] Model and training: config, preprocessing, augmentation, seed
- [ ] Metrics with 95% confidence interval (method named) next to the human and published lines
- [ ] Operating point: threshold fitted on validation
- [ ] Subgroups: source class; the five shipped test folds; the reader's category
- [x] Limitations; exploratory, one seed, no verdict
