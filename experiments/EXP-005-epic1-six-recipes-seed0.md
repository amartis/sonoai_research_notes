---
id: EXP-005
title: Epic 1 six recipes at seed 0 on RunPod - no recipe meets all pass levels on unseen datasource groups
status: done
created: 2026-11-30
from: [DEC-080, DEC-077, DEC-076, DEC-079]
related: [DEC-130, DEC-065, DIS-049]
---
# EXP-005: Epic 1 six recipes at seed 0

Board task: [TASK-197](../../backlog/tasks/task-197%20-%20Epic-1-runs-on-RunPod-R1-to-R6-at-seed-0-then-seeds-1-and-2-of-the-best-recipe-shift-test-EXP-record-with-the-DEC-076-verdict-per-recipe-DEC-080.md) (epic 1 runs on RunPod).

- Date: runs 2026-11-24; analysis 2026-11-30
- Code commit: not recorded (the pod copy has no `.git`, so `meta.json` holds no commit)
- Config: `configs/train/recipes/seg_anatomy_v2/` (recipes R1 to R6) and their plans in `configs/train/plans/seg_anatomy_v2/`
- Runs: `261120_epic1.r1_transunet_in21k/261120_runpod_a100_r1/261124-014259`, `261120_epic1.r2_transunet_scratch/261120_runpod_a100_r2/261124-090449`, `261120_epic1.r3_resenc_unet_scratch/261120_runpod_a100_r3/261124-110614`, `261120_epic1.r4_dinov3_mlp/261120_runpod_a100_r4/261124-032858`, `261120_epic1.r5_dinov3_unet/261120_runpod_a100_r5/261124-051429`, `261120_epic1.r6_dinov3_upernet/261120_runpod_a100_r6/261124-065913`
- Data: dataset version 261023 (enc1 on RunPod), sample file `anatomy_e1_samples_v3` (sha256 `fdf85557...fa32`,
  the same in all six runs and in this report): train 14,836, val 3,007, test 2,168 samples; test is 11 datasource
  groups not in train or val

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md)).

## Question / hypothesis

Does any of the six recipes of [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 model choice) meet the epic 1 pass levels ([DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md), epic 1 mission)
on datasource groups not seen in training? The verdict of each recipe at seed 0 was fixed in advance
(confirmatory). Comparisons between recipes are exploratory.

## Setup

R1 to R6 are the recipes of DEC-077 Table 1 (Table 1 below gives model and starting weights). Optimisation
([DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) Table 1): R1 to R3 SGD (momentum 0.9, Nesterov, lr 1e-3, weight decay 1e-4, poly schedule); R4 to R6
AdamW (head lr 1e-3, encoder 0.01 x head with layer factor 0.9, weight decay 1e-2, cosine, encoder frozen 1,000
steps then warmed up over 1,000, clipping 1.0). All: loss `leaf_dice_ce` 0.5/0.5, augmentation `us_bright_v1`
with the `percentile_v1` normalisation, batch 32, fp32, 30 epochs, seed 0. Checkpoint selected on val
([DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) rule 3). Seeds 1 and 2 were not run ([DEC-130](../decisions/DEC-130-epic1-seeds-1-and-2-skipped.md), seeds skipped).

## Results

**No recipe meets all pass levels, so the epic's success rule (DEC-077 rule 5.2: at least one recipe meets W1, W2
and W3) is not met.**

