---
id: EXP-009
title: Epic 1 test split - long-axis agreement, a boundary metric and organ detection rates of R4 and R1 against reference levels set in advance
status: planned
created: 2026-12-10
from: [DEC-190]
related: [EXP-005, DIS-109, DEC-065, DEC-076]
---
# EXP-009: Epic 1 test split - long-axis agreement, a boundary metric and organ detection rates against reference levels set in advance

Board task: [TASK-465 (epic 1 test split through the scoring entry point: long-axis agreement, a boundary metric and organ detection rates against levels set in advance)](../../backlog/tasks/task-465%20-%20Epic-1-test-split-through-the-public-test-entry-point-kidney-and-liver-long-axis-limits-of-agreement-in-percent-a-boundary-metric-per-organ-and-organ-detection-false-positive-and-false-negative-rates-against-levels-set-in-advance-DEC-190.md).

- Date: plan and reference levels 2026-12-10 (this version, committed before any number was computed); inference and analysis: not yet
- Code commit: `a8deb28` of the code repo (master with the merged entry point of [TASK-458](../../backlog/tasks/task-458%20-%20Epic-1-public-test-reader-and-scoring-entry-point-public-outline-sets-and-public-organ-class-sets-through-the-training-input-pipeline-Dice-with-a-boundary-metric-organ-detection-and-long-axis-agreement-synthetic-tests-DEC-190.md), the epic 1 public test reader and scoring entry point; `scripts/eval_public.py`, `src/sonoai/evaluation/outline_metrics.py`, `src/sonoai/training/public_anatomy.py`)
- Config: no training config; the two frozen runs of [EXP-005](EXP-005-epic1-six-recipes-seed0.md) (epic 1, six recipes R1 to R6 at seed 0), each scored with its checkpoint selected on val
- Runs (scored, under the runs root of member dev01): `261120_epic1.r4_dinov3_mlp/261120_runpod_a100_r4/261124-032858` (recipe R4, selected epoch 15), `261120_epic1.r1_transunet_in21k/261120_runpod_a100_r1/261124-014259` (recipe R1, selected epoch 30)
- Outputs (under the runs root of member dev02, new folders): `t465-test-split-r4`, `t465-test-split-r1`, `t465-test-split-r4-minus-r1`
- Data: dataset version 261023, plain style on machine01 (CPU, nothing leaves machine01), sample file `anatomy_e1_samples_v3` (the run's sha256 is checked by the reader), test split: 2,168 samples in 11 datasource groups not in train or val

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).
Aggregates only: no images, file names, sample numbers or datasource names; datasource groups are named by rank of size (G1 = largest of the 11 test datasource groups), as in the value table record [anatomy_e1_value_table.md](../datasets/261023/anatomy_e1_value_table.md) (the epic 1 value table of [TASK-459](../../backlog/tasks/task-459%20-%20Epic-1-value-table-from-the-EXP-005-per-sample-records-organ-detection-sensitivity-and-specificity-per-organ-R4-against-R1-with-paired-intervals-results-without-the-near-linked-test-groups-beside-the-reference-lines-DEC-190.md), computed from the EXP-005 per-sample records). This record adds to that value table and must not contradict it.

## Question / hypothesis

