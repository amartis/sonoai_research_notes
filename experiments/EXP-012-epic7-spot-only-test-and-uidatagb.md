---
id: EXP-012
title: Epic 7 spot-only model, test scores and the UIdataGB run - the any-spot bar is not met on specificity, and the stone probability is capped
status: done
created: 2026-12-10
from: [DEC-150, DEC-155]
related: [EXP-006, EXP-011, DEC-191, DEC-149, DEC-114]
---
# EXP-012: Epic 7 spot-only model, test scores and the UIdataGB run

Board task: [TASK-359](../../backlog/tasks/task-359%20-%20Epic-7-UIdataGB-independent-test-each-epic-7-model-on-all-images-unmapped-then-folder-against-predicted-class-table-and-score-spread-per-folder-DEC-150.md) (epic 7 UIdataGB independent test). Epic 7 is gallbladder diseases
([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission). This record covers the spot-only model (polyp, stone, tumor) of [EXP-006](EXP-006-epic7-spot-only-seed0.md) (epic 7 spot-only model, validation results). The cholecystitis counterpart is [EXP-011](EXP-011-epic7-cholecystitis-test-and-uidatagb.md) (cholecystitis test scores and UIdataGB run).

- Date: scores read and runs made 2026-12-10; this record 2026-12-10
- Code commit of the UIdataGB run: `3e131fd7` on branch `claude/dev02/exp-t359-chole-bench`
- Run scored: the spot-only model of EXP-006, seed 0, epoch 13 (checkpoint of the best AUC) and epoch 8 (checkpoint of the best Dice)
- Data: dataset version 261023, epic 7 sample file as in EXP-006 (train 10,772, validation 2,249, test 2,236 samples, split by whole datasource groups); UIdataGB (public ultrasound set, 10,692 images)
- UIdataGB run: `261210_e7_gb_uidatagb_spot` on the GPU box (RTX 3060), float32, both checkpoints in one pass, 1,437 s (24 min), 10,692 images, 1,747 scored whole after a failed crop. Per-sample numbers and scripts stay on machine01.

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).

