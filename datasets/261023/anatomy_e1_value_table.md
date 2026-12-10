# Epic 1 value table: organ detection, paired differences and results without near-linked test datasource groups, from the EXP-005 per-sample records

[TASK-459 (epic 1 value table from the per-sample records)](../../../backlog/tasks/task-459%20-%20Epic-1-value-table-from-the-EXP-005-per-sample-records-organ-detection-sensitivity-and-specificity-per-organ-R4-against-R1-with-paired-intervals-results-without-the-near-linked-test-groups-beside-the-reference-lines-DEC-190.md),
[DEC-190 (epic 1 value case: six value claims with reference lines, three stages)](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (rules 2, 3, 7 and 8),
[DIS-109 (epic 1 value case discussion)](../../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (facts F4 to F8: the test split, per-group results, the labeler's repeat Dice, published human lines and the cleared-product summary; fact F17: the throw-away organ detection analysis this record replaces),
[EXP-005 (epic 1, six recipes R1 to R6 at seed 0)](../../experiments/EXP-005-epic1-six-recipes-seed0.md),
[anatomy_e1_split.md](anatomy_e1_split.md) (the frozen epic 1 sample file v3).
Aggregates only: no images, file names, sample numbers, image hashes or datasource names; datasource groups are shown by rank of size (G1 = largest of the 11 test datasource groups). Small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts in committed text). Writing standard: [docs/writing.md](../../../docs/writing.md).

Computed on 2026-12-10 by `notebooks/data/e1-value-table.ipynb` (code repo, branch `claude/dev02/data-t459-value-table`), which runs top to bottom in about 10 seconds and is committed without outputs. **Exploratory report with no pass level** (rule 1 (independent report) of DEC-190: it changes no bar and no pass rule of [DEC-076](../../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), the epic 1 metrics). No training, no new inference, no new labeling. Reporting checklists (CLAIM, STARD): not applicable, no model is trained or newly evaluated; the numbers re-read stored evaluation records.

**Tables and folders read** (the list of the task; nothing was written to a data root or the runs root): the epic 1 sample file v3 of `261023_plain` (split, datasource group and organ state per sample, 20,011 rows); the data catalog's image and relation tables (near-duplicate links); of each of the six EXP-005 run folders, `eval/best.json` and the per-sample records of val and test at the epoch selected on val.

**Terms.** *Recipe R1 to R6*: the six models of [DEC-077](../../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 model choice); R4 = DINOv3 ConvNeXt-B encoder with an MLP decoder (primary), R1 = TransUNet with ImageNet-21k weights (baseline); the other four are in Table 10 only. *Organ present* = the sample file's state is positive; *organ absent* = the state is negative, the closed negatives of the epic 1 glossary (unknown samples are not scored). *Sensitivity* = share of organ-present samples with at least 1 predicted pixel of the organ. *Specificity* = W2 (no phantom organ; DEC-076, the epic 1 metrics record) in its 1-pixel form, without the area floors of the glossary's W2: share of organ-absent samples with 0 predicted pixels; *false positive rate* = 1 minus specificity. *Accuracy* = share of organ-present and organ-absent samples that are right under those two rules. *W1* = mean Dice over organ-present samples. *Near-linked* (proposed term T459-1) = a sample whose image has a near-duplicate link (64-bit difference hash, distance at most 4 bits, relation `near_duplicate_of` of the data catalog) to an image of a train or val sample; a test datasource group is near-linked when at least half of its samples are (see Method). *Reference line* (proposed term T459-2) = a number from other images or readers that a reader already trusts, quoted beside ours with its data set, n and protocol (rule 2 of DEC-190). *Value table* (proposed term T459-3) = the table of the six value claims, each our number beside its reference line (Table 1). *95% confidence interval* = percentile interval of a cluster bootstrap (2,000 replicates, seed 0) over the 11 test datasource groups (over images on val), the code of `sonoai.evaluation.epic1_report`; a difference between recipes uses the same drawn clusters for both, so it is paired.

## Summary

1. **EXP-005 is reproduced exactly.** Test W1 and W2 of R4 and R1, per organ, value and 95% confidence interval, equal the numbers of Tables 2 and 3 of EXP-005 at 3 decimals (16 values and 32 interval bounds); all six run folders hold the records (selected epochs 30, 30, 30, 15, 17 and 19 for R1 to R6). No number of fact F17 of DIS-109 differs from this record at 3 decimals.
2. **Organ detection of R4 on the test split is high for three organs when the organ is present** (n organ-present test samples in brackets): sensitivity liver 0.998 (1,617), kidney 0.991 (1,063), gallbladder 0.981 (268), stomach 0.886 (367). **When the organ is absent, only the gallbladder and the kidney are mostly quiet**: false positive rate gallbladder 0.059 (n = 1,495), kidney 0.049 (n = 718, but the 95% confidence interval reaches 0.391), stomach 0.286 (n = 1,512), liver 0.416 (n = 543).
3. **R4 minus R1** (paired, Dice): liver +0.016, kidney +0.031, gallbladder +0.104, all with a 95% confidence interval above 0; stomach +0.013 (-0.051 to +0.058), no difference shown. Differences in sensitivity and specificity are mostly inside the interval of 0; the only one that excludes 0 is the stomach specificity, +0.057 (+0.026 to +0.115) (Table 4).
4. **Near-linked images do not lift the score.** 508 of 2,168 test samples (23.4%) are near-linked, 499 of them in three groups (G4, G5, G7: 70.6%, 97.3% and 98.2% of their samples). Without those 3 groups (499 samples left out, 1,669 samples in 8 groups left) the R4 results move by at most 0.007 for liver, kidney and gallbladder W1 and sensitivity (Table 2); the stomach has too few groups left to say anything.
5. **The liver false positives are small regions on kidney views.** 542 of the 543 liver-absent test samples show the kidney; R4 predicts 0 liver pixels in 58.4%, at most 0.1% of the crop in 61.5% and at most 1% in 70.3% (Table 6). The false positive rate is 0.32 to 0.64 in each group with at least 21 liver-absent samples, so it is not one group (Table 7).
6. **Statements the numbers support, and those they do not**, with caveat and notebook section for each, are in Table 11.

## Method and choices

- **Records.** Per sample and organ the stored count matrix holds the state, predicted pixels, outline pixels, overlap pixels and crop area ([label_set_score.py](../../../src/sonoai/evaluation/label_set_score.py), `sample_record`). Dice = 2 x overlap / (predicted + outline), 0 when nothing is predicted (DEC-076 Table 1). The state is taken from the sample file, as in EXP-005.
- **Epoch.** The checkpoint epoch selected on val (`best.json`) of each run; test was not used to choose it.
- **Rules of this report** (choices of the notebook, not of DEC-076, the epic 1 metrics record): sensitivity uses at least 1 predicted pixel, the same rule as W2 uses for absence; Table 5 adds two stricter rules.
- **Left-out groups.** A test datasource group is "near-linked" when at least 50% of its samples are near-linked. The shares per group, by rank, are 8.3%, 0.2%, 0.0%, 70.6%, 97.3%, 4.0%, 98.2%, 19.5%, 12.9%, 0.0% and 25.0% (G1 to G11), so three groups are far above the rest and the rule picks them whatever the bar between 26% and 70%. A second variant leaves out only the 508 near-linked samples and keeps all 11 groups (Table 2, last block).
- **Rough intervals.** Test clusters are 11 datasource groups. Groups with at least one organ-present sample / at least one organ-absent sample: liver 11 / 6, kidney 9 / 7, stomach 6 / 8, gallbladder 8 / 7; without the 3 near-linked groups: liver 8 / 6, kidney 6 / 7, stomach 3 / 8, gallbladder 5 / 7. A rate with few contributing groups has a wide interval, and an interval can reach 0.000 or 1.000 only because one or two groups decide it (notably stomach without the near-linked groups, 3 groups with 152 samples); read such intervals as "unknown".

## Value table (rule 2 of DEC-190)

Table 1. The six value claims of rule 2 of DEC-190, with our number from the EXP-005 records (R4 unless stated; test split of 2,168 samples in 11 datasource groups not in train or val; 95% confidence interval by cluster bootstrap over groups), the reference line with its data set, n and protocol as quoted in DIS-109, and the weak points of rule 7 of DEC-190 in the same table. Every reference line is context from other images: the report never calls our model better or worse than a model tested on other images. Claims 5 and 6 are not computed here (they need public test sets or a reader study, stages B and C of DEC-190).

| Claim | Our number (n, 95% confidence interval) | Reference line (data set, n, protocol) | Weak points and caveat |
|---|---|---|---|
| 1. Holds on datasource groups never seen | W1: liver 0.907 (0.877 to 0.928) n = 1,617; kidney 0.910 (0.873 to 0.923) n = 1,063; gallbladder 0.838 (0.803 to 0.883) n = 268; stomach 0.618 (0.391 to 0.750) n = 367. Worst group (Table 9): liver 0.836 (G5, n = 181), kidney 0.819 (G5, n = 59), gallbladder 0.766 (G9, n = 12), stomach 0.391 (G5, n = 79; the worst of all, 0.000, is a group with n = 1). Without the 3 near-linked groups: liver 0.908 (0.879 to 0.921) n = 1,123; kidney 0.916 (0.887 to 0.927) n = 948; gallbladder 0.831 (0.791 to 0.887) n = 170; stomach 0.607 n = 152 (3 groups, no usable interval) | Models trained on the tested set, as reported by UltraBench 2 (fact F1 of DIS-109, UltraBench 2 is a fine-tuning benchmark; arXiv:2609.28610v2): AUL liver Dice 0.914 (DINOv3 ConvNeXt-L; ConvNeXt-B 0.908), 147 test images; Open Kidney capsule 0.853 (SAMUS; ConvNeXt-B 0.829), 103 test images. Protocol: fine-tuned on at most 1,000 train images of that set, 5 seeds, 256 x 256 input, Dice without background | Different images and protocol: a line, not a test. AUL is inside our train split (fact F2), so it is no unseen set. The origin of the 11 groups is unknown (the tables hold no device, institution or country); "11 independent clinical sources" cannot be shown. 508 of 2,168 test samples (23.4%) are near-linked, 499 in 3 groups |
| 2. As good as a human reader | Model against the labeler: not computed here (needs the planned second read). For orientation only, R4 W1 liver 0.907, kidney 0.910, gallbladder 0.838, stomach 0.618 beside the labeler's repeat Dice below | Labeler against own repeat in 261023 (DIS-109 Table 1): liver 0.895 (0.876 to 0.913) n = 36 pairs; kidney 0.889 (0.853 to 0.919) n = 13; stomach 0.698 (0.622 to 0.765) n = 6; gallbladder 0.891, n = 1 pair; across two labeling projects liver 0.911 (0.904 to 0.918) and kidney 0.912 (0.904 to 0.920), n = 98 pairs each. Open Kidney (DIS-109 fact F7; arXiv:2206.06657): two sonographers with at least 30 years of experience, 50 images, Dice 0.93 for the kidney capsule | The two columns are on different images, mostly train images for the pairs; the tables hold no labeler identity; human lines rest on 1 to 36 pairs. No two-reader Dice for liver, gallbladder or stomach was found. A claim "at human level" needs the planned second read (stage C) |
| 3. At the level a cleared product showed | Sensitivity liver 0.998 (0.991 to 1.000) n = 1,617; kidney 0.991 (0.959 to 0.998) n = 1,063; gallbladder 0.981 (0.953 to 1.000) n = 268; stomach 0.886 (0.671 to 0.977) n = 367. Specificity (W2): liver 0.584 (0.435 to 0.677) n = 543; kidney 0.951 (0.609 to 1.000) n = 718; gallbladder 0.941 (0.926 to 0.971) n = 1,495; stomach 0.714 (0.486 to 0.921) n = 1,512. Accuracy: liver 0.894 (0.786 to 0.984) n = 2,160; kidney 0.975 (0.943 to 0.996) n = 1,781; gallbladder 0.947 (0.937 to 0.973) n = 1,763; stomach 0.748 (0.597 to 0.913) n = 1,879. W1 as in claim 1 | 510(k) summary K253366 (GE LOGIQ Fortis, dated 2026-01-07; DIS-109 fact F8): abdominal view detection, 1,186 images of 49 subjects from one country; acceptance level 0.80 each for accuracy, sensitivity, specificity and Dice; result accuracy 94.8%, sensitivity 0.91, specificity 0.98, Dice 0.82, no confidence intervals. For the false positive rate: anatomy highlighting K232787 (source [13] of DIS-109, read on a mirror of the summary only), 183 scans, false positive 1.1%, false negative 2.2% (levels under 5% and under 15%); a published anatomy labeling device (source [15] of DIS-109, abstract only), 1,624 cases, false positive 3.5%, false negative 3.0% (facts F14, F15 of DIS-109). K253366 itself was re-read as PDF text | Other task (view detection), other images, number of readers not stated. **Liver specificity 0.584 is far below 0.80; the stomach is below 0.80 on accuracy and specificity.** Our test datasource groups are 11, theirs one country; our confidence intervals are wide |
| 4. Better than the alternatives on the same images | R4 minus R1, W1, paired: liver +0.016 (+0.009 to +0.022); kidney +0.031 (+0.018 to +0.044); gallbladder +0.104 (+0.045 to +0.133); stomach +0.013 (-0.051 to +0.058). n as in claim 1 | Later: open-weight models on our test split (stage C of DEC-190); R1 is our own baseline | One training run (seed 0) per recipe; R1 was selected at its last epoch (30), possibly undertrained (EXP-005 Table 1). Specificity differences are inside the interval of 0 for liver and kidney (Table 4) |
| 5. Works on public data it never saw | Not computed here | The reader pair and the trained models of the public set (rule 5 of DEC-190: public test sets are sealed for epic 1) | Needs the user's choice of public sets (open question 2 of DIS-109: which public sets are used) |
| 6. Saves work | Not computed here | 42.4% accepted unchanged of 3,933 tasks in an earlier labeling project of dataset 261023 where reviewers saw pre-drawn model drafts and gave an accept-or-change verdict (model not recorded; fact F10 of DIS-109, work saved); K231966 = the 510(k) summary of an automatic kidney measurement feature (GE LOGIQ E10): 30 patients, 2 sites, acceptance above 80% for the long view, result 96.45% length accuracy, 0.35 cm mean absolute error, "accuracy" not defined (source [4] of DIS-109, re-read as PDF text) | Needs the accept-or-edit study (stage C) |
| Weak point: liver absent | Specificity of R4 for the liver 0.584 (0.435 to 0.677), false positive rate 0.416 (0.323 to 0.565), n = 543 liver-absent test samples in 6 groups; R1 false positive rate 0.473 (0.427 to 0.694) | Others state false positive rates under 5% (K232787, the 1,624-case device) | 542 of the 543 are kidney views; see Tables 6 and 7. On val (seen groups) the rate is 0.071 (0.052 to 0.092), n = 630 |
| Weak point: stomach | W1 0.618, sensitivity 0.886, false positive rate 0.286, share of outlines with Dice at least 0.80: 0.379 (0.237 to 0.539) | Pass level of [DEC-065](../../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) (epic 1 mission) for the stomach: W1 at least 0.70, not met in EXP-005; the labeler's repeat Dice for the stomach is 0.698, n = 6 | The stomach is present in only 6 of 11 test groups |
| Weak point: group origin and links | 11 groups, G1 to G3 hold 66.1% of the test samples and the four smallest 5.1%; 508 near-linked samples | - | Near links are unspecific on liver images (DIS-109 fact F4), so what they mean is open |

## Reproduction of EXP-005

Table 2 of EXP-005 gives test W1 and Table 3 W2; the notebook (section "2. Reproduce EXP-005") recomputes both for R4 and R1 with `epic1_report` and asserts equality of value and both interval bounds at 3 decimals for 4 organs x 2 measures x 2 recipes; it stops otherwise. It then asserts that the notebook's own bootstrap (used for all new numbers) gives the same value, bounds and n as `epic1_report`. Both checks pass.

## Organ detection per organ, test split

Table 2. Organ detection of R4 on the test split per organ: W1, specificity (W2), sensitivity, accuracy and false positive rate, value (95% confidence interval, cluster bootstrap over groups) and n scored samples, for all 11 test groups, without the 3 near-linked groups (499 samples left out, 8 groups left) and without the 508 near-linked samples (11 groups kept). "Rough": few contributing groups, see Method.

| Block | Measure | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| All 11 groups, 2,168 samples | W1 | 0.907 (0.877 to 0.928), 1,617 | 0.910 (0.873 to 0.923), 1,063 | 0.618 (0.391 to 0.750), 367 | 0.838 (0.803 to 0.883), 268 |
| | Specificity (W2) | 0.584 (0.435 to 0.677), 543 | 0.951 (0.609 to 1.000), 718 | 0.714 (0.486 to 0.921), 1,512 | 0.941 (0.926 to 0.971), 1,495 |
| | Sensitivity | 0.998 (0.991 to 1.000), 1,617 | 0.991 (0.959 to 0.998), 1,063 | 0.886 (0.671 to 0.977), 367 | 0.981 (0.953 to 1.000), 268 |
| | Accuracy | 0.894 (0.786 to 0.984), 2,160 | 0.975 (0.943 to 0.996), 1,781 | 0.748 (0.597 to 0.913), 1,879 | 0.947 (0.937 to 0.973), 1,763 |
| | False positive rate | 0.416 (0.323 to 0.565), 543 | 0.049 (0.000 to 0.391), 718 | 0.286 (0.079 to 0.514), 1,512 | 0.059 (0.029 to 0.074), 1,495 |
| Without the 3 near-linked groups, 1,669 samples in 8 groups | W1 | 0.908 (0.879 to 0.921), 1,123 | 0.916 (0.887 to 0.927), 948 | 0.607 (0.000 to 0.649), 152 (rough, 3 groups) | 0.831 (0.791 to 0.887), 170 |
| | Specificity (W2) | 0.584 (0.439 to 0.674), 543 | 0.951 (0.577 to 0.994), 718 | 0.714 (0.490 to 0.919), 1,512 | 0.941 (0.927 to 0.970), 1,495 |
| | Sensitivity | 1.000 (1.000 to 1.000), 1,123 | 0.995 (0.965 to 1.000), 948 | 0.914 (0.000 to 0.961), 152 (rough, 3 groups) | 0.982 (0.938 to 1.000), 170 |
| | Accuracy | 0.864 (0.728 to 0.977), 1,666 | 0.976 (0.946 to 0.999), 1,666 | 0.733 (0.566 to 0.913), 1,664 | 0.945 (0.934 to 0.970), 1,665 |
| | False positive rate | 0.416 (0.326 to 0.561), 543 | 0.049 (0.006 to 0.423), 718 | 0.286 (0.081 to 0.510), 1,512 | 0.059 (0.030 to 0.073), 1,495 |
| Without the 508 near-linked samples, 1,660 samples in 11 groups | W1 | 0.907 (0.877 to 0.922), 1,119 | 0.916 (0.882 to 0.928), 940 | 0.629 (0.338 to 0.751), 178 | 0.832 (0.805 to 0.892), 171 |
| | Specificity (W2) | 0.586 (0.435 to 0.680), 538 | 0.949 (0.588 to 1.000), 652 | 0.721 (0.480 to 0.927), 1,446 | 0.941 (0.924 to 0.972), 1,432 |
| | Sensitivity | 0.999 (0.994 to 1.000), 1,119 | 0.995 (0.961 to 1.000), 940 | 0.910 (0.543 to 0.959), 178 | 0.982 (0.951 to 1.000), 171 |
| | Accuracy | 0.865 (0.741 to 0.982), 1,657 | 0.976 (0.941 to 1.000), 1,592 | 0.741 (0.568 to 0.918), 1,624 | 0.945 (0.934 to 0.972), 1,603 |
| | False positive rate | 0.414 (0.320 to 0.565), 538 | 0.051 (0.000 to 0.412), 652 | 0.279 (0.073 to 0.520), 1,446 | 0.059 (0.028 to 0.076), 1,432 |

Table 3. The same measures for R1 (TransUNet), all 11 test groups and without the 3 near-linked groups (8 groups left), same form as Table 2.

| Block | Measure | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| All 11 groups | W1 | 0.891 (0.861 to 0.914), 1,617 | 0.879 (0.839 to 0.896), 1,063 | 0.605 (0.460 to 0.728), 367 | 0.734 (0.675 to 0.835), 268 |
| | Specificity (W2) | 0.527 (0.306 to 0.573), 543 | 0.900 (0.556 to 0.956), 718 | 0.657 (0.453 to 0.857), 1,512 | 0.950 (0.929 to 0.971), 1,495 |
| | Sensitivity | 0.998 (0.994 to 1.000), 1,617 | 0.990 (0.960 to 0.998), 1,063 | 0.926 (0.828 to 0.971), 367 | 0.940 (0.905 to 1.000), 268 |
| | Accuracy | 0.880 (0.766 to 0.984), 2,160 | 0.953 (0.914 to 0.992), 1,781 | 0.710 (0.577 to 0.874), 1,879 | 0.948 (0.931 to 0.968), 1,763 |
| | False positive rate | 0.473 (0.427 to 0.694), 543 | 0.100 (0.044 to 0.444), 718 | 0.343 (0.143 to 0.547), 1,512 | 0.050 (0.029 to 0.071), 1,495 |
| Without the 3 near-linked groups | W1 | 0.888 (0.850 to 0.907), 1,123 | 0.882 (0.839 to 0.898), 948 | 0.548 (0.000 to 0.589), 152 (rough) | 0.698 (0.623 to 0.776), 170 |
| | Specificity (W2) | 0.527 (0.322 to 0.573), 543 | 0.900 (0.561 to 0.958), 718 | 0.657 (0.454 to 0.852), 1,512 | 0.950 (0.930 to 0.969), 1,495 |
| | Sensitivity | 0.999 (0.995 to 1.000), 1,123 | 0.994 (0.963 to 1.000), 948 | 0.928 (0.000 to 0.961), 152 (rough) | 0.929 (0.875 to 1.000), 170 |
| | Accuracy | 0.845 (0.723 to 0.974), 1,666 | 0.953 (0.911 to 0.996), 1,666 | 0.682 (0.535 to 0.850), 1,664 | 0.948 (0.930 to 0.967), 1,665 |
| | False positive rate | 0.473 (0.427 to 0.678), 543 | 0.100 (0.042 to 0.439), 718 | 0.343 (0.148 to 0.546), 1,512 | 0.050 (0.031 to 0.070), 1,495 |

## R4 minus R1, paired

Table 4. R4 minus R1 on the test split per organ, difference (paired cluster bootstrap 95% confidence interval; same drawn groups for both recipes), for W1, specificity (W2), sensitivity and accuracy; all 11 groups, without the 3 near-linked groups, without the 508 near-linked samples. A positive number favours R4. n scored samples as in Tables 2 and 3.

| Block | Measure | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| All 11 groups | W1 | +0.016 (+0.009 to +0.022) | +0.031 (+0.018 to +0.044) | +0.013 (-0.051 to +0.058) | +0.104 (+0.045 to +0.133) |
| | Specificity | +0.057 (-0.038 to +0.138) | +0.052 (-0.071 to +0.132) | +0.057 (+0.026 to +0.115) | -0.009 (-0.018 to +0.012) |
| | Sensitivity | -0.001 (-0.004 to +0.002) | +0.001 (-0.005 to +0.008) | -0.041 (-0.133 to +0.007) | +0.041 (0.000 to +0.058) |
| | Accuracy | +0.014 (-0.009 to +0.044) | +0.021 (-0.003 to +0.046) | +0.038 (-0.005 to +0.081) | -0.001 (-0.007 to +0.016) |
| Without the 3 near-linked groups (8 groups) | W1 | +0.020 (+0.014 to +0.029) | +0.034 (+0.024 to +0.056) | +0.060 (0.000 to +0.061), rough | +0.133 (+0.097 to +0.190) |
| | Specificity | +0.057 (-0.038 to +0.132) | +0.052 (-0.064 to +0.123) | +0.057 (+0.027 to +0.112) | -0.009 (-0.018 to +0.011) |
| | Sensitivity | +0.001 (0.000 to +0.005) | +0.001 (-0.007 to +0.010) | -0.013 (-0.091 to 0.000), rough | +0.053 (0.000 to +0.062) |
| | Accuracy | +0.019 (-0.012 to +0.058) | +0.023 (-0.003 to +0.049) | +0.050 (+0.021 to +0.102) | -0.002 (-0.008 to +0.014) |
| Without the 508 near-linked samples (11 groups) | W1 | +0.020 (+0.014 to +0.029) | +0.034 (+0.023 to +0.058) | +0.047 (+0.020 to +0.050) | +0.131 (+0.092 to +0.180) |
| | Specificity | +0.056 (-0.044 to +0.133) | +0.051 (-0.083 to +0.121) | +0.059 (+0.030 to +0.113) | -0.008 (-0.016 to +0.008) |
| | Sensitivity | +0.001 (0.000 to +0.004) | +0.001 (-0.010 to +0.012) | -0.022 (-0.172 to +0.029) | +0.053 (0.000 to +0.062) |
| | Accuracy | +0.019 (-0.013 to +0.057) | +0.021 (-0.004 to +0.048) | +0.050 (+0.022 to +0.098) | -0.002 (-0.007 to +0.010) |

## Share of outlines by Dice level, and stricter sensitivity rules

Table 5. Share of organ-present test samples of R4 and R1 by Dice level, value (95% confidence interval, cluster bootstrap over 11 groups), and sensitivity of R4 and R1 under two stricter rules (Dice above 0.5; predicted area at least 1% of the crop) beside the 1-pixel rule. n organ-present samples: liver 1,617, kidney 1,063, stomach 367, gallbladder 268.

| Recipe | Measure | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| R4 | Dice at least 0.80 | 0.929 (0.887 to 0.967) | 0.946 (0.895 to 0.961) | 0.379 (0.237 to 0.539) | 0.825 (0.782 to 0.919) |
| R4 | Dice at least 0.70 | 0.973 (0.947 to 0.994) | 0.972 (0.932 to 0.982) | 0.575 (0.349 to 0.749) | 0.892 (0.846 to 0.983) |
| R4 | Dice below 0.50 | 0.009 (0.000 to 0.026) | 0.015 (0.006 to 0.051) | 0.259 (0.110 to 0.560) | 0.049 (0.000 to 0.108) |
| R1 | Dice at least 0.80 | 0.887 (0.821 to 0.941) | 0.908 (0.870 to 0.927) | 0.262 (0.136 to 0.431) | 0.604 (0.504 to 0.816) |
| R1 | Dice at least 0.70 | 0.962 (0.936 to 0.986) | 0.949 (0.902 to 0.963) | 0.545 (0.355 to 0.771) | 0.754 (0.636 to 0.908) |
| R1 | Dice below 0.50 | 0.012 (0.000 to 0.030) | 0.027 (0.014 to 0.074) | 0.264 (0.071 to 0.477) | 0.123 (0.032 to 0.207) |
| R4 | Sensitivity, at least 1 pixel | 0.998 (0.991 to 1.000) | 0.991 (0.959 to 0.998) | 0.886 (0.671 to 0.977) | 0.981 (0.953 to 1.000) |
| R4 | Sensitivity, Dice above 0.5 | 0.991 (0.974 to 1.000) | 0.985 (0.949 to 0.994) | 0.741 (0.440 to 0.890) | 0.951 (0.892 to 1.000) |
| R4 | Sensitivity, area at least 1% of crop | 0.996 (0.984 to 1.000) | 0.989 (0.955 to 0.997) | 0.782 (0.518 to 0.932) | 0.840 (0.740 to 0.967) |
| R1 | Sensitivity, at least 1 pixel | 0.998 (0.994 to 1.000) | 0.990 (0.960 to 0.998) | 0.926 (0.828 to 0.971) | 0.940 (0.905 to 1.000) |
| R1 | Sensitivity, Dice above 0.5 | 0.988 (0.970 to 1.000) | 0.973 (0.926 to 0.986) | 0.736 (0.523 to 0.929) | 0.877 (0.793 to 0.968) |
| R1 | Sensitivity, area at least 1% of crop | 0.996 (0.988 to 1.000) | 0.980 (0.938 to 0.992) | 0.760 (0.497 to 0.942) | 0.761 (0.643 to 0.944) |

## Liver false positives in detail

Table 6. Liver-absent test samples (n = 543, in 6 of the 11 groups): the kidney state, the share of the crop that the predicted liver covers (quartiles over all 543, and over the false positive samples only), and the shares of samples at or under 0.1%, 1% and 5% of the crop (the same "at or under" rule as the W2 area floors of DEC-076; no sample sits exactly on a bar, so "under" gives the same numbers).

| | R4 | R1 |
|---|---|---|
| Liver-absent samples with the kidney present / absent | 542 / 1 | 542 / 1 |
| Samples with at least 1 predicted liver pixel | 226 (41.6%) | 257 (47.3%) |
| Predicted liver share of the crop, quartiles over all 543 (25%, 50%, 75%) | 0.0%, 0.0%, 1.9% | 0.0%, 0.0%, 1.4% |
| Quartiles among the false positive samples | 0.8%, 3.0%, 6.1% (n = 226) | 0.5%, 1.6%, 4.7% (n = 257) |
| Largest predicted share | 20.3% | 17.0% |
| Share of the 543 at or under 0.1%, 1%, 5% of the crop | 61.5%, 70.3%, 86.6% | 56.4%, 72.2%, 88.8% |

Table 7. Liver false positives by test datasource group (rank of size; groups without liver-absent samples are left out): n liver-absent samples, n with at least 1 predicted liver pixel, and rate, R4 and R1. Of all false positives, G1 to G3 hold 88.5% (R4) and 88.3% (R1) because they hold 496 of the 543 liver-absent samples.

| Group | Liver-absent n | R4 false positives (rate) | R1 false positives (rate) |
|---|---|---|---|
| G1 | 12 | 5 (0.417) | 6 (0.500) |
| G2 | 301 | 96 (0.319) | 129 (0.429) |
| G3 | 183 | 99 (0.541) | 92 (0.503) |
| G6 | 25 | 16 (0.640) | 21 (0.840) |
| G10 | 21 | 10 (0.476) | 8 (0.381) |
| G11 | 1 | 0 (0.000) | 1 (1.000) |

## Seen datasource groups (val) beside test, R4

Table 8. R4 on the val split ("seen" datasource groups: they share groups with train; 95% confidence interval by bootstrap over images) beside the test split, per organ: sensitivity, false positive rate, W1 and W2, value (95% confidence interval) and n. The val intervals are narrow because images of one group are not independent, so they are too narrow to compare with the test intervals.

| Split | Measure | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| Val, 3,007 samples | Sensitivity | 0.995 (0.992 to 0.997), 2,288 | 0.995 (0.991 to 0.998), 1,486 | 0.974 (0.960 to 0.987), 539 | 0.978 (0.960 to 0.993), 316 |
| Test | Sensitivity | 0.998 (0.991 to 1.000), 1,617 | 0.991 (0.959 to 0.998), 1,063 | 0.886 (0.671 to 0.977), 367 | 0.981 (0.953 to 1.000), 268 |
| Val | False positive rate | 0.071 (0.052 to 0.092), 630 | 0.023 (0.013 to 0.033), 836 | 0.050 (0.040 to 0.061), 1,617 | 0.019 (0.013 to 0.025), 1,916 |
| Test | False positive rate | 0.416 (0.323 to 0.565), 543 | 0.049 (0.000 to 0.391), 718 | 0.286 (0.079 to 0.514), 1,512 | 0.059 (0.029 to 0.074), 1,495 |
| Val | W1 | 0.926 (0.921 to 0.929), 2,288 | 0.932 (0.927 to 0.937), 1,486 | 0.773 (0.756 to 0.790), 539 | 0.845 (0.822 to 0.865), 316 |
| Test | W1 | 0.907 (0.877 to 0.928), 1,617 | 0.910 (0.873 to 0.923), 1,063 | 0.618 (0.391 to 0.750), 367 | 0.838 (0.803 to 0.883), 268 |
| Val | W2 | 0.929 (0.908 to 0.948), 630 | 0.977 (0.967 to 0.987), 836 | 0.950 (0.939 to 0.960), 1,617 | 0.981 (0.975 to 0.987), 1,916 |
| Test | W2 | 0.584 (0.435 to 0.677), 543 | 0.951 (0.609 to 1.000), 718 | 0.714 (0.486 to 0.921), 1,512 | 0.941 (0.926 to 0.971), 1,495 |

Table 9. R4 W1 per test datasource group (rank of size) and organ: mean Dice and n organ-present samples (point values, no interval); "-" = the group has no organ-present sample. The worst group per organ is marked with an asterisk; small counts are shown as they are.

| Group | Samples | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| G1 | 663 | 0.914, 649 | 0.851, 40 | 0.649, 129 | 0.830, 138 |
| G2 | 466 | 0.907, 165 | 0.927, 463 | - | 0.874, 8 |
| G3 | 304 | 0.851, 120 | 0.913, 304 | 0.000, 1 | - |
| G4 | 201 | 0.947, 201 | 0.917, 28 | 0.760, 93 | 0.889, 46 |
| G5 | 186 | 0.836, 181 * | 0.819, 59 * | 0.391, 79 | 0.767, 31 |
| G6 | 126 | 0.901, 101 | 0.896, 107 | - | - |
| G7 | 112 | 0.941, 112 | 0.912, 28 | 0.764, 43 | 0.890, 21 |
| G8 | 41 | 0.965, 41 | - | - | 0.810, 4 |
| G9 | 31 | 0.952, 31 | 0.949, 5 | 0.390, 22 | 0.766, 12 * |
| G10 | 30 | 0.874, 9 | 0.926, 29 | - | - |
| G11 | 8 | 0.889, 7 | - | - | 0.913, 8 |

The worst group of the stomach by point value is G3 with 0.000 on n = 1; among groups with at least 30 stomach-present samples it is G5 (0.391, n = 79), so no asterisk is set for the stomach. The asterisk marks G5 for the liver and the kidney (n = 181 and n = 59) and G9 for the gallbladder (n = 12; among groups with at least 30 gallbladder-present samples it is G5, 0.767, n = 31). Every liver and kidney test sample sits in a group with W1 at least 0.80 (fact F5 of DIS-109).

## The six recipes, test

Table 10. Test W1, sensitivity and false positive rate per recipe and organ, value (95% confidence interval, cluster bootstrap over the 11 groups; n as in Table 2: organ-present 1,617, 1,063, 367, 268; organ-absent 543, 718, 1,512, 1,495 for liver, kidney, stomach, gallbladder). The epoch in brackets is the one selected on val. R2 and R3 are included as run; R3 predicts no gallbladder pixel at all.

| Measure | Recipe (epoch) | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|---|
| W1 | R1 (30) | 0.891 (0.861 to 0.914) | 0.879 (0.839 to 0.896) | 0.605 (0.460 to 0.728) | 0.734 (0.675 to 0.835) |
| W1 | R2 (30) | 0.836 (0.795 to 0.862) | 0.754 (0.706 to 0.795) | 0.479 (0.415 to 0.524) | 0.589 (0.514 to 0.740) |
| W1 | R3 (30) | 0.776 (0.694 to 0.815) | 0.671 (0.612 to 0.721) | 0.049 (0.010 to 0.100) | 0.000 (0.000 to 0.000) |
| W1 | R4 (15) | 0.907 (0.877 to 0.928) | 0.910 (0.873 to 0.923) | 0.618 (0.391 to 0.750) | 0.838 (0.803 to 0.883) |
| W1 | R5 (17) | 0.898 (0.851 to 0.927) | 0.912 (0.881 to 0.924) | 0.565 (0.383 to 0.754) | 0.835 (0.810 to 0.884) |
| W1 | R6 (19) | 0.897 (0.851 to 0.926) | 0.904 (0.866 to 0.918) | 0.571 (0.407 to 0.757) | 0.824 (0.789 to 0.892) |
| Sensitivity | R1 | 0.998 (0.994 to 1.000) | 0.990 (0.960 to 0.998) | 0.926 (0.828 to 0.971) | 0.940 (0.905 to 1.000) |
| Sensitivity | R2 | 1.000 (1.000 to 1.000) | 0.992 (0.975 to 0.998) | 0.967 (0.937 to 0.991) | 0.899 (0.858 to 1.000) |
| Sensitivity | R3 | 1.000 (1.000 to 1.000) | 1.000 (1.000 to 1.000) | 0.698 (0.482 to 0.859) | 0.000 (0.000 to 0.000) |
| Sensitivity | R4 | 0.998 (0.991 to 1.000) | 0.991 (0.959 to 0.998) | 0.886 (0.671 to 0.977) | 0.981 (0.953 to 1.000) |
| Sensitivity | R5 | 0.994 (0.979 to 1.000) | 0.992 (0.962 to 0.999) | 0.807 (0.540 to 0.971) | 0.966 (0.944 to 1.000) |
| Sensitivity | R6 | 0.996 (0.986 to 1.000) | 0.992 (0.972 to 0.998) | 0.817 (0.609 to 0.979) | 0.955 (0.921 to 1.000) |
| False positive rate | R1 | 0.473 (0.427 to 0.694) | 0.100 (0.044 to 0.444) | 0.343 (0.143 to 0.547) | 0.050 (0.029 to 0.071) |
| False positive rate | R2 | 0.947 (0.924 to 0.982) | 0.358 (0.149 to 0.667) | 0.534 (0.248 to 0.709) | 0.170 (0.073 to 0.293) |
| False positive rate | R3 | 1.000 (1.000 to 1.000) | 0.942 (0.830 to 1.000) | 0.560 (0.266 to 0.748) | 0.000 (0.000 to 0.000) |
| False positive rate | R4 | 0.416 (0.323 to 0.565) | 0.049 (0.000 to 0.391) | 0.286 (0.079 to 0.514) | 0.059 (0.029 to 0.074) |
| False positive rate | R5 | 0.330 (0.197 to 0.585) | 0.058 (0.027 to 0.474) | 0.233 (0.077 to 0.401) | 0.056 (0.034 to 0.067) |
| False positive rate | R6 | 0.431 (0.267 to 0.676) | 0.143 (0.051 to 0.545) | 0.222 (0.067 to 0.381) | 0.042 (0.026 to 0.054) |

All six run folders hold the records. R5 has the lowest liver false positive rate (0.330) but its interval (0.197 to 0.585) overlaps that of R4 (0.323 to 0.565); no recipe gets the liver false positive rate near the 5% level others state.

## Statements

Table 11. Statements a buyer or partner could read, each with its number, n, 95% confidence interval, the caveat that must travel with it, and the section of `notebooks/data/e1-value-table.ipynb` that computes it. Part A: statements the numbers support. Part B: statements the numbers do not support, with the number that blocks each. "Group" = datasource group; all numbers are for R4 on the 2,168-sample test split unless stated.

| # | Statement | Number, n, 95% confidence interval | Caveat that must travel with it | Notebook section |
|---|---|---|---|---|
| A1 | On images from 11 datasource groups that were not used in training, the model's liver, kidney and gallbladder outlines agree with the labeler's outlines at a mean Dice of 0.91, 0.91 and 0.84. | Dice liver 0.907 (0.877 to 0.928), n = 1,617; kidney 0.910 (0.873 to 0.923), n = 1,063; gallbladder 0.838 (0.803 to 0.883), n = 268 | The reference is one labeler's outline, not several readers. The origin of the 11 groups (device, site, country) is not recorded, so "11 sites" cannot be said. The stomach is not included (B3) | 5. Organ detection per organ |
| A2 | For liver and kidney, 93% and 95% of outlines reach a Dice of at least 0.80; for the gallbladder 83%. | Liver 0.929 (0.887 to 0.967), n = 1,617; kidney 0.946 (0.895 to 0.961), n = 1,063; gallbladder 0.825 (0.782 to 0.919), n = 268 | Share of samples, not of patients; samples of one group are not independent, so the 11-group intervals are rough. 0.80 is the level named in a clearance summary for another task (view detection) | 7. Share of organ-present samples by Dice level |
| A3 | When the liver, kidney or gallbladder is in the image, the model draws it in 99.8%, 99.1% and 98.1% of images. | Sensitivity liver 0.998 (0.991 to 1.000), n = 1,617; kidney 0.991 (0.959 to 0.998), n = 1,063; gallbladder 0.981 (0.953 to 1.000), n = 268 | One predicted pixel counts. Under a stricter rule (predicted area at least 1% of the crop) the gallbladder falls to 0.840 (0.740 to 0.967); liver and kidney stay at 0.996 and 0.989. Dice above 0.5: 0.991, 0.985, 0.951 | 5. Organ detection per organ; 8. Sensitivity under two stricter rules |
| A4 | When the gallbladder is not in the image, the model draws one in 5.9% of images. | False positive rate gallbladder 0.059 (0.029 to 0.074), n = 1,495 | Not under 5%: the interval reaches 0.074, and R1 gets 0.050 (0.029 to 0.071). 7 of the 11 groups hold gallbladder-absent samples | 5. Organ detection per organ |
| A5 | When the kidney is not in the image, the model draws one in 4.9% of images. | False positive rate kidney 0.049 (0.000 to 0.391), n = 718 | The interval is wide: 7 groups hold kidney-absent samples and the result swings with one group. Do not state a level for the kidney alone | 5. Organ detection per organ |
| A6 | The R4 model outlines the liver, kidney and gallbladder better than the TransUNet baseline (R1) on the same images. | R4 minus R1, Dice: liver +0.016 (+0.009 to +0.022); kidney +0.031 (+0.018 to +0.044); gallbladder +0.104 (+0.045 to +0.133), n as in A1 | Paired over the same 11 groups; one training run per recipe (seed 0); R1 was selected at its last epoch and may be undertrained. One baseline only: not "better than the alternatives". No Dice difference shown for the stomach (+0.013, -0.051 to +0.058). Detection differences (sensitivity, specificity) mostly contain 0; the stomach specificity, +0.057 (+0.026 to +0.115), does not (B3) | 6. R4 minus R1 |
| A7 | Near-duplicate images do not lift the score: without the three test datasource groups that contain images near-duplicate to training images, liver, kidney and gallbladder scores change by less than 0.01. | Dice without 3 groups (1,669 samples, 8 groups): liver 0.908 (0.879 to 0.921), n = 1,123; kidney 0.916 (0.887 to 0.927), n = 948; gallbladder 0.831 (0.791 to 0.887), n = 170. Sensitivity 1.000, 0.995, 0.982 | 508 of 2,168 samples (23.4%) are near-linked; 499 are in 3 groups. The check covers only near-duplicate links by the 64-bit hash (distance at most 4). The stomach is an exception: only 3 groups are left, no usable interval. The 8 groups left are fewer, so intervals are rough. What a near link means on liver images is open (unspecific hash) | 4. Near-duplicate links; 5. Organ detection per organ |
| A8 | For liver, kidney and gallbladder the model's sensitivity is high on datasource groups seen in training (val) and on unseen ones (test); for the stomach it is lower on test. | Val sensitivity liver 0.995 (0.992 to 0.997), n = 2,288; kidney 0.995 (0.991 to 0.998), n = 1,486; gallbladder 0.978 (0.960 to 0.993), n = 316; test as in A3. Stomach: val 0.974 (0.960 to 0.987), n = 539, test 0.886 (0.671 to 0.977), n = 367 | Val intervals are over images and test intervals over groups, so they are not comparable. The false positive rate is NOT equal: liver val 0.071 against test 0.416 | 10. Val split beside test |
| A9 | Sensitivity, accuracy and Dice are above 0.80 for the liver, kidney and gallbladder, the level a cleared product tested against. | Accuracy liver 0.894 (0.786 to 0.984), n = 2,160; kidney 0.975 (0.943 to 0.996), n = 1,781; gallbladder 0.947 (0.937 to 0.973), n = 1,763 | Other task, other images, other readers. Lower end of the liver accuracy interval is 0.786, below 0.80. Specificity is not above 0.80 for the liver (B1). The stomach is not above 0.80 (B3) | 5. Organ detection per organ |
| B1 | NOT supported: "the model recognizes the liver" (knows when there is no liver). | False positive rate liver 0.416 (0.323 to 0.565), n = 543; R1 0.473; R5 (best) 0.330 (0.197 to 0.585). On val (seen groups) 0.071 (0.052 to 0.092), n = 630 | Others state under 5%. 542 of the 543 are kidney views; the predicted liver is under 1% of the crop in 70.3%, and 58.4% have no liver pixel. Decided by the liver-negative audit and re-read of [DIS-049](../../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md), not by this table | 9. Liver false positives in detail; 5. Organ detection per organ |
| B2 | NOT supported here: "as good as a human reader". | Beside the labeler's own repeat: liver 0.895 (0.876 to 0.913), n = 36 pairs; kidney 0.889 (0.853 to 0.919), n = 13 pairs (DIS-109 Table 1) | Different images; model against labeler on the same images and a second reader are not in the records. Needs the planned second read (stage C of DEC-190) | not computed; see Value table, claim 2 |
| B3 | NOT supported: any statement on the stomach. | Dice 0.618 (0.391 to 0.750), n = 367; sensitivity 0.886 (0.671 to 0.977); false positive rate 0.286 (0.079 to 0.514), n = 1,512; Dice at least 0.80 in 0.379 (0.237 to 0.539) | Below the 0.70 pass level of DEC-065 for W1; the labeler's own repeat Dice is 0.698 (n = 6). Stomach-present samples sit in 6 of 11 groups (3 without the near-linked groups). Worst group G5 0.391, n = 79 | 5. Organ detection per organ; 7; 11. Per-group W1 for R4 |
| B4 | NOT supported: "tested on 11 independent clinical sources" or "trained on private clinical data only". | 11 groups; G1 to G3 hold 66.1% of the test samples | The tables hold no origin information; 14.2% of the train samples are exact copies of public images (DEC-190, Consequences) | 13. Weak points |
| B5 | NOT supported: "works on public data it never saw" and "saves work". | not computed | Stage B and stage C of DEC-190 | not computed |

## Open points

- The 50% bar for "near-linked group" is a choice of this notebook; the result does not depend on it between 26% and 70% (Method). The user may prefer the sample-level variant (Table 2, last block).
- Source numbers for the reference lines are quoted from DIS-109 (facts F1, F6 to F8, F10, F14, F15); sources [1] to [5] of DIS-109 were re-read as PDF text on 2026-12-09, [12], [13] and [15] only on a mirror or as abstracts: re-read before outside use.
- Statement A9 and claim 3 compare to acceptance levels of a clearance summary for a different task; whether to quote them outside is the user's call (DEC-190 rule 8, audience buyers and partners).
