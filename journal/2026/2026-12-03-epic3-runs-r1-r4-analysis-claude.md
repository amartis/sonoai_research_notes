# Epic 3 (spot liver diseases): analysis of the RunPod runs R1 to R4

Written 2026-12-02 by Claude in a session with the user, saved 2026-12-03. Aggregates only. Exploratory:
it explains the scores of four runs and is not an experiment record. The discussion that used it (views
and suggestions for the next steps) is [DIS-094](../../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (what the scores of runs R1 to R4 show and how to improve).
The scripts that made the numbers are in the code repo:
[scripts/analysis/epic3_r1_r4/](../../../scripts/analysis/epic3_r1_r4/README.md).

## What was read

- Four runs of the epic 3 recipe of [DEC-115](../../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation) on one RunPod L40S, in the
  runs folder of member dev01. R1 to R4 is this note's own numbering, by start time (an assumption):

| Name | Resize mode | Seed | Run (recipe variant / plan) | Checkpoint pair (assessor, drawer epoch) |
|---|---|---|---|---|
| R1 | stretch | 0 | `261126_e3_dinov3_unet.stretch` / `261130_runpod_l40s_stretch` | 11, 11 |
| R2 | fit-scale | 0 | `261126_e3_dinov3_unet.fit` / `261202_runpod_l40s_fit` | 10, 12 |
| R3 | stretch | 1 | `261126_e3_dinov3_unet.stretch_s1` / `261202_runpod_l40s_stretch_s1` | 18, 11 |
| R4 | fit-scale | 1 | `261126_e3_dinov3_unet.fit_s1` / `261202_runpod_l40s_fit_s1` | 10, 12 |

Table 0. The four runs. The checkpoint pair is the one of [DEC-114](../../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint selection in two groups):
the assessor is chosen by validation image-level AUC, the drawer by validation Dice on positives. R3's
assessor epoch 18 carries the "possibly undertrained" flag of DEC-115 rule 6.4 (epoch 18 or later).

- The epic 3 sample file version 1 of dataset 261023 (plain style; see the
  [split record](../../datasets/261023/spot_e3_split.md)), read only, with the user's ok: image-level
  states, datasource groups, the four parts of the negatives.
- The official report (`sonoai.evaluation.epic3_report`) was run on the checkpoint pair of each run
  (intervals over datasource groups, cirrhosis bar, per-group tables, confusion matrices). Its output
  files are not stored; `official.py` in the scripts folder makes them again in about 2.5 minutes.
- Not read: images, checkpoints. Test was used only at the checkpoint pair of each run (the test rule of
  DEC-115 rule 6.2); everything about training behaviour used validation and train only.
- One slip, told to the user at the time: an early script printed the test rows of every epoch for R1 to
  R3. No number in this note comes from those rows, and the saved script reads validation and train only.

## 1. The bar ([DEC-112](../../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics, rules 4 and 5): not met by any run

Threshold fixed on validation (highest with validation sensitivity at least 0.80). Values on test with 95%
intervals from a bootstrap over datasource groups (2,000 replicates).

| Item | Measure (n, groups) | R1 stretch s0 | R2 fit s0 | R3 stretch s1 | R4 fit s1 | Bar |
|---|---|---|---|---|---|---|
| any spot class | AUC (440 pos, 1,765 neg) | 0.852 (0.790 to 0.924) | 0.888 (0.780 to 0.934) | 0.821 (0.749 to 0.910) | 0.881 (0.778 to 0.922) | none |
| | sensitivity (440, 11 groups) | 0.895 (0.860 to 0.947) | 0.893 (0.763 to 0.923) | 0.889 (0.831 to 0.949) | 0.905 (0.730 to 0.948) | >= 0.80: met |
| | specificity (1,765, 11 groups) | 0.598 (0.484 to 0.695) | 0.671 (0.615 to 0.741) | 0.440 (0.318 to 0.520) | 0.630 (0.545 to 0.777) | >= 0.90: not met |
| | specificity, validation minus test | +0.116 | +0.183 | +0.309 | +0.176 | <= 0.10: not met |
| | specificity on cirrhosis negatives (105, 8 groups) | 0.629 | 0.610 | 0.324 | 0.667 | >= 0.80: not met |
| hepatoma | AUC (257 pos, 2,005 neg) | 0.922 (0.883 to 0.962) | 0.932 (0.912 to 0.967) | 0.873 (0.759 to 0.967) | 0.917 (0.863 to 0.954) | none |
| | sensitivity (257, 7 groups) | 0.922 (0.873 to 0.958) | 0.918 (0.898 to 0.958) | 0.860 (0.684 to 0.969) | 0.930 (0.812 to 0.950) | >= 0.80: met |
| | specificity (2,005, 11 groups) | 0.750 (0.684 to 0.873) | 0.783 (0.743 to 0.871) | 0.718 (0.626 to 0.808) | 0.668 (0.583 to 0.818) | >= 0.90: not met |
| | specificity, validation minus test | +0.060 | +0.100 | +0.095 | +0.216 | <= 0.10: met, not met, met, not met |
| | specificity on cirrhosis negatives (105, 8 groups) | 0.695 | 0.752 | 0.638 | 0.638 | >= 0.80: not met |

Table 1. Bar items at the assessor checkpoint (the checkpoint chosen for the image-level score; epochs 11,
10, 18, 10). Sensitivity gaps are negative in all runs (test above validation).

## 2. Outline scores (drawer checkpoint, test)

| Class (n positive, groups) | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| hepatoma (257, 7) | 0.507 (0.346 to 0.783) | 0.570 (0.509 to 0.790) | 0.458 (0.258 to 0.766) | 0.581 (0.328 to 0.720) |
| hemangioma (78, 2) | 0.170 | 0.281 | 0.108 | 0.325 |
| hepatic cyst (31, 2) | 0.266 | 0.390 | 0.000 | 0.382 |
| hepatic stone (83, 10) | 0.421 | 0.393 | 0.363 | 0.374 |
| ascites (31, 3) | 0.791 | 0.798 | 0.813 | 0.825 |

Table 2. Mean Dice on samples positive with an outline. Classes with positives in fewer than 5 groups have
no reliable interval. No bar on Dice in epic 3.

Where a hepatoma is hit, the outline is fair (median Dice 0.71 to 0.77 in R1 to R3); the low means come
from positives with nothing drawn (hepatoma 14 to 24%, hemangioma 55 to 77% in R1 to R3).

## 3. Stretch against fit-scale, two seeds each

| Measure | Stretch (R1, R3) | Fit-scale (R2, R4) | Gap of means | Seed gaps |
|---|---|---|---|---|
| any spot AUC, validation | 0.859, 0.869 | 0.903, 0.877 | +0.026 | 0.010, 0.026 |
| hepatoma AUC, validation | 0.889, 0.890 | 0.914, 0.902 | +0.019 | 0.001, 0.012 |
| any spot AUC, test | 0.852, 0.821 | 0.888, 0.881 | +0.048 | 0.031, 0.007 |
| hepatoma AUC, test | 0.922, 0.873 | 0.932, 0.917 | +0.027 | 0.049, 0.015 |
| any spot specificity, test | 0.598, 0.440 | 0.671, 0.630 | +0.132 | 0.158, 0.041 |
| hepatoma specificity, test | 0.750, 0.718 | 0.783, 0.668 | -0.009 | 0.032, 0.115 |
| hepatoma Dice, test | 0.507, 0.458 | 0.570, 0.581 | +0.093 | 0.049, 0.011 |
| hemangioma Dice, test | 0.170, 0.108 | 0.281, 0.325 | +0.164 | 0.062, 0.044 |
| hepatic stone Dice, test | 0.421, 0.363 | 0.393, 0.374 | -0.009 | 0.058, 0.019 |

Table 3. Fit-scale is better on most test measures; on validation the gap is about as large as the seed gap; on hepatoma specificity and stone
Dice there is no difference. The comparison record of [TASK-363](../../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md) (stretch against fit-scale) decides.

## 4. Findings that explain the scores

### 4.1 Lesions come from very few datasource groups

| Split | Samples (groups) | Hepatoma positives (groups; share in the largest) | Hemangioma | Hepatic cyst | Hepatic stone |
|---|---|---|---|---|---|
| train | 11,329 (30) | 967 (9; 0.52) | 103 (9; 0.53) | 64 (8; 0.55) | 184 (20; 0.26) |
| validation | 2,426 (14) | 193 (2; 0.68) | 22 (2; 0.73) | 19 (2; 0.89) | 31 (8; 0.29) |
| test | 2,421 (11) | 257 (7; 0.50) | 79 (2; 0.90) | 33 (2; 0.82) | 83 (10; 0.43) |

Table 4. Image-level positives per split, the groups holding them and the share of the largest group.

- In train, 3 groups in which at least half the samples are hepatoma positive hold 71% of the hepatoma
  positives (962 samples). One validation group is of that kind (194 samples, 132 hepatoma positives).
- In that validation group every run flags nearly everything: hepatoma sensitivity 0.95 to 0.99, specificity
  0.13 to 0.21 on its 61 negatives.
- In the other validation group with hepatomas (the largest group, 61 positives) every run misses most:
  sensitivity 0.39 to 0.49, nothing drawn on 70 to 82%, Dice 0.11 to 0.16. Its lesions are not smaller (median
  outline 2.4 to 3.1% of the image against 1.1%). On test, sensitivity does not depend on lesion size.
- Reading: the model does well on groups that look like the lesion-rich training groups and poorly
  elsewhere. Whether it uses the look of a group (device, burnt-in marks) is not proven; I may not look at
  images.

### 4.2 The validation threshold is far too low for test (hepatoma)

To reach 0.80 sensitivity on validation, the threshold must also catch 44% of the hard validation group, so
it lands at 0.02 to 0.11 (R3: 0.002). Diagnostic only, not a valid result (threshold fitted on test):

| Run | Threshold from validation | Test specificity at it | Threshold giving test sensitivity 0.80 | Test specificity at it |
|---|---|---|---|---|
| R1 | 0.067 | 0.750 | 0.466 | 0.886 |
| R2 | 0.113 | 0.783 | 0.616 | 0.919 |
| R3 | 0.002 | 0.718 | 0.005 | 0.797 |
| R4 | 0.022 | 0.668 | 0.435 | 0.906 |

Table 5. Hepatoma. For any spot class the same diagnostic gives 0.752, 0.838, 0.674, 0.830: there the
ranking itself is also too weak.

### 4.3 What the false alarms are

- Spread evenly over the four parts of the negatives (any spot class, test, R2: cirrhosis 0.610,
  other diffuse 0.670, none 0.686, not known 0.661 specificity) and over groups. Not a cirrhosis problem.
- Mostly tiny or faint: of the any-spot false alarms on test, 30 to 43% have no pixel predicted as a spot
  class (85% in R3), 59 to 69% have less than 0.1% of the image predicted, 88 to 93% less than 1%.
- Leading class among them: hepatic stone 39 to 63%, hepatoma 30 to 40%.
- The loss hardly sees them. Checked on synthetic tensors: a 16 x 16 pixel false blob with hepatoma
  probability 0.3 on a lesion-free image changes the Dice part by 0.00001 and gets about 5,000 times less
  Dice gradient than a missed true lesion of that size; the cross-entropy part averages it over 262,144
  pixels. The image-level score (mean of the 50 highest probabilities) reacts to exactly such a blob.
- Other image scores are not better on validation (AUC of the maximum and of the pixel count are lower).

### 4.4 Training adds little to image-level detection, then overfits

- Validation hepatoma AUC after epoch 1 (encoder still frozen): 0.83 to 0.88. Best later: 0.91. Any spot:
  0.78 to 0.83, later 0.88 to 0.90.
- Validation hepatoma Dice peaks at epochs 6 to 13 and falls after (R1: 0.49 at epoch 11, 0.36 at 20), while
  train Dice rises to 0.91.
- Hemangioma, cyst and stone have train Dice 0.00 at epoch 5, then 0.72 to 0.92 at epoch 20: late start,
  then memorised. In R3 the train Dice of hepatic cyst is 0.00 at every evaluated epoch; section 4.7 shows
  why (its cyst pixels are predicted as hemangioma).
- Validation specificity at sensitivity 0.80 moves between epochs 8 and 20 from 0.70 to 0.86 (R1, hepatoma):
  the checkpoint choice is partly luck.

### 4.5 Would single-class training solve it? No

- Hepatoma false alarms on samples positive for another spot class: 72 to 104 of 435 to 665. If none of
  them happened, test specificity would rise from 0.750, 0.783, 0.718, 0.668 to 0.791, 0.828, 0.754, 0.720.
  The bar is 0.90.
- Hepatoma specificity on samples negative for all four spot classes is 0.787, 0.824, 0.737, 0.705: most
  false alarms are on images without any lesion.
- Missed hemangioma pixels go to background (0.56 to 0.86), not mainly to hepatoma (0.08 to 0.32).
- The Dice part of the loss is already computed per class; only the cross-entropy part couples the classes.
- A cyst-only model would train on 64 outlines from 8 groups and lose what it shares with hepatoma.

### 4.6 Averaging (validation only)

- Averaging the scores of two seeds: hepatoma validation specificity at sensitivity 0.80 goes from 0.883 and
  0.884 to 0.898 (fit-scale), any spot from 0.854 and 0.806 to 0.861.
- Averaging the scores of epochs 9 to 13 of one run gives about the level of the best single epoch (hepatoma
  AUC 0.898 to 0.916), without having to pick it.

### 4.7 Why the rare classes start late (train and validation only)

- The sampler already repeats them (repeat-factor sampling, t = 0.2; `sampler.json` of each run): a batch of
  32 holds on average 4.0 hepatoma, 1.2 hemangioma, 0.9 hepatic cyst and 1.6 hepatic stone images. One cyst
  image is drawn about 5.0 times per epoch, about 101 times in 20 epochs (hemangioma 4.0 and 79, stone 3.0
  and 59, hepatoma 1.3 and 26). Corrected on 2026-12-03: the first version of this note said about 6 times
  and 119 times for a cyst image, which was the repeat factor (5.95), not the expected number of draws.
- At train epoch 5 no pixel is predicted as a rare class. Hemangioma pixels are predicted hepatoma (0.45 to
  0.64) or background (0.27 to 0.55); cyst pixels background (0.63 to 0.81) or hepatoma (0.19 to 0.36); stone
  pixels background (0.95 to 0.98). The model first calls every mass hepatoma; the rare classes split off
  between epochs 5 and 10.
- In R3 the split went wrong: cyst pixels are predicted hemangioma (0.83 at epoch 10, 0.93 at epoch 20). R3
  learned cysts under the hemangioma output (an earlier version of 4.4 said "R3 never learns hepatic cyst").
- The image-level score does not start late: validation AUC at epoch 5 is 0.90 to 0.93 for hemangioma, 0.75
  to 0.89 for cyst, 0.66 to 0.81 for stone. The late start concerns the outline (Dice), which has no bar.
- Train Dice at epochs 5, 10, 15, 20 in R1: hemangioma 0.00, 0.46, 0.90, 0.91; hepatic cyst 0.00, 0.76,
  0.90, 0.92; hepatic stone 0.00, 0.50, 0.71, 0.74. Test Dice of hemangioma is 0.11 to 0.33 (Table 2): the
  outlines are memorised, not learned.
- Stones are tiny: 79 to 82 of the 83 test stones with an outline cover under 0.5% of the image.
- Epic 1 comparison of six recipes at seed 0 ([EXP-005](../../experiments/EXP-005-epic1-six-recipes-seed0.md)): the three DINOv3 decoders gave liver Dice 0.897 to
  0.907, the pretrained TransUNet 0.891, the two models from scratch 0.776 and 0.836. Pretraining mattered,
  the architecture little.

### 4.8 How short the data is (added 2026-12-03)

| Class | Train positives (groups; effective groups) | Validation | Test |
|---|---|---|---|
| hepatoma | 967 (9; 3.1) | 193 (2; 1.8) | 257 (7; 2.9) |
| hemangioma | 103 (9; 3.1) | 22 (2; 1.7) | 79 (2; 1.2) |
| hepatic cyst | 64 (8; 3.0) | 19 (2; 1.2) | 33 (2; 1.4) |
| hepatic stone | 184 (20; 6.8) | 31 (8; 5.1) | 83 (10; 3.7) |
| any spot class | 1,243 (20; 3.9) | 261 (8; 2.2) | 440 (11; 3.0) |

Table 7. Image-level positives per split, the datasource groups that hold them and the effective number of
groups: 1 divided by the sum of the squared group shares, so the positives are spread as if they came
equally from that many groups.

- The shortage is in groups more than in images: hepatoma has 967 train positives, spread like 3 groups.
- 10 of the 30 train groups (318 samples) hold no spot positive at all.
- Negatives are not short: 9,821 train samples are negative for all four spot classes.
- The 3 train groups in which at least half the samples are hepatoma positive (rates 0.61, 0.70, 0.85)
  hold 962 samples and only 267 hepatoma negatives.

### 4.9 The hepatoma score sits at a different level in each validation group (added 2026-12-03)

Validation only, assessor checkpoint; ranges over R1 to R4. Thresholds were 0.002 to 0.113.

| Validation group | Hepatoma positives / negatives | Median score of positives | Median score of negatives | AUC inside the group | Sensitivity / specificity at the threshold |
|---|---|---|---|---|---|
| lesion-rich group | 132 / 61 | 0.97 to 0.99 | 0.27 to 0.65 | 0.72 to 0.80 | 0.95 to 0.99 / 0.13 to 0.21 |
| largest group | 61 / 1,431 | 0.002 to 0.042 | 0.000 to 0.004 | 0.75 to 0.79 | 0.39 to 0.49 / 0.86 to 0.92 |
| other 12 groups | 0 / 670 | none | 0.000 to 0.009 | none | none / 0.72 to 0.89 |

Table 8. Hepatoma score per validation group.

- Inside each group the score ranks positives above negatives about equally well. What differs is the
  level: a lesion-free image of the lesion-rich group scores above a true hepatoma of the largest group.
- Among negatives only, the hepatoma score tells "is from the lesion-rich group" with AUC 0.90 to 0.95.
- The pooled validation AUC (0.89 to 0.91) is therefore higher than the AUC inside a group; part of it
  comes from telling groups apart. This refines 4.1: in the largest group the model does not rank worse,
  it scores lower.
- Two explanations that this analysis cannot separate: a shortcut learned from the lesion-rich train
  groups (4.8, last point), or harder negatives. Of the 61 negatives of the lesion-rich validation group,
  36 are cirrhosis negatives and 18 are positive for another spot class.

### 4.10 Samples that all four runs get wrong (added 2026-12-03)

Validation and test at the checkpoint pair, train at epoch 20 (the last train evaluation).

| Error made by all four runs | Train | Validation | Test |
|---|---|---|---|
| hepatoma positive missed (score under the run's threshold) | 0 of 967 (0%) | 23 of 193 (11.9%) | 8 of 257 (3.1%) |
| hepatoma outline with Dice under 0.1 | 0 of 967 (0%) | 52 of 193 (26.9%) | 25 of 257 (9.7%) |
| hepatoma negative flagged | 145 of 10,139 (1.4%) | 133 of 2,162 (6.2%) | 232 of 2,005 (11.6%) |
| any-spot negative flagged | 343 of 9,821 (3.5%) | 160 of 2,070 (7.7%) | 298 of 1,765 (16.9%) |

Table 9. Samples wrong in all four runs. If the runs erred independently, every hepatoma cell would be at
most 0.5% and the any-spot test cell 2.7%.

- Of one run's false alarms, 34% to 43% are shared by all four runs; of one run's missed hepatomas, 61%
  on validation and 34% on test. Rank correlation of the hepatoma score between two runs: 0.73 to 0.87 on
  positives, 0.58 to 0.61 on validation and test negatives, 0.32 on train negatives.
- Rare-class outlines on test with Dice under 0.1 in all four runs: 34 of 78 hemangiomas, 8 of 31 cysts,
  20 of 83 stones.
- Train positives: every labelled lesion is fitted at epoch 20, so a wrong positive label would be
  memorised and cannot be found this way.
- Train negatives: 190 samples negative for all four spot classes keep an any-spot score of 0.5 or more
  in all four runs. The leading class is hepatic stone for 152 of them (hepatoma 17, cyst 16, hemangioma
  5), the same class in all four runs for 90%; the predicted spot is tiny (median 0.06% of the image).
  Train has 184 labelled stones. These are unlabelled stones or look-alikes; only a reader can tell.
- Missed hepatomas on validation are a group effect: 47 score under 0.5 in all four runs, 40 of them in
  the largest group (66% of its 61 positives); their outlines are not small (median 3.4% of the image
  against 1.4%).
- Common false alarms on validation are mostly hard negatives: of the 30 hepatoma negatives that score
  0.5 or more in all four runs, 47% are cirrhosis negatives (3% of all negatives) and 30% are positive
  for another spot class. On test, 18 hepatoma negatives (0.9%) get a hepatoma drawing of at least 0.5%
  of the image in all four runs.
- Limit: the four runs share data, model and recipe. A common error shows a systematic cause, not
  necessarily a wrong label.
- Follow-up: a review list of the 190 train negatives with 60 control samples was written as a table
  (dataset record [spot_e3_flagged_negatives.md](../../datasets/261023/spot_e3_flagged_negatives.md));
  [TASK-396](../../../backlog/tasks/task-396%20-%20Epic-3-reader-review-of-the-train-negatives-that-all-four-runs-flag-Label-Studio-project-of-kind-spot_review-on-machine01-host-pull-the-result-dataset-record.md) (reader review of the train negatives that all four runs flag) carries the review. Test and
  validation samples are not on the list.

## Scripts

In the code repo, folder [scripts/analysis/epic3_r1_r4/](../../../scripts/analysis/epic3_r1_r4/README.md);
its README says which script is the source of which table or section. They read the run folders and, for
six of them, the sample file, and print aggregates only; `review_list.py --write` also wrote one table.

| Part of this note | Script |
|---|---|
| Tables 1 to 3; the four parts of the negatives in 4.3 | `official.py` |
| Table 4, Table 5, sections 4.1, 4.2, 4.3, 4.5, 4.6 | `deep.py` |
| Section 4.1: outline size, the two validation groups with hepatomas | `sizes.py` |
| Section 4.4: curves on validation and train | `curves.py` |
| Section 2 text; pixel confusion in 4.5 | `persample.py` |
| Section 4.3: the loss on a small false blob (synthetic tensors) | `loss_blob_check.py` |
| Section 4.7 | `late_start.py` |
| Sections 4.8 and 4.9 | `groups.py` |
| Section 4.10 | `agreement.py`; the review list: `review_list.py` |

Table 6. Source script of each part. Checked on 2026-12-03: the saved scripts gave the same output as the
session's working scripts (`deep.py`, `sizes.py`, and `persample.py` and `false_alarms.py` for R1 to R3,
line by line; the official report of R4 value by value).
