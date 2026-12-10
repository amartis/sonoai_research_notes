---
id: EXP-008
title: Epic 7 joint model at seed 0 - not kept, worse on validation than the single models on 5 of 9 measures
status: done
created: 2026-12-10
from: [DEC-158, DEC-155]
related: [EXP-006, EXP-007, DEC-191, DEC-114, DEC-149]
---
# EXP-008: Epic 7 joint model at seed 0 and the joint model verdict (validation)

Board task: [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (epic 7 first round on RunPod). Epic 7 is gallbladder diseases on dataset version 261023
([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission).

- Date: run 2026-12-10; this record 2026-12-10
- Code commit: `478a634cebd89c0433405158f1222d8b9b86b52c`, the commit shipped to the pod (the pod copy has no
  `.git`, so `meta.json` holds no commit)
- Config: `configs/train/recipes/seg_gbjoint_v1/261209_e7_joint_dinov3_unet.py` and its plan `configs/train/plans/seg_gbjoint_v1/261209_e7_joint_dinov3_unet/261209_runpod_l40s.py`
- Run: `dev02/261209_e7_joint_dinov3_unet/261209_runpod_l40s/261210-073246`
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

Is the joint model (spot classes and cholecystitis in one model) no worse than the single models? The rule was fixed
in advance (confirmatory): [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (epic 7 metrics) rule 6 keeps the joint model when, on validation, for any spot
class, each spot class and cholecystitis, its AUC is at most 0.02 below and its Dice on positives at most 0.05
below the single model's. The single models are [EXP-006](EXP-006-epic7-spot-only-seed0.md) (epic 7 spot-only) and [EXP-007](EXP-007-epic7-diffuse-only-seed0.md) (epic 7 diffuse-only).

## Setup

One RunPod Secure Cloud L40S 48 GB card (US-TX-3), 1.09 USD per hour. The user approved the round (up to 10 USD)
before it and started each run. Training took 1.91 h (5.7 min per epoch, evaluation included), about 2.1 USD. The round of three runs cost
about 6.3 USD by account balance, pod set-up and volume included.

Model ([DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), epic 7 model): DINOv3 ConvNeXt-B with the U-Net-style decoder, pretrained start, input 512 x 512,
resize mode stretch. Optimisation ([DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md), epic 7 optimisation, rules 1 to 5): AdamW (head learning rate 1e-3,
encoder 0.01 x head with layer factor 0.9, weight decay 1e-2, cosine, encoder frozen 1,000 steps then warmed up
over 1,000, clipping 1.0), batch 32, bf16, 20 epochs (6,720 steps), seed 0, augmentation `us_bright_v1`,
normalisation `percentile_v1`, repeat-factor sampling over polyp, stone, tumor and cholecystitis (t = 0.2). Task `seg_gbjoint_v1`; loss: the sum of the spot layer's loss (as EXP-006) and the cholecystitis layer's loss
(as EXP-007), weights 1 and 1. The recipe, seed and sampling are otherwise those of the two single models.

Checkpoints (DEC-155 rule 7): assessor **epoch 16** (`best.pt`), drawer **epoch 17**. Tumor has 14 outlined validation
positives, under the 15 of DEC-114 rule 5 (thin criteria), so tumor had no say in the choice; cholecystitis
counted 0.6, polyp and stone 0.2 each.

## Results

**Verdict: the joint model is not kept.** It misses at least 5 of the 9 criteria of DEC-155 rule 6 (the
joint model's margins; Table 1).

Table 1. Joint model verdict on validation (2,249 samples, 14 datasource groups; one seed). AUC from each model's
assessor checkpoint (spot-only epoch 13, diffuse-only 13, joint 16), Dice from its drawer checkpoint (spot-only 8,
diffuse-only 15, joint 17). n: positives / negatives for AUC, positives for Dice. Difference: joint minus
single. Margin: how far below the joint model may be. Any spot class has no Dice. No confidence intervals (see
Limitations).

| Class | Measure | n | Single model | Joint model | Difference | Margin | Criterion |
|---|---|---|---|---|---|---|---|
| any spot class | AUC | 124 / 304 | 0.805 | 0.788 | -0.017 | 0.02 | met |
| polyp | AUC | 29 / 457 | 0.735 | 0.668 | -0.067 | 0.02 | **not met** |
| stone | AUC | 87 / 2,110 | 0.928 | 0.901 | -0.027 | 0.02 | **not met** |
| tumor | AUC | 14 / 481 | 0.785 | 0.718 | -0.066 | 0.02 | **not met** |
| cholecystitis | AUC | 246 / 132 | 0.878 | 0.848 | -0.030 | 0.02 | **not met** |
| polyp | Dice on positives | 29 | 0.195 | 0.174 | -0.021 | 0.05 | met |
| stone | Dice on positives | 87 | 0.486 | 0.253 | -0.233 | 0.05 | **not met** |
| tumor | Dice on positives | 14 | 0.363 | 0.335 | -0.028 | 0.05 | met |
| cholecystitis | Dice on positives | 246 | 0.791 | 0.778 | -0.014 | 0.05 | met |

The "any spot class" AUC counts as negative only the 304 samples negative for all three classes. With the negatives of
DEC-155 rule 3 (negative for every *known* spot label; 2,121 samples) the spot-only model has AUC 0.267 (EXP-006
Table 2, any spot class by negatives) and the joint model's value is not known, because it wrote no per-sample records. **Read that way the any
spot criterion is undecided**; the verdict is the same either way.

Table 2. Validation and train per epoch, joint model (validation / train; train was scored at epochs 5, 10, 15 and 20
only). Train positives: polyp 185, stone 109, tumor 103, cholecystitis 532.

| Epoch | AUC polyp | AUC stone | AUC tumor | Dice polyp | Dice stone | Dice tumor | AUC cholecystitis | Dice cholecystitis |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.559 | 0.660 | 0.659 | 0.000 | 0.000 | 0.000 | 0.784 | 0.395 |
| 5 | 0.446 / 0.565 | 0.707 / 0.623 | 0.605 / 0.846 | 0.000 / 0.000 | 0.000 / 0.000 | 0.000 / 0.000 | 0.849 / 0.982 | 0.715 / 0.832 |
| 8 | 0.508 | 0.722 | 0.654 | 0.000 | 0.000 | 0.000 | 0.869 | 0.735 |
| 10 | 0.620 / 0.819 | 0.820 / 0.876 | 0.622 / 0.858 | 0.006 / 0.033 | 0.131 / 0.330 | 0.078 / 0.075 | 0.858 / 0.997 | 0.752 / 0.921 |
| 13 | 0.677 | 0.861 | 0.683 | 0.112 | 0.150 | 0.266 | 0.856 | 0.766 |
| 15 | 0.654 / 0.921 | 0.891 / 0.974 | 0.686 / 0.922 | 0.078 / 0.305 | 0.252 / 0.651 | 0.302 / 0.505 | 0.842 / 0.999 | 0.779 / 0.950 |
| 16 | 0.668 | 0.901 | 0.718 | 0.136 | 0.249 | 0.291 | 0.848 | 0.772 |
| 17 | 0.654 | 0.899 | 0.728 | 0.174 | 0.253 | 0.335 | 0.846 | 0.778 |
| 20 | 0.656 / 0.939 | 0.867 / 0.981 | 0.751 / 0.970 | 0.137 / 0.549 | 0.210 / 0.704 | 0.339 / 0.680 | 0.850 / 0.999 | 0.777 / 0.953 |

### Test

**The test results are held back.** [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, status proposed)
must be accepted or rejected before anyone reads a test result of TASK-374 (epic 7 first round), by its rule 7
(order). The trainer scored the test split after every epoch, so test values exist in the run's evaluation
folder, metrics log, TensorBoard folder and console log. None was opened for this record. No threshold, checkpoint or verdict here
uses the test split. The test part of the DEC-155 report (epic 7 metrics) is added after DEC-191 is settled.

## Analysis

- **The verdict does not hang on a close call.** The polyp and tumor AUC (0.067 and 0.066 below) and the stone Dice
  (0.233 below) miss by far. Near the margin: the stone AUC (0.027 below) and cholecystitis AUC (0.030 below) miss
  by about 0.01 or less; the any spot AUC (0.017 below) is met by 0.003.
- **It does not hang on the joint model's epoch either** (exploratory). Against the single models' values in Table 1,
  no epoch of the joint model meets the polyp AUC, stone AUC, tumor AUC or stone Dice criterion. With every model
  at its last epoch, 5 of 9 are again missed: the AUC of any spot class, polyp and tumor, and the Dice of polyp and
  stone.
- **The spot layer of the joint model learned late.** Its validation Dice was 0.000 for all three spot classes in
  epochs 1 to 8; the spot-only model drew polyp and tumor from epoch 1 or 2. At epoch 20 its train Dice is 0.549,
  0.704 and 0.680 (polyp, stone, tumor) against 0.779, 0.866 and 0.820 for the spot-only model. The joint model
  may be undertrained on the spot classes at 20 epochs; not tested.
- **The cholecystitis layer peaks early.** Its AUC is highest at epoch 9 (0.882, above the diffuse-only model's
  0.878) and is 0.848 at the chosen epoch 16, while the spot classes still improve: one epoch may not suit both
  layers (exploratory; one seed).
- **The cholecystitis outline is as good as the single model's** (0.778 against 0.791).
- No loss value is missing or infinite, and there is no lasting spike.

## Limitations

- **No per-sample records** (the user's decision of 2026-12-09 to run without them: [TASK-449](../../backlog/tasks/task-449%20-%20Epic-7-evaluation-writes-the-per-sample-records-one-integer-matrix-per-sample-DEC-155-rule-8-of-the-three-epic-7-tasks-in-each-run.md), epic 7 per-sample records, not used). So
  there are no 95% confidence intervals, thresholds, sensitivity, specificity or values per datasource group for the
  joint model, and no interval for any difference in Table 1. Scoring the kept checkpoints again would give them.
- One seed per model: the difference between two seeds of one model is not known, and may be as large as the margins.
- Few positives (14 tumor, 29 polyp) in few datasource groups (5 and 9).
- Table 1 uses the training-time evaluation, which does not score positives without an outline (1 stone, 1 tumor, 3
  cholecystitis); the DEC-155 report would count them in the AUC. This could change the AUC criteria of any spot
  class, stone, tumor and cholecystitis, but not the polyp AUC or the stone Dice, which decide the verdict alone.
- The checkpoints that are not the assessor or drawer are on the network volume only.

## Conclusion and next steps

By DEC-155 rule 6 (the joint model's margins) the joint model is not kept: on validation it is worse than the single models on polyp, stone and
tumor AUC, cholecystitis AUC and stone Dice. The spot-only and diffuse-only models go on. Open: DEC-191
(proposed; then the test part of the three records), and whether a later round still trains a joint model, which
is the user's choice.

## Reporting checklist

- [x] Data: counts per split here and per class in the split record
- [x] Split by datasource group; no group in two splits; test results not read
- [ ] Reference standard: labels are the project's annotations under strict_v1; who labelled is not restated here
- [x] Model and training: recipe, preprocessing, augmentation, seed
- [ ] Metrics with 95% confidence intervals: not possible without per-sample records (Limitations)
- [ ] Operating point: not possible without per-sample records (Limitations)
- [ ] Subgroups: not possible without per-sample records (Limitations)
- [x] Limitations; the verdict is confirmatory, the rest exploratory