**Terms used.** *AUC* = image-level area under the ROC curve (receiver operating characteristic) of the mean of the 50 highest probabilities of the class in the image. *Any spot* = polyp, stone or tumor (score from the sum of the three probabilities). *Sensitivity* = share of known positives at or above the threshold. *Specificity* = share of known negatives below it; "gallbladder visible" = negatives in which the gallbladder is visible; "all known" = all negatives. *Negatives for AUC* = samples negative for all three classes (304 validation, 106 test). *Dice on positives* = mean Dice over samples where the class is outlined. *Bar* = the any-spot bar of [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (epic 7 metrics, scores, bar): sensitivity at least 0.80, specificity at least 0.90, validation minus test specificity at most 0.10. *Thresholds* = DEC-155 rule 3, set on validation from the stored per-sample records. *Datasource groups* are written as letters (J on test). *Folder 1* to *folder 9* = the nine folders of UIdataGB, named as in the report; none is mapped to a class ([DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), epic 7 benchmark, rules 2 and 3).

## Question / hypothesis

Does the spot-only model meet the epic 7 any-spot bar on the test split, and how does it score on UIdataGB? Exploratory: one seed, and validation chose the checkpoints.

**Why now.** On 2026-12-10 the user asked to read the test scores without waiting for [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, status proposed). This record is a reading that DEC-191 may later replace as the official estimate; the test group verdict is part 1 only of its pooled estimate.

## Setup

Scores from the evaluation the trainer ran (EXP-006) and from stored per-sample records, read at the thresholds below. 95% confidence intervals for any spot at epoch 13: bootstrap over datasource groups, 2,000 replicates, seed 0; only 3 to 4 groups, so they are unreliable.

Table 1. Thresholds (DEC-155 rule 3, validation) of the two checkpoints.

| Checkpoint | Any spot | Polyp | Stone | Tumor |
|---|---|---|---|---|
| Epoch 13 (AUC) | 0.760338945 | 0.082023517 | 0.004713895 | 0.040254992 |
| Epoch 8 (Dice) | 0.683750699 | 0.120690767 | 0.256664940 | 0.225729063 |

## Results

Table 2. Training-time scores (one seed). AUC at epoch 15 (train) and epoch 13 (validation, test); Dice on positives at epoch 10 (train) and epoch 8 (validation, test).

| Class | AUC train | AUC validation | AUC test | Dice train | Dice validation | Dice test |
|---|---|---|---|---|---|---|
| Polyp | 0.988 | 0.735 | 0.737 | 0.656 | 0.195 | 0.177 |
| Stone | 0.999 | 0.928 | 0.813 | 0.727 | 0.486 | 0.387 |
| Tumor | 0.997 | 0.785 | 0.361 | 0.798 | 0.363 | 0.000 |
| Any spot | 0.968 | 0.805 | 0.637 | not scored | not scored | not scored |

Tumor AUC without the samples outlined as both polyp or stone and tumor: 0.767 validation, 0.361 test (no such sample in test).

Table 3. Validation / test at the thresholds of Table 1. Positives validation / test: any spot 126 / 149, polyp 29 / 34, stone 88 / 102, tumor 15 / 15; negatives for any spot 2,121 / 2,086 (348 / 140 gallbladder visible).

| Checkpoint | Class | Sensitivity | Specificity, gallbladder visible | Specificity, all known | Dice on positives |
|---|---|---|---|---|---|
| Epoch 13 | Any spot | 0.802 / 0.805 | 0.741 / 0.593 | 0.225 / 0.225 | not scored |
| Epoch 13 | Polyp | 0.828 / 0.824 | 0.505 / 0.373 | 0.543 / 0.418 | 0.230 / 0.330 |
| Epoch 13 | Stone | 0.807 / 0.627 | 0.872 / 0.872 | 0.921 / 0.947 | 0.325 / 0.127 |
| Epoch 13 | Tumor | 0.800 / 0.667 | 0.704 / 0.563 | 0.682 / 0.323 | 0.354 / 0.035 |
| Epoch 8 | Any spot | 0.802 / 0.832 | 0.764 / 0.593 | 0.470 / 0.384 | not scored |
| Epoch 8 | Polyp | 0.828 / 0.853 | 0.385 / 0.273 | 0.400 / 0.308 | not scored |
| Epoch 8 | Stone | 0.807 / 0.745 | 0.831 / 0.773 | 0.926 / 0.917 | not scored |
| Epoch 8 | Tumor | 0.800 / 0.533 | 0.700 / 0.452 | 0.696 / 0.579 | not scored |

AUC of any spot against all known negatives at epoch 13: 0.267 validation, 0.373 test. Any-spot specificity on cholecystitis-positive negatives, epoch 13: 0.782 (n=188) validation, 0.500 (n=60) test.

95% confidence intervals, any spot, epoch 13 (unreliable): validation sensitivity [0.514, 0.907], gallbladder-visible specificity [0.688, 0.846]; test sensitivity [0.318, 0.836], specificity [0.558, 0.917].

**Bar (any spot): not met.** Test specificity with the gallbladder visible is 0.593 against at least 0.90. The validation minus test gap is 0.149 (epoch 13) and 0.172 (epoch 8), against at most 0.10. Sensitivity meets 0.80 on both splits at epoch 13 (0.802, 0.805).

**One test group.** Test group J holds 139 of the 149 any-spot positives, all 15 tumor positives and 99 of the 102 stone positives. In J, any-spot sensitivity is 0.83 and specificity 0.56. Pooled within-group AUC on gallbladder-visible negatives (validation / test, epoch 13): any spot 0.792 / 0.669, polyp 0.805 / 0.777, stone 0.897 / 0.841, tumor 0.753 / 0.536.

### UIdataGB

At the validation thresholds, epoch 13, per folder (images; flagged at the threshold; share of images with the predicted area at least 1% and at least 5% of the input). No folder is related to a class, so a flagged share is neither a sensitivity nor a false-positive rate.

Table 4. Polyp score per folder, epoch 13, flagged at 0.082023517.

| Folder | Images | Score, median (quartiles) | Flagged at 0.082023517 | Area at least 1% | Area at least 5% |
|---|---|---|---|---|---|
| folder 1 | 1326 | 0.456001 (0.186989 to 0.763327) | 1083 (81.7%) | 60 (4.5%) | 0 (0.0%) |
| folder 2 | 1170 | 0.154275 (0.013081 to 0.415678) | 671 (57.4%) | 0 (0.0%) | 0 (0.0%) |
| folder 3 | 1146 | 0.293470 (0.023292 to 0.577665) | 769 (67.1%) | 5 (0.4%) | 0 (0.0%) |
| folder 4 | 1224 | 0.380719 (0.083702 to 0.667164) | 920 (75.2%) | 4 (0.3%) | 0 (0.0%) |
| folder 5 | 1062 | 0.320590 (0.052255 to 0.637902) | 761 (71.7%) | 6 (0.6%) | 0 (0.0%) |
| folder 6 | 1020 | 0.888116 (0.621750 to 0.966879) | 964 (94.5%) | 205 (20.1%) | 26 (2.5%) |
| folder 7 | 1164 | 0.475709 (0.200183 to 0.799871) | 948 (81.4%) | 61 (5.2%) | 0 (0.0%) |
| folder 8 | 1590 | 0.104794 (0.004558 to 0.390408) | 832 (52.3%) | 1 (0.1%) | 0 (0.0%) |
| folder 9 | 990 | 0.077901 (0.010983 to 0.516778) | 491 (49.6%) | 20 (2.0%) | 0 (0.0%) |
| all | 10692 | 0.327787 (0.040255 to 0.703122) | 7439 (69.6%) | 362 (3.4%) | 26 (0.2%) |

Table 5. Stone score per folder, epoch 13, flagged at 0.004713895.

| Folder | Images | Score, median (quartiles) | Flagged at 0.004713895 | Area at least 1% | Area at least 5% |
|---|---|---|---|---|---|
| folder 1 | 1326 | 0.322678 (0.003926 to 0.346818) | 970 (73.2%) | 277 (20.9%) | 30 (2.3%) |
| folder 2 | 1170 | 0.014091 (0.002331 to 0.342111) | 685 (58.5%) | 77 (6.6%) | 7 (0.6%) |
| folder 3 | 1146 | 0.019426 (0.002178 to 0.346813) | 682 (59.5%) | 192 (16.8%) | 12 (1.0%) |
| folder 4 | 1224 | 0.007905 (0.001989 to 0.306126) | 690 (56.4%) | 104 (8.5%) | 0 (0.0%) |
| folder 5 | 1062 | 0.025897 (0.002905 to 0.346807) | 731 (68.8%) | 84 (7.9%) | 0 (0.0%) |
| folder 6 | 1020 | 0.344623 (0.004775 to 0.346817) | 765 (75.0%) | 242 (23.7%) | 26 (2.5%) |
| folder 7 | 1164 | 0.029771 (0.003753 to 0.346809) | 816 (70.1%) | 161 (13.8%) | 3 (0.3%) |
| folder 8 | 1590 | 0.014657 (0.002314 to 0.346807) | 913 (57.4%) | 198 (12.5%) | 12 (0.8%) |
| folder 9 | 990 | 0.002354 (0.001104 to 0.009683) | 338 (34.1%) | 22 (2.2%) | 0 (0.0%) |
| all | 10692 | 0.017082 (0.002398 to 0.346808) | 6590 (61.6%) | 1357 (12.7%) | 90 (0.8%) |

Table 6. Tumor score per folder, epoch 13, flagged at 0.040254992.

| Folder | Images | Score, median (quartiles) | Flagged at 0.040254992 | Area at least 1% | Area at least 5% |
|---|---|---|---|---|---|
| folder 1 | 1326 | 0.441687 (0.076337 to 0.814668) | 1043 (78.7%) | 278 (21.0%) | 162 (12.2%) |
| folder 2 | 1170 | 0.947694 (0.674899 to 0.986094) | 1088 (93.0%) | 776 (66.3%) | 529 (45.2%) |
| folder 3 | 1146 | 0.712456 (0.235243 to 0.960010) | 988 (86.2%) | 429 (37.4%) | 268 (23.4%) |
| folder 4 | 1224 | 0.595097 (0.049744 to 0.928985) | 935 (76.4%) | 436 (35.6%) | 143 (11.7%) |
| folder 5 | 1062 | 0.851885 (0.410878 to 0.959230) | 993 (93.5%) | 513 (48.3%) | 242 (22.8%) |
| folder 6 | 1020 | 0.236985 (0.012678 to 0.794935) | 678 (66.5%) | 176 (17.3%) | 34 (3.3%) |
| folder 7 | 1164 | 0.698279 (0.090980 to 0.929162) | 942 (80.9%) | 440 (37.8%) | 132 (11.3%) |
| folder 8 | 1590 | 0.964551 (0.752292 to 0.988075) | 1495 (94.0%) | 1078 (67.8%) | 761 (47.9%) |
| folder 9 | 990 | 0.314854 (0.018958 to 0.942937) | 672 (67.9%) | 312 (31.5%) | 221 (22.3%) |
| all | 10692 | 0.743745 (0.182253 to 0.962688) | 8834 (82.6%) | 4438 (41.5%) | 2492 (23.3%) |

Table 7. Any-spot score per folder, epoch 13, flagged at 0.760338945.

| Folder | Images | Score, median (quartiles) | Flagged at 0.760338945 | Area at least 1% | Area at least 5% |
|---|---|---|---|---|---|
| folder 1 | 1326 | 0.801736 (0.757435 to 0.918985) | 991 (74.7%) | 614 (46.3%) | 222 (16.7%) |
| folder 2 | 1170 | 0.953324 (0.800870 to 0.986170) | 953 (81.5%) | 833 (71.2%) | 551 (47.1%) |
| folder 3 | 1146 | 0.841428 (0.747605 to 0.963827) | 850 (74.2%) | 668 (58.3%) | 290 (25.3%) |
| folder 4 | 1224 | 0.833328 (0.481956 to 0.941822) | 738 (60.3%) | 515 (42.1%) | 162 (13.2%) |
| folder 5 | 1062 | 0.896268 (0.761180 to 0.962337) | 845 (79.6%) | 628 (59.1%) | 259 (24.4%) |
| folder 6 | 1020 | 0.945378 (0.859527 to 0.971984) | 967 (94.8%) | 600 (58.8%) | 84 (8.2%) |
| folder 7 | 1164 | 0.876630 (0.760996 to 0.954042) | 884 (75.9%) | 614 (52.7%) | 177 (15.2%) |
| folder 8 | 1590 | 0.965116 (0.840742 to 0.988146) | 1409 (88.6%) | 1231 (77.4%) | 806 (50.7%) |
| folder 9 | 990 | 0.780710 (0.177378 to 0.968315) | 526 (53.1%) | 384 (38.8%) | 222 (22.4%) |
| all | 10692 | 0.898031 (0.760997 to 0.971139) | 8163 (76.3%) | 6087 (56.9%) | 2773 (25.9%) |

Pooled flagged shares at the validation threshold: epoch 13 any spot 76.3%, polyp 69.6%, stone 61.6%, tumor 82.6%; epoch 8 any spot 80.2%, polyp 81.7%, stone 61.7%, tumor 83.7%. No image scores stone at 0.5 or above (Table 5). Polyp: folder 6 stands out (94.5% flagged against 69.6% overall; 83.5% against 37.5% at 0.5, epoch 13). Tumor at 0.5: folder 8 83.1%, folder 2 80.6%, pooled 61.0%. Crop of the images: ok 8,945, fallback box 1,735, several boxes 12.

## Analysis

Exploratory; the causes below were not tested.

- **Why the tumor score fails on test (likely cause, not tested by retraining).** In train, 8,141 of 10,772 samples have polyp and tumor state unknown, so painting tumor there costs no loss. 5,797 of them are gallbladder-negative; at epoch 15 the model paints tumor on 97% of these, over 75% of the image on average. This fits the tumor AUC: test tumor negatives show a gallbladder in 24% of cases against 99% in train, and the AUC against J's 232 visible negatives is 0.536. It does not drive the any-spot bar.
- **Stray pixels do not explain the false positives.** 26 of 57 flagged gallbladder-visible test negatives have under 1% of the input predicted, but so do 85 of 120 flagged positives.
- **Model defect: the stone probability is capped.** It never exceeds 0.347 (epoch 13) or 0.270 (epoch 8) on train, validation, test and UIdataGB. This equals the softmax of the head's bias (0.34681 and 0.26965 for stone), so all features before the head are zero there. Likely dead ReLU features, so only the bias gets gradient; not tested. The epoch 8 tumor threshold 0.2257 equals the bias softmax for tumor, and the epoch 13 any-spot threshold (0.7603) is next to one minus the background bias softmax (0.7610). So thresholds sit on this value and are fragile, and stone and any-spot sensitivity and specificity inherit it. Follow-up: [TASK-493](../../backlog/tasks/task-493%20-%20Epic-7-spot-only-model-the-stone-probability-is-capped-at-the-softmax-of-the-head-bias-0.27-at-epoch-8-0.35-at-epoch-13-the-last-ReLU-of-the-decoder-gives-all-zeros-there-find-the-cause-and-check-the-epic-3-runs.md) (capped stone probability of the spot-only model, in Triage).
- **UIdataGB.** The model flags most images at the validation thresholds, so folders are not separated cleanly; the stone score is capped for all folders. Which folder holds which class is open: the user decides the folder-to-class question (DEC-150 rules 2 and 3).

## Limitations

- One seed; validation chose the checkpoints, so validation values are optimistic.
- One test group (J) dominates: the test values measure J, and the intervals are unreliable (3 to 4 groups).
- Thresholds are low and, for stone, tumor (epoch 8) and any spot (epoch 13), sit on the bias softmax value (see Analysis), so they are fragile.
- Stone and any-spot scores inherit the capped stone probability.
- The crop failed on 1,747 UIdataGB images (16%); they were scored whole.
- This reading precedes DEC-191 (proposed); the test group verdict is part 1 only of its pooled estimate.

## Conclusion and next steps

The spot-only model does not meet the epic 7 any-spot bar: sensitivity is 0.805 on test, but specificity with the gallbladder visible is 0.593 (bar 0.90) and the validation minus test gap is 0.149 (epoch 13) or 0.172 (epoch 8), bar 0.10. The tumor AUC on test (0.361) is below chance. Next, for the user: (1) the folder-to-class question for UIdataGB (open); (2) find the cause of the capped stone probability ([TASK-493](../../backlog/tasks/task-493%20-%20Epic-7-spot-only-model-the-stone-probability-is-capped-at-the-softmax-of-the-head-bias-0.27-at-epoch-8-0.35-at-epoch-13-the-last-ReLU-of-the-decoder-gives-all-zeros-there-find-the-cause-and-check-the-epic-3-runs.md)) before reading stone or any-spot results as final; (3) settle DEC-191 (proposed) for the official estimate.

## Reporting checklist

- [x] Data: counts per split here; per class in EXP-006
- [x] Split by datasource group; no group in two splits
- [ ] Reference standard: labels are the project's annotations under strict_v1; not restated here
- [x] Model and training: as in EXP-006; seed 0
- [x] Metrics with 95% confidence intervals (any spot, epoch 13; unreliable)
- [x] Operating point: validation threshold of DEC-155 rule 3
- [x] Subgroups: per datasource group (J), per folder (Tables 4 to 7)
- [x] Limitations; exploratory
