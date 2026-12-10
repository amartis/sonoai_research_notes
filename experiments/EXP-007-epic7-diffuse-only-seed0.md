---
id: EXP-007
title: Epic 7 diffuse-only model (cholecystitis) at seed 0 - validation AUC 0.878 and Dice 0.791
status: done
created: 2026-12-10
from: [DEC-158, DEC-155]
related: [EXP-006, EXP-008, DEC-191, DEC-114, DEC-149]
---
# EXP-007: Epic 7 diffuse-only model (cholecystitis) at seed 0 (validation)

Board task: [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (epic 7 first round on RunPod). Epic 7 is gallbladder diseases on dataset version 261023
([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission).

- Date: run 2026-12-10; this record 2026-12-10
- Code commit: `478a634cebd89c0433405158f1222d8b9b86b52c`, the commit shipped to the pod (the pod copy has no
  `.git`, so `meta.json` holds no commit)
- Config: `configs/train/recipes/seg_gbchole_v1/261209_e7_chole_dinov3_unet.py` and its plan `configs/train/plans/seg_gbchole_v1/261209_e7_chole_dinov3_unet/261209_runpod_l40s.py`
- Run: `dev02/261209_e7_chole_dinov3_unet/261209_runpod_l40s/261210-060354`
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

How well does the diffuse-only model score and outline cholecystitis on validation? It is also the single model that
the joint model of [EXP-008](EXP-008-epic7-joint-seed0-verdict.md) (epic 7 joint model) is compared with. Exploratory: validation also chose the
checkpoints.

## Setup

One RunPod Secure Cloud L40S 48 GB card (US-TX-3), 1.09 USD per hour. The user approved the round (up to 10 USD)
before it and started each run. Training took 1.48 h (4.4 min per epoch, evaluation included), about 1.6 USD.

Model ([DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), epic 7 model): DINOv3 ConvNeXt-B with the U-Net-style decoder, pretrained start, input 512 x 512,
resize mode stretch. Optimisation ([DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md), epic 7 optimisation, rules 1 to 5): AdamW (head learning rate 1e-3,
encoder 0.01 x head with layer factor 0.9, weight decay 1e-2, cosine, encoder frozen 1,000 steps then warmed up
over 1,000, clipping 1.0), batch 32, bf16, 20 epochs (6,720 steps), seed 0, augmentation `us_bright_v1`,
normalisation `percentile_v1`, repeat-factor sampling over polyp, stone, tumor and cholecystitis (t = 0.2). Task `seg_gbchole_v1`; loss: binary cross-entropy 0.5 plus soft Dice 0.5, masked on samples whose
cholecystitis state is unknown ([DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md), epic 7 task form, rule 4).

Checkpoints ([DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md), epic 7 metrics, rule 7): assessor **epoch 13** (`best.pt`), drawer **epoch 15**. The AUC below
is from epoch 13, the Dice from epoch 15.

## Results

Table 1. Diffuse-only model on validation (2,249 samples in 14 datasource groups, of which 378 have a known
cholecystitis state; one seed). AUC from the assessor (epoch 13), Dice from the drawer (epoch 15). "Share of
negatives with no predicted pixel" is at pixel probability 0.5, drawer. No confidence intervals (see Limitations).

| Class | Positives / negatives / unknown | Groups with a positive | AUC | Dice on positives | Share of negatives with no predicted pixel |
|---|---|---|---|---|---|
| cholecystitis | 246 / 132 / 1,871 | 9 | 0.878 | 0.791 | 0.492 |

The group count is that of the split record, where 3 more samples are positive without an outline.

Table 2. Validation and train per epoch, diffuse-only model (validation / train; train was scored at epochs 5, 10, 15
and 20 only). Train positives: 532.

| Epoch | AUC | Dice on positives | Loss |
|---|---|---|---|
| 1 | 0.800 | 0.425 | 0.254 |
| 5 | 0.852 / 0.982 | 0.722 / 0.843 | 0.183 / 0.088 |
| 8 | 0.861 | 0.697 | 0.183 |
| 10 | 0.857 / 0.996 | 0.755 / 0.925 | 0.176 / 0.069 |
| 13 | 0.878 | 0.756 | 0.169 |
| 15 | 0.867 / 0.999 | 0.791 / 0.953 | 0.167 / 0.062 |
| 16 | 0.869 | 0.778 | 0.168 |
| 17 | 0.872 | 0.781 | 0.167 |
| 20 | 0.868 / 1.000 | 0.777 / 0.959 | 0.169 / 0.060 |

### Test

**The test results are held back.** [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, status proposed)
must be accepted or rejected before anyone reads a test result of TASK-374 (epic 7 first round), by its rule 7
(order). The trainer scored the test split after every epoch, so test values exist in the run's evaluation
folder, metrics log, TensorBoard folder and console log. None was opened for this record. No threshold, checkpoint or verdict here
uses the test split. The test part of the DEC-155 report (epic 7 metrics) is added after DEC-191 is settled.

## Analysis

- **The choice of epoch matters little.** From epoch 9 the validation AUC stays between 0.857 and 0.878 and the Dice
  between 0.746 and 0.791.
- **Overfitting on the score.** The train AUC is 0.996 at epoch 10 and 1.000 at epoch 20; the validation AUC does not
  rise after epoch 13. The validation loss is lowest at epoch 9 (0.161) and ends at 0.169.
- **About half of the negatives get some predicted cholecystitis** (Table 1, last column). This is at pixel
  probability 0.5, not at the bar's threshold.
- **Training loss**: no value is missing or infinite. Single steps near 0.5 occur up to the last epoch, against a
  mean near 0.02; the cause was not checked.
- **The bar cannot be judged on validation from this run folder**: sensitivity and specificity at a threshold need
  the score of each sample, which this run did not write.

## Limitations

- **No per-sample records** (the user's decision of 2026-12-09: [TASK-449](../../backlog/tasks/task-449%20-%20Epic-7-evaluation-writes-the-per-sample-records-one-integer-matrix-per-sample-DEC-155-rule-8-of-the-three-epic-7-tasks-in-each-run.md), epic 7 per-sample records, not used). So
  there are no 95% confidence intervals, threshold, sensitivity, specificity, values per datasource group, or
  specificity on spot-positive negatives (DEC-155 rules 3 and 4). Scoring the kept checkpoints again would give them.
- One seed. Only 132 negatives, so the AUC rests on few of them.
- Validation chose the checkpoints, so these values are optimistic.
- Positives without an outline (3) are not scored by the training-time evaluation.
- The last-epoch checkpoint is on the network volume only.

## Conclusion and next steps

On validation the diffuse-only model reaches an AUC of 0.878 and a Dice of 0.791 for cholecystitis. Whether it meets
the epic 7 bar is open: the test part waits for DEC-191 (proposed), and the bar also needs per-sample scores.

## Reporting checklist

- [x] Data: counts per split here and per class in the split record
- [x] Split by datasource group; no group in two splits; test results not read
- [ ] Reference standard: labels are the project's annotations under strict_v1; who labelled is not restated here
- [x] Model and training: recipe, preprocessing, augmentation, seed
- [ ] Metrics with 95% confidence intervals: not possible without per-sample records (Limitations)
- [ ] Operating point: not possible without per-sample records (Limitations)
- [ ] Subgroups: not possible without per-sample records (Limitations)
- [x] Limitations; exploratory
