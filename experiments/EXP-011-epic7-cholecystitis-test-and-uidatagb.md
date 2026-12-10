---
id: EXP-011
title: Epic 7 cholecystitis test scores of the diffuse-only and joint models, and the UIdataGB run - the bar is not met on specificity
status: done
created: 2026-12-10
from: [DEC-150, DEC-155]
related: [EXP-007, EXP-008, DEC-191, DEC-149, DEC-114]
---
# EXP-011: Epic 7 cholecystitis test scores and the UIdataGB run

Board task: [TASK-359](../../backlog/tasks/task-359%20-%20Epic-7-UIdataGB-independent-test-each-epic-7-model-on-all-images-unmapped-then-folder-against-predicted-class-table-and-score-spread-per-folder-DEC-150.md) (epic 7 UIdataGB independent test). Epic 7 is gallbladder diseases
([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission). This record covers cholecystitis only.

- Date: scores read and runs made 2026-12-10; this record 2026-12-10
- Code commit of the UIdataGB run: `fe86f556` on branch `claude/dev02/exp-t359-chole-bench`
- Runs scored: the diffuse-only model of [EXP-007](EXP-007-epic7-diffuse-only-seed0.md) (epic 7 diffuse-only model) and the joint model of [EXP-008](EXP-008-epic7-joint-seed0-verdict.md) (epic 7 joint model), seed 0
- Data: dataset version 261023, epic 7 sample file as in EXP-007 (train 10,772, validation 2,249, test 2,236 samples, split by whole datasource groups); UIdataGB (public ultrasound set, 10,692 images)
- Rescoring output: the run folder `261210_e7_chole_rescore` on machine01 (per-sample numbers and scripts; machine01 only)

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).