Rule 8 (the audience is buyers and partners) of [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (epic 1 value case: six value claims with reference lines, three stages) asks for two claim forms that the EXP-005 records cannot give, because they hold no predicted outline: a length within a stated percent of the reader's, and false positive and false negative rates of organ detection beside levels set in advance. Fact F9 of [DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (the epic 1 value case discussion; F9 = guidance on metrics, Metrics Reloaded) adds a boundary metric beside the overlap metric.

Question: on the test split of dataset 261023, how close is the longest axis of the predicted outline of recipe R4 (DINOv3 ConvNeXt-B encoder, MLP decoder; the primary model) and of recipe R1 (TransUNet with ImageNet-21k weights; the baseline) to the longest axis of the labeler's outline, how close are the two boundaries, and how often is an organ drawn that is absent or missed that is present, each beside a reference level written down here before any number was computed?

**Kind of study.** The reference levels and every analysis choice below are fixed in advance; the comparison with each level is descriptive. No level is an acceptance criterion of epic 1: none changes the bar of [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) (epic 1 mission) or the pass rule of [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (epic 1 metrics), as rule 1 (independent report with no bar) of DEC-190 says. With respect to epic 1 the study is exploratory. No p-values are computed.

## Setup

### Design

1. **Inference.** Each run folder is scored once on the test split with the entry point of TASK-458 (`scripts/eval_public.py split`), on machine01's CPU, through the training input pipeline (unaugmented reads, crop, stretch resize to the recipe's 224 x 224 input grid, the recipe's normalisation). Nothing is trained, tuned or selected on test: the checkpoint is the one selected on val in EXP-005 (rule 3 of DEC-076, checkpoint selection on val). The entry point writes per-sample records (no file name or image identifier) and a report into a new folder under the runs root.
2. **Reproduction check first** (see Fixed analysis choices, point 9). It decides whether any other number of this record is used.
3. **Analysis** of the records with `sonoai.evaluation.outline_metrics` (`outline_report`, `paired_report`): no new inference, no table read.

### Data

Test split of the epic 1 sample file v3 of dataset 261023, counts as in EXP-005 and the value table record (no new table read for this version):

Table 1. Test split counts per organ: organ-present samples (sample file state positive; each has the labeler's outline) and organ-absent samples (closed negatives: the state is negative), for all 11 test datasource groups and without the 3 near-linked groups (proposed term T459-1, near-linked: at least half of the group's samples have a near-duplicate link to a train or val image; the groups ranked 4, 5 and 7 by size, 499 samples). Samples whose state is unknown are not scored for that organ.

| Block | Samples (groups) | Liver present / absent | Kidney present / absent | Gallbladder present / absent | Stomach present / absent |
|---|---|---|---|---|---|
| All 11 groups | 2,168 (11) | 1,617 / 543 | 1,063 / 718 | 268 / 1,495 | 367 / 1,512 |
| Without the 3 near-linked groups | 1,669 (8) | 1,123 / 543 | 948 / 718 | 170 / 1,495 | 152 / 1,512 |

### Runs and checkpoints

Table 2. The two scored runs (both run on RunPod in EXP-005, status done), the checkpoint and the output folder of this record.

| Recipe | Model and weights at start | Run (under the runs root, member dev01) | Checkpoint | Output folder (runs root, member dev02) |
|---|---|---|---|---|
| R4 (primary) | DINOv3 ConvNeXt-B encoder, MLP decoder | `261120_epic1.r4_dinov3_mlp/261120_runpod_a100_r4/261124-032858` | `checkpoints/best.pt`, epoch 15 selected on val | `t465-test-split-r4` |
| R1 (baseline) | TransUNet, ImageNet-21k weights | `261120_epic1.r1_transunet_in21k/261120_runpod_a100_r1/261124-014259` | `checkpoints/best.pt`, epoch 30 selected on val (last epoch; possibly undertrained, EXP-005 Table 1) | `t465-test-split-r1` |

The paired difference R4 minus R1 goes to `t465-test-split-r4-minus-r1`.

### Reference levels, set before any number was computed

Each level is **context from other images and other tasks**: a number a reader already trusts (a reference line, proposed term T459-2, in the sense of rule 2 of DEC-190), quoted with what its source measured. **None is an acceptance criterion of epic 1, and none is the bar of DEC-065 (epic 1 mission).** The report never calls our model better or worse than a product tested on other images.

Table 3. The reference levels of this record, their sources and what each source measured.

| Measure of this record | Reference level | Source and what it measured | How the source was read |
|---|---|---|---|
| Longest axis, relative difference predicted minus labeler, 95% limits of agreement | Both limits within -14.3% to +14.3% | The 510(k) summary K253595 (Philips, automatic abdominal measurement; source [12] of DIS-109, fact F14): automatic kidney length against the average of 3 sonographers' measurements, 150 exams at 3 sites; result -7.10% to 8.02% against a criterion of plus or minus 14.3% | Read only on a mirror of the FDA summary text (fda.innolitics.com), not on the FDA PDF; re-read before outside use |
| Organ detection, false positive rate (organ absent, organ drawn) | Under 5% | The 510(k) summary K232787 (anatomy highlighting for ultrasound-guided nerve blocks; source [13] of DIS-109, fact F14): 183 scans, correct 96.7%, false positive 1.1%, false negative 2.2%, against levels of at least 80%, under 5% and under 15% | Read only on a mirror of the FDA summary text; how K232787 defines a false positive or a false negative (per structure, per frame or per scan) is not known to us |
| Organ detection, false negative rate (organ present, nothing drawn) | Under 15% | K232787, as above | As above |
| Dice per organ (mean over organ-present samples, W1 of DEC-076) | At least 0.80 | The 510(k) summary K253366 (GE LOGIQ Fortis, abdominal view detection; fact F8 of DIS-109): 1,186 images of 49 subjects from one country, acceptance level 0.80 for accuracy, sensitivity, specificity and Dice; result Dice 0.82; the summary does not say on which structure the Dice is computed | Re-read as PDF text (FDA site) on 2026-12-09 |

What differs from the sources, said now so that no result is read against them as a test:

- **Long axis.** K253595 compares an automatic caliper length in physical units with the average of 3 sonographers on kidney exams. This record compares the longest axis (proposed term T458-2: the largest distance between two pixel centres of the largest 8-connected part of a mask) of the predicted outline with that of one labeler's outline, as a ratio, on still frames that were not chosen as long-axis views. The level was set for the kidney; it is quoted beside the liver and the gallbladder as the same number, not as a level anyone set for them.
- **Detection rates.** K232787 is another task (nerve block anatomy, other organs) on other images. K253366 is view detection; its Dice structure is unstated.
- **Readers.** All three sources use 2 or 3 expert readers; our reference is one labeler's outline per image.

### Fixed analysis choices

1. **Boundary metric.** Normalised surface Dice (proposed term T458-1: the share of the boundary pixels of both masks that lie within a tolerance t of the other mask's boundary) at tolerances t = 1, 2, 3 and 5 pixels of the model's 224 x 224 input grid, per organ, mean over organ-present samples. **No reference level**: descriptive only. A sample with the organ present and nothing predicted scores 0.
2. **Longest axis.** Measured on the predicted and the reference mask of each organ-present sample. **Lengths in crop pixels lead** (the input-grid lengths scaled back per axis to the crop, so the stretch resize does not bend them); lengths in input-grid pixels are a second column. Per sample the relative difference is (predicted minus labeler) / labeler. Scored on organ-present samples where both masks have an axis and the labeler's axis is above 0; samples with no predicted pixel are left out of the agreement and counted (they are false negatives of point 4).
3. **Limits of agreement.** Mean m and sample standard deviation s (ddof 1) of the relative differences; 95% limits of agreement m - 1.96 s and m + 1.96 s (Bland and Altman 1986, doi:10.1016/S0140-6736(86)90837-8; DOI checked by the lead, definition not re-read). Reported in percent with n, mean, both limits, and a 95% confidence interval for the mean and for each limit.
4. **Organ detection** (proposed term T458-5). An organ counts as predicted when the model predicts **at least 1 pixel** of it (row 1, leading). Second row, fixed now: **at least 502 pixels**, which is at least 1% of the crop area: the crop fills the whole input grid under the stretch resize of both recipes (224 x 224 = 50,176 input-grid pixels; 1% = 501.76, so "at least 1%" is at least 502 whole pixels). The entry point's `--min-pixels` counts pixels of the input grid, so it expresses this rule exactly for both recipes. The second row is computed from the same records (`outline_report` and `paired` with `min_pixels` 502), with no second inference. False positive rate = share of organ-absent samples (closed negatives) with the organ predicted; false negative rate = share of organ-present samples with the organ not predicted (1 minus sensitivity). Samples with an unknown state are left out. The 1-pixel row of R4 and R1 is the same rule as the value table record (Tables 2 and 3 there) and the 502-pixel row the same as its "area at least 1% of crop" (Table 5 there); a mismatch with those tables is reported.
5. **95% confidence intervals.** Percentile interval of a cluster bootstrap over the datasource groups (11 test groups; 8 without the near-linked groups), 2,000 replicates, seed 0, `numpy.random.default_rng` (the helpers of `sonoai.evaluation.epic1_report`, rule 4 of DEC-076). The paired difference R4 minus R1 uses the same drawn groups for both recipes.
6. **Every result twice**: all 11 test groups, and without the 3 near-linked test datasource groups (ranks 4, 5 and 7 by number of test samples: 201, 186 and 112 samples, as in the value table record). The ranks are taken from the records' group keys by sample count; the analysis stops if the three counts are not 201, 186 and 112.
7. **Order and scope of statements.** Kidney first, liver second, gallbladder third. The stomach is reported in every table but is outside every statement of this record (statement B3 of the value table record: no statement on the stomach is supported).
8. **Verdict beside each level** (fixed now, used in Table 6):
   - *met*: the whole 95% confidence interval lies on the side of the level that the source asks for (Dice: lower bound at least 0.80; false positive rate: upper bound under 0.05; false negative rate: upper bound under 0.15; limits of agreement: the lower bound of the lower limit's interval at least -14.3% and the upper bound of the upper limit's interval at most +14.3%);
   - *met by point value only*: the point value is on that side, the interval crosses the level;
   - *not met*: the point value is on the other side.
   With 11 clusters (8 without the near-linked groups) the intervals are rough; an interval set by one or two groups is marked "rough".
9. **Reproduction check, decisive.** The entry point's mean Dice per organ of R4 on the test split (all 11 groups, organ-present samples, 1-pixel rule) must equal EXP-005 Table 2 at 3 decimals: liver 0.907, kidney 0.910, stomach 0.618, gallbladder 0.838, with n 1,617, 1,063, 367 and 268. If any organ differs, **no other number of this record is used**: the record reports the mismatch and the task returns to the lead. The same check is made for R1 (EXP-005: liver 0.891, kidney 0.879, stomach 0.605, gallbladder 0.734); if only R1 fails, the R1 columns and the paired difference are left out and R4 stands.
10. **R4 minus R1.** Paired difference per organ for Dice, surface Dice at each tolerance, sensitivity, specificity, accuracy and the mean relative long-axis difference (`paired`), with paired 95% confidence intervals. A positive Dice or surface Dice difference favours R4; no level.

### What is not measured

- **Physical units.** The tables hold no pixel spacing, so lengths are relative differences, not millimetres. The relative difference in crop pixels equals the relative difference in physical length only if crop pixels are square in physical space (assumed, not checked).
- **A second reader.** No second reader outlined these test images; the reference is one labeler's outline. Agreement with experts as in K253595 (3 sonographers) is not measured.
- **Runtime and model size** (also asked for by rule 8 of DEC-190): not measured here; CPU time of this evaluation is not a deployment measure.
- **Organs of unknown state.** An organ whose state in the sample file is unknown is not scored for that sample.

## Results

Not yet computed. The tables below are empty shells, fixed with the levels above.

Table 4. Reproduction check (point 9 of Fixed analysis choices): mean Dice per organ on the test split, all 11 groups, entry point against EXP-005 Table 2, n organ-present samples.

| Recipe | Organ | EXP-005 | Entry point | n | Equal at 3 decimals |
|---|---|---|---|---|---|
| R4 | Kidney | 0.910 | | 1,063 | |
| R4 | Liver | 0.907 | | 1,617 | |
| R4 | Gallbladder | 0.838 | | 268 | |
| R4 | Stomach | 0.618 | | 367 | |
| R1 | Kidney | 0.879 | | 1,063 | |
| R1 | Liver | 0.891 | | 1,617 | |
| R1 | Gallbladder | 0.734 | | 268 | |
| R1 | Stomach | 0.605 | | 367 | |

Table 5. Longest-axis agreement, relative difference predicted minus labeler in percent, crop pixels (leading) and input-grid pixels: n scored, n left out for no predicted pixel, mean (95% confidence interval), 95% limits of agreement (95% confidence interval of each limit). Per recipe and block (all 11 groups; without the 3 near-linked groups).

| Recipe | Block | Organ | Grid | n scored | n no prediction | Mean, % | Lower limit, % | Upper limit, % |
|---|---|---|---|---|---|---|---|---|
| R4 | All 11 groups | Kidney | crop | | | | | |
| R4 | All 11 groups | Kidney | input | | | | | |
| R4 | All 11 groups | Liver | crop | | | | | |
| R4 | All 11 groups | Liver | input | | | | | |
| R4 | All 11 groups | Gallbladder | crop | | | | | |
| R4 | All 11 groups | Gallbladder | input | | | | | |
| R4 | All 11 groups | Stomach | crop | | | | | |
| R4 | All 11 groups | Stomach | input | | | | | |
| R4 | Without 3 near-linked groups | (same 8 rows) | | | | | | |
| R1 | All 11 groups | (same 8 rows) | | | | | | |
| R1 | Without 3 near-linked groups | (same 8 rows) | | | | | | |

Table 6. Each number beside its reference level (Table 3), with the verdict of point 8 of Fixed analysis choices: value (95% confidence interval), n, verdict. Organ detection at the 1-pixel rule; the 502-pixel rule in Table 8. Weak points stay in this table (rule 7 of DEC-190, weak points beside the strong ones).

| Recipe | Block | Measure | Reference level (source) | Kidney | Liver | Gallbladder | Stomach (outside every statement) |
|---|---|---|---|---|---|---|---|
| R4 | All 11 groups | Longest axis, 95% limits of agreement, crop pixels | Within plus or minus 14.3% (K253595, kidney length) | | | | |
| R4 | All 11 groups | False positive rate | Under 5% (K232787) | | | | |
| R4 | All 11 groups | False negative rate | Under 15% (K232787) | | | | |
| R4 | All 11 groups | Dice | At least 0.80 (K253366) | | | | |
| R4 | Without 3 near-linked groups | (same 4 rows) | | | | | |
| R1 | All 11 groups | (same 4 rows) | | | | | |
| R1 | Without 3 near-linked groups | (same 4 rows) | | | | | |

Table 7. Normalised surface Dice per organ at tolerances 1, 2, 3 and 5 input-grid pixels, mean over organ-present samples (95% confidence interval), n; no reference level.

| Recipe | Block | Tolerance, px | Kidney | Liver | Gallbladder | Stomach |
|---|---|---|---|---|---|---|
| R4 | All 11 groups | 1 | | | | |
| R4 | All 11 groups | 2 | | | | |
| R4 | All 11 groups | 3 | | | | |
| R4 | All 11 groups | 5 | | | | |
| R4 | Without 3 near-linked groups | (same 4 rows) | | | | |
| R1 | All 11 groups | (same 4 rows) | | | | |
| R1 | Without 3 near-linked groups | (same 4 rows) | | | | |

Table 8. Organ detection at two rules (at least 1 pixel; at least 502 input-grid pixels = 1% of the crop): false positive rate (n organ-absent), false negative rate (n organ-present), sensitivity, specificity and accuracy, value (95% confidence interval).

| Recipe | Block | Rule | Measure | Kidney | Liver | Gallbladder | Stomach |
|---|---|---|---|---|---|---|---|
| R4 | All 11 groups | 1 pixel | False positive rate | | | | |
| R4 | All 11 groups | 1 pixel | False negative rate | | | | |
| R4 | All 11 groups | 502 pixels | False positive rate | | | | |
| R4 | All 11 groups | 502 pixels | False negative rate | | | | |
| R4 | Without 3 near-linked groups | (same 4 rows) | | | | | |
| R1 | (same blocks and rows) | | | | | | |

Table 9. R4 minus R1, paired cluster bootstrap 95% confidence interval: Dice, surface Dice at 1, 2, 3 and 5 pixels, sensitivity, specificity, accuracy, mean relative long-axis difference; both blocks; organ detection at the 1-pixel and the 502-pixel rule.

| Block | Measure | Kidney | Liver | Gallbladder | Stomach |
|---|---|---|---|---|---|
| All 11 groups | Dice | | | | |
| | (further rows as listed in the caption) | | | | |
| Without 3 near-linked groups | (same rows) | | | | |

## Analysis

Not yet written. Failure cases in aggregate only (for example the distribution of relative long-axis differences per group rank), no images or file names.

## Limitations

Fixed now, completed with the results: one labeler per image as the reference; 11 test datasource groups of unknown origin (no device, institution or country in the tables; fact F4 of DIS-109, the test split); near-duplicate links in 3 groups; lengths relative only (no pixel spacing); still frames not chosen as long-axis views; the reference levels come from other tasks, other images and 2 or 3 expert readers; two of the three sources were read only on a mirror site; one training run (seed 0) per recipe.

## Conclusion and next steps

Not yet written.

## Reporting checklist

To be completed with the results (CLAIM 2024; STARD 2015 for the detection rates).

- [x] Data: datasources, inclusion and exclusion, counts per class per split (Table 1)
- [x] Split by datasource; no overlap between splits; test split untouched until the final evaluation (checkpoints selected on val in EXP-005)
- [ ] Reference standard: what the labels mean, who labelled, how disagreements were resolved
- [x] Model and training: as in EXP-005 (Table 2)
- [ ] Metrics with 95% confidence interval (method named) next to the baseline
- [x] Operating point: organ predicted at 1 pixel and at 502 pixels, both fixed before scoring; nothing chosen on test
- [ ] Subgroups (datasource group) where n allows
- [x] Limitations, and whether the result is exploratory or confirmatory (exploratory; levels set in advance)
