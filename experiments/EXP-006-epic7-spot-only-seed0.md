---
id: EXP-006
title: Epic 7 spot-only model at seed 0 - validation results; on samples with unknown polyp and tumor state it marks most of the image as tumor
status: done
created: 2026-12-10
from: [DEC-158, DEC-155]
related: [EXP-007, EXP-008, DEC-191, DEC-114, DEC-149]
---
# EXP-006: Epic 7 spot-only model at seed 0 (validation)

Board task: [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (epic 7 first round on RunPod). Epic 7 is gallbladder diseases on dataset version 261023
([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission).

- Date: run 2026-12-10; this record 2026-12-10
- Code commit: `478a634cebd89c0433405158f1222d8b9b86b52c`, the commit shipped to the pod (the pod copy has no
  `.git`, so `meta.json` holds no commit)
- Config: `configs/train/recipes/seg_gbspot_v1/261209_e7_spot_dinov3_unet.py` and its plan `configs/train/plans/seg_gbspot_v1/261209_e7_spot_dinov3_unet/261209_runpod_l40s.py`
- Run: `dev02/261209_e7_spot_dinov3_unet/261209_runpod_l40s/261210-044137`
- Data: dataset version 261023 (enc1 on RunPod), epic 7 sample file (sha256 `d32850bd...a107`, the same in the
  three runs): train 10,772, validation 2,249, test 2,236 samples, split by whole datasource groups (37, 14 and 4
  groups); counts per class in [the epic 7 split record](../datasets/261023/gb_e7_split.md)

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).

**Terms used.** *Assessor checkpoint* and *drawer checkpoint* = the two checkpoints that [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint
selection in two groups) names on validation: the assessor by image-level AUC, the drawer by Dice. *AUC* =
image-level area under the ROC curve of the mean of the 50 highest class probabilities of the image. *Dice* = mean
Dice over the validation samples where the class is outlined. *Unknown* = the labels do not say whether the class
is present; such a sample is not scored for that class.

## Question / hypothesis

How well does the spot-only model (polyp, stone, tumor) score and outline on validation, and is the epic 7 bar in
reach? It is also the single model that the joint model of [EXP-008](EXP-008-epic7-joint-seed0-verdict.md) (epic 7 joint model) is compared with.
Exploratory: validation also chose the checkpoints.

## Setup

One RunPod Secure Cloud L40S 48 GB card (US-TX-3), 1.09 USD per hour. The user approved the round (up to 10 USD)
before it and started each run. Training took 1.37 h (4.1 min per epoch, evaluation included), about 1.5 USD.

Model ([DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), epic 7 model): DINOv3 ConvNeXt-B with the U-Net-style decoder, pretrained start, input 512 x 512,
resize mode stretch. Optimisation ([DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md), epic 7 optimisation, rules 1 to 5): AdamW (head learning rate 1e-3,
encoder 0.01 x head with layer factor 0.9, weight decay 1e-2, cosine, encoder frozen 1,000 steps then warmed up
over 1,000, clipping 1.0), batch 32, bf16, 20 epochs (6,720 steps), seed 0, augmentation `us_bright_v1`,
normalisation `percentile_v1`, repeat-factor sampling over polyp, stone, tumor and cholecystitis (t = 0.2). Task `seg_gbspot_v1`; loss `leaf_dice_ce` 0.5/0.5.

Checkpoints ([DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md), epic 7 metrics, rule 7): assessor **epoch 13** (`best.pt`), drawer **epoch 8**. Tumor has 14
outlined validation positives, under the 15 of DEC-114 rule 5 (thin criteria), so tumor had **no say** in
the choice; polyp and stone count half each. AUC values below are from epoch 13, Dice values from epoch 8.

## Results

Table 1. Spot-only model on validation (2,249 samples, 14 datasource groups; one seed). AUC, sensitivity and
specificity from the assessor (epoch 13), Dice from the drawer (epoch 8). The threshold is the highest with
validation sensitivity at least 0.80 (DEC-155 rule 3), so the sensitivity is met by construction. "Any spot class"
counts as negative only the 304 samples negative for all three classes (the training-time evaluation's rule).
No confidence intervals (see Limitations).

| Class | Positives / negatives / unknown | Groups with a positive | AUC | Sensitivity | Specificity | Dice on positives |
|---|---|---|---|---|---|---|
| polyp | 29 / 457 / 1,763 | 9 | 0.735 | 0.828 | 0.543 | 0.195 |
| stone | 87 / 2,110 / 52 | 5 | 0.928 | 0.805 | 0.926 | 0.486 |
| tumor | 14 / 481 / 1,754 | 5 | 0.785 | 0.857 | 0.617 | 0.363 |
| any spot class | 124 / 304 / 1,821 | 10 | 0.805 | 0.806 | 0.786 | not defined |

Group counts are those of the split record, where one more stone and one more tumor sample are positive without an
outline.

**The any spot class result depends on which negatives count.** DEC-155 rule 3 (bar) takes samples negative for
every *known* spot label. On validation these are 2,121 samples (the 304 and 1,817 more with a class unknown).
Table 2 gives both. Rule 3 also asks that the gallbladder is visible (348 samples); that flag is not in the run
folder, so this figure is not computed.

Table 2. Any spot class on validation, assessor (epoch 13), 124 positives, by the negatives that count.

| Negatives | n | AUC | Specificity at validation sensitivity 0.806 |
|---|---|---|---|
| negative for all three classes | 304 | 0.805 | 0.786 |
| negative for every known class (DEC-155 rule 3, without the gallbladder-visible condition) | 2,121 | 0.267 | 0.225 |

**The model marks tumor on samples whose polyp and tumor states are unknown.** On the 1,817 added negatives
(polyp unknown on 96.6%, tumor on 96.3%) it predicts one or more tumor pixels on 87.7%, and predicted spot
pixels cover a median of 69.6% of the input. On the 304 samples negative for all three the same figures are 11.5%
and 0.0%.

Table 3. Predicted class, % of pixels, spot-only model on validation at epoch 13, for the three largest groups of
pixels by allowed classes ([DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md), epic 7 task form, rule 1); pixels pooled over samples.

| Classes allowed on the pixel | Samples | Share of all pixels, % | Predicted background | polyp | stone | tumor |
|---|---|---|---|---|---|---|
| background, polyp or tumor (both unknown) | 1,724 | 76.7 | 39.0 | 0.0 | 0.0 | 61.0 |
| background only | 423 | 18.8 | 97.4 | 0.0 | 0.0 | 2.6 |
| background or stone (stone unknown) | 37 | 1.6 | 97.1 | 0.1 | 0.0 | 2.8 |

Table 4. Validation and train per epoch, spot-only model (validation / train; train was scored at epochs 5, 10, 15
and 20 only). Train positives: polyp 185, stone 109, tumor 103.

| Epoch | AUC polyp | AUC stone | AUC tumor | Dice polyp | Dice stone | Dice tumor |
|---|---|---|---|---|---|---|
| 1 | 0.689 | 0.788 | 0.515 | 0.001 | 0.000 | 0.083 |
| 5 | 0.618 / 0.888 | 0.920 / 0.986 | 0.703 / 0.966 | 0.185 / 0.308 | 0.000 / 0.000 | 0.310 / 0.648 |
| 8 | 0.619 | 0.938 | 0.823 | 0.195 | 0.486 | 0.363 |
| 10 | 0.685 / 0.963 | 0.871 / 0.991 | 0.833 / 0.990 | 0.251 / 0.656 | 0.236 / 0.727 | 0.395 / 0.798 |
| 13 | 0.735 | 0.928 | 0.785 | 0.230 | 0.325 | 0.354 |
| 15 | 0.703 / 0.988 | 0.874 / 0.999 | 0.860 / 0.997 | 0.245 / 0.758 | 0.328 / 0.853 | 0.359 / 0.817 |
| 16 | 0.732 | 0.842 | 0.815 | 0.215 | 0.314 | 0.326 |
| 17 | 0.720 | 0.828 | 0.790 | 0.223 | 0.331 | 0.329 |
| 20 | 0.728 / 0.992 | 0.846 / 0.999 | 0.806 / 0.997 | 0.228 / 0.779 | 0.321 / 0.866 | 0.349 / 0.820 |

### Test

**The test results are held back.** [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, status proposed)
must be accepted or rejected before anyone reads a test result of TASK-374 (epic 7 first round), by its rule 7
(order). The trainer scored the test split after every epoch, so test values exist in the run's evaluation
folder, metrics log, TensorBoard folder and console log. None was opened for this record. No threshold, checkpoint or verdict here
uses the test split. The test part of the DEC-155 report (epic 7 metrics) is added after DEC-191 is settled.

## Analysis

- **Overfitting is strong.** At epoch 20 the train Dice is 0.779 (polyp), 0.866 (stone) and 0.820 (tumor) against
  0.228, 0.321 and 0.349 on validation; the train AUC is at least 0.991 for each class.
- **The stone Dice peaks at epoch 8** (0.486; second best epoch 0.398) and ends at 0.321. The stone AUC peaks at
  epoch 6 (0.948) and ends at 0.846. The drawer's stone value is a single high epoch.
- **The loss says little here.** Validation loss stays between 0.476 and 0.492 in all epochs. No loss value is
  missing or infinite, and there is no lasting spike.
- **Cause of Table 3, likely and not tested.** Where polyp and tumor are unknown, the target allows background,
  polyp and tumor (DEC-149 rule 1), so predicting tumor there should cost nothing in the loss. On those pixels the
  predicted tumor share grew from 0.6% at epoch 1 to 61.0% at epoch 13. These samples look different to the model
  from the true negatives; why is not known.
- **Nothing on validation suggests the bar is in reach for any spot class**: specificity is below 0.90 under both
  readings of Table 2. No claim: the bar is judged on test, with the gallbladder visible, which was not computed.

## Limitations

- **No 95% confidence intervals.** DEC-155 rule 3 asks for a bootstrap over datasource groups. The per-sample
  records hold sample numbers only; the group is in the sample file, which was not approved for reading in
  this task. An image bootstrap would be too narrow and is not given.
- Also missing for the same reason: specificity with the gallbladder visible, tumor without the samples outlined as
  both polyp and tumor, polyp and tumor sensitivity by lesion size, any-spot specificity on cholecystitis
  positives, and values per datasource group.
- One seed. Few positives (14 tumor, 29 polyp): differences of a few hundredths mean little.
- Validation chose the checkpoints and the threshold, so these values are optimistic.
- Positives without an outline (1 stone, 1 tumor) are not scored by the training-time evaluation.
- The checkpoints that are not the assessor or drawer (the other survivors and the last epoch) are on the
  network volume only.

## Conclusion and next steps

On validation the spot-only model ranks stone well (AUC 0.928) and polyp and tumor moderately (0.735 and 0.785);
its outlines are poor (Dice 0.195 to 0.486). Its any spot class score cannot be used as it is: it marks tumor on
most samples whose polyp and tumor states are unknown. Open: DEC-191 (proposed; then the test part), and how the
loss should treat pixels whose class is unknown, a question for the user.

## Reporting checklist

- [x] Data: counts per split here and per class in the split record
- [x] Split by datasource group; no group in two splits; test results not read
- [ ] Reference standard: labels are the project's annotations under strict_v1; who labelled is not restated here
- [x] Model and training: recipe, preprocessing, augmentation, seed
- [ ] Metrics with 95% confidence intervals: not possible from the run folder (Limitations)
- [x] Operating point: threshold from validation only
- [ ] Subgroups: not possible from the run folder (Limitations)
- [x] Limitations; exploratory