**Terms used.** *AUC* = image-level area under the ROC curve (receiver operating characteristic) of the mean of the 50 highest class probabilities of the image. *Sensitivity* = share of known positives at or above the threshold. *Specificity* = share of known negatives below it. *Dice on positives* = mean Dice over samples where the class is outlined. *Bar* = the cholecystitis bar of [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (epic 7 metrics, scores, bar): sensitivity at least 0.80, specificity at least 0.90, validation minus test specificity at most 0.10. *Datasource groups* are written as letters (A, B, C on validation; J, K, L on test). *Folder 1* to *folder 9* = the nine folders of UIdataGB, named as in the report; none is mapped to a class ([DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), epic 7 benchmark, rules 2 and 3).

## Question / hypothesis

Does the diffuse-only model meet the epic 7 bar for cholecystitis on the test split, and how do the two models score on UIdataGB? Exploratory: one seed, and validation chose the checkpoints.

**Why now.** On 2026-12-10 the user asked to read the test scores without waiting for [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, status proposed), for cholecystitis only. EXP-007 held the test results back for that reason. This record is a reading of the test split that DEC-191 may later replace as the official estimate.

## Setup

**Training-time scores.** From the evaluation the trainer ran in each run (EXP-007 and EXP-008). Positives / negatives: train 532 / 748, validation 246 / 132, test 79 / 132.

**Rescoring.** The diffuse-only model at epoch 13 (assessor checkpoint) was scored again on machine01, CPU, float32, plain style, on the samples with a known cholecystitis state. The threshold is the DEC-155 rule 3 threshold, 0.995969688, set on validation (249 positives: three more than the training-time count of 246, because positives without an outline count here). The AUC was reproduced (validation 0.8782, test 0.6458). 95% confidence intervals: bootstrap over datasource groups, 2,000 replicates, seed 0. The test split has only 3 scored groups, so its intervals are unreliable.

**UIdataGB run.** GPU box (RTX 3060), run name `261210_e7_gb_uidatagb`, float32, 22 min, 10,692 images, both models, each image scored once; images the box crop failed on (1,747, 16%) were scored whole. The threshold comes from CPU float32 and the scores from GPU float32 (precision caveat). The set has no normal class, so there is no specificity.

## Results

Table 1. Training-time scores (one seed). Epoch of the checkpoint in brackets where given.

| Model | AUC train | AUC validation | AUC test | Dice train | Dice validation | Dice test |
|---|---|---|---|---|---|---|
| Diffuse-only | 0.996 (epoch 10) | 0.878 | 0.646 (epoch 13) | 0.953 | 0.791 | 0.794 (epoch 15) |
| Joint | 0.999 (epoch 15) | 0.848 | 0.517 (epoch 16) | 0.950 (epoch 15) | 0.778 | 0.789 (epoch 17) |

At pixel probability 0.5, any pixel above it on the test split: 77 of 79 positives and 110 of 132 negatives (diffuse-only, epoch 13).

Table 2. Diffuse-only model, epoch 13, rescored at the validation threshold 0.995969688, with 95% confidence intervals (bootstrap over datasource groups, 2,000 replicates, seed 0). "Gallbladder visible" = known negatives in which the gallbladder is visible.

| Measure | Validation | Test |
|---|---|---|
| Sensitivity | 0.803 (200 of 249) [0.598, 0.901] | 0.911 (72 of 79) [0.714, 1.000] |
| Specificity, gallbladder visible | 0.744 (93 of 125) [0.386, 0.912] | 0.314 (38 of 121) [0.297, 1.000] |
| Specificity, all known negatives | 0.727 (96 of 132) [0.381, 0.912] | 0.311 (41 of 132) [0.295, 1.000] |
| AUC | 0.878 [0.813, 0.932] | 0.646 [0.627, 1.000] |
| AUC inside datasource groups, pooled by pairs | 0.807 | 0.641 |

Validation minus test specificity: 0.430 [-0.474, 0.595]. At test sensitivity 0.80 the test specificity is 0.40.

**Bar: not met.** Specificity is far below 0.90 on test (0.314) and below it on validation (0.744); the gap is 0.430 against at most 0.10. Sensitivity meets 0.80 on both splits.

Table 3. Diffuse-only model per datasource group at the same threshold (positives / negatives with known state).

| Split | Group | Positives / negatives | AUC inside the group | Sensitivity | Specificity |
|---|---|---|---|---|---|
| Validation | A | 111 / 26 | 0.765 | not recorded | 0.19 |
| Validation | B | 36 / 58 | 0.844 | not recorded | 0.91 |
| Validation | C | 20 / 27 | 0.839 | not recorded | 0.74 |
| Test | J | 57 / 129 | 0.639 | 0.91 | 0.30 |
| Test | K | 15 / 2 | not recorded | not recorded | not recorded |
| Test | L | 7 / 1 | not recorded | not recorded | not recorded |

The fourth test group has no known state. J holds 57 of the 79 test positives and 129 of the 132 test negatives, so the test specificity measures one datasource group. Only 3 of the 4 test groups are scored.

Table 4. UIdataGB, flagged shares per folder (images; flagged at the validation threshold 0.995969688 for the diffuse-only model, at 0.5 for both). No folder is related to a class, so a flagged share is neither a sensitivity nor a false-positive rate.

| Folder | Images | Diffuse-only flagged at 0.995969688 | Diffuse-only flagged at 0.5 | Joint flagged at 0.5 | Scored whole (crop failed) |
|---|---|---|---|---|---|
| folder 1 | 1,326 | 1,225 (92.4%) | 1,308 (98.6%) | 1,320 (99.5%) | 197 |
| folder 2 | 1,170 | 1,068 (91.3%) | 1,162 (99.3%) | 1,167 (99.7%) | 105 |
| folder 3 | 1,146 | 1,048 (91.4%) | 1,127 (98.3%) | 1,146 (100.0%) | 146 |
| folder 4 | 1,224 | 1,206 (98.5%) | 1,222 (99.8%) | 1,224 (100.0%) | 248 |
| folder 5 | 1,062 | 999 (94.1%) | 1,050 (98.9%) | 1,062 (100.0%) | 182 |
| folder 6 | 1,020 | 960 (94.1%) | 998 (97.8%) | 1,019 (99.9%) | 411 |
| folder 7 | 1,164 | 1,123 (96.5%) | 1,161 (99.7%) | 1,164 (100.0%) | 137 |
| folder 8 | 1,590 | 1,293 (81.3%) | 1,547 (97.3%) | 1,575 (99.1%) | 279 |
| folder 9 | 990 | 845 (85.4%) | 962 (97.2%) | 983 (99.3%) | 42 |
| all | 10,692 | 9,767 (91.3%) | 10,537 (98.6%) | 10,660 (99.7%) | 1,747 |

The joint model's validation threshold was not computed, so it has no flagged share at that threshold (limitation). Median scores are 0.999993 (diffuse-only) and 0.999941 (joint); both models score almost every image above 0.5 (any pixel above 0.5: 10,540 and 10,660 of 10,692). Crop of the images: ok 8,945, fallback box 1,735, several boxes 12, no box, short side and unreadable 0.

## Analysis

Exploratory; the causes below were not tested.

- **Test specificity is low and rests on one datasource group.** The test AUC is 0.646 (diffuse-only) and 0.517 (joint), against 0.878 and 0.848 on validation. Sensitivity is high on test (0.911), so the model flags most test samples of both states. The within-group AUC (0.641 on test, 0.807 on validation) shows that the loss is not only a threshold shift.
- **Validation also varies by group**: specificity 0.19 in group A, 0.91 in B, 0.74 in C. In train, 16 of 25 groups have both labels, so label balance differs much between groups.
- **Stones (possible cause).** 73 of the 132 test negatives are stone-positive (validation 28 of 132, train 38 of 748). In train, stone-positive meant cholecystitis in 66 of 104 samples; in test, 13 of 86. Validation specificity is 0.32 on stone-positive negatives and 0.89 on stone-negative negatives. So the model may have learned stones as a sign of cholecystitis.
- **Image shape (hypothesis, untested).** 87% of test crops are portrait against 2% of train samples with a known state, and the input is stretched to 512 x 512. This is confounded with group J.
- **UIdataGB.** Both models flag nearly every image, so the run does not separate folders; it shows that the score saturates near 1 on this public set. Folders 8 and 9 have the lowest flagged shares and the shortest predicted areas. Which folder holds which class is open: the user decides the folder-to-class question next (DEC-150 rules 2 and 3), and only then can a table of folder against class be read.
- **DEC-150 rule 4 (other public models on our test groups) was not run for cholecystitis.** GBCNet (a public gallbladder classifier) has no cholecystitis output, and UltraSam (a public segmentation model) needs a box prompt. This waits for the user.

## Limitations

- One seed; validation chose the checkpoints, so validation values are optimistic.
- The test split has 3 scored datasource groups: the test intervals are unreliable and the test specificity measures one group.
- Scores saturate near 1, so rank differences sit in the sixth decimal on UIdataGB and the threshold sits close to the saturation.
- 102 of 211 scored test samples are pairs from the same image, so samples are not independent.
- The joint model has no validation threshold, so it has no flagged share at that threshold.
- Threshold from CPU float32, UIdataGB scores from GPU float32.
- The crop failed on 1,747 UIdataGB images (16%); they were scored whole.
- This reading precedes DEC-191 (proposed); the official test estimate may differ.

## Conclusion and next steps

The diffuse-only model does not meet the epic 7 bar for cholecystitis: sensitivity is 0.911 on test, but specificity is 0.314 (bar 0.90) and the validation minus test gap is 0.430 (bar 0.10). The test result rests on one datasource group and may be driven by stones or image shape. Next, for the user: (1) the folder-to-class question for UIdataGB (open); (2) whether to run DEC-150 rule 4 for cholecystitis, which needs a model with a cholecystitis output or a box prompt; (3) settle DEC-191 (proposed) for the official estimate.

## Reporting checklist

- [x] Data: counts per split here; per class in the split record of EXP-007
- [x] Split by datasource group; no group in two splits
- [ ] Reference standard: labels are the project's annotations under strict_v1; not restated here
- [x] Model and training: as in EXP-007 and EXP-008; seed 0
- [x] Metrics with 95% confidence intervals (bootstrap over datasource groups; test intervals unreliable)
- [x] Operating point: validation threshold of DEC-155 rule 3
- [x] Subgroups: per datasource group (Table 3), per folder (Table 4)
- [x] Limitations; exploratory
