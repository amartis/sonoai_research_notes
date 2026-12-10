---
id: EXP-009
title: Epic 1 test split - long-axis agreement, a boundary metric and organ detection rates of R4 and R1 against reference levels set in advance
status: done
created: 2026-12-10
from: [DEC-190]
related: [EXP-005, DIS-109, DEC-065, DEC-076]
---
# EXP-009: Epic 1 test split - long-axis agreement, a boundary metric and organ detection rates against reference levels set in advance

Board task: [TASK-465 (epic 1 test split through the scoring entry point: long-axis agreement, a boundary metric and organ detection rates against levels set in advance)](../../backlog/tasks/task-465%20-%20Epic-1-test-split-through-the-public-test-entry-point-kidney-and-liver-long-axis-limits-of-agreement-in-percent-a-boundary-metric-per-organ-and-organ-detection-false-positive-and-false-negative-rates-against-levels-set-in-advance-DEC-190.md).

- Date: plan and reference levels 2026-12-10 (research_notes commit 36d8bcc, before any number was computed); inference and analysis 2026-12-10
- Code commit: `a8deb28` of the code repo (master with the merged entry point of [TASK-458](../../backlog/tasks/task-458%20-%20Epic-1-public-test-reader-and-scoring-entry-point-public-outline-sets-and-public-organ-class-sets-through-the-training-input-pipeline-Dice-with-a-boundary-metric-organ-detection-and-long-axis-agreement-synthetic-tests-DEC-190.md), the epic 1 public test reader and scoring entry point; `scripts/eval_public.py`, `src/sonoai/evaluation/outline_metrics.py`, `src/sonoai/training/public_anatomy.py`)
- Config: no training config; the two frozen runs of [EXP-005](EXP-005-epic1-six-recipes-seed0.md) (epic 1, six recipes R1 to R6 at seed 0), each scored with its checkpoint selected on val
- Runs (scored, under the runs root of member dev01): `261120_epic1.r4_dinov3_mlp/261120_runpod_a100_r4/261124-032858` (recipe R4, selected epoch 15), `261120_epic1.r1_transunet_in21k/261120_runpod_a100_r1/261124-014259` (recipe R1, selected epoch 30)
- Outputs (under the runs root of member dev02, new folders): `t465-test-split-r4`, `t465-test-split-r1`, `t465-test-split-r4-minus-r1`
- Data: dataset version 261023, plain style on machine01 (CPU, nothing leaves machine01), sample file `anatomy_e1_samples_v3` (the run's sha256 is checked by the reader), test split: 2,168 samples in 11 datasource groups not in train or val

Writing standard: [docs/writing.md](../../docs/writing.md) ([DEC-021](../decisions/DEC-021-communication-and-research-writing-standards.md), communication and research writing standards).
Aggregates only: no images, file names, sample numbers or datasource names; datasource groups are named by rank of size (G1 = largest of the 11 test datasource groups), as in the value table record [anatomy_e1_value_table.md](../datasets/261023/anatomy_e1_value_table.md) (the epic 1 value table, proposed term T459-3, of [TASK-459](../../backlog/tasks/task-459%20-%20Epic-1-value-table-from-the-EXP-005-per-sample-records-organ-detection-sensitivity-and-specificity-per-organ-R4-against-R1-with-paired-intervals-results-without-the-near-linked-test-groups-beside-the-reference-lines-DEC-190.md), computed from the EXP-005 per-sample records). This record adds to that value table and must not contradict it.

## Question / hypothesis

Rule 8 (the audience is buyers and partners) of [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (epic 1 value case: six value claims with reference lines (proposed term T459-2), three stages) asks for two claim forms that the EXP-005 records cannot give, because they hold no predicted outline: a length within a stated percent of the reader's, and false positive and false negative rates of organ detection beside levels set in advance. Fact F9 of [DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (the epic 1 value case discussion; F9 = guidance on metrics, Metrics Reloaded) adds a boundary metric beside the overlap metric.

Question: on the test split of dataset 261023, how close is the longest axis (proposed term T458-2: the largest distance between two pixel centres of the largest 8-connected part of a mask) of the predicted outline of recipe R4 (DINOv3 ConvNeXt-B encoder, MLP decoder; the primary model) and of recipe R1 (TransUNet with ImageNet-21k weights; the baseline) to the longest axis of the labeler's outline, how close are the two boundaries, and how often (organ detection, proposed term T458-5: an organ counts as predicted when the model predicts at least k pixels of it) is an organ drawn that is absent or missed that is present, each beside a reference line whose level was written down here before any number was computed?

**Kind of study.** The reference levels and every analysis choice below are fixed in advance; the comparison with each level is descriptive. No level is an acceptance criterion of epic 1: none changes the bar of [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) (epic 1 mission) or the pass rule of [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (epic 1 metrics), as rule 1 (independent report with no bar) of DEC-190 says. With respect to epic 1 the study is exploratory. No p-values are computed.

## Setup

### Design

1. **Inference.** Each run folder is scored once on the test split with the entry point of TASK-458 (`scripts/eval_public.py split`), on machine01's CPU, through the training input pipeline (unaugmented reads, crop, stretch resize to the recipe's 224 x 224 input grid, the pixels the model reads, the recipe's normalisation). Nothing is trained, tuned or selected on test: the checkpoint is the one selected on val in EXP-005 (rule 3 of DEC-076, checkpoint selection on val). The entry point writes per-sample records (no file name or image identifier) and a report into a new folder under the runs root.
2. **Reproduction check first** (see Fixed analysis choices, point 9). It decides whether any other number of this record is used.
3. **Analysis** of the records with `sonoai.evaluation.outline_metrics` (`outline_report`, `paired_report`): no new inference, no table read. The code that computes every table of Results is the notebook `notebooks/data/e1-test-split-levels.ipynb` of the code repo (reads the three output folders; no outputs saved in git).

### Data

Test split of the epic 1 sample file v3 of dataset 261023, counts as in EXP-005 and the value table record (no new table read for this version):

Table 1. Test split counts per organ: organ-present samples (sample file state positive; each has the labeler's outline) and organ-absent samples (closed negative, proposed term T416-6: a negative state whose reason is a labeler's closure answer that the organ is absent), for all 11 test datasource groups and without the 3 near-linked groups (proposed term T459-1, near-linked: at least half of the group's samples have a near-duplicate link to a train or val image; the groups ranked 4, 5 and 7 by size, 499 samples). Samples whose state is unknown are not scored for that organ.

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

Each level is **context from other images and other tasks**: a number a reader already trusts (a reference line, in the sense of rule 2 of DEC-190, epic 1 value case: six claims, each a number beside a reference line), quoted with what its source measured. A level is the value of a reference line that a result must reach to count as met. **None is an acceptance criterion of epic 1, and none is the bar of DEC-065 (epic 1 mission).** The report never calls our model better or worse than a product tested on other images.

Table 3. The reference levels of this record, their sources and what each source measured.

| Measure of this record | Reference level | Source and what it measured | How the source was read |
|---|---|---|---|
| Longest axis, relative difference predicted minus labeler, 95% limits of agreement | Both limits within -14.3% to +14.3% | The 510(k) summary K253595 (Philips, automatic abdominal measurement; source [12] of DIS-109 (the epic 1 value case discussion), https://fda.innolitics.com/device/K253595, a mirror; fact F14 of DIS-109, what clearance summaries show): automatic kidney length against the average of 3 sonographers' measurements, 150 exams at 3 sites; result -7.10% to 8.02% against a criterion of plus or minus 14.3% | Read only on a mirror of the FDA summary text (fda.innolitics.com), not on the FDA PDF; re-read before outside use |
| Organ detection, false positive rate (organ absent, organ drawn) | Under 5% | The 510(k) summary K232787 (anatomy highlighting for ultrasound-guided nerve blocks; source [13] of DIS-109, https://fda.innolitics.com/device/K232787, a mirror; fact F14 of DIS-109, what clearance summaries show): 183 scans, correct 96.7%, false positive 1.1%, false negative 2.2%, against levels of at least 80%, under 5% and under 15% | Read only on a mirror of the FDA summary text; how K232787 defines a false positive or a false negative (per structure, per frame or per scan) is not known to us |
| Organ detection, false negative rate (organ present, nothing drawn) | Under 15% | K232787, as above | As above |
| Dice per organ (mean over organ-present samples, W1 of DEC-076, epic 1 metrics: the mean Dice over the samples where the organ is present) | At least 0.80 | The 510(k) summary K253366 (GE LOGIQ Fortis, abdominal view detection; source [3] of DIS-109, https://www.accessdata.fda.gov/cdrh_docs/pdf25/K253366.pdf; fact F8 of DIS-109 (the epic 1 value case discussion): what a cleared product showed): 1,186 images of 49 subjects from one country, acceptance level 0.80 for accuracy, sensitivity, specificity and Dice; result Dice 0.82; the summary does not say on which structure the Dice is computed | Re-read as PDF text (FDA site) on 2026-12-09 |

What differs from the sources, said now so that no result is read against them as a test:

- **Long axis.** K253595 compares an automatic caliper length in physical units with the average of 3 sonographers on kidney exams. This record compares the longest axis of the predicted outline with that of one labeler's outline, as a ratio, on still frames that were not chosen as long-axis views. The level was set for the kidney; it is quoted beside the liver and the gallbladder as the same number, not as a level anyone set for them.
- **Detection rates.** K232787 is another task (nerve block anatomy, other organs) on other images. K253366 is view detection; its Dice structure is unstated.
- **Readers.** All three sources use 2 or 3 expert readers; our reference is one labeler's outline per image.

### Fixed analysis choices

1. **Boundary metric.** Normalised surface Dice (proposed term T458-1: the share of the boundary pixels of both masks that lie within a tolerance t of the other mask's boundary) at tolerances t = 1, 2, 3 and 5 pixels of the model's 224 x 224 input grid, per organ, mean over organ-present samples. **No reference line**: descriptive only. A sample with the organ present and nothing predicted scores 0.
2. **Longest axis.** Measured on the predicted and the reference mask of each organ-present sample. **Lengths in crop pixels lead** (pixels of the crop before the resize; the input-grid lengths scaled back per axis to the crop, so the stretch resize does not bend them); lengths in input-grid pixels are a second column. Per sample the relative difference is (predicted minus labeler) / labeler. Scored on organ-present samples where both masks have an axis and the labeler's axis is above 0; samples with no predicted pixel are left out of the agreement and counted (they are false negatives of point 4).
3. **Limits of agreement.** Mean m and sample standard deviation s (ddof 1) of the relative differences; 95% limits of agreement m - 1.96 s and m + 1.96 s (Bland and Altman 1986, doi:10.1016/S0140-6736(86)90837-8; DOI checked by the lead, definition not re-read). Reported in percent with n, mean, both limits, and a 95% confidence interval for the mean and for each limit.
4. **Organ detection** (defined at the Question). An organ counts as predicted when the model predicts **at least 1 pixel** of it (row 1, leading). Second row, fixed now: **at least 502 pixels**, which is at least 1% of the crop area: the crop fills the whole input grid under the stretch resize of both recipes (224 x 224 = 50,176 input-grid pixels; 1% = 501.76, so "at least 1%" is at least 502 whole pixels). The entry point's `--min-pixels` counts pixels of the input grid, so it expresses this rule exactly for both recipes. The second row is computed from the same records (`outline_report` and `paired` with `min_pixels` 502), with no second inference. False positive rate = share of organ-absent samples (closed negatives, as in Table 1) with the organ predicted; false negative rate = share of organ-present samples with the organ not predicted (1 minus sensitivity). Samples with an unknown state are left out. The 1-pixel row of R4 and R1 is the same rule as the value table record (Tables 2 and 3 there) and the 502-pixel row the same as its "area at least 1% of crop" (Table 5 there); a mismatch with those tables is reported.
5. **95% confidence intervals.** Percentile interval of a cluster bootstrap over the datasource groups (11 test groups; 8 without the near-linked groups), 2,000 replicates, seed 0, `numpy.random.default_rng` (the helpers of `sonoai.evaluation.epic1_report`, rule 4 of DEC-076, epic 1 metrics: 95% percentile intervals from a cluster bootstrap, 2,000 replicates, seed 0). The paired difference R4 minus R1 uses the same drawn groups for both recipes.
6. **Every result twice**: all 11 test groups, and without the 3 near-linked test datasource groups (ranks 4, 5 and 7 by number of test samples: 201, 186 and 112 samples, as in the value table record). The ranks are taken from the records' group keys by sample count; the analysis stops if the three counts are not 201, 186 and 112.
7. **Order and scope of statements.** Kidney first, liver second, gallbladder third. The stomach is reported in every table but is outside every statement of this record (statement B3 of the value table record: no statement on the stomach is supported).
8. **Verdict beside each level** (fixed now, used in Table 6):
   - *met*: the whole 95% confidence interval lies on the side of the level that the source asks for (Dice: lower bound at least 0.80; false positive rate: upper bound under 0.05; false negative rate: upper bound under 0.15; limits of agreement: the lower bound of the lower limit's interval at least -14.3% and the upper bound of the upper limit's interval at most +14.3%);
   - *met by point value only*: the point value is on that side, the interval crosses the level;
   - *not met*: the point value is on the other side.
   With 11 clusters (8 without the near-linked groups) the intervals are rough; an interval set by one or two groups is marked "rough" (a warning that the interval rests on very few groups).
9. **Reproduction check, decisive.** The entry point's mean Dice per organ of R4 on the test split (all 11 groups, organ-present samples, 1-pixel rule) must equal EXP-005 Table 2 at 3 decimals: liver 0.907, kidney 0.910, stomach 0.618, gallbladder 0.838, with n 1,617, 1,063, 367 and 268. If any organ differs, **no other number of this record is used**: the record reports the mismatch and the task returns to the lead. The same check is made for R1 (EXP-005: liver 0.891, kidney 0.879, stomach 0.605, gallbladder 0.734); if only R1 fails, the R1 columns and the paired difference are left out and R4 stands.
10. **R4 minus R1.** Paired difference per organ for Dice, surface Dice at each tolerance, sensitivity, specificity, accuracy and the mean relative long-axis difference (`paired`), with paired 95% confidence intervals. A positive Dice or surface Dice difference favours R4; no level.

### What is not measured

- **Physical units.** The tables hold no pixel spacing, so lengths are relative differences, not millimetres. The relative difference in crop pixels equals the relative difference in physical length only if crop pixels are square in physical space (assumed, not checked).
- **A second reader.** No second reader outlined these test images; the reference is one labeler's outline. Agreement with experts as in K253595 (3 sonographers) is not measured.
- **Runtime and model size** (also asked for by rule 8 of DEC-190, epic 1 value case: the audience is buyers and partners): not measured here; CPU time of this evaluation is not a deployment measure.
- **Organs of unknown state.** An organ whose state in the sample file is unknown is not scored for that sample.

## Results

Computed on 2026-12-10, after the commit of the plan and levels above (research_notes commit `36d8bcc`). The lead ran the entry point on machine01's CPU (R4 24 minutes, R1 20 minutes; both exited 0). The analysis recomputed every report from the per-sample records with `outline_report` and `paired_report` of `sonoai.evaluation.outline_metrics`; the recomputation equals the entry point's own `report.json` and `paired.json` (value and interval bounds of Dice and of the long-axis limits, checked by assertion). The three near-linked groups were found from the records' group keys by sample count: the 11 group sizes are 663, 466, 304, 201, 186, 126, 112, 41, 31, 30 and 8, the same as Table 9 of the value table record, so the groups ranked 4, 5 and 7 hold 201, 186 and 112 samples (point 6 of Fixed analysis choices). Rates and shares are given as proportions with 3 decimals; long-axis differences in percent with 1 decimal. Every interval is a 95% confidence interval by cluster bootstrap over datasource groups (2,000 replicates, seed 0).

**Summary.**

1. **Reproduction check (point 9 of Fixed analysis choices): R4 passes, R1 fails by 0.0005 on the stomach.** R4's mean Dice per organ equals EXP-005 at 3 decimals for all four organs, with the same n and interval bounds. R1's stomach Dice is 0.604 here against 0.605 in EXP-005 (0.60446 against at least 0.6045); its interval bounds (0.460 to 0.728) are equal. Under the rule fixed in advance R1 would be left out; **the lead decided on 2026-12-10 to report R1 and R4 minus R1 with this deviation stated** (Deviation, below Table 4). Tables 5 to 8, 10 and 11 are R4; R1 is in Tables 13 and 14, R4 minus R1 in Table 9.
2. **Kidney length: the 95% limits of agreement are not within plus or minus 14.3%.** The longest axis of R4's kidney outline differs from the labeler's by a mean of -2.9% (-4.6 to -1.4) with 95% limits of agreement -21.8% (-26.8 to -18.4) to +16.1% (+14.3 to +20.0), n = 1,053 samples in 9 datasource groups. The level of K253595 (the 510(k) summary of an automatic kidney length measurement) is not met; liver and gallbladder do not meet it either.
3. **Most single lengths are close.** 0.893 (0.841 to 0.925) of kidney samples and 0.898 (0.835 to 0.951) of liver samples lie within plus or minus 14.3%; the median absolute difference is 4.6% (3.5 to 6.6) for the kidney and 3.3% (2.3 to 5.2) for the liver. The limits are set by a tail of about one sample in ten, mostly shorter predicted outlines.
4. **Organ detection.** The false negative rate is under the 15% level for kidney, liver and gallbladder with the whole 95% confidence interval under it (1-pixel detection rule: an organ counts as predicted from 1 predicted pixel). The false positive rate is under 5% only for the kidney, by point value only (the point value is under the level, its 95% confidence interval crosses it) (0.049; its 95% confidence interval reaches 0.391); liver 0.416 and gallbladder 0.059 are not under 5%. At the 502-pixel rule (1% of the crop) the gallbladder false positive rate falls to 0.006 (0.000 to 0.010), but its false negative rate rises to 0.160 (0.033 to 0.260), above 15%.
5. **Without the three near-linked groups** no verdict changes, except that the gallbladder Dice 95% confidence interval then reaches below 0.80 (0.831, 0.791 to 0.887).

### Reproduction check

Table 4. Reproduction check (point 9 of Fixed analysis choices): mean Dice per organ on the test split, all 11 groups, organ-present samples, entry point on CPU against EXP-005 Table 2 (GPU evaluation during training), n organ-present samples. "Equal" = the same value at 3 decimals, the rule fixed in advance.

| Recipe | Organ | EXP-005 | Entry point (95% confidence interval) | n | Equal at 3 decimals |
|---|---|---|---|---|---|
| R4 | Kidney | 0.910 | 0.910 (0.873 to 0.923) | 1,063 | yes |
| R4 | Liver | 0.907 | 0.907 (0.877 to 0.928) | 1,617 | yes |
| R4 | Gallbladder | 0.838 | 0.838 (0.803 to 0.883) | 268 | yes |
| R4 | Stomach | 0.618 | 0.618 (0.391 to 0.750) | 367 | yes |
| R1 | Kidney | 0.879 | 0.879 (0.839 to 0.896) | 1,063 | yes |
| R1 | Liver | 0.891 | 0.891 (0.861 to 0.914) | 1,617 | yes |
| R1 | Gallbladder | 0.734 | 0.734 (0.675 to 0.835) | 268 | yes |
| R1 | Stomach | 0.605 | 0.604 (0.460 to 0.728) | 367 | **no** (difference 0.0005) |

Rounding ties: two values are exact rounding ties, 0.8125 (the upper bound of the gallbladder share within plus or minus 14.3% without the near-linked groups, Table 10, printed 0.813) and 0.0625 (the upper bound of the paired gallbladder sensitivity at 1 pixel without them, Table 9, printed +0.062), so the notebook may print the third decimal one step away from the record (0.812 and +0.063).

Why R1 moved: per sample and organ, the count row of the CPU run differs from the count row stored by the GPU evaluation of EXP-005 in 1,241 liver, 598 kidney, 420 stomach and 127 gallbladder rows of R1 (median 1 predicted pixel, at most 47 pixels) and in 326, 138, 91 and 32 rows of R4 (median 1 pixel, at most 5 pixels), out of 2,168 samples. This fits floating-point differences between CPU and GPU at pixels where two classes score almost the same (an interpretation, not checked further). Detection counts of R4 agree too: the 1-pixel false positive rates and the 502-pixel false negative rates below equal Tables 2 and 5 of the value table record at 3 decimals (values and bounds).

**Deviation from point 9 of Fixed analysis choices (reproduction check).** The rule fixed before the run reads, word for word: "If any organ differs, **no other number of this record is used**: the record reports the mismatch and the task returns to the lead. The same check is made for R1 (EXP-005: liver 0.891, kidney 0.879, stomach 0.605, gallbladder 0.734); if only R1 fails, the R1 columns and the paired difference are left out and R4 stands." R1 fails it: its stomach Dice is 0.604 here against 0.605 in EXP-005 (six recipes at seed 0), a difference of 0.0005 (0.60446 against a stored value that rounds to 0.605). The cause found is CPU against GPU arithmetic: the per-sample count rows differ by a median of 1 predicted pixel (paragraph above). The task's own acceptance criterion for the reproduction is 0.001 (criterion 2 of TASK-465, this task: the entry point reproduces the EXP-005 test Dice per organ of R4 to 0.001), which the difference is within; the stomach is outside every statement of this record. The lead decided on 2026-12-10 to report R1 and the paired difference R4 minus R1 with this deviation stated. Every R1 number and every R4 minus R1 difference below is reported under this deviation. The paired stomach Dice difference is +0.014 here against +0.013 from the stored EXP-005 records (value table record, Table 4), from the same cause.

### Number beside level

Table 6. Each R4 number beside its reference line (Table 3: K253595 for the length, K232787 for the detection rates, K253366 for Dice; context from other tasks and images, not an acceptance criterion of epic 1). Cell: value (95% confidence interval), n, verdict. **Met** = the point value is on the side the level asks for; the verdict then says whether the whole interval is on that side ("interval wholly met") or crosses the level ("by point value only", point 8 of Fixed analysis choices). Organ detection at the 1-pixel rule; the 502-pixel rule in the last rows. Long axis in crop pixels. The stomach is shown but is outside every statement. "Rough" = the interval rests on 3 groups or fewer; the marks in every table of this record follow this rule, which differs from point 8 of Fixed analysis choices ("set by one or two groups", the rule fixed in advance), and no mark was changed.

| Block | Measure | Reference level (source) | Kidney | Liver | Gallbladder | Stomach (outside every statement) |
|---|---|---|---|---|---|---|
| All 11 groups | Longest axis, 95% limits of agreement | Within plus or minus 14.3% (K253595) | -21.8% (-26.8 to -18.4) to +16.1% (+14.3 to +20.0), n = 1,053; **not met** | -20.8% (-28.2 to -13.7) to +17.2% (+12.7 to +22.7), n = 1,613; **not met** | -39.5% (-48.0 to -22.9) to +25.3% (+18.2 to +34.9), n = 263; **not met** | -63.9% (-87.5 to -35.1) to +37.8% (+22.3 to +52.2), n = 325; not met |
| | False positive rate | Under 0.05 (K232787) | 0.049 (0.000 to 0.391), n = 718; **met by point value only** | 0.416 (0.323 to 0.565), n = 543; **not met** | 0.059 (0.029 to 0.074), n = 1,495; **not met** | 0.286 (0.079 to 0.514), n = 1,512; not met |
| | False negative rate | Under 0.15 (K232787) | 0.009 (0.002 to 0.041), n = 1,063; **met, interval wholly met** | 0.002 (0.000 to 0.009), n = 1,617; **met, interval wholly met** | 0.019 (0.000 to 0.047), n = 268; **met, interval wholly met** | 0.114 (0.023 to 0.329), n = 367; met by point value only |
| | Dice | At least 0.80 (K253366) | 0.910 (0.873 to 0.923), n = 1,063; **met, interval wholly met** | 0.907 (0.877 to 0.928), n = 1,617; **met, interval wholly met** | 0.838 (0.803 to 0.883), n = 268; **met, interval wholly met** | 0.618 (0.391 to 0.750), n = 367; not met |
| Without the 3 near-linked groups (8 groups) | Longest axis, 95% limits of agreement | Within plus or minus 14.3% | -21.1% (-24.0 to -18.1) to +15.0% (+12.4 to +16.1), n = 943; **not met** | -19.2% (-21.0 to -14.9) to +17.6% (+14.0 to +25.1), n = 1,123; **not met** | -39.9% (-43.9 to -25.2) to +18.7% (+13.0 to +30.8), n = 167; **not met** | -62.2% (-73.7 to -60.1) to +19.8% (+16.0 to +45.8), n = 139, rough; not met |
| | False positive rate | Under 0.05 | 0.049 (0.006 to 0.423), n = 718; **met by point value only** | 0.416 (0.326 to 0.561), n = 543; **not met** | 0.059 (0.030 to 0.073), n = 1,495; **not met** | 0.286 (0.081 to 0.510), n = 1,512; not met |
| | False negative rate | Under 0.15 | 0.005 (0.000 to 0.035), n = 948; **met, interval wholly met** | 0.000 (0.000 to 0.000), n = 1,123; **met, interval wholly met** | 0.018 (0.000 to 0.062), n = 170; **met, interval wholly met** | 0.086 (0.039 to 1.000), n = 152, rough; met by point value only |
| | Dice | At least 0.80 | 0.916 (0.887 to 0.927), n = 948; **met, interval wholly met** | 0.908 (0.879 to 0.921), n = 1,123; **met, interval wholly met** | 0.831 (0.791 to 0.887), n = 170; **met by point value only** | 0.607 (0.000 to 0.649), n = 152, rough; not met |
| All 11 groups, 502-pixel rule | False positive rate | Under 0.05 | 0.026 (0.000 to 0.282), n = 718; met by point value only | 0.297 (0.221 to 0.506), n = 543; not met | 0.006 (0.000 to 0.010), n = 1,495; met, interval wholly met | 0.132 (0.019 to 0.263); not met |
| | False negative rate | Under 0.15 | 0.011 (0.003 to 0.045), n = 1,063; met, interval wholly met | 0.004 (0.000 to 0.016), n = 1,617; met, interval wholly met | 0.160 (0.033 to 0.260), n = 268; **not met** | 0.218 (0.068 to 0.482); not met |
| Weak points (rule 7 of DEC-190, epic 1 value case: weak points go in the same table as the strong ones) | | | Kidney-absent samples sit in 7 groups: the false positive interval swings with one group. Length tail: 0.070 of samples below -14.3%, 0.037 above +14.3% | Liver false positives: 542 of the 543 liver-absent samples are kidney views (value table record, Table 6) | No single detection rule meets both rate levels: 1 pixel fails the false positive level, 502 pixels the false negative level | Below the DEC-065 stomach bar; 6 of 11 groups hold stomach-present samples |

### Long-axis agreement

Table 5. R4 longest-axis agreement, relative difference predicted minus labeler in percent, in crop pixels (leading) and input-grid pixels: n scored, n left out because nothing was predicted, mean (95% confidence interval), 95% limits of agreement (95% confidence interval of each limit).

| Block | Organ | Grid | n scored | n left out (no prediction) | Mean, % | Lower limit, % | Upper limit, % |
|---|---|---|---|---|---|---|---|
| All 11 groups | Kidney | crop | 1,053 | 10 | -2.9 (-4.6 to -1.4) | -21.8 (-26.8 to -18.4) | +16.1 (+14.3 to +20.0) |
| | Kidney | input | 1,053 | 10 | -3.3 (-4.8 to -2.1) | -22.1 (-27.4 to -19.0) | +15.5 (+13.9 to +19.5) |
| | Liver | crop | 1,613 | 4 | -1.8 (-4.2 to +1.4) | -20.8 (-28.2 to -13.7) | +17.2 (+12.7 to +22.7) |
| | Liver | input | 1,613 | 4 | -2.1 (-4.3 to +0.6) | -20.3 (-27.1 to -13.3) | +16.2 (+12.2 to +20.3) |
| | Gallbladder | crop | 263 | 5 | -7.1 (-10.9 to +1.8) | -39.5 (-48.0 to -22.9) | +25.3 (+18.2 to +34.9) |
| | Gallbladder | input | 263 | 5 | -7.4 (-11.2 to +1.4) | -39.3 (-47.3 to -23.1) | +24.5 (+18.0 to +33.0) |
| | Stomach | crop | 325 | 42 | -13.1 (-22.4 to -0.7) | -63.9 (-87.5 to -35.1) | +37.8 (+22.3 to +52.2) |
| | Stomach | input | 325 | 42 | -12.7 (-21.9 to -0.1) | -64.0 (-86.9 to -35.1) | +38.6 (+22.0 to +54.1) |
| Without the 3 near-linked groups | Kidney | crop | 943 | 5 | -3.0 (-5.1 to -1.5) | -21.1 (-24.0 to -18.1) | +15.0 (+12.4 to +16.1) |
| | Kidney | input | 943 | 5 | -3.4 (-5.1 to -2.4) | -21.4 (-24.2 to -18.8) | +14.5 (+12.6 to +16.2) |
| | Liver | crop | 1,123 | 0 | -0.8 (-2.4 to +2.8) | -19.2 (-21.0 to -14.9) | +17.6 (+14.0 to +25.1) |
| | Liver | input | 1,123 | 0 | -1.2 (-2.5 to +1.6) | -19.0 (-21.2 to -14.3) | +16.5 (+13.8 to +21.7) |
| | Gallbladder | crop | 167 | 3 | -10.6 (-11.5 to -5.4) | -39.9 (-43.9 to -25.2) | +18.7 (+13.0 to +30.8) |
| | Gallbladder | input | 167 | 3 | -10.9 (-11.5 to -6.8) | -39.7 (-42.9 to -28.3) | +17.9 (+14.7 to +24.3) |
| | Stomach | crop | 139 | 13 | -21.2 (-22.0 to -14.0), rough | -62.2 (-73.7 to -60.1), rough | +19.8 (+16.0 to +45.8), rough |
| | Stomach | input | 139 | 13 | -21.5 (-22.0 to -16.7), rough | -62.3 (-76.7 to -60.1), rough | +19.4 (+16.0 to +43.3), rough |

Table 10. R4 share of samples whose relative long-axis difference (crop pixels) lies within plus or minus 14.3% and within plus or minus 10%, the median absolute relative difference, and the shares below -14.3% and above +14.3% (point values), with 95% confidence intervals by the same cluster bootstrap (computed in the notebook `notebooks/data/e1-test-split-levels.ipynb`; the n of Table 5). Added after the plan at the lead's request: a share is not driven by a few large differences, the limits of agreement are.

| Block | Organ | Within plus or minus 14.3% | Within plus or minus 10% | Median absolute difference, % | Below -14.3% / above +14.3% |
|---|---|---|---|---|---|
| All 11 groups | Kidney | 0.893 (0.841 to 0.925) | 0.779 (0.686 to 0.845) | 4.6 (3.5 to 6.6) | 0.070 / 0.037 |
| | Liver | 0.898 (0.835 to 0.951) | 0.833 (0.726 to 0.918) | 3.3 (2.3 to 5.2) | 0.063 / 0.038 |
| | Gallbladder | 0.734 (0.694 to 0.823) | 0.532 (0.494 to 0.620) | 9.4 (6.7 to 10.2) | 0.217 / 0.049 |
| | Stomach | 0.462 (0.291 to 0.667) | 0.363 (0.233 to 0.566) | 16.3 (7.8 to 21.2) | 0.446 / 0.092 |
| Without the 3 near-linked groups | Kidney | 0.902 (0.863 to 0.929) | 0.791 (0.705 to 0.849) | 4.5 (3.5 to 6.3) | 0.068 / 0.030 |
| | Liver | 0.896 (0.835 to 0.928) | 0.829 (0.722 to 0.877) | 3.5 (2.5 to 5.4) | 0.052 / 0.053 |
| | Gallbladder | 0.701 (0.682 to 0.813) | 0.503 (0.472 to 0.674) | 10.0 (4.9 to 11.0) | 0.287 / 0.012 |
| | Stomach | 0.259 (0.226 to 0.533), rough | 0.209 (0.169 to 0.533), rough | 21.6 (9.0 to 21.9), rough | 0.698 / 0.043 |

Table 11. R4 kidney and liver longest-axis agreement per test datasource group (rank of size; crop pixels; point values, no interval): n scored, mean and 95% limits of agreement in percent, share of samples outside plus or minus 14.3%. Groups with no organ-present sample are left out; small counts are shown as they are.

| Group | Kidney n | Kidney mean; limits, % | Kidney share outside | Liver n | Liver mean; limits, % | Liver share outside |
|---|---|---|---|---|---|---|
| G1 | 37 | -7.6; -19.7 to +4.5 | 0.081 | 649 | -2.7; -19.2 to +13.9 | 0.094 |
| G2 | 463 | -1.5; -18.0 to +15.1 | 0.071 | 165 | +1.3; -16.6 to +19.2 | 0.109 |
| G3 | 304 | -4.8; -23.8 to +14.1 | 0.145 | 120 | +3.8; -22.4 to +29.9 | 0.225 |
| G4 (near-linked) | 27 | +1.2; -14.1 to +16.5 | 0.111 | 201 | -0.5; -6.3 to +5.3 | 0.000 |
| G5 (near-linked) | 56 | -4.2; -35.6 to +27.1 | 0.268 | 177 | -10.1; -37.8 to +17.5 | 0.249 |
| G6 | 105 | -3.9; -24.7 to +17.0 | 0.095 | 101 | +3.9; -12.0 to +19.7 | 0.069 |
| G7 (near-linked) | 27 | +2.3; -11.7 to +16.3 | 0.111 | 112 | -0.7; -8.9 to +7.4 | 0.027 |
| G8 | - | - | - | 41 | -1.6; -7.3 to +4.0 | 0.000 |
| G9 | 5 | -3.5; -8.5 to +1.4 | 0.000 | 31 | -1.4; -10.6 to +7.7 | 0.000 |
| G10 | 29 | -0.8; -19.6 to +18.0 | 0.069 | 9 | -6.3; -38.0 to +25.4 | 0.333 |
| G11 | - | - | - | 7 | -5.1; -17.9 to +7.7 | 0.143 |

### Boundary metric

Table 7. R4 normalised surface Dice per organ at tolerances 1, 2, 3 and 5 pixels of the 224 x 224 input grid, mean over organ-present samples (95% confidence interval); n = organ-present samples (Table 1). No reference level.

| Block | Tolerance, px | Kidney | Liver | Gallbladder | Stomach |
|---|---|---|---|---|---|
| All 11 groups | 1 | 0.413 (0.376 to 0.441) | 0.391 (0.372 to 0.412) | 0.416 (0.324 to 0.458) | 0.211 (0.143 to 0.256) |
| | 2 | 0.610 (0.567 to 0.643) | 0.569 (0.550 to 0.595) | 0.605 (0.497 to 0.656) | 0.330 (0.224 to 0.402) |
| | 3 | 0.748 (0.704 to 0.781) | 0.698 (0.680 to 0.726) | 0.753 (0.658 to 0.798) | 0.438 (0.296 to 0.526) |
| | 5 | 0.875 (0.845 to 0.898) | 0.827 (0.806 to 0.854) | 0.889 (0.850 to 0.910) | 0.586 (0.399 to 0.688) |
| Without the 3 near-linked groups | 1 | 0.410 (0.368 to 0.440) | 0.405 (0.391 to 0.445) | 0.454 (0.367 to 0.499) | 0.201 (0.000 to 0.214), rough |
| | 2 | 0.607 (0.559 to 0.643) | 0.582 (0.563 to 0.632) | 0.651 (0.565 to 0.714) | 0.312 (0.000 to 0.334), rough |
| | 3 | 0.745 (0.697 to 0.781) | 0.707 (0.684 to 0.765) | 0.796 (0.719 to 0.842) | 0.421 (0.000 to 0.450), rough |
| | 5 | 0.876 (0.844 to 0.901) | 0.833 (0.805 to 0.882) | 0.909 (0.851 to 0.933) | 0.581 (0.000 to 0.619), rough |

### Organ detection

Table 8. R4 organ detection at two rules (organ predicted with at least 1 pixel; with at least 502 input-grid pixels = 1% of the crop): false positive rate (count / n organ-absent) and false negative rate (count / n organ-present), value (95% confidence interval).

| Block | Rule | Measure | Kidney | Liver | Gallbladder | Stomach |
|---|---|---|---|---|---|---|
| All 11 groups | 1 pixel | False positive rate | 0.049 (0.000 to 0.391), 35 / 718 | 0.416 (0.323 to 0.565), 226 / 543 | 0.059 (0.029 to 0.074), 88 / 1,495 | 0.286 (0.079 to 0.514), 432 / 1,512 |
| | 1 pixel | False negative rate | 0.009 (0.002 to 0.041), 10 / 1,063 | 0.002 (0.000 to 0.009), 4 / 1,617 | 0.019 (0.000 to 0.047), 5 / 268 | 0.114 (0.023 to 0.329), 42 / 367 |
| | 502 pixels | False positive rate | 0.026 (0.000 to 0.282), 19 / 718 | 0.297 (0.221 to 0.506), 161 / 543 | 0.006 (0.000 to 0.010), 9 / 1,495 | 0.132 (0.019 to 0.263), 199 / 1,512 |
| | 502 pixels | False negative rate | 0.011 (0.003 to 0.045), 12 / 1,063 | 0.004 (0.000 to 0.016), 7 / 1,617 | 0.160 (0.033 to 0.260), 43 / 268 | 0.218 (0.068 to 0.482), 80 / 367 |
| Without the 3 near-linked groups | 1 pixel | False positive rate | 0.049 (0.006 to 0.423), 35 / 718 | 0.416 (0.326 to 0.561), 226 / 543 | 0.059 (0.030 to 0.073), 88 / 1,495 | 0.286 (0.081 to 0.510), 432 / 1,512 |
| | 1 pixel | False negative rate | 0.005 (0.000 to 0.035), 5 / 948 | 0.000 (0.000 to 0.000), 0 / 1,123 | 0.018 (0.000 to 0.062), 3 / 170 | 0.086 (0.039 to 1.000), 13 / 152, rough |
| | 502 pixels | False positive rate | 0.026 (0.006 to 0.304), 19 / 718 | 0.297 (0.225 to 0.479), 161 / 543 | 0.006 (0.001 to 0.010), 9 / 1,495 | 0.132 (0.019 to 0.259), 199 / 1,512 |
| | 502 pixels | False negative rate | 0.006 (0.000 to 0.035), 6 / 948 | 0.000 (0.000 to 0.000), 0 / 1,123 | 0.194 (0.062 to 0.344), 33 / 170 | 0.191 (0.140 to 1.000), 29 / 152, rough |

The near-linked groups hold no organ-absent sample, so the false positive counts are the same in both blocks; only the drawn groups of the bootstrap differ.

### R4 minus R1

Reported under the deviation from point 9 of Fixed analysis choices (below Table 4: R1's stomach Dice differs from EXP-005 by 0.0005).

Table 9. R4 minus R1 on the same test samples, paired cluster bootstrap (the same drawn datasource groups for both recipes; 2,000 replicates, seed 0): difference (95% confidence interval). A positive difference in Dice, surface Dice, sensitivity, specificity and share within plus or minus 14.3% favours R4. "Mean long-axis difference" is the difference of the signed mean relative differences in percentage points (closer to 0 is not shown by its sign). The share row is computed in the notebook `notebooks/data/e1-test-split-levels.ipynb` with the same bootstrap; the other rows are `paired.json` and its recomputation in the notebook. n as in Tables 5 and 13.

| Block | Measure | Kidney | Liver | Gallbladder | Stomach (outside every statement) |
|---|---|---|---|---|---|
| All 11 groups | Dice | +0.031 (+0.018 to +0.044) | +0.016 (+0.009 to +0.022) | +0.104 (+0.045 to +0.133) | +0.014 (-0.051 to +0.058) |
| | Surface Dice, 1 px | +0.081 (+0.063 to +0.086) | +0.060 (+0.049 to +0.069) | +0.148 (+0.070 to +0.184) | +0.025 (+0.000 to +0.056) |
| | Surface Dice, 2 px | +0.102 (+0.084 to +0.109) | +0.069 (+0.057 to +0.079) | +0.181 (+0.088 to +0.227) | +0.036 (-0.005 to +0.076) |
| | Surface Dice, 3 px | +0.099 (+0.082 to +0.116) | +0.065 (+0.055 to +0.076) | +0.183 (+0.096 to +0.223) | +0.033 (-0.023 to +0.071) |
| | Surface Dice, 5 px | +0.070 (+0.043 to +0.096) | +0.043 (+0.029 to +0.050) | +0.138 (+0.087 to +0.166) | +0.021 (-0.048 to +0.068) |
| | Share of lengths within plus or minus 14.3% | +0.061 (+0.034 to +0.092) | +0.059 (+0.040 to +0.093) | +0.154 (+0.126 to +0.234) | +0.082 (-0.031 to +0.268) |
| | Mean long-axis difference, percentage points | +0.5 (-0.7 to +4.0) | +2.8 (+1.7 to +4.8) | +0.2 (-2.7 to +2.5) | -2.0 (-4.7 to +0.5) |
| | Sensitivity, 1 pixel | +0.001 (-0.005 to +0.008) | -0.001 (-0.004 to +0.002) | +0.041 (+0.000 to +0.058) | -0.041 (-0.133 to +0.007) |
| | Specificity, 1 pixel | +0.052 (-0.071 to +0.132) | +0.057 (-0.038 to +0.138) | -0.009 (-0.018 to +0.012) | +0.057 (+0.026 to +0.115) |
| | Sensitivity, 502 pixels | +0.008 (-0.004 to +0.029) | +0.000 (-0.004 to +0.002) | +0.078 (+0.019 to +0.111) | +0.022 (-0.036 to +0.077) |
| | Specificity, 502 pixels | +0.015 (-0.073 to +0.026) | -0.018 (-0.101 to +0.154) | -0.002 (-0.006 to +0.007) | +0.019 (+0.003 to +0.046) |
| Without the 3 near-linked groups | Dice | +0.034 (+0.024 to +0.056) | +0.020 (+0.014 to +0.029) | +0.133 (+0.097 to +0.190) | +0.060 (+0.000 to +0.061), rough |
| | Surface Dice, 2 px | +0.106 (+0.101 to +0.113) | +0.075 (+0.066 to +0.091) | +0.222 (+0.150 to +0.284) | +0.049 (+0.000 to +0.052), rough |
| | Share of lengths within plus or minus 14.3% | +0.070 (+0.054 to +0.127) | +0.056 (+0.039 to +0.114) | +0.144 (+0.085 to +0.361) | -0.025 (-0.073 to +0.357), rough |
| | Sensitivity, 1 pixel | +0.001 (-0.007 to +0.010) | +0.001 (+0.000 to +0.005) | +0.053 (+0.000 to +0.062) | -0.013 (-0.091 to +0.000), rough |
| | Specificity, 1 pixel | +0.052 (-0.064 to +0.123) | +0.057 (-0.038 to +0.132) | -0.009 (-0.018 to +0.011) | +0.057 (+0.027 to +0.112) |

The Dice, sensitivity and specificity differences at the 1-pixel rule equal Table 4 of the value table record at 3 decimals, except the stomach Dice (+0.014 here, +0.013 there; Deviation).

### Recipe R1 (TransUNet), reported under the deviation

Table 13. R1 numbers beside the reference lines (Table 3), same form and verdict rule as Table 6: value (95% confidence interval), n, verdict. Reported under the deviation from point 9 of Fixed analysis choices (below Table 4).

| Block | Measure | Reference level (source) | Kidney | Liver | Gallbladder | Stomach (outside every statement) |
|---|---|---|---|---|---|---|
| All 11 groups | Longest axis, 95% limits of agreement | Within plus or minus 14.3% (K253595) | -29.1% (-36.8 to -25.9) to +22.3% (+18.3 to +24.1), n = 1,052; not met | -27.0% (-34.1 to -21.0) to +17.8% (+13.7 to +23.4), n = 1,614; not met | -48.7% (-55.5 to -35.4) to +34.2% (+29.7 to +44.6), n = 252; not met | -69.9% to +47.7%, n = 340; not met |
| | False positive rate | Under 0.05 (K232787) | 0.100 (0.044 to 0.444), n = 718; not met | 0.473 (0.427 to 0.694), n = 543; not met | 0.050 (0.029 to 0.071), n = 1,495 (75 of 1,495 = 0.0502); not met | 0.343 (0.143 to 0.547); not met |
| | False negative rate | Under 0.15 (K232787) | 0.010 (0.002 to 0.040), n = 1,063; met, interval wholly met | 0.002 (0.000 to 0.006), n = 1,617; met, interval wholly met | 0.060 (0.000 to 0.095), n = 268; met, interval wholly met | 0.074 (0.029 to 0.172); met by point value only |
| | Dice | At least 0.80 (K253366) | 0.879 (0.839 to 0.896); met, interval wholly met | 0.891 (0.861 to 0.914); met, interval wholly met | 0.734 (0.675 to 0.835); not met | 0.604 (0.460 to 0.728); not met |
| Without the 3 near-linked groups | Longest axis, 95% limits of agreement | Within plus or minus 14.3% | -29.7% (-40.4 to -26.9) to +22.6% (+18.1 to +24.4), n = 942; not met | -26.3% (-35.1 to -20.1) to +19.2% (+15.0 to +27.0), n = 1,122; not met | -53.8% (-74.5 to -42.3) to +32.3% (+27.7 to +60.3), n = 158; not met | -76.9% to +33.3%, rough; not met |
| | False positive rate | Under 0.05 | 0.100 (0.042 to 0.439); not met | 0.473 (0.427 to 0.678); not met | 0.050 (0.031 to 0.070); not met | 0.343 (0.148 to 0.546); not met |
| | False negative rate | Under 0.15 | 0.006 (0.000 to 0.037), n = 948; met, interval wholly met | 0.001 (0.000 to 0.005), n = 1,123; met, interval wholly met | 0.071 (0.000 to 0.125), n = 170; met, interval wholly met | 0.072 (0.039 to 1.000), rough; met by point value only |
| | Dice | At least 0.80 | 0.882 (0.839 to 0.898); met, interval wholly met | 0.888 (0.850 to 0.907); met, interval wholly met | 0.698 (0.623 to 0.776); not met | 0.547 (0.000 to 0.588), rough; not met |
| All 11 groups, 502-pixel rule | False positive rate | Under 0.05 | 0.042 (0.000 to 0.226); met by point value only | 0.278 (0.242 to 0.614); not met | 0.004 (0.000 to 0.011); met, interval wholly met | 0.151 (0.034 to 0.284); not met |
| | False negative rate | Under 0.15 | 0.020 (0.008 to 0.062); met, interval wholly met | 0.004 (0.000 to 0.012); met, interval wholly met | 0.239 (0.056 to 0.357); not met | 0.240 (0.058 to 0.503); not met |

Table 14. R1 long-axis agreement in crop pixels (n scored, n left out for no prediction, mean in percent), share of lengths within plus or minus 14.3% and within plus or minus 10%, median absolute difference, and normalised surface Dice at 1, 2, 3 and 5 input-grid pixels; all 11 groups; value (95% confidence interval) where an interval is given. Without the near-linked groups: in the analysis outputs, not repeated here (the paired rows of Table 9 cover them).

| Organ | n scored / left out | Mean, % | Within plus or minus 14.3% | Within plus or minus 10% | Median absolute difference, % | Surface Dice 1 / 2 / 3 / 5 px |
|---|---|---|---|---|---|---|
| Kidney | 1,052 / 11 | -3.4 (-7.2 to -2.0) | 0.832 (0.780 to 0.875) | 0.728 (0.648 to 0.791) | 5.5 (4.3 to 7.3) | 0.333 (0.298 to 0.367) / 0.507 (0.458 to 0.549) / 0.649 (0.588 to 0.696) / 0.805 (0.752 to 0.847) |
| Liver | 1,614 / 3 | -4.6 (-6.8 to -1.8) | 0.840 (0.766 to 0.885) | 0.729 (0.628 to 0.796) | 4.9 (3.7 to 6.9) | 0.332 (0.316 to 0.350) / 0.500 (0.480 to 0.526) / 0.633 (0.611 to 0.662) / 0.784 (0.765 to 0.814) |
| Gallbladder | 252 / 16 | -7.3 (-10.9 to -0.3) | 0.579 (0.533 to 0.636) | 0.468 (0.421 to 0.508) | 11.3 (9.7 to 13.2) | 0.268 (0.251 to 0.277) / 0.424 (0.397 to 0.433) / 0.571 (0.538 to 0.580) / 0.751 (0.714 to 0.767) |
| Stomach | 340 / 27 | -11.1 (-21.6 to +4.0) | 0.379 (0.302 to 0.465) | 0.300 (0.239 to 0.364) | 19.3 (15.6 to 24.0) | 0.187 (0.145 to 0.218) / 0.295 (0.237 to 0.345) / 0.405 (0.329 to 0.484) / 0.565 (0.461 to 0.665) |

## Analysis

**Why the kidney limits of agreement miss the level although most lengths are close.** The limits are mean plus or minus 1.96 standard deviations, so they follow the tail. 113 of 1,053 kidney samples (0.107) lie outside plus or minus 14.3%, 74 of them below (predicted shorter) and 39 above. The tail is not one group: every kidney group with at least 27 samples has 0.069 to 0.268 of its samples outside (Table 11), the most in G5 (near-linked) and G3. The tail is not mainly failed outlines: of the 113, 0.690 still have a Dice of at least 0.80 (median Dice 0.853, against 0.942 for samples within the band). So in most tail samples the outline overlaps well and the long ends differ. Which part of the outline differs (a cut-off pole, an organ that leaves the crop, a prediction in two parts of which only the larger is measured) cannot be read from the records (they hold the two lengths, not the masks) and is not claimed. For the liver, 164 of 1,613 are outside (0.567 of them with Dice at least 0.80); for the gallbladder 70 of 263 (0.486), with a clear bias to shorter predicted outlines (0.217 below -14.3%, 0.049 above).

**What differs from the setting of K253595** (the source of the plus or minus 14.3% level), so the "not met" verdict is a statement about our setting, not a ranking against that product:

1. **Reference.** Theirs is the mean of 3 sonographers' measurements; averaging three readers lowers the reference's own error. Ours is one labeler's outline, with no repeat on these images. The labeler's own outline repeat (fact F6 of DIS-109: kidney Dice 0.889 over 13 pairs, mostly train images) shows that one outline is not exact, but its length agreement was not measured.
2. **What is measured.** Theirs is a kidney length measured on an exam (by device and readers with calipers, as read on the mirror; method details not verified). Ours is the longest axis (maximum Feret diameter) of the largest connected part of an outline drawn for segmentation, not for measurement.
3. **Which images.** Theirs are kidney exams, presumably long-axis views chosen for measuring (unverified). Ours are all test frames in which the kidney is outlined, including oblique and partial views; a partial kidney gives a short axis whose relative error is larger.
4. **Grid.** Our lengths are measured on crops stretched to 224 x 224 and scaled back per axis. This is not what drives the result: the input-grid column gives almost the same numbers (kidney mean -3.3% against -2.9%, limits -22.1% to +15.5% against -21.8% to +16.1%; Table 5).
5. **Units.** Our differences are ratios of pixel lengths (no pixel spacing in the tables); theirs are in physical units. A ratio is the same in both only for square pixels (assumed).
6. **Sample size and clusters.** Theirs: 150 exams at 3 sites. Ours: 1,053 frames in 9 datasource groups; frames of one group are not independent, which the cluster bootstrap reflects in the wide limit intervals.

**Detection.** The 1-pixel rule counts any stray pixel; the 502-pixel rule removes small stray regions. That moves the gallbladder from failing the false positive level to failing the false negative level, because many true gallbladder outlines are themselves small (43 of 268 present gallbladders are predicted with fewer than 502 pixels). Neither rule was chosen on test, and no rule between them was tried: choosing a rule on these results would be choosing on the test split. A rule chosen on val would be a new, planned analysis.

**Boundary.** At 1 to 2 input-grid pixels only 0.39 to 0.61 of boundary pixels agree for kidney, liver and gallbladder; at 5 pixels 0.83 to 0.89. One input-grid pixel stands for a different crop length in each sample, so these tolerances are not physical distances. No reference level was set and none is implied.

**Near-linked groups.** Leaving them out changes the kidney and liver limits by at most 1.6 percentage points and no verdict except the gallbladder Dice interval (lower bound 0.791). The near-linked groups are mixed for the liver: G4 and G7 agree closely (0.000 and 0.027 of samples outside plus or minus 14.3%), G5 poorly (mean -10.1%, 0.249 outside); leaving all three out moves the liver mean from -1.8% to -0.8% while the limits barely change.

## Limitations

- **R1 is reported under a deviation**: it failed the reproduction check fixed in advance by 0.0005 on the stomach Dice (CPU against GPU arithmetic); the lead decided to report it with the deviation stated (below Table 4). R1 is one baseline, selected at its last epoch (possibly undertrained, EXP-005 Table 1).
- **One labeler per image** as the reference, no second reader on these images; the reference lines come from 2 or 3 expert readers.
- **Datasource groups of unknown origin** (11 test groups; no device, institution or country in the tables; fact F4 of DIS-109, the epic 1 value case discussion: what the test split holds); 9 groups hold kidney samples, 7 hold kidney-absent samples, so the kidney false positive interval is set by one or two groups.
- **Near-duplicate links** in 3 groups (results also given without them).
- **Lengths are relative** (no pixel spacing) and measured on frames not chosen as long-axis views; only the largest connected part of each mask is measured.
- **Sources** of the length and detection levels (K253595, K232787) were read only on a mirror site of the FDA summaries; their definitions of a false positive, a false negative and the length were not checked at the source.
- **One training run** (seed 0) per recipe; CPU inference moved per-sample predictions by a median of 1 pixel against the GPU evaluation of EXP-005 (Table 4).
- **Shares within a band** (Table 10) were added after the plan, at the lead's request; they are descriptive and no level was set for them.

## Conclusion and next steps

R4's kidney, liver and gallbladder outlines on 11 unseen datasource groups meet the Dice level of 0.80 and the false negative level of 15% with the whole 95% confidence interval. They do not meet the length agreement level of plus or minus 14.3% of K253595: the kidney's 95% limits of agreement are -21.8% to +16.1%, although 0.893 of kidney lengths lie within that band. The false positive level of 5% is met only by the kidney, by point value, with an interval up to 0.391; the liver (0.416) is far from it. R4 beats R1 on the same images in Dice, surface Dice and the share of lengths within plus or minus 14.3% for kidney, liver and gallbladder (every 95% confidence interval above 0; Table 9; R1 reported under a deviation from the fixed reproduction rule); R1 meets fewer levels (its gallbladder Dice 0.734 is below 0.80).

Next steps (none started here):

1. **R1 decided**: reported under a recorded deviation (the lead, 2026-12-10; below Table 4).
2. A length claim needs a reference made for length: the planned second read of stage C of DEC-190 (epic 1 value case: a later stage with accept-or-edit verdicts and time; three readers) with a measured kidney length on long-axis views, or at least a repeat outline of the kidney by the labeler on test images, to give the human limits of agreement beside ours.
3. A detection rule (pixel count) chosen on the val split, then applied once to test, if a single operating point for both rate levels is wanted.
4. The liver false positives stay with the liver-negative audit and re-read of [DIS-049](../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md) (low test W2 liver).

## Statements

Table 12. Statements a buyer or partner could read, each with its number, n, 95% confidence interval and the caveat that must travel with it. Part A: supported. Part B: not supported, with the number that blocks each. All numbers are R4 on the 2,168-sample test split (11 datasource groups not in train or val). They add to Table 11 of the value table record and do not replace it.

| # | Statement | Number, n, 95% confidence interval | Caveat that must travel with it |
|---|---|---|---|
| A1 | On images from datasource groups not used in training, the length of the model's kidney outline is within plus or minus 14.3% of the labeler's in 89% of images and within plus or minus 10% in 78%; the median difference is 4.6%. | Within plus or minus 14.3%: 0.893 (0.841 to 0.925); within plus or minus 10%: 0.779 (0.686 to 0.845); median absolute difference 4.6% (3.5 to 6.6); n = 1,053 in 9 groups | One labeler's outline as reference; longest axis of an outline, not a measured length; frames not chosen as long-axis views; relative lengths only. The 95% limits of agreement are -21.8% to +16.1% (B1) |
| A2 | The same holds for the liver: 90% within plus or minus 14.3%, median difference 3.3%. | 0.898 (0.835 to 0.951); within plus or minus 10%: 0.833 (0.726 to 0.918); median 3.3% (2.3 to 5.2); n = 1,613 in 11 groups | As A1; limits of agreement -20.8% to +17.2% (B2) |
| A3 | When the kidney, liver or gallbladder is in the image, the model misses it in 0.9%, 0.2% and 1.9% of images, under the 15% level stated in a clearance summary for anatomy highlighting. | False negative rate kidney 0.009 (0.002 to 0.041), n = 1,063; liver 0.002 (0.000 to 0.009), n = 1,617; gallbladder 0.019 (0.000 to 0.047), n = 268 | One predicted pixel counts as found. At the 1%-of-crop rule the gallbladder misses 0.160 (0.033 to 0.260), above 15%. The level comes from another task (nerve block anatomy, K232787), read on a mirror site |
| A4 | The kidney, liver and gallbladder outlines reach a mean Dice of at least 0.80, the level a cleared abdominal product was tested against, with the whole 95% confidence interval above it. | Kidney 0.910 (0.873 to 0.923), n = 1,063; liver 0.907 (0.877 to 0.928), n = 1,617; gallbladder 0.838 (0.803 to 0.883), n = 268 | Same numbers as EXP-005, reproduced on CPU. Other task (view detection, K253366), other images. Without the 3 near-linked groups the gallbladder interval reaches 0.791 |
| A5 | Within 5 pixels of a 224-pixel image side, 87.5%, 82.7% and 88.9% of the boundary of the kidney, liver and gallbladder outlines agree with the labeler's. | Normalised surface Dice at 5 px: kidney 0.875 (0.845 to 0.898); liver 0.827 (0.806 to 0.854); gallbladder 0.889 (0.850 to 0.910); n as in A4 | Pixels of the model's input grid, not millimetres; at 2 px 0.61, 0.57, 0.61. No reference level |
| B1 | NOT supported: "kidney length agrees with the reader within plus or minus 14.3% (95% limits of agreement)", the form of K253595. | Limits of agreement -21.8% (-26.8 to -18.4) to +16.1% (+14.3 to +20.0), n = 1,053; without the near-linked groups -21.1% to +15.0% | The source used the mean of 3 sonographers and measured lengths on kidney exams; we use one labeler's outline on any kidney frame. The miss comes from a tail of 0.107 of samples, mostly shorter predicted outlines |
| B2 | NOT supported: the same claim for the liver or the gallbladder. | Liver -20.8% to +17.2%, n = 1,613; gallbladder -39.5% to +25.3%, n = 263 | The level was set for the kidney only; gallbladder outlines are predicted shorter (0.217 below -14.3%) |
| B3 | NOT supported: "false positive rate under 5%" for any organ as a firm claim. | Kidney 0.049 (0.000 to 0.391), n = 718: under 5% by point value only; gallbladder 0.059 (0.029 to 0.074); liver 0.416 (0.323 to 0.565) | Kidney-absent samples sit in 7 groups. Gallbladder at the 1%-of-crop rule: 0.006 (0.000 to 0.010), but then its false negative rate is 0.160. Liver: value table statement B1 and the DIS-049 audit |
| A6 | On the same images, the R4 model's kidney, liver and gallbladder outlines follow the labeler's boundary more closely than the TransUNet baseline (R1) and more of their lengths fall within plus or minus 14.3%. | R4 minus R1, surface Dice at 2 px: kidney +0.102 (+0.084 to +0.109), liver +0.069 (+0.057 to +0.079), gallbladder +0.181 (+0.088 to +0.227); share within plus or minus 14.3%: +0.061 (+0.034 to +0.092), +0.059 (+0.040 to +0.093), +0.154 (+0.126 to +0.234); n as in Table 9 | One baseline only, not "better than the alternatives"; one run per recipe (seed 0); R1 selected at its last epoch, possibly undertrained; R1 reported under a deviation from the fixed reproduction rule (stomach Dice differs from EXP-005 by 0.0005) |
| B4 | NOT supported: "R4 detects organs better than R1" or "R4 has a smaller mean length bias than R1". | Specificity differences at 1 pixel: kidney +0.052 (-0.071 to +0.132), liver +0.057 (-0.038 to +0.138), gallbladder -0.009 (-0.018 to +0.012); sensitivity differences contain 0 for kidney and liver; mean long-axis difference: kidney +0.5 (-0.7 to +4.0) percentage points | Detection differences mostly contain 0 (value table record, Table 4, the same); the gallbladder sensitivity difference reaches 0.000 at the 1-pixel rule. No statement on the stomach |
| B5 | NOT supported: any statement on the stomach. | Limits of agreement -63.9% to +37.8%, n = 325; false positive rate 0.286; false negative rate 0.114 | Outside every statement (point 7 of Fixed analysis choices); value table statement B3 |

## Open questions

1. **R1 and the paired difference (decided).** The lead decided on 2026-12-10 to report R1 with the deviation stated (below Table 4). The question was: add R1 and R4 minus R1 to this record although R1's stomach Dice reproduces EXP-005 to 0.0005 and not to 3 decimals, as the rule fixed in advance required? Recommendation: yes, as a recorded deviation from point 9 of Fixed analysis choices. Why: the difference is below the 0.001 of the task's acceptance criterion; it comes from CPU against GPU arithmetic (median 1 pixel per row); the stomach is outside every statement. Best alternative: keep R1 out, which is what the rule says, if the strictness of the fixed rules matters more than the baseline. Cost to reverse: low (the R1 tables are computed; adding or removing them changes only this record).
2. The levels of K253595 and K232787 were read only on a mirror; re-read at the FDA before any outside use (open point of the value table record).

## Reporting checklist

CLAIM 2024 (unverified: DIS-109 records no DOI or URL); STARD 2015 for the detection rates (unverified: no DOI or URL recorded).

- [x] Data: datasources, inclusion and exclusion, counts per class per split (Table 1)
- [x] Split by datasource; no overlap between splits; test split untouched until the final evaluation (checkpoints selected on val in EXP-005)
- [x] Reference standard: one labeler's outline per image and the sample file's presence states; no second reader (Limitations)
- [x] Model and training: as in EXP-005 (Table 2)
- [x] Metrics with 95% confidence interval (cluster bootstrap over datasource groups) next to the reference lines; R4 minus R1 paired (Table 9), R1 under a recorded deviation (below Table 4)
- [x] Operating point: organ predicted at 1 pixel and at 502 pixels, both fixed before scoring; nothing chosen on test
- [x] Subgroups (datasource group): Table 11, and every result without the 3 near-linked groups
- [x] Limitations, and whether the result is exploratory or confirmatory (exploratory; levels set in advance)