Table 1. Runs, one per recipe at seed 0, 30 epochs, on one RunPod A100 80 GB: epoch selected on val, mean
wall-clock time per epoch (evaluation included), total time, and cost estimated at $2.19/h (the rate used in
[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model and optimisation; not a bill, pod setup excluded).

| Recipe | Model and weights at start | Selected epoch (of 30) | Min per epoch | Total, h | Cost estimate, $ |
|---|---|---|---|---|---|
| R1 | `transunet`, ImageNet-21k | 30 (possibly undertrained) | 3.4 | 1.68 | 3.7 |
| R2 | `transunet`, from scratch | 30 (possibly undertrained) | 3.5 | 1.77 | 3.9 |
| R3 | `resenc_unet`, from scratch | 30 (possibly undertrained) | 2.1 | 1.05 | 2.3 |
| R4 | DINOv3 ConvNeXt-B, MLP decoder | 15 | 3.3 | 1.65 | 3.6 |
| R5 | DINOv3 ConvNeXt-B, U-Net-style decoder | 17 | 3.2 | 1.60 | 3.5 |
| R6 | DINOv3 ConvNeXt-B, UPerNet decoder | 19 | 3.9 | 1.94 | 4.2 |

Table 2. W1 (mean Dice on samples where the organ is present) per organ, test, value (95% CI, cluster bootstrap, 2,000 replicates, seed 0;
test clusters are 11 datasource groups, val clusters images) and the DEC-076 rule 5 result. n test samples: liver 1,617, kidney 1,063, stomach 367, gallbladder 268. Pass level: liver >= 0.85, kidney >= 0.70, stomach >= 0.70, gallbladder >= 0.70.

| Recipe | liver | kidney | stomach | gallbladder |
|---|---|---|---|---|
| R1 | 0.891 (0.861 to 0.914): met | 0.879 (0.839 to 0.896): met | 0.605 (0.460 to 0.728): not met | 0.734 (0.675 to 0.835): met, but the 95% CI lower bound is on the wrong side of the bar |
| R2 | 0.836 (0.795 to 0.862): not met | 0.754 (0.706 to 0.795): met | 0.479 (0.415 to 0.524): not met | 0.589 (0.514 to 0.740): not met |
| R3 | 0.776 (0.694 to 0.815): not met | 0.671 (0.612 to 0.721): not met | 0.049 (0.010 to 0.100): not met | 0.000 (0.000 to 0.000): not met |
| R4 | 0.907 (0.877 to 0.928): met | 0.910 (0.873 to 0.923): met | 0.618 (0.391 to 0.750): not met | 0.838 (0.803 to 0.883): met |
| R5 | 0.898 (0.851 to 0.927): met | 0.912 (0.881 to 0.924): met | 0.565 (0.383 to 0.754): not met | 0.835 (0.810 to 0.884): met |
| R6 | 0.897 (0.851 to 0.926): met | 0.904 (0.866 to 0.918): met | 0.571 (0.407 to 0.757): not met | 0.824 (0.789 to 0.892): met |

Table 3. W2 (share of samples with the organ closed absent that have 0 predicted pixels) per organ, test, value (95% CI, cluster bootstrap, 2,000 replicates, seed 0;
test clusters are 11 datasource groups, val clusters images) and the DEC-076 rule 5 result. n test samples: liver 543, kidney 718, stomach 1,512, gallbladder 1,495. Pass level: liver >= 0.90, kidney >= 0.90, stomach >= 0.90, gallbladder >= 0.90.

| Recipe | liver | kidney | stomach | gallbladder |
|---|---|---|---|---|
| R1 | 0.527 (0.306 to 0.573): not met | 0.900 (0.556 to 0.956): not met | 0.657 (0.453 to 0.857): not met | 0.950 (0.929 to 0.971): met |
| R2 | 0.053 (0.018 to 0.076): not met | 0.642 (0.333 to 0.851): not met | 0.466 (0.291 to 0.752): not met | 0.830 (0.707 to 0.927): not met |
| R3 | 0.000 (0.000 to 0.000): not met | 0.058 (0.000 to 0.170): not met | 0.440 (0.252 to 0.734): not met | 1.000 (1.000 to 1.000): met |
| R4 | 0.584 (0.435 to 0.677): not met | 0.951 (0.609 to 1.000): met, but the 95% CI lower bound is on the wrong side of the bar | 0.714 (0.486 to 0.921): not met | 0.941 (0.926 to 0.971): met |
| R5 | 0.670 (0.415 to 0.803): not met | 0.942 (0.526 to 0.973): met, but the 95% CI lower bound is on the wrong side of the bar | 0.767 (0.599 to 0.923): not met | 0.944 (0.933 to 0.966): met |
| R6 | 0.569 (0.324 to 0.733): not met | 0.857 (0.455 to 0.949): not met | 0.778 (0.619 to 0.933): not met | 0.958 (0.946 to 0.974): met |

Table 4. W3 (W1 on val minus W1 on test) per organ, val minus test, value (95% CI, cluster bootstrap, 2,000 replicates, seed 0;
test clusters are 11 datasource groups, val clusters images) and the DEC-076 rule 5 result. Pass level: liver <= 0.10, kidney <= 0.10, stomach <= 0.10, gallbladder <= 0.10.

| Recipe | liver | kidney | stomach | gallbladder |
|---|---|---|---|---|
| R1 | 0.023 (-0.003 to 0.051): met | 0.041 (0.023 to 0.080): met | 0.141 (0.020 to 0.279): not met | 0.003 (-0.097 to 0.069): met |
| R2 | 0.046 (0.020 to 0.086): met | 0.130 (0.088 to 0.180): not met | 0.216 (0.163 to 0.285): not met | 0.025 (-0.129 to 0.109): met, but the 95% CI upper bound is on the wrong side of the bar |
| R3 | 0.061 (0.022 to 0.139): met, but the 95% CI upper bound is on the wrong side of the bar | 0.126 (0.075 to 0.186): not met | 0.156 (0.098 to 0.201): not met | 0.000 (0.000 to 0.000): met |
| R4 | 0.019 (-0.004 to 0.049): met | 0.022 (0.008 to 0.061): met | 0.155 (0.026 to 0.374): not met | 0.007 (-0.040 to 0.047): met |
| R5 | 0.025 (-0.006 to 0.072): met | 0.021 (0.008 to 0.053): met | 0.199 (0.017 to 0.386): not met | 0.008 (-0.045 to 0.042): met |
| R6 | 0.030 (-0.001 to 0.076): met | 0.026 (0.011 to 0.065): met | 0.201 (0.016 to 0.377): not met | 0.022 (-0.049 to 0.066): met |

Table 5. Verdict per recipe: criteria not met (point estimate), of the 12 (3 criteria x 4 organs), and the val mean
W1 over the four organs.

| Recipe | Val mean W1 | All criteria met | Not met |
|---|---|---|---|
| R1 | 0.82900 | no | 5: W1 stomach, W2 liver, W2 kidney, W2 stomach, W3 stomach |
| R2 | 0.76921 | no | 9: W1 liver, W1 stomach, W1 gallbladder, W2 liver, W2 kidney, W2 stomach, W2 gallbladder, W3 kidney, W3 stomach |
| R3 | 0.46002 | no | 9: W1 liver, W1 kidney, W1 stomach, W1 gallbladder, W2 liver, W2 kidney, W2 stomach, W3 kidney, W3 stomach |
| R4 | 0.86890 | no | 4: W1 stomach, W2 liver, W2 stomach, W3 stomach |
| R5 | 0.86546 | no | 4: W1 stomach, W2 liver, W2 stomach, W3 stomach |
| R6 | 0.86865 | no | 5: W1 stomach, W2 liver, W2 kidney, W2 stomach, W3 stomach |

Table 6. Brightness shift test ([DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md) rule 3, report only), test split: for each organ the largest drop,
unchanged read minus shifted read, over the 10 levels of grid bright_grid_v1, with its 95% CI (paired cluster
bootstrap over datasource groups) and the level. A positive drop is a worse score. The largest of 10 levels is
picked after seeing them; all levels are in the appendix.

| Recipe | Measure | liver | kidney | stomach | gallbladder |
|---|---|---|---|---|---|
| R1 | W1 | 0.016 (0.010 to 0.029) at `offset_-0.2` | 0.018 (0.008 to 0.036) at `offset_-0.2` | 0.039 (0.005 to 0.067) at `gamma_2.0` | 0.028 (0.008 to 0.084) at `offset_-0.2` |
| R1 | W2 | 0.061 (-0.005 to 0.229) at `offset_-0.2` | 0.056 (-0.048 to 0.062) at `offset_-0.2` | 0.042 (-0.006 to 0.077) at `gamma_0.5` | 0.020 (0.012 to 0.033) at `offset_-0.2` |
| R2 | W1 | 0.036 (0.024 to 0.063) at `offset_-0.2` | 0.068 (0.050 to 0.079) at `gamma_0.5` | 0.134 (0.092 to 0.167) at `gamma_2.0` | 0.170 (0.122 to 0.258) at `gamma_2.0` |
| R2 | W2 | 0.033 (0.000 to 0.052) at `gamma_0.5` | 0.136 (0.067 to 0.216) at `offset_-0.2` | 0.023 (-0.050 to 0.095) at `gamma_0.5` | 0.062 (-0.056 to 0.171) at `offset_-0.2` |
| R3 | W1 | 0.072 (0.044 to 0.120) at `offset_-0.2` | 0.140 (0.124 to 0.157) at `offset_-0.2` | 0.031 (0.010 to 0.047) at `gamma_0.5` | 0.000 (0.000 to 0.000) at `gain_0.5` |
| R3 | W2 | 0.000 (0.000 to 0.000) at `gain_0.5` | 0.040 (0.000 to 0.132) at `offset_-0.2` | 0.373 (0.231 to 0.618) at `gamma_2.0` | 0.000 (0.000 to 0.000) at `gain_0.5` |
| R4 | W1 | 0.006 (0.003 to 0.013) at `offset_-0.2` | 0.009 (0.005 to 0.021) at `offset_-0.2` | 0.003 (-0.007 to 0.018) at `gain_2.0` | 0.024 (0.004 to 0.058) at `offset_-0.2` |
| R4 | W2 | 0.026 (0.003 to 0.128) at `gain_2.0` | 0.022 (0.000 to 0.056) at `offset_-0.2` | 0.028 (0.015 to 0.053) at `offset_-0.2` | 0.003 (-0.010 to 0.037) at `offset_-0.2` |
| R5 | W1 | 0.008 (0.001 to 0.020) at `offset_-0.2` | 0.010 (0.004 to 0.018) at `offset_-0.2` | 0.003 (-0.004 to 0.011) at `gain_2.0` | 0.012 (-0.000 to 0.028) at `offset_-0.2` |
| R5 | W2 | 0.050 (-0.024 to 0.066) at `offset_-0.2` | 0.018 (-0.020 to 0.028) at `gamma_0.5` | 0.042 (0.021 to 0.057) at `offset_-0.2` | 0.003 (0.000 to 0.015) at `offset_-0.2` |
| R6 | W1 | 0.010 (0.005 to 0.020) at `offset_-0.2` | 0.007 (0.004 to 0.011) at `offset_-0.2` | 0.004 (-0.008 to 0.027) at `gain_2.0` | 0.015 (0.006 to 0.032) at `offset_-0.2` |
| R6 | W2 | 0.015 (-0.036 to 0.060) at `offset_-0.2` | 0.117 (-0.119 to 0.140) at `gamma_0.5` | 0.034 (0.009 to 0.061) at `offset_-0.2` | 0.003 (0.002 to 0.007) at `gain_2.0` |

## Analysis

- By point estimate, all six recipes miss stomach W1, stomach W2 and stomach W3 (Tables 2 to 4). R4, R5 and
  R6 meet the W1 pass level on liver, kidney and gallbladder; Table 5 lists every miss.
- **Caveat on liver W2** ([DIS-049](../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md), low test liver W2 of R1 and R4): R1 and R4 are far lower on test than on
  val (0.860 and 0.929 on val) and fail on largely the same test liver negatives, almost all kidney views; a
  label error is suspected, not shown. The audit ([TASK-232](../../backlog/tasks/task-232%20-%20Liver-negative-audit-of-the-TASK-197-runs-R1-and-R4-failure-rate-per-datasource-group-and-spleen-state-on-val-and-test-and-a-training-dynamics-count-of-train-liver-negatives-fit-late-or-never-aggregate-dataset-record-DIS-049.md)) and the blinded re-read ([TASK-233](../../backlog/tasks/task-233%20-%20Blinded-re-read-of-test-liver-negatives-in-Label-Studio-40-both-fail-and-40-both-pass-samples-of-R1-and-R4-no-model-output-liver-visible-spleen-visible-kidney-side-dataset-record-DIS-049.md)) are not done.
- R1, R2 and R3 were selected at epoch 30, so DEC-080 rule 4 flags them as possibly undertrained; R2 and R3
  do not judge their architectures.
- R4 has the highest val mean W1 (Table 5). The gap to R6 is small and has one seed each.
- R1 against R4 to R6 differs in model and optimiser, so it does not say which made the difference.
- Further exploratory reading of these runs: [six-runs note](../journal/2026/2026-11-24-epic1-six-runs-analysis-claude.md).

## Limitations

- One seed per recipe: run-to-run variation is unknown (seeds 1 and 2 skipped, DEC-130).
- 11 test datasource groups; several intervals are wide, and a group-level label problem can move W2 a lot.
- Reference labels are the project's annotations; the liver-negative labels are in question (above).
- No paired intervals between recipes in this record.

## Conclusion and next steps

The epic 1 bar is not met by any of the six recipes at seed 0. What follows is the user's decision in a consult
session: the liver-negative audit and re-read, and the options of [DIS-052](../discussions/DIS-052-epic1-next-recipes-after-six-seed0-runs.md) (next epic 1 recipes).

## Reporting checklist

- [x] Data: counts per split here and per organ in the tables; inclusion rules in the dataset records of the sample file
- [x] Split by datasource group for test; val split by image; test not used for selection
- [ ] Reference standard: who labelled and how disagreements were resolved is not restated here
- [x] Model and training: recipes, preprocessing, augmentation, seed
- [x] Metrics with 95% CI (cluster bootstrap); the pass level is the baseline
- [x] Operating point: argmax prediction, 0 pixels for "absent"; no threshold fitted
- [x] Subgroups: per datasource group in the appendix
- [x] Limitations, and which parts are confirmatory

## Appendix: full tables per recipe

Output of the epic 1 report and the test table of the brightness shift report. Datasource groups are ranks
(G1 is the largest), per split.

### R1: `transunet`, ImageNet-21k

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.913 (0.909 to 0.917) | 2,288 | 0.860 (0.831 to 0.886) | 630 | 0.870 (0.842 to 0.895) | 0.930 (0.909 to 0.950) |
| liver | test | 0.891 (0.861 to 0.914) | 1,617 | 0.527 (0.306 to 0.573) | 543 | 0.564 (0.306 to 0.612) | 0.722 (0.386 to 0.758) |
| kidney | val | 0.920 (0.915 to 0.924) | 1,486 | 0.919 (0.900 to 0.937) | 836 | 0.934 (0.917 to 0.950) | 0.959 (0.946 to 0.972) |
| kidney | test | 0.879 (0.839 to 0.896) | 1,063 | 0.900 (0.556 to 0.956) | 718 | 0.919 (0.639 to 0.971) | 0.958 (0.774 to 1.000) |
| stomach | val | 0.746 (0.727 to 0.765) | 539 | 0.889 (0.874 to 0.904) | 1,617 | 0.905 (0.891 to 0.920) | 0.959 (0.949 to 0.968) |
| stomach | test | 0.605 (0.460 to 0.728) | 367 | 0.657 (0.453 to 0.857) | 1,512 | 0.688 (0.486 to 0.877) | 0.849 (0.716 to 0.966) |
| gallbladder | val | 0.738 (0.706 to 0.763) | 316 | 0.983 (0.977 to 0.988) | 1,916 | 0.986 (0.981 to 0.991) | 0.998 (0.996 to 1.000) |
| gallbladder | test | 0.734 (0.675 to 0.835) | 268 | 0.950 (0.929 to 0.971) | 1,495 | 0.960 (0.943 to 0.982) | 0.996 (0.989 to 1.000) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.023 (-0.003 to 0.051) |
| kidney | 0.041 (0.023 to 0.080) |
| stomach | 0.141 (0.020 to 0.279) |
| gallbladder | 0.003 (-0.097 to 0.069) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.891 (0.861 to 0.914) | >= 0.85 | met |
| W1 | kidney | 0.879 (0.839 to 0.896) | >= 0.70 | met |
| W1 | stomach | 0.605 (0.460 to 0.728) | >= 0.70 | not met |
| W1 | gallbladder | 0.734 (0.675 to 0.835) | >= 0.70 | met, but the 95% CI lower bound is on the wrong side of the bar |
| W2 | liver | 0.527 (0.306 to 0.573) | >= 0.90 | not met |
| W2 | kidney | 0.900 (0.556 to 0.956) | >= 0.90 | not met |
| W2 | stomach | 0.657 (0.453 to 0.857) | >= 0.90 | not met |
| W2 | gallbladder | 0.950 (0.929 to 0.971) | >= 0.90 | met |
| W3 | liver | 0.023 (-0.003 to 0.051) | <= 0.10 | met |
| W3 | kidney | 0.041 (0.023 to 0.080) | <= 0.10 | met |
| W3 | stomach | 0.141 (0.020 to 0.279) | <= 0.10 | not met |
| W3 | gallbladder | 0.003 (-0.097 to 0.069) | <= 0.10 | met |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.935 (469) | 0.000 (2) | 0.910 (222) | 0.968 (247) | 0.813 (187) | 0.972 (284) | n/a (0) | 0.998 (469) |
| G2 | 306 | 0.951 (191) | 0.912 (114) | 0.950 (305) | 0.000 (1) | 0.869 (103) | 0.905 (201) | n/a (0) | 0.997 (304) |
| G3 | 236 | 0.927 (236) | n/a (0) | 0.881 (52) | n/a (0) | 0.581 (52) | n/a (0) | 0.791 (52) | n/a (0) |
| G4 | 174 | 0.890 (112) | 0.887 (62) | 0.941 (174) | n/a (0) | 0.881 (59) | 0.861 (115) | n/a (0) | 1.000 (174) |
| G5 | 170 | 0.916 (161) | 0.111 (9) | 0.802 (5) | 0.982 (165) | 0.727 (8) | 1.000 (162) | n/a (0) | 0.994 (170) |
| G6 | 137 | 0.457 (6) | 0.931 (130) | 0.948 (137) | n/a (0) | n/a (0) | 1.000 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.889 (109) | n/a (0) | 0.899 (30) | n/a (0) | 0.586 (7) | n/a (0) | 0.780 (58) | n/a (0) |
| G8 | 136 | 0.705 (2) | 0.992 (133) | 0.919 (136) | n/a (0) | 0.462 (1) | 0.993 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.892 (75) | n/a (0) | 0.896 (59) | n/a (0) | 0.541 (4) | n/a (0) | 0.766 (37) | n/a (0) |
| G10 | 101 | 0.923 (101) | n/a (0) | 0.557 (5) | n/a (0) | 0.448 (19) | n/a (0) | 0.659 (15) | n/a (0) |
| G11 | 100 | 0.938 (100) | n/a (0) | 0.912 (89) | 0.818 (11) | 0.833 (1) | 0.667 (27) | 0.527 (1) | 0.889 (27) |
| G12 | 99 | 0.900 (91) | n/a (0) | 0.722 (13) | n/a (0) | n/a (0) | n/a (0) | 0.768 (26) | n/a (0) |
| G13 | 96 | 0.822 (72) | 0.208 (24) | 0.859 (17) | 0.658 (79) | 0.711 (9) | 0.529 (87) | 0.732 (57) | 0.897 (39) |
| G14 | 77 | 0.919 (75) | n/a (0) | 0.831 (8) | n/a (0) | 0.436 (4) | n/a (0) | 0.452 (10) | n/a (0) |
| G15 | 63 | 0.936 (63) | n/a (0) | 0.939 (31) | n/a (0) | 0.671 (16) | n/a (0) | 0.229 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 0.927 (55) | 0.941 (55) | n/a (0) | n/a (0) | 0.982 (55) | n/a (0) | 1.000 (55) |
| G17 | 50 | 0.965 (50) | n/a (0) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) |
| G18 | 46 | 0.880 (45) | n/a (0) | 0.826 (15) | n/a (0) | 0.515 (23) | n/a (0) | 0.792 (5) | n/a (0) |
| G19 | 45 | 0.936 (45) | n/a (0) | n/a (0) | 0.909 (44) | 0.598 (31) | 0.308 (13) | 0.615 (16) | 0.931 (29) |
| G20 | 42 | 0.894 (42) | n/a (0) | 0.789 (2) | 0.872 (39) | n/a (0) | 0.707 (41) | 0.217 (1) | 0.950 (40) |
| G21 | 39 | 0.934 (39) | n/a (0) | n/a (0) | 0.974 (39) | n/a (0) | 0.590 (39) | 0.288 (3) | 0.917 (36) |
| G22 | 34 | 0.870 (34) | n/a (0) | 0.438 (2) | 0.906 (32) | 0.554 (3) | 0.645 (31) | 0.622 (4) | 0.933 (30) |
| G23 | 32 | 0.895 (28) | 0.000 (4) | 0.833 (11) | 0.952 (21) | 0.817 (3) | 0.517 (29) | 0.805 (7) | 0.960 (25) |
| G24 | 30 | 0.909 (30) | n/a (0) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.566 (3) | 0.846 (26) | 0.928 (29) | n/a (0) | n/a (0) | 1.000 (29) | n/a (0) | 1.000 (29) |
| G26 | 27 | 0.559 (2) | 0.720 (25) | 0.930 (27) | n/a (0) | n/a (0) | 0.963 (27) | n/a (0) | 1.000 (27) |
| G27 | 26 | 0.777 (8) | 0.722 (18) | 0.851 (10) | 0.750 (16) | n/a (0) | 0.962 (26) | 0.873 (1) | 0.920 (25) |
| G28 | 18 | 0.868 (6) | 0.750 (12) | 0.925 (9) | 0.667 (9) | n/a (0) | 0.944 (18) | 0.684 (1) | 0.941 (17) |
| G29 | 13 | 0.709 (11) | 0.500 (2) | 0.933 (13) | n/a (0) | 0.000 (1) | 0.917 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.881 (12) | n/a (0) | 0.939 (1) | n/a (0) | 0.241 (5) | n/a (0) | 0.843 (3) | n/a (0) |
| G31 | 12 | 0.855 (11) | 1.000 (1) | 0.634 (3) | 1.000 (9) | 0.380 (2) | 0.400 (10) | 0.801 (2) | 1.000 (10) |
| G32 | 12 | 0.823 (12) | n/a (0) | n/a (0) | 0.917 (12) | n/a (0) | 0.583 (12) | 0.845 (12) | n/a (0) |
| G33 | 11 | 0.831 (11) | n/a (0) | 0.880 (1) | 0.900 (10) | 0.931 (1) | 0.700 (10) | 0.254 (1) | 0.600 (10) |
| G34 | 10 | 0.953 (10) | n/a (0) | 0.917 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.788 (7) | 0.333 (3) | 0.768 (1) | 0.556 (9) | n/a (0) | 0.700 (10) | 0.796 (3) | 0.857 (7) |
| G36 | 7 | n/a (0) | 0.714 (7) | 0.916 (7) | n/a (0) | n/a (0) | 1.000 (7) | n/a (0) | 0.714 (7) |
| G37 | 7 | 0.933 (7) | n/a (0) | 0.608 (1) | 1.000 (6) | n/a (0) | 1.000 (7) | n/a (0) | 0.714 (7) |
| G38 | 5 | 0.902 (5) | n/a (0) | n/a (0) | 1.000 (5) | n/a (0) | 0.800 (5) | n/a (0) | 0.800 (5) |
| G39 | 3 | 0.943 (3) | n/a (0) | 0.922 (3) | n/a (0) | n/a (0) | 1.000 (3) | n/a (0) | 1.000 (3) |
| G40 | 2 | 0.893 (2) | n/a (0) | 0.920 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.908 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 1.000 (2) | 0.951 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 1.000 (1) | 0.901 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.896 (649) | 0.500 (12) | 0.845 (40) | 0.910 (620) | 0.589 (129) | 0.445 (530) | 0.700 (138) | 0.946 (522) |
| G2 | 466 | 0.883 (165) | 0.571 (301) | 0.901 (463) | 0.333 (3) | n/a (0) | 0.781 (466) | 0.651 (8) | 0.945 (458) |
| G3 | 304 | 0.811 (120) | 0.497 (183) | 0.877 (304) | n/a (0) | 0.000 (1) | 0.950 (302) | n/a (0) | 0.983 (303) |
| G4 | 201 | 0.936 (201) | n/a (0) | 0.912 (28) | n/a (0) | 0.751 (93) | n/a (0) | 0.868 (46) | n/a (0) |
| G5 | 186 | 0.833 (181) | n/a (0) | 0.808 (59) | n/a (0) | 0.475 (79) | n/a (0) | 0.655 (31) | n/a (0) |
| G6 | 126 | 0.889 (101) | 0.160 (25) | 0.829 (107) | 0.474 (19) | n/a (0) | 0.500 (126) | n/a (0) | 0.913 (126) |
| G7 | 112 | 0.933 (112) | n/a (0) | 0.901 (28) | n/a (0) | 0.728 (43) | n/a (0) | 0.851 (21) | n/a (0) |
| G8 | 41 | 0.960 (41) | n/a (0) | n/a (0) | 1.000 (41) | n/a (0) | 0.415 (41) | 0.669 (4) | 0.892 (37) |
| G9 | 31 | 0.945 (31) | n/a (0) | 0.929 (5) | 1.000 (26) | 0.331 (22) | 0.333 (9) | 0.605 (12) | 0.947 (19) |
| G10 | 30 | 0.852 (9) | 0.619 (21) | 0.882 (29) | 1.000 (1) | n/a (0) | 0.667 (30) | n/a (0) | 0.967 (30) |
| G11 | 8 | 0.887 (7) | 0.000 (1) | n/a (0) | 0.500 (8) | n/a (0) | 0.500 (8) | 0.865 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 30): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.891 (0.861 to 0.914) | reference | 1,617 | 0.527 (0.306 to 0.573) | reference | 543 |
| liver | gain_0.5 | 0.891 (0.861 to 0.914) | 0.000 (0.000 to 0.000) | 1,617 | 0.527 (0.306 to 0.573) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.891 (0.861 to 0.914) | 0.000 (-0.000 to 0.000) | 1,617 | 0.527 (0.306 to 0.573) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.890 (0.861 to 0.914) | 0.000 (-0.000 to 0.000) | 1,617 | 0.527 (0.306 to 0.573) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_2.0 | 0.880 (0.850 to 0.908) | 0.010 (0.002 to 0.016) | 1,617 | 0.501 (0.227 to 0.558) | 0.026 (0.013 to 0.100) | 543 |
| liver | offset_-0.2 | 0.875 (0.835 to 0.900) | 0.016 (0.010 to 0.029) | 1,617 | 0.466 (0.164 to 0.499) | 0.061 (-0.005 to 0.229) | 543 |
| liver | offset_+0.2 | 0.891 (0.861 to 0.914) | 0.000 (-0.000 to 0.000) | 1,617 | 0.527 (0.306 to 0.573) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.886 (0.858 to 0.910) | 0.004 (0.001 to 0.006) | 1,617 | 0.497 (0.322 to 0.551) | 0.029 (-0.016 to 0.053) | 543 |
| liver | gamma_2.0 | 0.886 (0.855 to 0.909) | 0.005 (0.003 to 0.009) | 1,617 | 0.495 (0.193 to 0.536) | 0.031 (0.010 to 0.128) | 543 |
| liver | contrast_0.6 | 0.891 (0.861 to 0.914) | -0.000 (-0.000 to 0.000) | 1,617 | 0.527 (0.306 to 0.573) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.891 (0.860 to 0.915) | -0.000 (-0.002 to 0.002) | 1,617 | 0.527 (0.267 to 0.570) | 0.000 (-0.010 to 0.058) | 543 |
| kidney | unchanged | 0.879 (0.839 to 0.896) | reference | 1,063 | 0.900 (0.556 to 0.956) | reference | 718 |
| kidney | gain_0.5 | 0.879 (0.839 to 0.896) | 0.000 (0.000 to 0.000) | 1,063 | 0.900 (0.556 to 0.956) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.879 (0.839 to 0.896) | -0.000 (-0.000 to 0.000) | 1,063 | 0.900 (0.556 to 0.956) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.879 (0.839 to 0.896) | 0.000 (-0.000 to 0.001) | 1,063 | 0.901 (0.609 to 0.965) | -0.001 (-0.035 to 0.000) | 718 |
| kidney | gain_2.0 | 0.876 (0.836 to 0.894) | 0.003 (0.001 to 0.007) | 1,063 | 0.862 (0.444 to 0.951) | 0.038 (0.000 to 0.108) | 718 |
| kidney | offset_-0.2 | 0.861 (0.805 to 0.880) | 0.018 (0.008 to 0.036) | 1,063 | 0.844 (0.605 to 0.943) | 0.056 (-0.048 to 0.062) | 718 |
| kidney | offset_+0.2 | 0.879 (0.839 to 0.896) | -0.000 (-0.000 to 0.000) | 1,063 | 0.900 (0.581 to 0.965) | 0.000 (-0.028 to 0.020) | 718 |
| kidney | gamma_0.5 | 0.877 (0.843 to 0.890) | 0.003 (-0.005 to 0.006) | 1,063 | 0.866 (0.548 to 0.937) | 0.033 (0.013 to 0.057) | 718 |
| kidney | gamma_2.0 | 0.879 (0.836 to 0.897) | -0.000 (-0.002 to 0.005) | 1,063 | 0.890 (0.578 to 0.959) | 0.010 (-0.049 to 0.053) | 718 |
| kidney | contrast_0.6 | 0.879 (0.839 to 0.896) | 0.000 (0.000 to 0.000) | 1,063 | 0.900 (0.556 to 0.956) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.881 (0.842 to 0.897) | -0.002 (-0.003 to -0.001) | 1,063 | 0.901 (0.615 to 0.971) | -0.001 (-0.065 to 0.019) | 718 |
| stomach | unchanged | 0.604 (0.460 to 0.728) | reference | 367 | 0.657 (0.453 to 0.857) | reference | 1,512 |
| stomach | gain_0.5 | 0.604 (0.460 to 0.728) | 0.000 (0.000 to 0.000) | 367 | 0.657 (0.453 to 0.857) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.604 (0.460 to 0.728) | 0.000 (0.000 to 0.000) | 367 | 0.657 (0.453 to 0.857) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.605 (0.461 to 0.727) | -0.000 (-0.002 to 0.001) | 367 | 0.657 (0.450 to 0.857) | 0.001 (-0.004 to 0.003) | 1,512 |
| stomach | gain_2.0 | 0.588 (0.465 to 0.710) | 0.017 (-0.006 to 0.030) | 367 | 0.621 (0.411 to 0.838) | 0.036 (0.009 to 0.047) | 1,512 |
| stomach | offset_-0.2 | 0.567 (0.347 to 0.701) | 0.037 (-0.004 to 0.098) | 367 | 0.663 (0.447 to 0.860) | -0.005 (-0.040 to 0.011) | 1,512 |
| stomach | offset_+0.2 | 0.604 (0.460 to 0.728) | 0.000 (-0.000 to 0.001) | 367 | 0.657 (0.451 to 0.857) | 0.001 (0.000 to 0.002) | 1,512 |
| stomach | gamma_0.5 | 0.622 (0.525 to 0.714) | -0.018 (-0.064 to 0.014) | 367 | 0.615 (0.423 to 0.847) | 0.042 (-0.006 to 0.077) | 1,512 |
| stomach | gamma_2.0 | 0.565 (0.384 to 0.708) | 0.039 (0.005 to 0.067) | 367 | 0.684 (0.477 to 0.875) | -0.026 (-0.046 to -0.009) | 1,512 |
| stomach | contrast_0.6 | 0.604 (0.460 to 0.728) | 0.000 (0.000 to 0.000) | 367 | 0.657 (0.453 to 0.857) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.600 (0.445 to 0.724) | 0.005 (-0.004 to 0.015) | 367 | 0.656 (0.446 to 0.854) | 0.001 (-0.013 to 0.012) | 1,512 |
| gallbladder | unchanged | 0.734 (0.675 to 0.835) | reference | 268 | 0.950 (0.929 to 0.971) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.734 (0.675 to 0.835) | 0.000 (0.000 to 0.000) | 268 | 0.950 (0.929 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.734 (0.675 to 0.835) | 0.000 (0.000 to 0.000) | 268 | 0.950 (0.929 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.734 (0.675 to 0.836) | 0.000 (-0.001 to 0.001) | 268 | 0.951 (0.933 to 0.972) | -0.001 (-0.004 to 0.000) | 1,495 |
| gallbladder | gain_2.0 | 0.721 (0.664 to 0.827) | 0.013 (0.001 to 0.019) | 268 | 0.948 (0.924 to 0.961) | 0.002 (-0.002 to 0.015) | 1,495 |
| gallbladder | offset_-0.2 | 0.706 (0.612 to 0.810) | 0.028 (0.008 to 0.084) | 268 | 0.930 (0.897 to 0.958) | 0.020 (0.012 to 0.033) | 1,495 |
| gallbladder | offset_+0.2 | 0.734 (0.675 to 0.835) | 0.000 (-0.000 to 0.001) | 268 | 0.950 (0.929 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.711 (0.650 to 0.812) | 0.023 (0.014 to 0.035) | 268 | 0.951 (0.934 to 0.973) | -0.001 (-0.009 to 0.004) | 1,495 |
| gallbladder | gamma_2.0 | 0.740 (0.677 to 0.829) | -0.006 (-0.013 to 0.014) | 268 | 0.945 (0.919 to 0.966) | 0.005 (-0.002 to 0.012) | 1,495 |
| gallbladder | contrast_0.6 | 0.734 (0.675 to 0.835) | 0.000 (0.000 to 0.000) | 268 | 0.950 (0.929 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.737 (0.677 to 0.836) | -0.003 (-0.004 to -0.000) | 268 | 0.947 (0.921 to 0.966) | 0.003 (0.000 to 0.011) | 1,495 |

### R2: `transunet`, from scratch

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.882 (0.878 to 0.887) | 2,288 | 0.687 (0.652 to 0.722) | 630 | 0.763 (0.731 to 0.797) | 0.856 (0.828 to 0.881) |
| liver | test | 0.836 (0.795 to 0.862) | 1,617 | 0.053 (0.018 to 0.076) | 543 | 0.094 (0.048 to 0.123) | 0.243 (0.152 to 0.292) |
| kidney | val | 0.884 (0.878 to 0.891) | 1,486 | 0.728 (0.697 to 0.759) | 836 | 0.798 (0.770 to 0.824) | 0.914 (0.894 to 0.932) |
| kidney | test | 0.754 (0.706 to 0.795) | 1,063 | 0.642 (0.333 to 0.851) | 718 | 0.760 (0.536 to 0.923) | 0.930 (0.625 to 0.955) |
| stomach | val | 0.695 (0.674 to 0.717) | 539 | 0.812 (0.793 to 0.832) | 1,617 | 0.865 (0.849 to 0.883) | 0.947 (0.936 to 0.957) |
| stomach | test | 0.479 (0.415 to 0.524) | 367 | 0.466 (0.291 to 0.752) | 1,512 | 0.582 (0.426 to 0.835) | 0.825 (0.733 to 0.934) |
| gallbladder | val | 0.615 (0.580 to 0.648) | 316 | 0.950 (0.941 to 0.959) | 1,916 | 0.969 (0.960 to 0.976) | 0.993 (0.989 to 0.996) |
| gallbladder | test | 0.589 (0.514 to 0.740) | 268 | 0.830 (0.707 to 0.927) | 1,495 | 0.911 (0.835 to 0.967) | 0.983 (0.966 to 0.997) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.046 (0.020 to 0.086) |
| kidney | 0.130 (0.088 to 0.180) |
| stomach | 0.216 (0.163 to 0.285) |
| gallbladder | 0.025 (-0.129 to 0.109) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, DEC-066 rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.836 (0.795 to 0.862) | >= 0.85 | not met |
| W1 | kidney | 0.754 (0.706 to 0.795) | >= 0.70 | met |
| W1 | stomach | 0.479 (0.415 to 0.524) | >= 0.70 | not met |
| W1 | gallbladder | 0.589 (0.514 to 0.740) | >= 0.70 | not met |
| W2 | liver | 0.053 (0.018 to 0.076) | >= 0.90 | not met |
| W2 | kidney | 0.642 (0.333 to 0.851) | >= 0.90 | not met |
| W2 | stomach | 0.466 (0.291 to 0.752) | >= 0.90 | not met |
| W2 | gallbladder | 0.830 (0.707 to 0.927) | >= 0.90 | not met |
| W3 | liver | 0.046 (0.020 to 0.086) | <= 0.10 | met |
| W3 | kidney | 0.130 (0.088 to 0.180) | <= 0.10 | not met |
| W3 | stomach | 0.216 (0.163 to 0.285) | <= 0.10 | not met |
| W3 | gallbladder | 0.025 (-0.129 to 0.109) | <= 0.10 | met, but the 95% CI upper bound is on the wrong side of the bar |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.917 (469) | 0.000 (2) | 0.897 (222) | 0.895 (247) | 0.780 (187) | 0.901 (284) | n/a (0) | 1.000 (469) |
| G2 | 306 | 0.938 (191) | 0.772 (114) | 0.940 (305) | 0.000 (1) | 0.859 (103) | 0.871 (201) | n/a (0) | 1.000 (304) |
| G3 | 236 | 0.904 (236) | n/a (0) | 0.854 (52) | n/a (0) | 0.570 (52) | n/a (0) | 0.760 (52) | n/a (0) |
| G4 | 174 | 0.887 (112) | 0.790 (62) | 0.923 (174) | n/a (0) | 0.874 (59) | 0.765 (115) | n/a (0) | 0.971 (174) |
| G5 | 170 | 0.896 (161) | 0.000 (9) | 0.293 (5) | 0.848 (165) | 0.530 (8) | 0.920 (162) | n/a (0) | 1.000 (170) |
| G6 | 137 | 0.324 (6) | 0.769 (130) | 0.921 (137) | n/a (0) | n/a (0) | 0.985 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.839 (109) | n/a (0) | 0.807 (30) | n/a (0) | 0.480 (7) | n/a (0) | 0.707 (58) | n/a (0) |
| G8 | 136 | 0.544 (2) | 0.880 (133) | 0.899 (136) | n/a (0) | 0.000 (1) | 0.978 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.814 (75) | n/a (0) | 0.797 (59) | n/a (0) | 0.293 (4) | n/a (0) | 0.578 (37) | n/a (0) |
| G10 | 101 | 0.892 (101) | n/a (0) | 0.408 (5) | n/a (0) | 0.334 (19) | n/a (0) | 0.560 (15) | n/a (0) |
| G11 | 100 | 0.912 (100) | n/a (0) | 0.860 (89) | 0.182 (11) | 0.018 (1) | 0.519 (27) | 0.006 (1) | 0.889 (27) |
| G12 | 99 | 0.856 (91) | n/a (0) | 0.538 (13) | n/a (0) | n/a (0) | n/a (0) | 0.631 (26) | n/a (0) |
| G13 | 96 | 0.755 (72) | 0.042 (24) | 0.788 (17) | 0.278 (79) | 0.316 (9) | 0.356 (87) | 0.487 (57) | 0.667 (39) |
| G14 | 77 | 0.876 (75) | n/a (0) | 0.653 (8) | n/a (0) | 0.438 (4) | n/a (0) | 0.439 (10) | n/a (0) |
| G15 | 63 | 0.898 (63) | n/a (0) | 0.849 (31) | n/a (0) | 0.523 (16) | n/a (0) | 0.000 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 0.727 (55) | 0.889 (55) | n/a (0) | n/a (0) | 0.982 (55) | n/a (0) | 0.982 (55) |
| G17 | 50 | 0.952 (50) | n/a (0) | n/a (0) | 0.820 (50) | n/a (0) | 0.960 (50) | n/a (0) | 0.880 (50) |
| G18 | 46 | 0.813 (45) | n/a (0) | 0.812 (15) | n/a (0) | 0.372 (23) | n/a (0) | 0.735 (5) | n/a (0) |
| G19 | 45 | 0.908 (45) | n/a (0) | n/a (0) | 0.864 (44) | 0.611 (31) | 0.077 (13) | 0.629 (16) | 0.724 (29) |
| G20 | 42 | 0.848 (42) | n/a (0) | 0.382 (2) | 0.385 (39) | n/a (0) | 0.439 (41) | 0.012 (1) | 0.725 (40) |
| G21 | 39 | 0.900 (39) | n/a (0) | n/a (0) | 0.872 (39) | n/a (0) | 0.564 (39) | 0.208 (3) | 0.778 (36) |
| G22 | 34 | 0.849 (34) | n/a (0) | 0.370 (2) | 0.875 (32) | 0.340 (3) | 0.484 (31) | 0.407 (4) | 0.933 (30) |
| G23 | 32 | 0.848 (28) | 0.000 (4) | 0.829 (11) | 0.571 (21) | 0.134 (3) | 0.448 (29) | 0.621 (7) | 0.560 (25) |
| G24 | 30 | 0.869 (30) | n/a (0) | n/a (0) | 0.733 (30) | n/a (0) | 0.700 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.175 (3) | 0.769 (26) | 0.827 (29) | n/a (0) | n/a (0) | 0.931 (29) | n/a (0) | 0.966 (29) |
| G26 | 27 | 0.198 (2) | 0.600 (25) | 0.876 (27) | n/a (0) | n/a (0) | 0.889 (27) | n/a (0) | 0.963 (27) |
| G27 | 26 | 0.653 (8) | 0.111 (18) | 0.810 (10) | 0.562 (16) | n/a (0) | 1.000 (26) | 0.849 (1) | 0.920 (25) |
| G28 | 18 | 0.791 (6) | 0.083 (12) | 0.841 (9) | 0.222 (9) | n/a (0) | 0.889 (18) | 0.193 (1) | 0.765 (17) |
| G29 | 13 | 0.729 (11) | 0.000 (2) | 0.909 (13) | n/a (0) | 0.000 (1) | 0.917 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.820 (12) | n/a (0) | 0.653 (1) | n/a (0) | 0.254 (5) | n/a (0) | 0.494 (3) | n/a (0) |
| G31 | 12 | 0.866 (11) | 0.000 (1) | 0.799 (3) | 0.778 (9) | 0.501 (2) | 0.100 (10) | 0.820 (2) | 1.000 (10) |
| G32 | 12 | 0.777 (12) | n/a (0) | n/a (0) | 0.500 (12) | n/a (0) | 0.583 (12) | 0.736 (12) | n/a (0) |
| G33 | 11 | 0.712 (11) | n/a (0) | 0.829 (1) | 0.300 (10) | 0.005 (1) | 0.600 (10) | 0.000 (1) | 0.600 (10) |
| G34 | 10 | 0.932 (10) | n/a (0) | 0.879 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.808 (7) | 0.000 (3) | 0.530 (1) | 0.222 (9) | n/a (0) | 0.500 (10) | 0.676 (3) | 0.286 (7) |
| G36 | 7 | n/a (0) | 0.000 (7) | 0.850 (7) | n/a (0) | n/a (0) | 0.714 (7) | n/a (0) | 0.286 (7) |
| G37 | 7 | 0.914 (7) | n/a (0) | 0.802 (1) | 0.167 (6) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G38 | 5 | 0.847 (5) | n/a (0) | n/a (0) | 0.600 (5) | n/a (0) | 0.400 (5) | n/a (0) | 0.400 (5) |
| G39 | 3 | 0.893 (3) | n/a (0) | 0.819 (3) | n/a (0) | n/a (0) | 0.000 (3) | n/a (0) | 0.333 (3) |
| G40 | 2 | 0.684 (2) | n/a (0) | 0.850 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.866 (2) | n/a (0) | n/a (0) | 0.500 (2) | n/a (0) | 0.500 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 0.000 (2) | 0.918 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 0.000 (1) | 0.677 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.850 (649) | 0.083 (12) | 0.737 (40) | 0.632 (620) | 0.504 (129) | 0.309 (530) | 0.491 (138) | 0.948 (522) |
| G2 | 466 | 0.816 (165) | 0.076 (301) | 0.789 (463) | 0.000 (3) | n/a (0) | 0.451 (466) | 0.614 (8) | 0.742 (458) |
| G3 | 304 | 0.704 (120) | 0.022 (183) | 0.715 (304) | n/a (0) | 0.000 (1) | 0.881 (302) | n/a (0) | 0.858 (303) |
| G4 | 201 | 0.879 (201) | n/a (0) | 0.858 (28) | n/a (0) | 0.489 (93) | n/a (0) | 0.766 (46) | n/a (0) |
| G5 | 186 | 0.789 (181) | n/a (0) | 0.761 (59) | n/a (0) | 0.381 (79) | n/a (0) | 0.601 (31) | n/a (0) |
| G6 | 126 | 0.829 (101) | 0.000 (25) | 0.647 (107) | 0.368 (19) | n/a (0) | 0.214 (126) | n/a (0) | 0.587 (126) |
| G7 | 112 | 0.884 (112) | n/a (0) | 0.837 (28) | n/a (0) | 0.557 (43) | n/a (0) | 0.773 (21) | n/a (0) |
| G8 | 41 | 0.947 (41) | n/a (0) | n/a (0) | 0.927 (41) | n/a (0) | 0.512 (41) | 0.656 (4) | 0.865 (37) |
| G9 | 31 | 0.901 (31) | n/a (0) | 0.859 (5) | 0.923 (26) | 0.513 (22) | 0.222 (9) | 0.632 (12) | 0.632 (19) |
| G10 | 30 | 0.748 (9) | 0.048 (21) | 0.821 (29) | 0.000 (1) | n/a (0) | 0.300 (30) | n/a (0) | 0.933 (30) |
| G11 | 8 | 0.766 (7) | 0.000 (1) | n/a (0) | 0.000 (8) | n/a (0) | 0.625 (8) | 0.617 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 30): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.836 (0.795 to 0.862) | reference | 1,617 | 0.052 (0.000 to 0.074) | reference | 543 |
| liver | gain_0.5 | 0.836 (0.795 to 0.862) | 0.000 (0.000 to 0.000) | 1,617 | 0.052 (0.000 to 0.074) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.836 (0.795 to 0.862) | -0.000 (-0.000 to 0.000) | 1,617 | 0.052 (0.000 to 0.074) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.835 (0.794 to 0.860) | 0.001 (0.000 to 0.002) | 1,617 | 0.052 (0.000 to 0.074) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_2.0 | 0.823 (0.782 to 0.847) | 0.012 (0.005 to 0.020) | 1,617 | 0.055 (0.023 to 0.073) | -0.004 (-0.029 to 0.003) | 543 |
| liver | offset_-0.2 | 0.799 (0.742 to 0.831) | 0.036 (0.024 to 0.063) | 1,617 | 0.031 (0.005 to 0.049) | 0.020 (-0.040 to 0.030) | 543 |
| liver | offset_+0.2 | 0.836 (0.795 to 0.862) | 0.000 (-0.000 to 0.000) | 1,617 | 0.052 (0.000 to 0.074) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.814 (0.771 to 0.841) | 0.022 (0.015 to 0.031) | 1,617 | 0.018 (0.000 to 0.022) | 0.033 (0.000 to 0.052) | 543 |
| liver | gamma_2.0 | 0.810 (0.769 to 0.837) | 0.026 (0.016 to 0.034) | 1,617 | 0.031 (0.000 to 0.043) | 0.020 (-0.016 to 0.034) | 543 |
| liver | contrast_0.6 | 0.836 (0.795 to 0.862) | -0.000 (-0.000 to -0.000) | 1,617 | 0.052 (0.000 to 0.074) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.836 (0.794 to 0.860) | 0.000 (-0.002 to 0.002) | 1,617 | 0.053 (0.018 to 0.076) | -0.002 (-0.029 to 0.000) | 543 |
| kidney | unchanged | 0.754 (0.706 to 0.795) | reference | 1,063 | 0.642 (0.333 to 0.851) | reference | 718 |
| kidney | gain_0.5 | 0.754 (0.706 to 0.795) | 0.000 (0.000 to 0.000) | 1,063 | 0.642 (0.333 to 0.851) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.754 (0.706 to 0.795) | -0.000 (-0.000 to 0.000) | 1,063 | 0.642 (0.333 to 0.851) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.755 (0.706 to 0.796) | -0.000 (-0.001 to -0.000) | 1,063 | 0.639 (0.333 to 0.839) | 0.003 (0.000 to 0.019) | 718 |
| kidney | gain_2.0 | 0.746 (0.689 to 0.791) | 0.008 (0.001 to 0.019) | 1,063 | 0.570 (0.375 to 0.738) | 0.072 (-0.045 to 0.182) | 718 |
| kidney | offset_-0.2 | 0.733 (0.705 to 0.764) | 0.021 (-0.009 to 0.043) | 1,063 | 0.506 (0.095 to 0.731) | 0.136 (0.067 to 0.216) | 718 |
| kidney | offset_+0.2 | 0.755 (0.706 to 0.795) | -0.000 (-0.000 to 0.000) | 1,063 | 0.642 (0.333 to 0.851) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gamma_0.5 | 0.687 (0.635 to 0.730) | 0.068 (0.050 to 0.079) | 1,063 | 0.635 (0.404 to 0.863) | 0.007 (-0.056 to 0.011) | 718 |
| kidney | gamma_2.0 | 0.745 (0.702 to 0.785) | 0.009 (-0.012 to 0.021) | 1,063 | 0.595 (0.190 to 0.819) | 0.047 (0.000 to 0.139) | 718 |
| kidney | contrast_0.6 | 0.754 (0.706 to 0.795) | -0.000 (-0.000 to 0.000) | 1,063 | 0.642 (0.333 to 0.851) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.762 (0.712 to 0.803) | -0.008 (-0.009 to -0.003) | 1,063 | 0.623 (0.363 to 0.764) | 0.019 (0.000 to 0.108) | 718 |
| stomach | unchanged | 0.479 (0.415 to 0.524) | reference | 367 | 0.466 (0.291 to 0.752) | reference | 1,512 |
| stomach | gain_0.5 | 0.479 (0.415 to 0.524) | 0.000 (0.000 to 0.000) | 367 | 0.466 (0.291 to 0.752) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.479 (0.415 to 0.524) | 0.000 (0.000 to 0.000) | 367 | 0.466 (0.291 to 0.752) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.479 (0.413 to 0.523) | 0.000 (-0.005 to 0.007) | 367 | 0.466 (0.292 to 0.754) | 0.001 (-0.003 to 0.005) | 1,512 |
| stomach | gain_2.0 | 0.434 (0.367 to 0.493) | 0.044 (0.006 to 0.097) | 367 | 0.460 (0.262 to 0.773) | 0.006 (-0.021 to 0.036) | 1,512 |
| stomach | offset_-0.2 | 0.377 (0.303 to 0.435) | 0.102 (0.084 to 0.114) | 367 | 0.521 (0.417 to 0.734) | -0.055 (-0.130 to 0.023) | 1,512 |
| stomach | offset_+0.2 | 0.478 (0.414 to 0.523) | 0.000 (0.000 to 0.002) | 367 | 0.466 (0.291 to 0.752) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gamma_0.5 | 0.452 (0.413 to 0.490) | 0.027 (-0.009 to 0.068) | 367 | 0.443 (0.208 to 0.792) | 0.023 (-0.050 to 0.095) | 1,512 |
| stomach | gamma_2.0 | 0.345 (0.312 to 0.403) | 0.134 (0.092 to 0.167) | 367 | 0.513 (0.391 to 0.690) | -0.047 (-0.166 to 0.064) | 1,512 |
| stomach | contrast_0.6 | 0.479 (0.415 to 0.524) | 0.000 (0.000 to 0.000) | 367 | 0.466 (0.291 to 0.752) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.467 (0.410 to 0.510) | 0.012 (0.005 to 0.017) | 367 | 0.480 (0.323 to 0.749) | -0.014 (-0.033 to 0.005) | 1,512 |
| gallbladder | unchanged | 0.589 (0.513 to 0.740) | reference | 268 | 0.830 (0.707 to 0.927) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.589 (0.513 to 0.740) | 0.000 (0.000 to 0.000) | 268 | 0.830 (0.707 to 0.927) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.589 (0.513 to 0.740) | 0.000 (0.000 to 0.000) | 268 | 0.830 (0.707 to 0.927) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.591 (0.515 to 0.744) | -0.002 (-0.007 to -0.001) | 268 | 0.829 (0.707 to 0.928) | 0.001 (-0.003 to 0.006) | 1,495 |
| gallbladder | gain_2.0 | 0.588 (0.517 to 0.732) | 0.001 (-0.006 to 0.013) | 268 | 0.786 (0.652 to 0.895) | 0.044 (0.024 to 0.087) | 1,495 |
| gallbladder | offset_-0.2 | 0.453 (0.381 to 0.579) | 0.136 (0.080 to 0.252) | 268 | 0.768 (0.643 to 0.920) | 0.062 (-0.056 to 0.171) | 1,495 |
| gallbladder | offset_+0.2 | 0.590 (0.513 to 0.741) | -0.001 (-0.004 to 0.000) | 268 | 0.830 (0.707 to 0.927) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.512 (0.415 to 0.676) | 0.077 (-0.003 to 0.106) | 268 | 0.872 (0.770 to 0.943) | -0.042 (-0.092 to -0.003) | 1,495 |
| gallbladder | gamma_2.0 | 0.419 (0.377 to 0.518) | 0.170 (0.122 to 0.258) | 268 | 0.793 (0.665 to 0.930) | 0.037 (-0.019 to 0.089) | 1,495 |
| gallbladder | contrast_0.6 | 0.589 (0.513 to 0.740) | 0.000 (0.000 to 0.000) | 268 | 0.830 (0.707 to 0.927) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.600 (0.525 to 0.752) | -0.011 (-0.013 to -0.002) | 268 | 0.799 (0.679 to 0.910) | 0.031 (0.011 to 0.062) | 1,495 |

### R3: `resenc_unet`, from scratch

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.837 (0.832 to 0.843) | 2,288 | 0.251 (0.216 to 0.285) | 630 | 0.432 (0.391 to 0.470) | 0.729 (0.693 to 0.762) |
| liver | test | 0.776 (0.694 to 0.815) | 1,617 | 0.000 (0.000 to 0.000) | 543 | 0.017 (0.000 to 0.029) | 0.123 (0.005 to 0.315) |
| kidney | val | 0.797 (0.788 to 0.806) | 1,486 | 0.110 (0.089 to 0.133) | 836 | 0.286 (0.255 to 0.316) | 0.634 (0.600 to 0.665) |
| kidney | test | 0.671 (0.612 to 0.721) | 1,063 | 0.058 (0.000 to 0.170) | 718 | 0.155 (0.048 to 0.314) | 0.479 (0.250 to 0.735) |
| stomach | val | 0.205 (0.187 to 0.224) | 539 | 0.596 (0.574 to 0.620) | 1,617 | 0.907 (0.893 to 0.921) | 0.997 (0.994 to 0.999) |
| stomach | test | 0.049 (0.010 to 0.100) | 367 | 0.440 (0.252 to 0.734) | 1,512 | 0.867 (0.746 to 0.958) | 0.999 (0.996 to 1.000) |
| gallbladder | val | 0.000 (0.000 to 0.000) | 316 | 1.000 (1.000 to 1.000) | 1,916 | 1.000 (1.000 to 1.000) | 1.000 (1.000 to 1.000) |
| gallbladder | test | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 1,495 | 1.000 (1.000 to 1.000) | 1.000 (1.000 to 1.000) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.061 (0.022 to 0.139) |
| kidney | 0.126 (0.075 to 0.186) |
| stomach | 0.156 (0.098 to 0.201) |
| gallbladder | 0.000 (0.000 to 0.000) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, DEC-066 rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.776 (0.694 to 0.815) | >= 0.85 | not met |
| W1 | kidney | 0.671 (0.612 to 0.721) | >= 0.70 | not met |
| W1 | stomach | 0.049 (0.010 to 0.100) | >= 0.70 | not met |
| W1 | gallbladder | 0.000 (0.000 to 0.000) | >= 0.70 | not met |
| W2 | liver | 0.000 (0.000 to 0.000) | >= 0.90 | not met |
| W2 | kidney | 0.058 (0.000 to 0.170) | >= 0.90 | not met |
| W2 | stomach | 0.440 (0.252 to 0.734) | >= 0.90 | not met |
| W2 | gallbladder | 1.000 (1.000 to 1.000) | >= 0.90 | met |
| W3 | liver | 0.061 (0.022 to 0.139) | <= 0.10 | met, but the 95% CI upper bound is on the wrong side of the bar |
| W3 | kidney | 0.126 (0.075 to 0.186) | <= 0.10 | not met |
| W3 | stomach | 0.156 (0.098 to 0.201) | <= 0.10 | not met |
| W3 | gallbladder | 0.000 (0.000 to 0.000) | <= 0.10 | met |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.871 (469) | 0.000 (2) | 0.784 (222) | 0.198 (247) | 0.295 (187) | 0.500 (284) | n/a (0) | 1.000 (469) |
| G2 | 306 | 0.889 (191) | 0.719 (114) | 0.905 (305) | 0.000 (1) | 0.252 (103) | 0.592 (201) | n/a (0) | 1.000 (304) |
| G3 | 236 | 0.863 (236) | n/a (0) | 0.731 (52) | n/a (0) | 0.116 (52) | n/a (0) | 0.000 (52) | n/a (0) |
| G4 | 174 | 0.854 (112) | 0.613 (62) | 0.892 (174) | n/a (0) | 0.311 (59) | 0.557 (115) | n/a (0) | 1.000 (174) |
| G5 | 170 | 0.833 (161) | 0.000 (9) | 0.032 (5) | 0.036 (165) | 0.015 (8) | 0.463 (162) | n/a (0) | 1.000 (170) |
| G6 | 137 | 0.266 (6) | 0.008 (130) | 0.841 (137) | n/a (0) | n/a (0) | 0.779 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.798 (109) | n/a (0) | 0.737 (30) | n/a (0) | 0.044 (7) | n/a (0) | 0.000 (58) | n/a (0) |
| G8 | 136 | 0.392 (2) | 0.271 (133) | 0.844 (136) | n/a (0) | 0.000 (1) | 0.716 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.777 (75) | n/a (0) | 0.668 (59) | n/a (0) | 0.011 (4) | n/a (0) | 0.000 (37) | n/a (0) |
| G10 | 101 | 0.861 (101) | n/a (0) | 0.475 (5) | n/a (0) | 0.020 (19) | n/a (0) | 0.000 (15) | n/a (0) |
| G11 | 100 | 0.884 (100) | n/a (0) | 0.794 (89) | 0.000 (11) | 0.000 (1) | 0.852 (27) | 0.000 (1) | 1.000 (27) |
| G12 | 99 | 0.816 (91) | n/a (0) | 0.371 (13) | n/a (0) | n/a (0) | n/a (0) | 0.000 (26) | n/a (0) |
| G13 | 96 | 0.675 (72) | 0.000 (24) | 0.731 (17) | 0.013 (79) | 0.141 (9) | 0.310 (87) | 0.000 (57) | 1.000 (39) |
| G14 | 77 | 0.845 (75) | n/a (0) | 0.633 (8) | n/a (0) | 0.003 (4) | n/a (0) | 0.000 (10) | n/a (0) |
| G15 | 63 | 0.837 (63) | n/a (0) | 0.667 (31) | n/a (0) | 0.012 (16) | n/a (0) | 0.000 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 0.018 (55) | 0.764 (55) | n/a (0) | n/a (0) | 0.836 (55) | n/a (0) | 1.000 (55) |
| G17 | 50 | 0.921 (50) | n/a (0) | n/a (0) | 0.420 (50) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) |
| G18 | 46 | 0.774 (45) | n/a (0) | 0.721 (15) | n/a (0) | 0.046 (23) | n/a (0) | 0.000 (5) | n/a (0) |
| G19 | 45 | 0.881 (45) | n/a (0) | n/a (0) | 0.114 (44) | 0.005 (31) | 0.846 (13) | 0.000 (16) | 1.000 (29) |
| G20 | 42 | 0.798 (42) | n/a (0) | 0.554 (2) | 0.000 (39) | n/a (0) | 0.707 (41) | 0.000 (1) | 1.000 (40) |
| G21 | 39 | 0.884 (39) | n/a (0) | n/a (0) | 0.179 (39) | n/a (0) | 0.795 (39) | 0.000 (3) | 1.000 (36) |
| G22 | 34 | 0.796 (34) | n/a (0) | 0.312 (2) | 0.062 (32) | 0.003 (3) | 0.645 (31) | 0.000 (4) | 1.000 (30) |
| G23 | 32 | 0.818 (28) | 0.000 (4) | 0.717 (11) | 0.000 (21) | 0.222 (3) | 0.103 (29) | 0.000 (7) | 1.000 (25) |
| G24 | 30 | 0.815 (30) | n/a (0) | n/a (0) | 0.000 (30) | n/a (0) | 0.067 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.272 (3) | 0.000 (26) | 0.289 (29) | n/a (0) | n/a (0) | 0.966 (29) | n/a (0) | 1.000 (29) |
| G26 | 27 | 0.421 (2) | 0.000 (25) | 0.776 (27) | n/a (0) | n/a (0) | 0.815 (27) | n/a (0) | 1.000 (27) |
| G27 | 26 | 0.701 (8) | 0.000 (18) | 0.584 (10) | 0.000 (16) | n/a (0) | 0.808 (26) | 0.000 (1) | 1.000 (25) |
| G28 | 18 | 0.584 (6) | 0.000 (12) | 0.710 (9) | 0.000 (9) | n/a (0) | 0.611 (18) | 0.000 (1) | 1.000 (17) |
| G29 | 13 | 0.531 (11) | 0.000 (2) | 0.822 (13) | n/a (0) | 0.000 (1) | 0.667 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.735 (12) | n/a (0) | 0.541 (1) | n/a (0) | 0.000 (5) | n/a (0) | 0.000 (3) | n/a (0) |
| G31 | 12 | 0.858 (11) | 0.000 (1) | 0.607 (3) | 0.000 (9) | 0.464 (2) | 0.000 (10) | 0.000 (2) | 1.000 (10) |
| G32 | 12 | 0.704 (12) | n/a (0) | n/a (0) | 0.000 (12) | n/a (0) | 0.083 (12) | 0.000 (12) | n/a (0) |
| G33 | 11 | 0.684 (11) | n/a (0) | 0.643 (1) | 0.100 (10) | 0.000 (1) | 0.500 (10) | 0.000 (1) | 1.000 (10) |
| G34 | 10 | 0.886 (10) | n/a (0) | 0.817 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.750 (7) | 0.000 (3) | 0.439 (1) | 0.000 (9) | n/a (0) | 0.100 (10) | 0.000 (3) | 1.000 (7) |
| G36 | 7 | n/a (0) | 0.000 (7) | 0.629 (7) | n/a (0) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G37 | 7 | 0.784 (7) | n/a (0) | 0.449 (1) | 0.000 (6) | n/a (0) | 0.857 (7) | n/a (0) | 1.000 (7) |
| G38 | 5 | 0.813 (5) | n/a (0) | n/a (0) | 0.000 (5) | n/a (0) | 0.800 (5) | n/a (0) | 1.000 (5) |
| G39 | 3 | 0.796 (3) | n/a (0) | 0.500 (3) | n/a (0) | n/a (0) | 1.000 (3) | n/a (0) | 1.000 (3) |
| G40 | 2 | 0.449 (2) | n/a (0) | 0.638 (2) | n/a (0) | n/a (0) | 0.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.652 (2) | n/a (0) | n/a (0) | 0.000 (2) | n/a (0) | 0.000 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 0.000 (2) | 0.725 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 0.000 (1) | 0.350 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.826 (649) | 0.000 (12) | 0.692 (40) | 0.053 (620) | 0.045 (129) | 0.257 (530) | 0.000 (138) | 1.000 (522) |
| G2 | 466 | 0.786 (165) | 0.000 (301) | 0.726 (463) | 0.000 (3) | n/a (0) | 0.464 (466) | 0.000 (8) | 1.000 (458) |
| G3 | 304 | 0.519 (120) | 0.000 (183) | 0.602 (304) | n/a (0) | 0.000 (1) | 0.805 (302) | n/a (0) | 1.000 (303) |
| G4 | 201 | 0.751 (201) | n/a (0) | 0.730 (28) | n/a (0) | 0.010 (93) | n/a (0) | 0.000 (46) | n/a (0) |
| G5 | 186 | 0.764 (181) | n/a (0) | 0.655 (59) | n/a (0) | 0.133 (79) | n/a (0) | 0.000 (31) | n/a (0) |
| G6 | 126 | 0.766 (101) | 0.000 (25) | 0.597 (107) | 0.000 (19) | n/a (0) | 0.119 (126) | n/a (0) | 1.000 (126) |
| G7 | 112 | 0.767 (112) | n/a (0) | 0.714 (28) | n/a (0) | 0.017 (43) | n/a (0) | 0.000 (21) | n/a (0) |
| G8 | 41 | 0.925 (41) | n/a (0) | n/a (0) | 0.220 (41) | n/a (0) | 0.707 (41) | 0.000 (4) | 1.000 (37) |
| G9 | 31 | 0.859 (31) | n/a (0) | 0.497 (5) | 0.000 (26) | 0.011 (22) | 0.778 (9) | 0.000 (12) | 1.000 (19) |
| G10 | 30 | 0.741 (9) | 0.000 (21) | 0.745 (29) | 0.000 (1) | n/a (0) | 0.467 (30) | n/a (0) | 1.000 (30) |
| G11 | 8 | 0.561 (7) | 0.000 (1) | n/a (0) | 0.000 (8) | n/a (0) | 0.625 (8) | 0.000 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 30): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.776 (0.695 to 0.815) | reference | 1,617 | 0.000 (0.000 to 0.000) | reference | 543 |
| liver | gain_0.5 | 0.776 (0.695 to 0.815) | 0.000 (0.000 to 0.000) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.776 (0.695 to 0.815) | -0.000 (-0.000 to 0.000) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.776 (0.694 to 0.815) | 0.001 (-0.001 to 0.001) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_2.0 | 0.755 (0.676 to 0.793) | 0.021 (0.009 to 0.028) | 1,617 | 0.002 (0.000 to 0.003) | -0.002 (-0.003 to 0.000) | 543 |
| liver | offset_-0.2 | 0.704 (0.611 to 0.762) | 0.072 (0.044 to 0.120) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | offset_+0.2 | 0.777 (0.695 to 0.815) | -0.000 (-0.001 to 0.000) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.738 (0.653 to 0.777) | 0.038 (0.010 to 0.056) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_2.0 | 0.762 (0.693 to 0.802) | 0.014 (-0.003 to 0.033) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_0.6 | 0.776 (0.695 to 0.815) | 0.000 (-0.000 to 0.000) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.776 (0.704 to 0.813) | 0.000 (-0.011 to 0.009) | 1,617 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 543 |
| kidney | unchanged | 0.671 (0.613 to 0.721) | reference | 1,063 | 0.058 (0.000 to 0.170) | reference | 718 |
| kidney | gain_0.5 | 0.671 (0.613 to 0.721) | 0.000 (0.000 to 0.000) | 1,063 | 0.058 (0.000 to 0.170) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.671 (0.613 to 0.721) | -0.000 (-0.000 to 0.000) | 1,063 | 0.058 (0.000 to 0.170) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.672 (0.614 to 0.722) | -0.001 (-0.002 to -0.000) | 1,063 | 0.057 (0.000 to 0.151) | 0.001 (0.000 to 0.019) | 718 |
| kidney | gain_2.0 | 0.671 (0.610 to 0.724) | 0.000 (-0.005 to 0.019) | 1,063 | 0.031 (0.000 to 0.075) | 0.028 (0.000 to 0.094) | 718 |
| kidney | offset_-0.2 | 0.531 (0.479 to 0.577) | 0.140 (0.124 to 0.157) | 1,063 | 0.018 (0.000 to 0.038) | 0.040 (0.000 to 0.132) | 718 |
| kidney | offset_+0.2 | 0.672 (0.613 to 0.722) | -0.000 (-0.001 to 0.000) | 1,063 | 0.058 (0.000 to 0.170) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gamma_0.5 | 0.657 (0.599 to 0.704) | 0.015 (0.001 to 0.019) | 1,063 | 0.029 (0.000 to 0.154) | 0.029 (-0.027 to 0.033) | 718 |
| kidney | gamma_2.0 | 0.627 (0.587 to 0.662) | 0.044 (0.025 to 0.060) | 1,063 | 0.064 (0.000 to 0.100) | -0.006 (-0.051 to 0.073) | 718 |
| kidney | contrast_0.6 | 0.671 (0.613 to 0.721) | -0.000 (-0.000 to 0.000) | 1,063 | 0.058 (0.000 to 0.170) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.667 (0.607 to 0.717) | 0.004 (-0.001 to 0.013) | 1,063 | 0.064 (0.000 to 0.133) | -0.006 (-0.026 to 0.036) | 718 |
| stomach | unchanged | 0.049 (0.010 to 0.100) | reference | 367 | 0.440 (0.252 to 0.734) | reference | 1,512 |
| stomach | gain_0.5 | 0.049 (0.010 to 0.100) | 0.000 (0.000 to 0.000) | 367 | 0.440 (0.252 to 0.734) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.049 (0.010 to 0.100) | 0.000 (0.000 to 0.000) | 367 | 0.440 (0.252 to 0.734) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.048 (0.008 to 0.099) | 0.001 (0.000 to 0.002) | 367 | 0.449 (0.269 to 0.741) | -0.009 (-0.019 to -0.002) | 1,512 |
| stomach | gain_2.0 | 0.042 (0.000 to 0.097) | 0.007 (0.002 to 0.012) | 367 | 0.541 (0.376 to 0.839) | -0.101 (-0.151 to -0.056) | 1,512 |
| stomach | offset_-0.2 | 0.101 (0.090 to 0.109) | -0.052 (-0.086 to -0.006) | 367 | 0.099 (0.025 to 0.260) | 0.341 (0.222 to 0.477) | 1,512 |
| stomach | offset_+0.2 | 0.049 (0.010 to 0.100) | 0.000 (-0.000 to 0.000) | 367 | 0.442 (0.255 to 0.733) | -0.003 (-0.006 to 0.002) | 1,512 |
| stomach | gamma_0.5 | 0.018 (0.000 to 0.055) | 0.031 (0.010 to 0.047) | 367 | 0.876 (0.832 to 0.983) | -0.437 (-0.593 to -0.249) | 1,512 |
| stomach | gamma_2.0 | 0.095 (0.076 to 0.124) | -0.046 (-0.082 to -0.019) | 367 | 0.067 (0.017 to 0.122) | 0.373 (0.231 to 0.618) | 1,512 |
| stomach | contrast_0.6 | 0.049 (0.010 to 0.100) | 0.000 (0.000 to 0.000) | 367 | 0.440 (0.252 to 0.734) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.062 (0.020 to 0.111) | -0.013 (-0.014 to -0.010) | 367 | 0.325 (0.157 to 0.559) | 0.114 (0.087 to 0.167) | 1,512 |
| gallbladder | unchanged | 0.000 (0.000 to 0.000) | reference | 268 | 1.000 (1.000 to 1.000) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_2.0 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | offset_-0.2 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | offset_+0.2 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_2.0 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_0.6 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.000 (0.000 to 0.000) | 0.000 (0.000 to 0.000) | 268 | 1.000 (1.000 to 1.000) | 0.000 (0.000 to 0.000) | 1,495 |

### R4: DINOv3 ConvNeXt-B, MLP decoder

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.926 (0.921 to 0.929) | 2,288 | 0.929 (0.908 to 0.948) | 630 | 0.930 (0.909 to 0.950) | 0.946 (0.928 to 0.963) |
| liver | test | 0.907 (0.877 to 0.928) | 1,617 | 0.584 (0.435 to 0.677) | 543 | 0.615 (0.440 to 0.702) | 0.703 (0.494 to 0.779) |
| kidney | val | 0.932 (0.927 to 0.937) | 1,486 | 0.977 (0.967 to 0.987) | 836 | 0.977 (0.967 to 0.987) | 0.984 (0.975 to 0.992) |
| kidney | test | 0.910 (0.873 to 0.923) | 1,063 | 0.951 (0.609 to 1.000) | 718 | 0.960 (0.609 to 1.000) | 0.974 (0.718 to 1.000) |
| stomach | val | 0.773 (0.756 to 0.790) | 539 | 0.950 (0.939 to 0.960) | 1,617 | 0.955 (0.945 to 0.964) | 0.979 (0.972 to 0.986) |
| stomach | test | 0.618 (0.391 to 0.750) | 367 | 0.714 (0.486 to 0.921) | 1,512 | 0.738 (0.517 to 0.937) | 0.868 (0.737 to 0.981) |
| gallbladder | val | 0.845 (0.822 to 0.865) | 316 | 0.981 (0.975 to 0.987) | 1,916 | 0.985 (0.980 to 0.990) | 0.995 (0.992 to 0.998) |
| gallbladder | test | 0.838 (0.803 to 0.883) | 268 | 0.941 (0.926 to 0.971) | 1,495 | 0.956 (0.942 to 0.983) | 0.994 (0.990 to 1.000) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.019 (-0.004 to 0.049) |
| kidney | 0.022 (0.008 to 0.061) |
| stomach | 0.155 (0.026 to 0.374) |
| gallbladder | 0.007 (-0.040 to 0.047) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, DEC-066 rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.907 (0.877 to 0.928) | >= 0.85 | met |
| W1 | kidney | 0.910 (0.873 to 0.923) | >= 0.70 | met |
| W1 | stomach | 0.618 (0.391 to 0.750) | >= 0.70 | not met |
| W1 | gallbladder | 0.838 (0.803 to 0.883) | >= 0.70 | met |
| W2 | liver | 0.584 (0.435 to 0.677) | >= 0.90 | not met |
| W2 | kidney | 0.951 (0.609 to 1.000) | >= 0.90 | met, but the 95% CI lower bound is on the wrong side of the bar |
| W2 | stomach | 0.714 (0.486 to 0.921) | >= 0.90 | not met |
| W2 | gallbladder | 0.941 (0.926 to 0.971) | >= 0.90 | met |
| W3 | liver | 0.019 (-0.004 to 0.049) | <= 0.10 | met |
| W3 | kidney | 0.022 (0.008 to 0.061) | <= 0.10 | met |
| W3 | stomach | 0.155 (0.026 to 0.374) | <= 0.10 | not met |
| W3 | gallbladder | 0.007 (-0.040 to 0.047) | <= 0.10 | met |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.946 (469) | 0.500 (2) | 0.924 (222) | 0.980 (247) | 0.817 (187) | 0.982 (284) | n/a (0) | 0.987 (469) |
| G2 | 306 | 0.958 (191) | 0.974 (114) | 0.957 (305) | 1.000 (1) | 0.884 (103) | 0.960 (201) | n/a (0) | 1.000 (304) |
| G3 | 236 | 0.938 (236) | n/a (0) | 0.901 (52) | n/a (0) | 0.625 (52) | n/a (0) | 0.897 (52) | n/a (0) |
| G4 | 174 | 0.884 (112) | 0.968 (62) | 0.949 (174) | n/a (0) | 0.883 (59) | 0.913 (115) | n/a (0) | 0.994 (174) |
| G5 | 170 | 0.933 (161) | 0.667 (9) | 0.845 (5) | 0.994 (165) | 0.862 (8) | 1.000 (162) | n/a (0) | 1.000 (170) |
| G6 | 137 | 0.288 (6) | 0.969 (130) | 0.955 (137) | n/a (0) | n/a (0) | 1.000 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.903 (109) | n/a (0) | 0.914 (30) | n/a (0) | 0.653 (7) | n/a (0) | 0.894 (58) | n/a (0) |
| G8 | 136 | 0.783 (2) | 0.992 (133) | 0.930 (136) | n/a (0) | 0.598 (1) | 0.993 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.912 (75) | n/a (0) | 0.915 (59) | n/a (0) | 0.551 (4) | n/a (0) | 0.848 (37) | n/a (0) |
| G10 | 101 | 0.935 (101) | n/a (0) | 0.655 (5) | n/a (0) | 0.527 (19) | n/a (0) | 0.715 (15) | n/a (0) |
| G11 | 100 | 0.941 (100) | n/a (0) | 0.917 (89) | 1.000 (11) | 0.942 (1) | 0.704 (27) | 0.738 (1) | 0.889 (27) |
| G12 | 99 | 0.916 (91) | n/a (0) | 0.753 (13) | n/a (0) | n/a (0) | n/a (0) | 0.832 (26) | n/a (0) |
| G13 | 96 | 0.870 (72) | 0.375 (24) | 0.900 (17) | 0.937 (79) | 0.689 (9) | 0.897 (87) | 0.825 (57) | 0.821 (39) |
| G14 | 77 | 0.924 (75) | n/a (0) | 0.869 (8) | n/a (0) | 0.510 (4) | n/a (0) | 0.669 (10) | n/a (0) |
| G15 | 63 | 0.942 (63) | n/a (0) | 0.945 (31) | n/a (0) | 0.737 (16) | n/a (0) | 0.801 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 0.982 (55) | 0.955 (55) | n/a (0) | n/a (0) | 1.000 (55) | n/a (0) | 1.000 (55) |
| G17 | 50 | 0.972 (50) | n/a (0) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) |
| G18 | 46 | 0.898 (45) | n/a (0) | 0.820 (15) | n/a (0) | 0.634 (23) | n/a (0) | 0.884 (5) | n/a (0) |
| G19 | 45 | 0.947 (45) | n/a (0) | n/a (0) | 0.977 (44) | 0.668 (31) | 0.308 (13) | 0.775 (16) | 0.897 (29) |
| G20 | 42 | 0.910 (42) | n/a (0) | 0.855 (2) | 0.949 (39) | n/a (0) | 0.902 (41) | 0.508 (1) | 1.000 (40) |
| G21 | 39 | 0.945 (39) | n/a (0) | n/a (0) | 1.000 (39) | n/a (0) | 0.795 (39) | 0.508 (3) | 0.889 (36) |
| G22 | 34 | 0.905 (34) | n/a (0) | 0.451 (2) | 1.000 (32) | 0.635 (3) | 0.871 (31) | 0.884 (4) | 0.967 (30) |
| G23 | 32 | 0.918 (28) | 0.250 (4) | 0.897 (11) | 0.952 (21) | 0.820 (3) | 0.759 (29) | 0.908 (7) | 0.920 (25) |
| G24 | 30 | 0.917 (30) | n/a (0) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.612 (3) | 0.962 (26) | 0.949 (29) | n/a (0) | n/a (0) | 1.000 (29) | n/a (0) | 1.000 (29) |
| G26 | 27 | 0.611 (2) | 0.880 (25) | 0.950 (27) | n/a (0) | n/a (0) | 1.000 (27) | n/a (0) | 1.000 (27) |
| G27 | 26 | 0.892 (8) | 0.778 (18) | 0.910 (10) | 0.938 (16) | n/a (0) | 0.962 (26) | 0.938 (1) | 0.920 (25) |
| G28 | 18 | 0.899 (6) | 0.917 (12) | 0.938 (9) | 0.889 (9) | n/a (0) | 1.000 (18) | 0.767 (1) | 0.941 (17) |
| G29 | 13 | 0.727 (11) | 1.000 (2) | 0.944 (13) | n/a (0) | 0.000 (1) | 0.833 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.934 (12) | n/a (0) | 0.896 (1) | n/a (0) | 0.280 (5) | n/a (0) | 0.914 (3) | n/a (0) |
| G31 | 12 | 0.931 (11) | 1.000 (1) | 0.631 (3) | 1.000 (9) | 0.571 (2) | 0.700 (10) | 0.904 (2) | 0.900 (10) |
| G32 | 12 | 0.809 (12) | n/a (0) | n/a (0) | 0.917 (12) | n/a (0) | 1.000 (12) | 0.915 (12) | n/a (0) |
| G33 | 11 | 0.790 (11) | n/a (0) | 0.920 (1) | 1.000 (10) | 0.882 (1) | 0.900 (10) | 0.857 (1) | 0.900 (10) |
| G34 | 10 | 0.938 (10) | n/a (0) | 0.933 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.847 (7) | 0.667 (3) | 0.385 (1) | 0.889 (9) | n/a (0) | 1.000 (10) | 0.880 (3) | 0.571 (7) |
| G36 | 7 | n/a (0) | 0.714 (7) | 0.933 (7) | n/a (0) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G37 | 7 | 0.936 (7) | n/a (0) | 0.922 (1) | 1.000 (6) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G38 | 5 | 0.912 (5) | n/a (0) | n/a (0) | 1.000 (5) | n/a (0) | 0.800 (5) | n/a (0) | 0.800 (5) |
| G39 | 3 | 0.965 (3) | n/a (0) | 0.937 (3) | n/a (0) | n/a (0) | 1.000 (3) | n/a (0) | 1.000 (3) |
| G40 | 2 | 0.954 (2) | n/a (0) | 0.937 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.882 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 1.000 (2) | 0.971 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 1.000 (1) | 0.937 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.914 (649) | 0.583 (12) | 0.851 (40) | 0.968 (620) | 0.649 (129) | 0.464 (530) | 0.830 (138) | 0.925 (522) |
| G2 | 466 | 0.907 (165) | 0.681 (301) | 0.927 (463) | 0.667 (3) | n/a (0) | 0.876 (466) | 0.874 (8) | 0.934 (458) |
| G3 | 304 | 0.851 (120) | 0.459 (183) | 0.913 (304) | n/a (0) | 0.000 (1) | 0.983 (302) | n/a (0) | 0.980 (303) |
| G4 | 201 | 0.947 (201) | n/a (0) | 0.917 (28) | n/a (0) | 0.760 (93) | n/a (0) | 0.889 (46) | n/a (0) |
| G5 | 186 | 0.836 (181) | n/a (0) | 0.819 (59) | n/a (0) | 0.391 (79) | n/a (0) | 0.767 (31) | n/a (0) |
| G6 | 126 | 0.901 (101) | 0.360 (25) | 0.896 (107) | 0.263 (19) | n/a (0) | 0.516 (126) | n/a (0) | 0.937 (126) |
| G7 | 112 | 0.941 (112) | n/a (0) | 0.912 (28) | n/a (0) | 0.764 (43) | n/a (0) | 0.890 (21) | n/a (0) |
| G8 | 41 | 0.965 (41) | n/a (0) | n/a (0) | 1.000 (41) | n/a (0) | 0.707 (41) | 0.810 (4) | 0.946 (37) |
| G9 | 31 | 0.952 (31) | n/a (0) | 0.949 (5) | 1.000 (26) | 0.390 (22) | 0.667 (9) | 0.766 (12) | 0.842 (19) |
| G10 | 30 | 0.874 (9) | 0.524 (21) | 0.926 (29) | 1.000 (1) | n/a (0) | 0.767 (30) | n/a (0) | 1.000 (30) |
| G11 | 8 | 0.889 (7) | 1.000 (1) | n/a (0) | 1.000 (8) | n/a (0) | 0.750 (8) | 0.913 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 15): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.907 (0.877 to 0.928) | reference | 1,617 | 0.584 (0.435 to 0.677) | reference | 543 |
| liver | gain_0.5 | 0.907 (0.877 to 0.928) | 0.000 (0.000 to 0.000) | 1,617 | 0.584 (0.435 to 0.677) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.907 (0.877 to 0.928) | 0.000 (0.000 to 0.000) | 1,617 | 0.584 (0.435 to 0.677) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.907 (0.877 to 0.928) | 0.000 (-0.000 to 0.000) | 1,617 | 0.584 (0.435 to 0.677) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_2.0 | 0.903 (0.877 to 0.925) | 0.004 (-0.001 to 0.007) | 1,617 | 0.558 (0.336 to 0.669) | 0.026 (0.003 to 0.128) | 543 |
| liver | offset_-0.2 | 0.900 (0.869 to 0.921) | 0.006 (0.003 to 0.013) | 1,617 | 0.582 (0.415 to 0.680) | 0.002 (-0.003 to 0.024) | 543 |
| liver | offset_+0.2 | 0.907 (0.877 to 0.928) | 0.000 (0.000 to 0.000) | 1,617 | 0.584 (0.435 to 0.677) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.907 (0.881 to 0.926) | -0.000 (-0.005 to 0.003) | 1,617 | 0.569 (0.344 to 0.662) | 0.015 (-0.001 to 0.109) | 543 |
| liver | gamma_2.0 | 0.905 (0.873 to 0.927) | 0.002 (-0.001 to 0.006) | 1,617 | 0.593 (0.441 to 0.689) | -0.009 (-0.029 to 0.000) | 543 |
| liver | contrast_0.6 | 0.907 (0.877 to 0.928) | 0.000 (0.000 to 0.000) | 1,617 | 0.584 (0.435 to 0.677) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.907 (0.877 to 0.929) | -0.000 (-0.002 to 0.001) | 1,617 | 0.606 (0.440 to 0.702) | -0.022 (-0.026 to 0.000) | 543 |
| kidney | unchanged | 0.910 (0.873 to 0.923) | reference | 1,063 | 0.951 (0.609 to 1.000) | reference | 718 |
| kidney | gain_0.5 | 0.910 (0.873 to 0.923) | 0.000 (0.000 to 0.000) | 1,063 | 0.951 (0.609 to 1.000) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.910 (0.873 to 0.923) | 0.000 (0.000 to 0.000) | 1,063 | 0.951 (0.609 to 1.000) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.910 (0.873 to 0.922) | 0.000 (-0.000 to 0.000) | 1,063 | 0.950 (0.600 to 0.986) | 0.001 (0.000 to 0.026) | 718 |
| kidney | gain_2.0 | 0.908 (0.866 to 0.922) | 0.003 (-0.000 to 0.010) | 1,063 | 0.953 (0.734 to 0.986) | -0.001 (-0.136 to 0.022) | 718 |
| kidney | offset_-0.2 | 0.901 (0.855 to 0.915) | 0.009 (0.005 to 0.021) | 1,063 | 0.929 (0.566 to 1.000) | 0.022 (0.000 to 0.056) | 718 |
| kidney | offset_+0.2 | 0.910 (0.873 to 0.923) | -0.000 (-0.000 to 0.000) | 1,063 | 0.951 (0.609 to 1.000) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gamma_0.5 | 0.910 (0.875 to 0.922) | 0.000 (-0.002 to 0.001) | 1,063 | 0.935 (0.533 to 0.980) | 0.017 (0.011 to 0.087) | 718 |
| kidney | gamma_2.0 | 0.911 (0.874 to 0.923) | -0.001 (-0.001 to 0.001) | 1,063 | 0.953 (0.566 to 1.000) | -0.001 (-0.005 to 0.056) | 718 |
| kidney | contrast_0.6 | 0.910 (0.873 to 0.923) | 0.000 (0.000 to 0.000) | 1,063 | 0.951 (0.609 to 1.000) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.911 (0.873 to 0.924) | -0.001 (-0.001 to -0.000) | 1,063 | 0.950 (0.609 to 1.000) | 0.001 (0.000 to 0.002) | 718 |
| stomach | unchanged | 0.618 (0.391 to 0.750) | reference | 367 | 0.714 (0.486 to 0.921) | reference | 1,512 |
| stomach | gain_0.5 | 0.618 (0.391 to 0.750) | 0.000 (0.000 to 0.000) | 367 | 0.714 (0.486 to 0.921) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.618 (0.391 to 0.750) | 0.000 (0.000 to 0.000) | 367 | 0.714 (0.486 to 0.921) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.618 (0.395 to 0.750) | -0.000 (-0.003 to 0.001) | 367 | 0.716 (0.488 to 0.925) | -0.002 (-0.008 to 0.000) | 1,512 |
| stomach | gain_2.0 | 0.615 (0.402 to 0.742) | 0.003 (-0.007 to 0.018) | 367 | 0.718 (0.493 to 0.927) | -0.004 (-0.012 to 0.007) | 1,512 |
| stomach | offset_-0.2 | 0.632 (0.416 to 0.750) | -0.014 (-0.024 to 0.002) | 367 | 0.687 (0.450 to 0.905) | 0.028 (0.015 to 0.053) | 1,512 |
| stomach | offset_+0.2 | 0.618 (0.391 to 0.750) | -0.000 (-0.000 to 0.000) | 367 | 0.714 (0.486 to 0.920) | 0.001 (0.000 to 0.005) | 1,512 |
| stomach | gamma_0.5 | 0.640 (0.477 to 0.741) | -0.022 (-0.065 to 0.007) | 367 | 0.692 (0.440 to 0.916) | 0.022 (-0.008 to 0.055) | 1,512 |
| stomach | gamma_2.0 | 0.623 (0.390 to 0.755) | -0.005 (-0.016 to 0.009) | 367 | 0.699 (0.471 to 0.910) | 0.015 (0.005 to 0.053) | 1,512 |
| stomach | contrast_0.6 | 0.618 (0.391 to 0.750) | 0.000 (0.000 to 0.000) | 367 | 0.714 (0.486 to 0.921) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.620 (0.399 to 0.754) | -0.002 (-0.008 to 0.005) | 367 | 0.720 (0.490 to 0.926) | -0.005 (-0.012 to -0.002) | 1,512 |
| gallbladder | unchanged | 0.838 (0.803 to 0.883) | reference | 268 | 0.941 (0.926 to 0.971) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.838 (0.803 to 0.883) | 0.000 (0.000 to 0.000) | 268 | 0.941 (0.926 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.838 (0.803 to 0.883) | 0.000 (0.000 to 0.000) | 268 | 0.941 (0.926 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.839 (0.804 to 0.885) | -0.001 (-0.001 to -0.000) | 268 | 0.941 (0.926 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_2.0 | 0.841 (0.804 to 0.887) | -0.003 (-0.004 to -0.000) | 268 | 0.940 (0.923 to 0.969) | 0.001 (-0.002 to 0.003) | 1,495 |
| gallbladder | offset_-0.2 | 0.814 (0.748 to 0.876) | 0.024 (0.004 to 0.058) | 268 | 0.938 (0.906 to 0.956) | 0.003 (-0.010 to 0.037) | 1,495 |
| gallbladder | offset_+0.2 | 0.838 (0.804 to 0.884) | -0.000 (-0.001 to 0.000) | 268 | 0.941 (0.926 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.837 (0.801 to 0.881) | 0.001 (-0.001 to 0.005) | 268 | 0.944 (0.927 to 0.973) | -0.003 (-0.008 to 0.000) | 1,495 |
| gallbladder | gamma_2.0 | 0.835 (0.807 to 0.881) | 0.003 (-0.006 to 0.006) | 268 | 0.948 (0.930 to 0.969) | -0.007 (-0.015 to 0.002) | 1,495 |
| gallbladder | contrast_0.6 | 0.838 (0.803 to 0.883) | 0.000 (0.000 to 0.000) | 268 | 0.941 (0.926 to 0.971) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.836 (0.797 to 0.882) | 0.002 (-0.000 to 0.007) | 268 | 0.942 (0.927 to 0.971) | -0.001 (-0.002 to 0.000) | 1,495 |

### R5: DINOv3 ConvNeXt-B, U-Net-style decoder

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.923 (0.918 to 0.927) | 2,288 | 0.957 (0.941 to 0.972) | 630 | 0.959 (0.943 to 0.973) | 0.973 (0.960 to 0.985) |
| liver | test | 0.898 (0.851 to 0.927) | 1,617 | 0.670 (0.415 to 0.803) | 543 | 0.689 (0.440 to 0.814) | 0.740 (0.511 to 0.849) |
| kidney | val | 0.933 (0.929 to 0.937) | 1,486 | 0.959 (0.946 to 0.972) | 836 | 0.963 (0.950 to 0.975) | 0.977 (0.967 to 0.987) |
| kidney | test | 0.912 (0.881 to 0.924) | 1,063 | 0.942 (0.526 to 0.973) | 718 | 0.946 (0.526 to 0.976) | 0.958 (0.590 to 0.983) |
| stomach | val | 0.764 (0.745 to 0.782) | 539 | 0.968 (0.959 to 0.976) | 1,617 | 0.972 (0.964 to 0.980) | 0.987 (0.981 to 0.992) |
| stomach | test | 0.565 (0.383 to 0.754) | 367 | 0.767 (0.599 to 0.923) | 1,512 | 0.779 (0.613 to 0.934) | 0.899 (0.821 to 0.973) |
| gallbladder | val | 0.842 (0.818 to 0.863) | 316 | 0.985 (0.979 to 0.990) | 1,916 | 0.988 (0.983 to 0.993) | 0.994 (0.991 to 0.997) |
| gallbladder | test | 0.835 (0.810 to 0.884) | 268 | 0.944 (0.933 to 0.966) | 1,495 | 0.955 (0.945 to 0.977) | 0.989 (0.983 to 0.997) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.025 (-0.006 to 0.072) |
| kidney | 0.021 (0.008 to 0.053) |
| stomach | 0.199 (0.017 to 0.386) |
| gallbladder | 0.008 (-0.045 to 0.042) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, DEC-066 rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.898 (0.851 to 0.927) | >= 0.85 | met |
| W1 | kidney | 0.912 (0.881 to 0.924) | >= 0.70 | met |
| W1 | stomach | 0.565 (0.383 to 0.754) | >= 0.70 | not met |
| W1 | gallbladder | 0.835 (0.810 to 0.884) | >= 0.70 | met |
| W2 | liver | 0.670 (0.415 to 0.803) | >= 0.90 | not met |
| W2 | kidney | 0.942 (0.526 to 0.973) | >= 0.90 | met, but the 95% CI lower bound is on the wrong side of the bar |
| W2 | stomach | 0.767 (0.599 to 0.923) | >= 0.90 | not met |
| W2 | gallbladder | 0.944 (0.933 to 0.966) | >= 0.90 | met |
| W3 | liver | 0.025 (-0.006 to 0.072) | <= 0.10 | met |
| W3 | kidney | 0.021 (0.008 to 0.053) | <= 0.10 | met |
| W3 | stomach | 0.199 (0.017 to 0.386) | <= 0.10 | not met |
| W3 | gallbladder | 0.008 (-0.045 to 0.042) | <= 0.10 | met |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.947 (469) | 0.500 (2) | 0.924 (222) | 0.976 (247) | 0.821 (187) | 0.989 (284) | n/a (0) | 0.994 (469) |
| G2 | 306 | 0.957 (191) | 1.000 (114) | 0.957 (305) | 1.000 (1) | 0.866 (103) | 0.990 (201) | n/a (0) | 1.000 (304) |
| G3 | 236 | 0.935 (236) | n/a (0) | 0.899 (52) | n/a (0) | 0.631 (52) | n/a (0) | 0.883 (52) | n/a (0) |
| G4 | 174 | 0.895 (112) | 0.984 (62) | 0.952 (174) | n/a (0) | 0.879 (59) | 0.939 (115) | n/a (0) | 0.994 (174) |
| G5 | 170 | 0.934 (161) | 0.778 (9) | 0.895 (5) | 1.000 (165) | 0.863 (8) | 1.000 (162) | n/a (0) | 1.000 (170) |
| G6 | 137 | 0.171 (6) | 1.000 (130) | 0.955 (137) | n/a (0) | n/a (0) | 0.993 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.906 (109) | n/a (0) | 0.899 (30) | n/a (0) | 0.518 (7) | n/a (0) | 0.894 (58) | n/a (0) |
| G8 | 136 | 0.794 (2) | 0.992 (133) | 0.929 (136) | n/a (0) | 0.777 (1) | 0.993 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.901 (75) | n/a (0) | 0.904 (59) | n/a (0) | 0.669 (4) | n/a (0) | 0.846 (37) | n/a (0) |
| G10 | 101 | 0.934 (101) | n/a (0) | 0.665 (5) | n/a (0) | 0.497 (19) | n/a (0) | 0.736 (15) | n/a (0) |
| G11 | 100 | 0.940 (100) | n/a (0) | 0.925 (89) | 0.909 (11) | 0.918 (1) | 0.815 (27) | 0.790 (1) | 0.852 (27) |
| G12 | 99 | 0.917 (91) | n/a (0) | 0.812 (13) | n/a (0) | n/a (0) | n/a (0) | 0.854 (26) | n/a (0) |
| G13 | 96 | 0.863 (72) | 0.500 (24) | 0.907 (17) | 0.835 (79) | 0.522 (9) | 0.885 (87) | 0.821 (57) | 0.795 (39) |
| G14 | 77 | 0.903 (75) | n/a (0) | 0.864 (8) | n/a (0) | 0.399 (4) | n/a (0) | 0.594 (10) | n/a (0) |
| G15 | 63 | 0.940 (63) | n/a (0) | 0.943 (31) | n/a (0) | 0.778 (16) | n/a (0) | 0.790 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 1.000 (55) | 0.955 (55) | n/a (0) | n/a (0) | 1.000 (55) | n/a (0) | 1.000 (55) |
| G17 | 50 | 0.973 (50) | n/a (0) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) |
| G18 | 46 | 0.901 (45) | n/a (0) | 0.837 (15) | n/a (0) | 0.608 (23) | n/a (0) | 0.897 (5) | n/a (0) |
| G19 | 45 | 0.945 (45) | n/a (0) | n/a (0) | 0.955 (44) | 0.627 (31) | 0.538 (13) | 0.789 (16) | 0.931 (29) |
| G20 | 42 | 0.908 (42) | n/a (0) | 0.860 (2) | 0.846 (39) | n/a (0) | 0.902 (41) | 0.648 (1) | 1.000 (40) |
| G21 | 39 | 0.944 (39) | n/a (0) | n/a (0) | 0.974 (39) | n/a (0) | 0.872 (39) | 0.542 (3) | 0.861 (36) |
| G22 | 34 | 0.900 (34) | n/a (0) | 0.449 (2) | 1.000 (32) | 0.524 (3) | 0.935 (31) | 0.765 (4) | 0.967 (30) |
| G23 | 32 | 0.868 (28) | 0.250 (4) | 0.916 (11) | 0.952 (21) | 0.809 (3) | 0.862 (29) | 0.909 (7) | 1.000 (25) |
| G24 | 30 | 0.920 (30) | n/a (0) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.590 (3) | 0.962 (26) | 0.948 (29) | n/a (0) | n/a (0) | 1.000 (29) | n/a (0) | 1.000 (29) |
| G26 | 27 | 0.120 (2) | 0.960 (25) | 0.948 (27) | n/a (0) | n/a (0) | 1.000 (27) | n/a (0) | 1.000 (27) |
| G27 | 26 | 0.780 (8) | 0.944 (18) | 0.897 (10) | 0.938 (16) | n/a (0) | 1.000 (26) | 0.947 (1) | 0.960 (25) |
| G28 | 18 | 0.902 (6) | 0.917 (12) | 0.941 (9) | 1.000 (9) | n/a (0) | 1.000 (18) | 0.774 (1) | 1.000 (17) |
| G29 | 13 | 0.721 (11) | 0.500 (2) | 0.941 (13) | n/a (0) | 0.000 (1) | 1.000 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.917 (12) | n/a (0) | 0.910 (1) | n/a (0) | 0.239 (5) | n/a (0) | 0.935 (3) | n/a (0) |
| G31 | 12 | 0.856 (11) | 1.000 (1) | 0.634 (3) | 1.000 (9) | 0.837 (2) | 0.900 (10) | 0.937 (2) | 1.000 (10) |
| G32 | 12 | 0.823 (12) | n/a (0) | n/a (0) | 0.917 (12) | n/a (0) | 1.000 (12) | 0.906 (12) | n/a (0) |
| G33 | 11 | 0.792 (11) | n/a (0) | 0.898 (1) | 1.000 (10) | 0.886 (1) | 1.000 (10) | 0.795 (1) | 0.900 (10) |
| G34 | 10 | 0.934 (10) | n/a (0) | 0.935 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.866 (7) | 0.667 (3) | 0.593 (1) | 0.889 (9) | n/a (0) | 1.000 (10) | 0.878 (3) | 0.714 (7) |
| G36 | 7 | n/a (0) | 0.857 (7) | 0.929 (7) | n/a (0) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G37 | 7 | 0.937 (7) | n/a (0) | 0.932 (1) | 1.000 (6) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G38 | 5 | 0.887 (5) | n/a (0) | n/a (0) | 0.800 (5) | n/a (0) | 0.800 (5) | n/a (0) | 0.800 (5) |
| G39 | 3 | 0.967 (3) | n/a (0) | 0.924 (3) | n/a (0) | n/a (0) | 1.000 (3) | n/a (0) | 1.000 (3) |
| G40 | 2 | 0.951 (2) | n/a (0) | 0.943 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.888 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 1.000 (2) | 0.972 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 1.000 (1) | 0.939 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.912 (649) | 0.750 (12) | 0.851 (40) | 0.965 (620) | 0.534 (129) | 0.583 (530) | 0.817 (138) | 0.933 (522) |
| G2 | 466 | 0.903 (165) | 0.807 (301) | 0.929 (463) | 0.667 (3) | n/a (0) | 0.880 (466) | 0.855 (8) | 0.939 (458) |
| G3 | 304 | 0.822 (120) | 0.503 (183) | 0.908 (304) | n/a (0) | 0.000 (1) | 0.974 (302) | n/a (0) | 0.974 (303) |
| G4 | 201 | 0.950 (201) | n/a (0) | 0.918 (28) | n/a (0) | 0.777 (93) | n/a (0) | 0.888 (46) | n/a (0) |
| G5 | 186 | 0.781 (181) | n/a (0) | 0.843 (59) | n/a (0) | 0.314 (79) | n/a (0) | 0.780 (31) | n/a (0) |
| G6 | 126 | 0.905 (101) | 0.240 (25) | 0.906 (107) | 0.158 (19) | n/a (0) | 0.627 (126) | n/a (0) | 0.937 (126) |
| G7 | 112 | 0.943 (112) | n/a (0) | 0.908 (28) | n/a (0) | 0.747 (43) | n/a (0) | 0.898 (21) | n/a (0) |
| G8 | 41 | 0.965 (41) | n/a (0) | n/a (0) | 1.000 (41) | n/a (0) | 0.756 (41) | 0.766 (4) | 0.919 (37) |
| G9 | 31 | 0.950 (31) | n/a (0) | 0.954 (5) | 0.885 (26) | 0.421 (22) | 0.444 (9) | 0.819 (12) | 0.895 (19) |
| G10 | 30 | 0.868 (9) | 0.619 (21) | 0.916 (29) | 1.000 (1) | n/a (0) | 0.833 (30) | n/a (0) | 1.000 (30) |
| G11 | 8 | 0.865 (7) | 1.000 (1) | n/a (0) | 1.000 (8) | n/a (0) | 1.000 (8) | 0.911 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 17): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.898 (0.851 to 0.927) | reference | 1,617 | 0.670 (0.415 to 0.803) | reference | 543 |
| liver | gain_0.5 | 0.898 (0.851 to 0.927) | 0.000 (0.000 to 0.000) | 1,617 | 0.670 (0.415 to 0.803) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.898 (0.851 to 0.927) | -0.000 (-0.000 to 0.000) | 1,617 | 0.670 (0.415 to 0.803) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.898 (0.851 to 0.927) | 0.000 (-0.000 to 0.000) | 1,617 | 0.670 (0.415 to 0.803) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_2.0 | 0.893 (0.851 to 0.924) | 0.005 (-0.002 to 0.009) | 1,617 | 0.670 (0.373 to 0.799) | 0.000 (-0.015 to 0.087) | 543 |
| liver | offset_-0.2 | 0.890 (0.844 to 0.919) | 0.008 (0.001 to 0.020) | 1,617 | 0.621 (0.407 to 0.757) | 0.050 (-0.024 to 0.066) | 543 |
| liver | offset_+0.2 | 0.898 (0.851 to 0.927) | 0.000 (-0.000 to 0.000) | 1,617 | 0.670 (0.415 to 0.803) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.898 (0.859 to 0.925) | -0.001 (-0.009 to 0.003) | 1,617 | 0.669 (0.458 to 0.790) | 0.002 (-0.054 to 0.015) | 543 |
| liver | gamma_2.0 | 0.894 (0.843 to 0.925) | 0.003 (0.001 to 0.009) | 1,617 | 0.632 (0.387 to 0.788) | 0.039 (-0.016 to 0.077) | 543 |
| liver | contrast_0.6 | 0.898 (0.851 to 0.927) | -0.000 (-0.000 to 0.000) | 1,617 | 0.670 (0.415 to 0.803) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.898 (0.850 to 0.927) | 0.000 (-0.001 to 0.001) | 1,617 | 0.667 (0.422 to 0.811) | 0.004 (-0.029 to 0.020) | 543 |
| kidney | unchanged | 0.912 (0.881 to 0.924) | reference | 1,063 | 0.942 (0.526 to 0.973) | reference | 718 |
| kidney | gain_0.5 | 0.912 (0.881 to 0.924) | 0.000 (0.000 to 0.000) | 1,063 | 0.942 (0.526 to 0.973) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.912 (0.881 to 0.924) | 0.000 (0.000 to 0.000) | 1,063 | 0.942 (0.526 to 0.973) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.912 (0.881 to 0.924) | -0.000 (-0.000 to 0.000) | 1,063 | 0.940 (0.507 to 0.967) | 0.001 (0.000 to 0.035) | 718 |
| kidney | gain_2.0 | 0.909 (0.879 to 0.922) | 0.002 (-0.001 to 0.007) | 1,063 | 0.936 (0.533 to 0.964) | 0.006 (-0.020 to 0.028) | 718 |
| kidney | offset_-0.2 | 0.902 (0.867 to 0.912) | 0.010 (0.004 to 0.018) | 1,063 | 0.928 (0.482 to 0.962) | 0.014 (0.000 to 0.077) | 718 |
| kidney | offset_+0.2 | 0.912 (0.881 to 0.924) | -0.000 (-0.000 to 0.000) | 1,063 | 0.942 (0.526 to 0.973) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gamma_0.5 | 0.911 (0.885 to 0.922) | 0.000 (-0.006 to 0.002) | 1,063 | 0.923 (0.533 to 0.959) | 0.018 (-0.020 to 0.028) | 718 |
| kidney | gamma_2.0 | 0.911 (0.879 to 0.924) | 0.000 (-0.002 to 0.003) | 1,063 | 0.937 (0.442 to 0.968) | 0.004 (-0.003 to 0.105) | 718 |
| kidney | contrast_0.6 | 0.912 (0.881 to 0.924) | -0.000 (-0.000 to 0.000) | 1,063 | 0.942 (0.526 to 0.973) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.912 (0.881 to 0.924) | -0.000 (-0.002 to -0.000) | 1,063 | 0.936 (0.513 to 0.963) | 0.006 (0.000 to 0.029) | 718 |
| stomach | unchanged | 0.565 (0.383 to 0.754) | reference | 367 | 0.767 (0.599 to 0.923) | reference | 1,512 |
| stomach | gain_0.5 | 0.565 (0.383 to 0.754) | 0.000 (0.000 to 0.000) | 367 | 0.767 (0.599 to 0.923) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.565 (0.383 to 0.754) | 0.000 (0.000 to 0.000) | 367 | 0.767 (0.599 to 0.923) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.566 (0.383 to 0.758) | -0.001 (-0.004 to 0.002) | 367 | 0.768 (0.600 to 0.926) | -0.001 (-0.007 to 0.001) | 1,512 |
| stomach | gain_2.0 | 0.562 (0.385 to 0.753) | 0.003 (-0.004 to 0.011) | 367 | 0.771 (0.605 to 0.932) | -0.004 (-0.015 to 0.003) | 1,512 |
| stomach | offset_-0.2 | 0.592 (0.394 to 0.758) | -0.027 (-0.053 to -0.002) | 367 | 0.725 (0.550 to 0.899) | 0.042 (0.021 to 0.057) | 1,512 |
| stomach | offset_+0.2 | 0.565 (0.383 to 0.754) | -0.000 (-0.001 to -0.000) | 367 | 0.767 (0.599 to 0.923) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gamma_0.5 | 0.569 (0.407 to 0.739) | -0.004 (-0.037 to 0.014) | 367 | 0.769 (0.593 to 0.933) | -0.002 (-0.016 to 0.010) | 1,512 |
| stomach | gamma_2.0 | 0.583 (0.391 to 0.761) | -0.018 (-0.036 to -0.003) | 367 | 0.738 (0.564 to 0.900) | 0.029 (0.022 to 0.045) | 1,512 |
| stomach | contrast_0.6 | 0.565 (0.383 to 0.754) | 0.000 (0.000 to 0.000) | 367 | 0.767 (0.599 to 0.923) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.569 (0.378 to 0.760) | -0.004 (-0.007 to 0.004) | 367 | 0.769 (0.597 to 0.927) | -0.001 (-0.010 to 0.004) | 1,512 |
| gallbladder | unchanged | 0.835 (0.810 to 0.884) | reference | 268 | 0.944 (0.933 to 0.966) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.835 (0.810 to 0.884) | 0.000 (0.000 to 0.000) | 268 | 0.944 (0.933 to 0.966) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.835 (0.810 to 0.884) | 0.000 (0.000 to 0.000) | 268 | 0.944 (0.933 to 0.966) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.835 (0.810 to 0.885) | -0.001 (-0.001 to -0.000) | 268 | 0.944 (0.933 to 0.966) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_2.0 | 0.834 (0.806 to 0.884) | 0.001 (-0.003 to 0.009) | 268 | 0.946 (0.934 to 0.969) | -0.003 (-0.004 to 0.000) | 1,495 |
| gallbladder | offset_-0.2 | 0.823 (0.786 to 0.882) | 0.012 (-0.000 to 0.028) | 268 | 0.940 (0.923 to 0.960) | 0.003 (0.000 to 0.015) | 1,495 |
| gallbladder | offset_+0.2 | 0.835 (0.810 to 0.884) | -0.000 (-0.000 to -0.000) | 268 | 0.944 (0.933 to 0.966) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.834 (0.810 to 0.882) | 0.001 (-0.005 to 0.003) | 268 | 0.955 (0.942 to 0.982) | -0.011 (-0.016 to -0.008) | 1,495 |
| gallbladder | gamma_2.0 | 0.836 (0.811 to 0.883) | -0.002 (-0.003 to 0.002) | 268 | 0.946 (0.933 to 0.964) | -0.002 (-0.007 to 0.004) | 1,495 |
| gallbladder | contrast_0.6 | 0.835 (0.810 to 0.884) | 0.000 (0.000 to 0.000) | 268 | 0.944 (0.933 to 0.966) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.835 (0.810 to 0.884) | -0.000 (-0.001 to 0.000) | 268 | 0.945 (0.933 to 0.963) | -0.001 (-0.006 to 0.004) | 1,495 |

### R6: DINOv3 ConvNeXt-B, UPerNet decoder

Table: W1 and W2 per organ and split, value (95% CI) and n scored samples. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; W2 at the 0.1% and 1% area floors (information only, DEC-076 rule 2). Val: 3,007 samples in 2,920 images; test: 2,168 samples in 11 datasource groups. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images. Presence states read from: the sample file. Split samples without a per-sample record: val 0, test 0.

| Organ | Split | W1 (95% CI) | n positive | W2 (95% CI) | n closed negative | W2, 0.1% floor (95% CI) | W2, 1% floor (95% CI) |
|---|---|---|---|---|---|---|---|
| liver | val | 0.926 (0.922 to 0.930) | 2,288 | 0.943 (0.924 to 0.960) | 630 | 0.946 (0.928 to 0.963) | 0.960 (0.946 to 0.975) |
| liver | test | 0.897 (0.851 to 0.926) | 1,617 | 0.569 (0.324 to 0.733) | 543 | 0.600 (0.349 to 0.772) | 0.659 (0.410 to 0.826) |
| kidney | val | 0.930 (0.924 to 0.935) | 1,486 | 0.977 (0.966 to 0.987) | 836 | 0.982 (0.971 to 0.990) | 0.988 (0.980 to 0.995) |
| kidney | test | 0.904 (0.866 to 0.918) | 1,063 | 0.857 (0.455 to 0.949) | 718 | 0.868 (0.480 to 0.949) | 0.897 (0.567 to 0.957) |
| stomach | val | 0.772 (0.754 to 0.789) | 539 | 0.965 (0.956 to 0.974) | 1,617 | 0.968 (0.959 to 0.976) | 0.986 (0.980 to 0.991) |
| stomach | test | 0.571 (0.407 to 0.757) | 367 | 0.778 (0.619 to 0.933) | 1,512 | 0.797 (0.642 to 0.943) | 0.903 (0.826 to 0.977) |
| gallbladder | val | 0.846 (0.821 to 0.867) | 316 | 0.987 (0.982 to 0.992) | 1,916 | 0.991 (0.986 to 0.995) | 0.996 (0.993 to 0.998) |
| gallbladder | test | 0.824 (0.789 to 0.892) | 268 | 0.958 (0.946 to 0.974) | 1,495 | 0.965 (0.954 to 0.981) | 0.993 (0.990 to 0.997) |

Table: W3 = W1(val) - W1(test) per organ, value (95% CI); val and test drawn independently. 95% percentile CI, cluster bootstrap, 2,000 replicates, seed 0; clusters: test datasource groups, val images.

| Organ | W3 (95% CI) |
|---|---|
| liver | 0.030 (-0.001 to 0.076) |
| kidney | 0.026 (0.011 to 0.065) |
| stomach | 0.201 (0.016 to 0.377) |
| gallbladder | 0.022 (-0.049 to 0.066) |

Table: Result of each criterion and organ against the Epic 1 pass levels (DEC-065 Table 1, DEC-066 rule 1; DEC-076 rule 5), W1 and W2 on test. 'met' = the point estimate meets the pass level; the remark names a 95% CI bound on the wrong side of it (lower bound for W1 and W2, upper bound for W3); 'the bar' in the remark's fixed wording is the pass level.

| Criterion | Organ | Value (95% CI) | Pass level | Result against the pass level |
|---|---|---|---|---|
| W1 | liver | 0.897 (0.851 to 0.926) | >= 0.85 | met |
| W1 | kidney | 0.904 (0.866 to 0.918) | >= 0.70 | met |
| W1 | stomach | 0.571 (0.407 to 0.757) | >= 0.70 | not met |
| W1 | gallbladder | 0.824 (0.789 to 0.892) | >= 0.70 | met |
| W2 | liver | 0.569 (0.324 to 0.733) | >= 0.90 | not met |
| W2 | kidney | 0.857 (0.455 to 0.949) | >= 0.90 | not met |
| W2 | stomach | 0.778 (0.619 to 0.933) | >= 0.90 | not met |
| W2 | gallbladder | 0.958 (0.946 to 0.974) | >= 0.90 | met |
| W3 | liver | 0.030 (-0.001 to 0.076) | <= 0.10 | met |
| W3 | kidney | 0.026 (0.011 to 0.065) | <= 0.10 | met |
| W3 | stomach | 0.201 (0.016 to 0.377) | <= 0.10 | not met |
| W3 | gallbladder | 0.022 (-0.049 to 0.066) | <= 0.10 | met |

All criteria met: no.

Table: Per datasource group, val split (43 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 471 | 0.948 (469) | 0.500 (2) | 0.929 (222) | 0.980 (247) | 0.825 (187) | 0.986 (284) | n/a (0) | 0.998 (469) |
| G2 | 306 | 0.959 (191) | 0.947 (114) | 0.957 (305) | 1.000 (1) | 0.883 (103) | 0.945 (201) | n/a (0) | 0.997 (304) |
| G3 | 236 | 0.936 (236) | n/a (0) | 0.907 (52) | n/a (0) | 0.641 (52) | n/a (0) | 0.896 (52) | n/a (0) |
| G4 | 174 | 0.900 (112) | 0.968 (62) | 0.949 (174) | n/a (0) | 0.875 (59) | 0.904 (115) | n/a (0) | 0.994 (174) |
| G5 | 170 | 0.940 (161) | 0.889 (9) | 0.887 (5) | 1.000 (165) | 0.860 (8) | 0.994 (162) | n/a (0) | 1.000 (170) |
| G6 | 137 | 0.287 (6) | 0.977 (130) | 0.955 (137) | n/a (0) | n/a (0) | 1.000 (136) | n/a (0) | 1.000 (136) |
| G7 | 137 | 0.907 (109) | n/a (0) | 0.912 (30) | n/a (0) | 0.704 (7) | n/a (0) | 0.904 (58) | n/a (0) |
| G8 | 136 | 0.849 (2) | 0.992 (133) | 0.933 (136) | n/a (0) | 0.708 (1) | 0.993 (134) | n/a (0) | 1.000 (135) |
| G9 | 122 | 0.911 (75) | n/a (0) | 0.878 (59) | n/a (0) | 0.411 (4) | n/a (0) | 0.859 (37) | n/a (0) |
| G10 | 101 | 0.937 (101) | n/a (0) | 0.579 (5) | n/a (0) | 0.463 (19) | n/a (0) | 0.801 (15) | n/a (0) |
| G11 | 100 | 0.941 (100) | n/a (0) | 0.920 (89) | 1.000 (11) | 0.924 (1) | 0.889 (27) | 0.820 (1) | 0.889 (27) |
| G12 | 99 | 0.921 (91) | n/a (0) | 0.765 (13) | n/a (0) | n/a (0) | n/a (0) | 0.828 (26) | n/a (0) |
| G13 | 96 | 0.870 (72) | 0.542 (24) | 0.871 (17) | 0.911 (79) | 0.626 (9) | 0.931 (87) | 0.813 (57) | 0.872 (39) |
| G14 | 77 | 0.919 (75) | n/a (0) | 0.768 (8) | n/a (0) | 0.439 (4) | n/a (0) | 0.677 (10) | n/a (0) |
| G15 | 63 | 0.940 (63) | n/a (0) | 0.948 (31) | n/a (0) | 0.727 (16) | n/a (0) | 0.506 (1) | n/a (0) |
| G16 | 55 | n/a (0) | 1.000 (55) | 0.955 (55) | n/a (0) | n/a (0) | 1.000 (55) | n/a (0) | 1.000 (55) |
| G17 | 50 | 0.973 (50) | n/a (0) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) | n/a (0) | 1.000 (50) |
| G18 | 46 | 0.902 (45) | n/a (0) | 0.791 (15) | n/a (0) | 0.656 (23) | n/a (0) | 0.902 (5) | n/a (0) |
| G19 | 45 | 0.946 (45) | n/a (0) | n/a (0) | 0.977 (44) | 0.670 (31) | 0.692 (13) | 0.779 (16) | 0.897 (29) |
| G20 | 42 | 0.908 (42) | n/a (0) | 0.457 (2) | 0.974 (39) | n/a (0) | 1.000 (41) | 0.289 (1) | 1.000 (40) |
| G21 | 39 | 0.944 (39) | n/a (0) | n/a (0) | 1.000 (39) | n/a (0) | 0.923 (39) | 0.486 (3) | 0.833 (36) |
| G22 | 34 | 0.903 (34) | n/a (0) | 0.461 (2) | 1.000 (32) | 0.298 (3) | 0.871 (31) | 0.655 (4) | 0.967 (30) |
| G23 | 32 | 0.899 (28) | 0.500 (4) | 0.919 (11) | 0.952 (21) | 0.815 (3) | 0.862 (29) | 0.916 (7) | 1.000 (25) |
| G24 | 30 | 0.915 (30) | n/a (0) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) | n/a (0) | 1.000 (30) |
| G25 | 29 | 0.564 (3) | 1.000 (26) | 0.949 (29) | n/a (0) | n/a (0) | 1.000 (29) | n/a (0) | 1.000 (29) |
| G26 | 27 | 0.469 (2) | 0.920 (25) | 0.949 (27) | n/a (0) | n/a (0) | 0.963 (27) | n/a (0) | 1.000 (27) |
| G27 | 26 | 0.812 (8) | 0.944 (18) | 0.912 (10) | 0.938 (16) | n/a (0) | 1.000 (26) | 0.955 (1) | 0.960 (25) |
| G28 | 18 | 0.898 (6) | 0.833 (12) | 0.945 (9) | 0.778 (9) | n/a (0) | 1.000 (18) | 0.689 (1) | 1.000 (17) |
| G29 | 13 | 0.702 (11) | 0.500 (2) | 0.944 (13) | n/a (0) | 0.000 (1) | 0.917 (12) | n/a (0) | 1.000 (13) |
| G30 | 12 | 0.933 (12) | n/a (0) | 0.906 (1) | n/a (0) | 0.282 (5) | n/a (0) | 0.937 (3) | n/a (0) |
| G31 | 12 | 0.930 (11) | 1.000 (1) | 0.630 (3) | 1.000 (9) | 0.659 (2) | 0.900 (10) | 0.920 (2) | 1.000 (10) |
| G32 | 12 | 0.818 (12) | n/a (0) | n/a (0) | 1.000 (12) | n/a (0) | 1.000 (12) | 0.924 (12) | n/a (0) |
| G33 | 11 | 0.791 (11) | n/a (0) | 0.906 (1) | 0.900 (10) | 0.902 (1) | 1.000 (10) | 0.873 (1) | 0.800 (10) |
| G34 | 10 | 0.933 (10) | n/a (0) | 0.936 (8) | n/a (0) | n/a (0) | n/a (0) | n/a (0) | n/a (0) |
| G35 | 10 | 0.801 (7) | 0.667 (3) | 0.000 (1) | 1.000 (9) | n/a (0) | 0.900 (10) | 0.851 (3) | 0.857 (7) |
| G36 | 7 | n/a (0) | 0.714 (7) | 0.923 (7) | n/a (0) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G37 | 7 | 0.937 (7) | n/a (0) | 0.925 (1) | 1.000 (6) | n/a (0) | 1.000 (7) | n/a (0) | 1.000 (7) |
| G38 | 5 | 0.900 (5) | n/a (0) | n/a (0) | 1.000 (5) | n/a (0) | 1.000 (5) | n/a (0) | 1.000 (5) |
| G39 | 3 | 0.963 (3) | n/a (0) | 0.933 (3) | n/a (0) | n/a (0) | 1.000 (3) | n/a (0) | 1.000 (3) |
| G40 | 2 | 0.939 (2) | n/a (0) | 0.947 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G41 | 2 | 0.877 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G42 | 2 | n/a (0) | 1.000 (2) | 0.972 (2) | n/a (0) | n/a (0) | 1.000 (2) | n/a (0) | 1.000 (2) |
| G43 | 1 | n/a (0) | 1.000 (1) | 0.937 (1) | n/a (0) | n/a (0) | 1.000 (1) | n/a (0) | 1.000 (1) |

Table: Per datasource group, test split (11 datasource groups, named G1.. by decreasing sample count; no group number shown): samples, and per organ W1 and W2 with n scored samples (point values, no CI).

| Datasource group (rank) | Samples | liver W1 (n) | liver W2 (n) | kidney W1 (n) | kidney W2 (n) | stomach W1 (n) | stomach W2 (n) | gallbladder W1 (n) | gallbladder W2 (n) |
|---|---|---|---|---|---|---|---|---|---|
| G1 | 663 | 0.913 (649) | 0.833 (12) | 0.841 (40) | 0.873 (620) | 0.528 (129) | 0.608 (530) | 0.799 (138) | 0.958 (522) |
| G2 | 466 | 0.901 (165) | 0.731 (301) | 0.923 (463) | 0.000 (3) | n/a (0) | 0.873 (466) | 0.873 (8) | 0.943 (458) |
| G3 | 304 | 0.759 (120) | 0.328 (183) | 0.906 (304) | n/a (0) | 0.000 (1) | 0.983 (302) | n/a (0) | 0.977 (303) |
| G4 | 201 | 0.950 (201) | n/a (0) | 0.924 (28) | n/a (0) | 0.774 (93) | n/a (0) | 0.907 (46) | n/a (0) |
| G5 | 186 | 0.816 (181) | n/a (0) | 0.831 (59) | n/a (0) | 0.343 (79) | n/a (0) | 0.754 (31) | n/a (0) |
| G6 | 126 | 0.898 (101) | 0.240 (25) | 0.872 (107) | 0.105 (19) | n/a (0) | 0.627 (126) | n/a (0) | 0.960 (126) |
| G7 | 112 | 0.944 (112) | n/a (0) | 0.921 (28) | n/a (0) | 0.765 (43) | n/a (0) | 0.898 (21) | n/a (0) |
| G8 | 41 | 0.965 (41) | n/a (0) | n/a (0) | 1.000 (41) | n/a (0) | 0.854 (41) | 0.744 (4) | 0.973 (37) |
| G9 | 31 | 0.952 (31) | n/a (0) | 0.952 (5) | 0.846 (26) | 0.439 (22) | 0.444 (9) | 0.767 (12) | 0.895 (19) |
| G10 | 30 | 0.873 (9) | 0.571 (21) | 0.899 (29) | 1.000 (1) | n/a (0) | 0.800 (30) | n/a (0) | 1.000 (30) |
| G11 | 8 | 0.889 (7) | 1.000 (1) | n/a (0) | 1.000 (8) | n/a (0) | 1.000 (8) | 0.919 (8) | n/a (0) |

Samples whose sample-file presence state differs from the presence state read from the target, per split and organ: val liver 0, kidney 0, stomach 0, gallbladder 0; test liver 0, kidney 0, stomach 0, gallbladder 0.

Table: Brightness shift test, test split, checkpoint selected on val (epoch 19): W1 and W2 per organ, for the unchanged read (the reference) and at each level of bright_grid_v1, value (95% CI), and the drop W(unchanged) - W(level), value (95% CI); a positive drop is a lower score at the level. W1 = mean DSC over samples where the organ is positive; W2 = share of closed-negative samples with 0 predicted pixels; n = scored samples, the same at every level. 2,168 samples in 11 clusters (datasource groups). 95% percentile CI, paired cluster bootstrap, 2,000 replicates, seed 0: each replicate draws the clusters once and uses them for the unchanged read and every level (DEC-076 rule 4, DEC-079 rule 3.2). Presence states read from: the sample file. Split samples without a per-sample record: 0.

| Organ | Unchanged or level | W1 (95% CI) | W1 drop (95% CI) | n positive | W2 (95% CI) | W2 drop (95% CI) | n closed negative |
|---|---|---|---|---|---|---|---|
| liver | unchanged | 0.897 (0.851 to 0.926) | reference | 1,617 | 0.569 (0.324 to 0.733) | reference | 543 |
| liver | gain_0.5 | 0.897 (0.851 to 0.926) | 0.000 (0.000 to 0.000) | 1,617 | 0.569 (0.324 to 0.733) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_0.7 | 0.897 (0.851 to 0.926) | -0.000 (-0.000 to 0.000) | 1,617 | 0.569 (0.324 to 0.733) | 0.000 (0.000 to 0.000) | 543 |
| liver | gain_1.4 | 0.897 (0.851 to 0.926) | -0.000 (-0.000 to 0.000) | 1,617 | 0.571 (0.324 to 0.737) | -0.002 (-0.003 to 0.000) | 543 |
| liver | gain_2.0 | 0.896 (0.855 to 0.924) | 0.001 (-0.006 to 0.005) | 1,617 | 0.573 (0.333 to 0.732) | -0.004 (-0.015 to 0.087) | 543 |
| liver | offset_-0.2 | 0.887 (0.832 to 0.920) | 0.010 (0.005 to 0.020) | 1,617 | 0.554 (0.282 to 0.738) | 0.015 (-0.036 to 0.060) | 543 |
| liver | offset_+0.2 | 0.897 (0.851 to 0.926) | 0.000 (-0.000 to 0.000) | 1,617 | 0.569 (0.324 to 0.733) | 0.000 (0.000 to 0.000) | 543 |
| liver | gamma_0.5 | 0.899 (0.859 to 0.926) | -0.002 (-0.008 to 0.001) | 1,617 | 0.589 (0.362 to 0.748) | -0.020 (-0.039 to 0.055) | 543 |
| liver | gamma_2.0 | 0.890 (0.834 to 0.923) | 0.007 (0.002 to 0.016) | 1,617 | 0.562 (0.306 to 0.731) | 0.007 (-0.054 to 0.033) | 543 |
| liver | contrast_0.6 | 0.897 (0.851 to 0.926) | -0.000 (-0.000 to 0.000) | 1,617 | 0.569 (0.324 to 0.733) | 0.000 (0.000 to 0.000) | 543 |
| liver | contrast_1.5 | 0.896 (0.847 to 0.926) | 0.001 (-0.000 to 0.004) | 1,617 | 0.582 (0.335 to 0.749) | -0.013 (-0.024 to 0.000) | 543 |
| kidney | unchanged | 0.904 (0.866 to 0.918) | reference | 1,063 | 0.857 (0.455 to 0.949) | reference | 718 |
| kidney | gain_0.5 | 0.904 (0.866 to 0.918) | 0.000 (0.000 to 0.000) | 1,063 | 0.857 (0.455 to 0.949) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_0.7 | 0.904 (0.866 to 0.918) | -0.000 (-0.000 to 0.000) | 1,063 | 0.857 (0.455 to 0.949) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gain_1.4 | 0.904 (0.866 to 0.918) | -0.000 (-0.001 to 0.000) | 1,063 | 0.855 (0.445 to 0.943) | 0.001 (0.000 to 0.026) | 718 |
| kidney | gain_2.0 | 0.903 (0.868 to 0.917) | 0.001 (-0.004 to 0.003) | 1,063 | 0.819 (0.569 to 0.928) | 0.038 (-0.159 to 0.065) | 718 |
| kidney | offset_-0.2 | 0.897 (0.855 to 0.910) | 0.007 (0.004 to 0.011) | 1,063 | 0.870 (0.423 to 0.933) | -0.014 (-0.019 to 0.053) | 718 |
| kidney | offset_+0.2 | 0.904 (0.866 to 0.918) | -0.000 (-0.000 to 0.000) | 1,063 | 0.857 (0.455 to 0.949) | 0.000 (0.000 to 0.000) | 718 |
| kidney | gamma_0.5 | 0.906 (0.871 to 0.919) | -0.001 (-0.010 to 0.001) | 1,063 | 0.740 (0.567 to 0.957) | 0.117 (-0.119 to 0.140) | 718 |
| kidney | gamma_2.0 | 0.903 (0.863 to 0.918) | 0.001 (-0.001 to 0.004) | 1,063 | 0.841 (0.418 to 0.943) | 0.015 (0.000 to 0.039) | 718 |
| kidney | contrast_0.6 | 0.904 (0.866 to 0.918) | 0.000 (0.000 to 0.000) | 1,063 | 0.857 (0.455 to 0.949) | 0.000 (0.000 to 0.000) | 718 |
| kidney | contrast_1.5 | 0.905 (0.867 to 0.919) | -0.001 (-0.003 to 0.000) | 1,063 | 0.866 (0.469 to 0.957) | -0.010 (-0.026 to 0.000) | 718 |
| stomach | unchanged | 0.571 (0.407 to 0.757) | reference | 367 | 0.778 (0.619 to 0.933) | reference | 1,512 |
| stomach | gain_0.5 | 0.571 (0.407 to 0.757) | 0.000 (0.000 to 0.000) | 367 | 0.778 (0.619 to 0.933) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_0.7 | 0.571 (0.407 to 0.757) | 0.000 (0.000 to 0.000) | 367 | 0.778 (0.619 to 0.933) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_1.4 | 0.570 (0.397 to 0.759) | 0.001 (-0.002 to 0.007) | 367 | 0.778 (0.619 to 0.933) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | gain_2.0 | 0.567 (0.356 to 0.760) | 0.004 (-0.008 to 0.027) | 367 | 0.778 (0.622 to 0.937) | -0.001 (-0.009 to 0.005) | 1,512 |
| stomach | offset_-0.2 | 0.589 (0.408 to 0.756) | -0.018 (-0.047 to 0.006) | 367 | 0.743 (0.564 to 0.923) | 0.034 (0.009 to 0.061) | 1,512 |
| stomach | offset_+0.2 | 0.571 (0.406 to 0.758) | 0.001 (-0.000 to 0.003) | 367 | 0.777 (0.618 to 0.931) | 0.001 (0.000 to 0.005) | 1,512 |
| stomach | gamma_0.5 | 0.585 (0.401 to 0.758) | -0.014 (-0.036 to 0.010) | 367 | 0.769 (0.604 to 0.933) | 0.009 (-0.018 to 0.023) | 1,512 |
| stomach | gamma_2.0 | 0.589 (0.414 to 0.754) | -0.017 (-0.044 to 0.005) | 367 | 0.756 (0.578 to 0.930) | 0.022 (0.002 to 0.048) | 1,512 |
| stomach | contrast_0.6 | 0.571 (0.407 to 0.757) | 0.000 (0.000 to 0.000) | 367 | 0.778 (0.619 to 0.933) | 0.000 (0.000 to 0.000) | 1,512 |
| stomach | contrast_1.5 | 0.571 (0.396 to 0.758) | 0.001 (-0.006 to 0.012) | 367 | 0.772 (0.601 to 0.932) | 0.006 (-0.005 to 0.026) | 1,512 |
| gallbladder | unchanged | 0.824 (0.789 to 0.892) | reference | 268 | 0.958 (0.946 to 0.974) | reference | 1,495 |
| gallbladder | gain_0.5 | 0.824 (0.789 to 0.892) | 0.000 (0.000 to 0.000) | 268 | 0.958 (0.946 to 0.974) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_0.7 | 0.824 (0.789 to 0.892) | 0.000 (0.000 to 0.000) | 268 | 0.958 (0.946 to 0.974) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gain_1.4 | 0.824 (0.789 to 0.893) | -0.000 (-0.002 to -0.000) | 268 | 0.959 (0.946 to 0.977) | -0.001 (-0.003 to 0.000) | 1,495 |
| gallbladder | gain_2.0 | 0.822 (0.787 to 0.892) | 0.002 (-0.002 to 0.005) | 268 | 0.955 (0.941 to 0.971) | 0.003 (0.002 to 0.007) | 1,495 |
| gallbladder | offset_-0.2 | 0.809 (0.762 to 0.885) | 0.015 (0.006 to 0.032) | 268 | 0.957 (0.945 to 0.970) | 0.001 (-0.002 to 0.011) | 1,495 |
| gallbladder | offset_+0.2 | 0.824 (0.789 to 0.892) | -0.000 (-0.001 to -0.000) | 268 | 0.958 (0.946 to 0.974) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | gamma_0.5 | 0.823 (0.787 to 0.890) | 0.001 (-0.001 to 0.005) | 268 | 0.957 (0.943 to 0.974) | 0.001 (-0.001 to 0.008) | 1,495 |
| gallbladder | gamma_2.0 | 0.827 (0.797 to 0.893) | -0.004 (-0.014 to 0.000) | 268 | 0.961 (0.951 to 0.973) | -0.003 (-0.008 to 0.004) | 1,495 |
| gallbladder | contrast_0.6 | 0.824 (0.789 to 0.892) | 0.000 (0.000 to 0.000) | 268 | 0.958 (0.946 to 0.974) | 0.000 (0.000 to 0.000) | 1,495 |
| gallbladder | contrast_1.5 | 0.824 (0.788 to 0.892) | -0.001 (-0.002 to 0.002) | 268 | 0.957 (0.948 to 0.972) | 0.001 (-0.002 to 0.003) | 1,495 |
