# Epic 1 false positive rate that does not rest on not-drawn labels: how the closed-negative state arose, the model on non-abdominal images, and minimum-area rules

[TASK-468 (epic 1 false positive rate without not-drawn labels)](../../../backlog/tasks/task-468%20-%20Epic-1-false-positive-rate-that-does-not-rest-on-not-drawn-labels-how-the-organ-absent-labels-arose-the-model-on-off-target-images-and-area-floors.md),
[DEC-190 (epic 1 value case: six value claims with reference lines, three stages)](../../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (rule 7: weak points go in the same table as the strong ones),
[DIS-049 (epic 1 low test W2 liver, label check)](../../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md),
[anatomy_e1_value_table.md](anatomy_e1_value_table.md) (the value table of [TASK-459](../../../backlog/tasks/task-459%20-%20Epic-1-value-table-from-the-EXP-005-per-sample-records-organ-detection-sensitivity-and-specificity-per-organ-R4-against-R1-with-paired-intervals-results-without-the-near-linked-test-groups-beside-the-reference-lines-DEC-190.md), whose liver false positive rate this record examines),
[EXP-005 (epic 1, six recipes R1 to R6 at seed 0)](../../experiments/EXP-005-epic1-six-recipes-seed0.md),
[anatomy_e1_split.md](anatomy_e1_split.md) (the frozen epic 1 sample file v3).
Aggregates only: no images, file names, sample numbers, image hashes or datasource names; datasource groups are shown by rank of size (G1 = largest of the 11 test datasource groups), labeling projects by their number (P14), body parts by name. Small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts in committed text). Writing standard: [docs/writing.md](../../../docs/writing.md).

Computed on 2026-12-10 by `notebooks/data/e1-false-positive-rate.ipynb` (code repo, branch `claude/dev02/data-t468-false-positive-rate`), committed without outputs. **Exploratory report with no pass level** (rule 1 of DEC-190, the epic 1 value case: the value case is an independent report with no bar; it changes no bar and no pass rule of [DEC-076](../../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), the epic 1 metrics). The only new inference is on 577 non-abdominal images (Part 2); no training, no new labeling, no label changed. Reporting checklists (CLAIM, STARD): not applicable, no model is trained or newly validated for a clinical claim.

**Tables and folders read** (the list of the task; **nothing was written** to a data root or the runs root): of dataset 261023 (plain style), the epic 1 sample file v3 (20,011 samples), the presence table (`strict_v1`), the sample-label index (v1) and the crop table (`taskcrops_df`, one row per crop of a labeling task: image, datasource, labeling project, crop box); the repo's labeling-project schema and fact relations config; of each of the six EXP-005 run folders the best-epoch file and the per-sample val and test records; of the two [TASK-465 (epic 1 test split through the public test entry point, record EXP-009)](../../../backlog/tasks/task-465%20-%20Epic-1-test-split-through-the-public-test-entry-point-kidney-and-liver-long-axis-limits-of-agreement-in-percent-a-boundary-metric-per-organ-and-organ-detection-false-positive-and-false-negative-rates-against-levels-set-in-advance-DEC-190.md) test split folders the per-sample records. **Images**: the 577 non-abdominal images were decoded in memory by the training input pipeline (crop box of the labeling task, resize to 224 x 224, percentile normalisation) and run through R4 and R1 on CPU; no image was opened, shown or described, and nothing was stored.

**Terms.** *Recipe R4* = DINOv3 ConvNeXt-B encoder with an MLP decoder (primary), *R1* = TransUNet with ImageNet-21k weights (baseline), both of [DEC-077](../../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 model choice); checkpoints selected on val (epochs 15 and 30). *Closed negative* = the sample file's state for that organ is `negative` under the presence policy `strict_v1`, so the organ is taken as absent (the term of the epic 1 glossary; here it means: a labeling task of the sample was finished and gave no outline of the organ). *False positive rate* = share of closed negatives (or non-abdominal images) with at least 1 predicted pixel of the organ. *Minimum-area rule* (plain words, no new term; the glossary's W2 area minimum-area rule is a different rule, 0.1% and 1% for scoring "predicts none") = the organ counts as drawn only when its predicted area is at least 1% or at least 5% of the input grid (224 x 224 pixels; under the stretch resize this equals the share of the crop). *Non-abdominal image* (proposed term T468-3) = an ultrasound image of a body part that cannot hold an upper-abdomen organ, not in the sample file and without a crop in any other labeling project. *95% confidence interval* = Wilson interval on samples where nothing else is said; on the test split also the percentile interval of a cluster bootstrap over the datasource groups (2,000 replicates, seed 0, the code of the value table), for non-abdominal images over datasources. Samples of one group are not independent, so Wilson intervals are too narrow on test.

## Summary

1. **Every closed negative of the four organs has one origin: a finished task of labeling project P14, closure tag `anatomy_checked` (value `checked`).** All 33,526 negative pairs (liver 4,281, kidney 5,564, stomach 10,953, gallbladder 12,728) come from policy rule 2 of `strict_v1` (reason `closed`) and from that closure. **No negative rests on an explicit absent answer**, so the split the task asked for (negatives from an explicit answer against negatives where nothing was drawn) is empty. The only explicit absent closure of these organs in the sample file (`anatomy_absent`, 8 rows, 5 unknown and 3 positive, none negative) belongs to rule item R08 (the project 14 `anatomy_absent` answer; defined in [interpretation_rules.md](interpretation_rules.md), dropped by the 95% respect cut-off because fewer than 5 cases were tested, [rule_respect.md](rule_respect.md)); the policy reads a dropped closure as no closure, so it made no negative (Table 1).
2. **So the tables cannot tell "checked and absent" from "not drawn".** P14 offers all four organs as outline tags on every image and its labelers tick `anatomy_checked` in 99.7% of the tasks where they drew any anatomy outline (14,503 of 14,553; Table 4 of [rule_respect.md](rule_respect.md), the record of how often each labeling rule is respected), so the tick means "finished", not "this organ is absent". The false positive rate on closed negatives is therefore the rate on all negatives, and no rate on negatives from an explicit answer exists (Tables 1 and 3). This is the main result: the split is empty, not because the labels are sound but because the tables hold no evidence that could separate the two.
3. **Minimum-area rules show that most false positives are small** (R4, test, cluster bootstrap 95% confidence interval): liver 0.416 (0.323 to 0.565) at 1 pixel, 0.297 (0.221 to 0.506) at 1% of the crop and 0.134 (0.098 to 0.257) at 5% (n = 543); stomach 0.286, 0.132 and 0.000; gallbladder 0.059, 0.006 and 0.000; kidney 0.049, 0.026 and 0.003 (Table 4). On val (R4) the liver rate is 0.071, 0.054 and 0.013 (n = 630; Table 5).
4. **On non-abdominal images the model draws abdominal organs often** (R4; 6 unseen breast datasources, n = 500; 1 thyroid datasource seen in training, n = 77): at least 1 pixel of liver in 0.736 (0.647 to 0.837) of breast images and 0.961 (0.892 to 0.987) of thyroid images, kidney 0.848 (0.794 to 0.888) and 0.286 (0.197 to 0.395); at 5% of the crop liver 0.394 and 0.818, kidney 0.560 and 0.065 (Tables 6 and 7). No breast or thyroid image was in the train split, so the model never saw a non-abdominal image as a negative; the rate says the model has no "not an abdominal view" behaviour, **not** what its false positive rate on abdominal images would be if every label were checked (Statement B3 in Table 11: the non-abdominal rate is not the abdominal rate).
5. **What the three measurements say together** (Table 8): the liver false positives of the test split are small regions (161 of 543 reach 1%, 73 reach 5% for R4), the rate is far above the rate on val (0.071), and the labels cannot be cleared by this record. Stating the liver false positive rate as a property of the model needs the blinded read of the next task ([TASK-469 (blinded read of liver-absent test samples in a notebook)](../../../backlog/tasks/task-469%20-%20Epic-1-blinded-read-of-liver-absent-test-samples-in-a-notebook-for-the-user-50-where-the-model-drew-a-liver-and-50-where-it-did-not-no-model-output-shown-corrected-false-positive-rate.md)) or another source that does not depend on the labeler.

## Method and choices

- **Presence state and its origin.** The sample file's states equal the `strict_v1` presence table on all 80,044 sample-organ pairs (checked in the notebook). For each negative pair the notebook takes the basis tasks of the presence table, their labeling project and their closure items from the sample-label index v1, and asks whether the project offers the organ as an outline tag (`label_projects.yaml`). Policy rule 2 of `strict_v1`: no task gives the organ, no conflict, at least one task answers `closed` (carries a closure item, not a dropped rule item, that closes the tag group offering the organ).
- **Subsets (open question 1).** Closed negatives = all negatives. The notebook also counts those whose basis is an explicit `absent` closure (none), and whether the closing project offers the organ as a polygon tag (it does, for all) and the task is finished (the closure item is given, for all). A further subset, "also a second task of another project that asks for the organ outline" (P2), was added because it is the only second labeling pass the tables hold; it exists for stomach and gallbladder only.
- **Records.** Predicted pixels per sample and organ from the stored count matrices (EXP-005 `eval/*_samples.jsonl` at the epoch selected on val); the crop area is 224 x 224 = 50,176 pixels (stretch resize, so a share of the input is a share of the crop). The test records of [TASK-465 (epic 1 test split run through the public test entry point, record EXP-009)](../../../backlog/tasks/task-465%20-%20Epic-1-test-split-through-the-public-test-entry-point-kidney-and-liver-long-axis-limits-of-agreement-in-percent-a-boundary-metric-per-organ-and-organ-detection-false-positive-and-false-negative-rates-against-levels-set-in-advance-DEC-190.md) (CPU run of the same checkpoints) agree with the EXP-005 test records (GPU run): predicted pixels are equal in 1,655 of 2,168 samples for R4 and 529 for R1, the largest difference is 5 pixels (R4) and 47 (R1), and no sample-organ pair changes side at 1 pixel, 1% or 5% of the crop (8,672 pairs each). The minimum-area rules use the EXP-005 records.
- **Non-abdominal images.** Crops of the crop table (`taskcrops_df`) in labeling projects that ask for one non-abdominal body part: breast (P29), thyroid (P31, P45), spine (P43), prostate (P42), uterus (P46), knee (P47). Kept: the image is not in the sample file, has no crop in any other labeling project, and the crop's shorter side is at least 224 px (the sample file's own rule). Random sample of up to 500 images (seed 0). The pipeline is the training reader (`TaskSamples`, unaugmented) with a placeholder target; R4 and R1 run on CPU in batches of 8 under `torch.inference_mode`. Lung (P41) and bladder (P39) were not taken as non-abdominal (a lung view can show the liver dome, a bladder view is abdominal).
- **Clusters.** Test negatives: the 11 test datasource groups (G1 to G11 by size). Non-abdominal images: datasources by rank of eligible images (B1 to B6 for breast); thyroid has one datasource, so only the Wilson interval is shown.
- **Rerun.** The notebook runs in about 20 seconds from the stored non-abdominal counts (`INFER_STORED`, counts per datasource rank, not per image). They were made by `T468_INFER=<recipe>:<part>:<start>:<stop>` runs of the notebook's own `infer` function in 8 chunks (R4 about 1.1 s and R1 about 1.7 s per image on 2 busy CPU cores, so about 27 minutes in all). `T468_VERIFY=1` reruns everything and checks equality with the stored counts; that full rerun was not done; one chunk (R4, thyroid, 77 images) was rerun and gave equal counts, the others were not (open question 3).

## Part 1: how the closed-negative state arose

Table 1. Negative samples of the epic 1 sample file v3 per organ and split, and what made them negative. All come from policy rule 2 (reason `closed`) of `strict_v1`, so the columns show the labeling project and answer. "Project asks for the outline and task finished" = the closing project offers the organ as an outline tag and the closure item is given. "Second task" = a task of another labeling project (P2) that also offers the organ outline and does not draw it. "Another organ outlined" = at least one of the other three organs is positive in the same sample. n = negative samples.

| Organ | Split | Negative samples | From P14, `anatomy_checked` (checked) | Explicit absent answer | Project asks for the outline and task finished | Also a second task (P2) | Another organ outlined | Datasource groups |
|---|---|---|---|---|---|---|---|---|
| liver | train | 3,108 | 3,108 | 0 | 3,108 | 0 | 2,991 | 24 |
| liver | val | 630 | 630 | 0 | 630 | 0 | 606 | 19 |
| liver | test | 543 | 543 | 0 | 543 | 0 | 543 | 6 |
| kidney | train | 4,010 | 4,010 | 0 | 4,010 | 0 | 3,893 | 25 |
| kidney | val | 836 | 836 | 0 | 836 | 0 | 812 | 21 |
| kidney | test | 718 | 718 | 0 | 718 | 0 | 718 | 7 |
| stomach | train | 7,824 | 7,824 | 0 | 7,824 | 82 | 7,707 | 35 |
| stomach | val | 1,617 | 1,617 | 0 | 1,617 | 13 | 1,593 | 33 |
| stomach | test | 1,512 | 1,512 | 0 | 1,512 | 0 | 1,512 | 8 |
| gallbladder | train | 9,317 | 9,317 | 0 | 9,317 | 82 | 9,200 | 34 |
| gallbladder | val | 1,916 | 1,916 | 0 | 1,916 | 13 | 1,892 | 32 |
| gallbladder | test | 1,495 | 1,495 | 0 | 1,495 | 0 | 1,495 | 7 |

In plain words: the sample file calls an organ "absent" when the labeler finished a P14 task, ticked the box that says the anatomy labels of the image are checked, and drew no outline of that organ. P14 never asked "is the liver present?" as a question of its own. The tag that could say "absent" (`anatomy_absent`) is nearly unused (8 index rows for the four organs in the sample file, none negative) and the policy drops it. Whether a small liver was left out of a finished task cannot be seen in any table.

Table 2. Negative test samples per organ and test datasource group (rank of size), n samples. Groups G4, G5 and G7 hold no negative of these organs.

| Group | Liver | Kidney | Stomach | Gallbladder |
|---|---|---|---|---|
| G1 | 12 | 620 | 530 | 522 |
| G2 | 301 | 3 | 466 | 458 |
| G3 | 183 | 0 | 302 | 303 |
| G6 | 25 | 19 | 126 | 126 |
| G8 | 0 | 41 | 41 | 37 |
| G9 | 0 | 26 | 9 | 19 |
| G10 | 21 | 1 | 30 | 30 |
| G11 | 1 | 8 | 8 | 0 |

Table 3. False positive rate (at least 1 predicted pixel) of R4 and R1 on closed negatives (= all negatives) and on the second-task subset, value (95% confidence interval) and n. Test: cluster bootstrap over test groups (Wilson in Table 3a); val: Wilson. No negative rests on an explicit absent answer, so the rate on such negatives does not exist (n = 0). The second-task subset exists on val only (13 samples of stomach and gallbladder; the Wilson interval is very wide).

| Split | Recipe | Organ | Closed negatives (all negatives) | Second-task subset |
|---|---|---|---|---|
| test | R4 | liver | 0.416 (0.323 to 0.565), n = 543 | n = 0 |
| test | R4 | kidney | 0.049 (0.000 to 0.391), n = 718 | n = 0 |
| test | R4 | stomach | 0.286 (0.079 to 0.514), n = 1,512 | n = 0 |
| test | R4 | gallbladder | 0.059 (0.029 to 0.074), n = 1,495 | n = 0 |
| test | R1 | liver | 0.473 (0.427 to 0.694), n = 543 | n = 0 |
| test | R1 | kidney | 0.100 (0.044 to 0.444), n = 718 | n = 0 |
| test | R1 | stomach | 0.343 (0.143 to 0.547), n = 1,512 | n = 0 |
| test | R1 | gallbladder | 0.050 (0.029 to 0.071), n = 1,495 | n = 0 |
| val | R4 | liver | 0.071 (0.054 to 0.094), n = 630 | n = 0 |
| val | R4 | kidney | 0.023 (0.015 to 0.035), n = 836 | n = 0 |
| val | R4 | stomach | 0.050 (0.040 to 0.062), n = 1,617 | 0.000 (0.000 to 0.228), n = 13 |
| val | R4 | gallbladder | 0.019 (0.014 to 0.026), n = 1,916 | 0.000 (0.000 to 0.228), n = 13 |
| val | R1 | liver | 0.140 (0.115 to 0.169), n = 630 | n = 0 |
| val | R1 | kidney | 0.081 (0.065 to 0.102), n = 836 | n = 0 |
| val | R1 | stomach | 0.111 (0.096 to 0.127), n = 1,617 | 0.077 (0.014 to 0.333), n = 13 |
| val | R1 | gallbladder | 0.017 (0.012 to 0.024), n = 1,916 | 0.000 (0.000 to 0.228), n = 13 |

Table 3a. The same test rates with Wilson intervals (samples treated as independent; too narrow, see Terms): R4 liver 0.416 (0.375 to 0.458), kidney 0.049 (0.035 to 0.067), stomach 0.286 (0.264 to 0.309), gallbladder 0.059 (0.048 to 0.072); R1 liver 0.473 (0.432 to 0.515), kidney 0.100 (0.080 to 0.124), stomach 0.343 (0.319 to 0.367), gallbladder 0.050 (0.040 to 0.062); n as in Table 3. The test rates equal those of the value table, so this part reproduces it.

## Part 3: minimum-area rules

Table 4. False positive rate on all negatives at three minimum-area rules (1 pixel, 1% and 5% of the input grid, equal to the share of the crop under the stretch resize), R4 and R1, test split: value (95% confidence interval, cluster bootstrap over 11 test groups) and n. A minimum-area rule changes which predicted regions count as a drawn organ, not the labels.

| Recipe | Organ | At least 1 pixel | At least 1% of the crop | At least 5% of the crop |
|---|---|---|---|---|
| R4 | liver | 0.416 (0.323 to 0.565), n = 543 | 0.297 (0.221 to 0.506), n = 543 | 0.134 (0.098 to 0.257), n = 543 |
| R4 | kidney | 0.049 (0.000 to 0.391), n = 718 | 0.026 (0.000 to 0.282), n = 718 | 0.003 (0.000 to 0.027), n = 718 |
| R4 | stomach | 0.286 (0.079 to 0.514), n = 1,512 | 0.132 (0.019 to 0.263), n = 1,512 | 0.000 (0.000 to 0.000), n = 1,512 |
| R4 | gallbladder | 0.059 (0.029 to 0.074), n = 1,495 | 0.006 (0.000 to 0.010), n = 1,495 | 0.000 (0.000 to 0.000), n = 1,495 |
| R1 | liver | 0.473 (0.427 to 0.694), n = 543 | 0.278 (0.242 to 0.614), n = 543 | 0.112 (0.086 to 0.300), n = 543 |
| R1 | kidney | 0.100 (0.044 to 0.444), n = 718 | 0.042 (0.000 to 0.226), n = 718 | 0.003 (0.000 to 0.027), n = 718 |
| R1 | stomach | 0.343 (0.143 to 0.547), n = 1,512 | 0.151 (0.034 to 0.284), n = 1,512 | 0.000 (0.000 to 0.000), n = 1,512 |
| R1 | gallbladder | 0.050 (0.029 to 0.071), n = 1,495 | 0.004 (0.000 to 0.011), n = 1,495 | 0.001 (0.000 to 0.002), n = 1,495 |

Liver-absent test samples (n = 543): predicted liver of at least 1 pixel in 226 (R4) and 257 (R1), at least 1% in 161 and 151, at least 5% in 73 and 61, at least 10% in 14 and 9. A "0.000 (0.000 to 0.000)" interval means no sample in the drawn groups had a false positive; with 6 to 8 groups it is not a guarantee.

Table 5. The same on val (percent rules are shares of the input grid) (Wilson intervals; val is by image inside seen groups), all six EXP-005 recipes, so the best and worst recipe show beside R4. n = 630 liver, 836 kidney, 1,617 stomach, 1,916 gallbladder negatives.

| Recipe | Organ | At least 1 pixel | At least 1% | At least 5% |
|---|---|---|---|---|
| R1 | liver | 0.140 (0.115 to 0.169) | 0.070 (0.052 to 0.092) | 0.019 (0.011 to 0.033) |
| R1 | kidney | 0.081 (0.065 to 0.102) | 0.041 (0.029 to 0.056) | 0.005 (0.002 to 0.012) |
| R1 | stomach | 0.111 (0.096 to 0.127) | 0.041 (0.033 to 0.052) | 0.000 (0.000 to 0.002) |
| R1 | gallbladder | 0.017 (0.012 to 0.024) | 0.002 (0.001 to 0.005) | 0.000 (0.000 to 0.002) |
| R2 | liver | 0.313 (0.278 to 0.350) | 0.144 (0.119 to 0.174) | 0.029 (0.018 to 0.045) |
| R2 | kidney | 0.272 (0.242 to 0.303) | 0.086 (0.069 to 0.107) | 0.012 (0.007 to 0.022) |
| R2 | stomach | 0.188 (0.170 to 0.208) | 0.053 (0.043 to 0.065) | 0.000 (0.000 to 0.002) |
| R2 | gallbladder | 0.050 (0.041 to 0.060) | 0.007 (0.004 to 0.012) | 0.001 (0.000 to 0.004) |
| R3 | liver | 0.749 (0.714 to 0.781) | 0.271 (0.238 to 0.307) | 0.125 (0.102 to 0.154) |
| R3 | kidney | 0.890 (0.867 to 0.909) | 0.366 (0.334 to 0.399) | 0.117 (0.097 to 0.141) |
| R3 | stomach | 0.404 (0.380 to 0.428) | 0.003 (0.001 to 0.007) | 0.000 (0.000 to 0.002) |
| R3 | gallbladder | 0.000 (0.000 to 0.002) | 0.000 (0.000 to 0.002) | 0.000 (0.000 to 0.002) |
| R4 | liver | 0.071 (0.054 to 0.094) | 0.054 (0.039 to 0.074) | 0.013 (0.006 to 0.025) |
| R4 | kidney | 0.023 (0.015 to 0.035) | 0.016 (0.009 to 0.026) | 0.000 (0.000 to 0.005) |
| R4 | stomach | 0.050 (0.040 to 0.062) | 0.021 (0.015 to 0.029) | 0.000 (0.000 to 0.002) |
| R4 | gallbladder | 0.019 (0.014 to 0.026) | 0.005 (0.002 to 0.009) | 0.000 (0.000 to 0.002) |
| R5 | liver | 0.043 (0.030 to 0.062) | 0.027 (0.017 to 0.043) | 0.003 (0.001 to 0.012) |
| R5 | kidney | 0.041 (0.029 to 0.056) | 0.023 (0.015 to 0.035) | 0.000 (0.000 to 0.005) |
| R5 | stomach | 0.032 (0.025 to 0.042) | 0.013 (0.009 to 0.020) | 0.000 (0.000 to 0.002) |
| R5 | gallbladder | 0.015 (0.011 to 0.022) | 0.006 (0.003 to 0.010) | 0.001 (0.000 to 0.003) |
| R6 | liver | 0.057 (0.042 to 0.078) | 0.040 (0.027 to 0.058) | 0.014 (0.008 to 0.027) |
| R6 | kidney | 0.023 (0.015 to 0.035) | 0.012 (0.007 to 0.022) | 0.001 (0.000 to 0.007) |
| R6 | stomach | 0.035 (0.027 to 0.045) | 0.014 (0.009 to 0.021) | 0.000 (0.000 to 0.002) |
| R6 | gallbladder | 0.013 (0.009 to 0.019) | 0.004 (0.002 to 0.008) | 0.000 (0.000 to 0.002) |

(R3 draws no gallbladder at all, as in EXP-005, so its gallbladder rate of 0.000 is not a good result.)

## Part 2: non-abdominal images

**Were any in the epic 1 train split?** No breast or thyroid image was: 0 of the 2,958 crops of P29 (breast) and 0 of the 96 crops of P31 and P45 (thyroid) are in the sample file, by crop and by image. The images of P42 to P47 (prostate, spine, uterus, knee, and 18 thyroid images) are mixed image sets: 66 of their images (4 spine, 12 prostate, 45 uterus, 4 knee, 1 thyroid) are in the sample file as 63 samples (train 55, val 8), all with at least one organ outlined and none with a negative, and 594 more of their images have crops in another labeling project, so these projects do not identify a body part and no image of them is used as non-abdominal. The 6 breast datasources have no sample in the train split at all (unseen); the 1 thyroid datasource has train samples (seen) but not these images.

Table 6. Candidates, by body part (n crops and images): after leaving out images that are also in the sample file or in any other labeling project, and crops with a shorter side under 224 px, the eligible images; the sample is up to 500 of them (seed 0). Body parts with 0 eligible images are not used.

| Body part | Crops | Images | Image also in the sample file | Image also in another project | Shorter side under 224 px | Eligible images | Datasources |
|---|---|---|---|---|---|---|---|
| breast | 2,958 | 2,958 | 0 | 0 | 757 | 2,201 | 6 |
| thyroid | 96 | 96 | 1 | 18 | 0 | 77 | 1 |
| knee | 180 | 128 | 4 | 124 | 0 | 0 | 0 |
| prostate | 106 | 98 | 12 | 86 | 0 | 0 | 0 |
| spine | 56 | 44 | 4 | 40 | 0 | 0 | 0 |
| uterus | 545 | 371 | 45 | 326 | 0 | 0 | 0 |

The sample: breast 500 images (datasource ranks B1 to B6: 177, 152, 60, 58, 37, 16), thyroid 77 images (all, 1 datasource).

Table 7. Share of non-abdominal images with the organ drawn, at three minimum-area rules (at least 1 pixel, at least 1% or at least 5% of the input grid, equal to the share of the crop under the stretch resize), R4 and R1: value (95% confidence interval) and n. Breast: cluster bootstrap over 6 datasources for the 1-pixel rule (Wilson for the others); with only 6 datasources the bootstrap interval is narrow and rough, and the Wilson interval treats images as independent. Thyroid is one datasource, so its Wilson interval does not account for datasource clustering at all. Wilson intervals for the 1-pixel rule of breast are in the notebook.

| Body part | Recipe | Organ | At least 1 pixel | At least 1% of the crop | At least 5% of the crop |
|---|---|---|---|---|---|
| breast | R4 | liver | 0.736 (0.647 to 0.837), n = 500 | 0.570 (0.526 to 0.613), n = 500 | 0.394 (0.352 to 0.437), n = 500 |
| breast | R4 | kidney | 0.848 (0.794 to 0.888), n = 500 | 0.720 (0.679 to 0.758), n = 500 | 0.560 (0.516 to 0.603), n = 500 |
| breast | R4 | stomach | 0.134 (0.085 to 0.198), n = 500 | 0.020 (0.011 to 0.036), n = 500 | 0.000 (0.000 to 0.008), n = 500 |
| breast | R4 | gallbladder | 0.372 (0.292 to 0.470), n = 500 | 0.244 (0.208 to 0.284), n = 500 | 0.074 (0.054 to 0.100), n = 500 |
| breast | R1 | liver | 0.812 (0.724 to 0.903), n = 500 | 0.546 (0.502 to 0.589), n = 500 | 0.266 (0.229 to 0.306), n = 500 |
| breast | R1 | kidney | 0.982 (0.975 to 0.991), n = 500 | 0.910 (0.882 to 0.932), n = 500 | 0.728 (0.687 to 0.765), n = 500 |
| breast | R1 | stomach | 0.142 (0.092 to 0.197), n = 500 | 0.022 (0.012 to 0.039), n = 500 | 0.000 (0.000 to 0.008), n = 500 |
| breast | R1 | gallbladder | 0.574 (0.545 to 0.620), n = 500 | 0.366 (0.325 to 0.409), n = 500 | 0.136 (0.109 to 0.169), n = 500 |
| thyroid | R4 | liver | 0.961 (0.892 to 0.987), n = 77 | 0.935 (0.857 to 0.972), n = 77 | 0.818 (0.718 to 0.888), n = 77 |
| thyroid | R4 | kidney | 0.286 (0.197 to 0.395), n = 77 | 0.156 (0.091 to 0.253), n = 77 | 0.065 (0.028 to 0.143), n = 77 |
| thyroid | R4 | stomach | 0.039 (0.013 to 0.108), n = 77 | 0.000 (0.000 to 0.048), n = 77 | 0.000 (0.000 to 0.048), n = 77 |
| thyroid | R4 | gallbladder | 0.208 (0.132 to 0.311), n = 77 | 0.065 (0.028 to 0.143), n = 77 | 0.000 (0.000 to 0.048), n = 77 |
| thyroid | R1 | liver | 0.922 (0.840 to 0.964), n = 77 | 0.831 (0.732 to 0.899), n = 77 | 0.597 (0.486 to 0.700), n = 77 |
| thyroid | R1 | kidney | 0.714 (0.605 to 0.803), n = 77 | 0.442 (0.336 to 0.553), n = 77 | 0.143 (0.082 to 0.238), n = 77 |
| thyroid | R1 | stomach | 0.468 (0.360 to 0.578), n = 77 | 0.117 (0.063 to 0.207), n = 77 | 0.000 (0.000 to 0.048), n = 77 |
| thyroid | R1 | gallbladder | 0.338 (0.242 to 0.449), n = 77 | 0.156 (0.091 to 0.253), n = 77 | 0.013 (0.002 to 0.070), n = 77 |

## Part 4: the three measurements side by side

Table 8. R4, test split, per organ: the false positive rate on closed negatives (= all negatives; no negative rests on an explicit absent answer), on non-abdominal breast and thyroid images (1 pixel), and with the 1% and 5% minimum-area rules (all negatives; breast; share of the input grid). Value (95% confidence interval) and n. Test and breast: cluster bootstrap (groups, datasources); thyroid: Wilson. The measurements answer different questions: the closed-negative rate depends on the labels, the non-abdominal images do not but come from a different image population (Statement B3 in Table 11), the minimum-area rules change only the counting rule.

| Organ | All negatives | Non-abdominal breast | Non-abdominal thyroid | All negatives, 1% rule | All negatives, 5% rule | Breast, 1% rule | Breast, 5% rule |
|---|---|---|---|---|---|---|---|
| liver | 0.416 (0.323 to 0.565), n = 543 | 0.736 (0.647 to 0.837), n = 500 | 0.961 (0.892 to 0.987), n = 77 | 0.297 (0.221 to 0.506), n = 543 | 0.134 (0.098 to 0.257), n = 543 | 0.570 (0.447 to 0.713), n = 500 | 0.394 (0.268 to 0.550), n = 500 |
| kidney | 0.049 (0.000 to 0.391), n = 718 | 0.848 (0.794 to 0.888), n = 500 | 0.286 (0.197 to 0.395), n = 77 | 0.026 (0.000 to 0.282), n = 718 | 0.003 (0.000 to 0.027), n = 718 | 0.720 (0.667 to 0.783), n = 500 | 0.560 (0.491 to 0.655), n = 500 |
| stomach | 0.286 (0.079 to 0.514), n = 1,512 | 0.134 (0.085 to 0.198), n = 500 | 0.039 (0.013 to 0.108), n = 77 | 0.132 (0.019 to 0.263), n = 1,512 | 0.000 (0.000 to 0.000), n = 1,512 | 0.020 (0.005 to 0.048), n = 500 | 0.000 (0.000 to 0.000), n = 500 |
| gallbladder | 0.059 (0.029 to 0.074), n = 1,495 | 0.372 (0.292 to 0.470), n = 500 | 0.208 (0.132 to 0.311), n = 77 | 0.006 (0.000 to 0.010), n = 1,495 | 0.000 (0.000 to 0.000), n = 1,495 | 0.244 (0.174 to 0.332), n = 500 | 0.074 (0.026 to 0.130), n = 500 |

Table 9. R1 (baseline), test split, same form as Table 8.

| Organ | All negatives | Non-abdominal breast | Non-abdominal thyroid | All negatives, 1% rule | All negatives, 5% rule | Breast, 1% rule | Breast, 5% rule |
|---|---|---|---|---|---|---|---|
| liver | 0.473 (0.427 to 0.694), n = 543 | 0.812 (0.724 to 0.903), n = 500 | 0.922 (0.840 to 0.964), n = 77 | 0.278 (0.242 to 0.614), n = 543 | 0.112 (0.086 to 0.300), n = 543 | 0.546 (0.433 to 0.674), n = 500 | 0.266 (0.173 to 0.368), n = 500 |
| kidney | 0.100 (0.044 to 0.444), n = 718 | 0.982 (0.975 to 0.991), n = 500 | 0.714 (0.605 to 0.803), n = 77 | 0.042 (0.000 to 0.226), n = 718 | 0.003 (0.000 to 0.027), n = 718 | 0.910 (0.877 to 0.940), n = 500 | 0.728 (0.674 to 0.779), n = 500 |
| stomach | 0.343 (0.143 to 0.547), n = 1,512 | 0.142 (0.092 to 0.197), n = 500 | 0.468 (0.360 to 0.578), n = 77 | 0.151 (0.034 to 0.284), n = 1,512 | 0.000 (0.000 to 0.000), n = 1,512 | 0.022 (0.011 to 0.039), n = 500 | 0.000 (0.000 to 0.000), n = 500 |
| gallbladder | 0.050 (0.029 to 0.071), n = 1,495 | 0.574 (0.545 to 0.620), n = 500 | 0.338 (0.242 to 0.449), n = 77 | 0.004 (0.000 to 0.011), n = 1,495 | 0.001 (0.000 to 0.002), n = 1,495 | 0.366 (0.332 to 0.396), n = 500 | 0.136 (0.086 to 0.189), n = 500 |

Table 10. Val split, per organ and recipe (R4, R1): false positive rate on closed negatives (= all negatives), with the 1% and 5% minimum-area rules (share of the input grid), value (Wilson 95% confidence interval) and n. The non-abdominal columns do not depend on the split.

| Organ | Recipe | Closed negatives (all negatives) | 1% rule | 5% rule |
|---|---|---|---|---|
| liver | R4 | 0.071 (0.054 to 0.094), n = 630 | 0.054 (0.039 to 0.074) | 0.013 (0.006 to 0.025) |
| liver | R1 | 0.140 (0.115 to 0.169), n = 630 | 0.070 (0.052 to 0.092) | 0.019 (0.011 to 0.033) |
| kidney | R4 | 0.023 (0.015 to 0.035), n = 836 | 0.016 (0.009 to 0.026) | 0.000 (0.000 to 0.005) |
| kidney | R1 | 0.081 (0.065 to 0.102), n = 836 | 0.041 (0.029 to 0.056) | 0.005 (0.002 to 0.012) |
| stomach | R4 | 0.050 (0.040 to 0.062), n = 1,617 | 0.021 (0.015 to 0.029) | 0.000 (0.000 to 0.002) |
| stomach | R1 | 0.111 (0.096 to 0.127), n = 1,617 | 0.041 (0.033 to 0.052) | 0.000 (0.000 to 0.002) |
| gallbladder | R4 | 0.019 (0.014 to 0.026), n = 1,916 | 0.005 (0.002 to 0.009) | 0.000 (0.000 to 0.002) |
| gallbladder | R1 | 0.017 (0.012 to 0.024), n = 1,916 | 0.002 (0.001 to 0.005) | 0.000 (0.000 to 0.002) |

## Statements

Table 11. What can and cannot be said about false positives, each with number, n, 95% confidence interval, the caveat that must travel with it, and the notebook section. Part A: supported. Part B: not supported, with the number that blocks it. R4 on the test split unless stated.

| # | Statement | Number, n, 95% confidence interval | Caveat that must travel with it |
|---|---|---|---|
| A1 | Where the labels call the liver absent, R4 draws a liver in 41.6% of the 543 test samples, 29.7% at the 1% rule and 13.4% at the 5% rule. | 0.416 (0.323 to 0.565), 0.297 (0.221 to 0.506), 0.134 (0.098 to 0.257), n = 543 (6 groups); R1 0.473, 0.278, 0.112 | "Absent" means a finished P14 task without a liver outline (Table 1); the rate rests on that label. 542 of the 543 are kidney views. Val (seen groups): 0.071, 0.054, 0.013, n = 630 |
| A2 | Most false positives are small regions. At 5% of the crop the false positive rate is at most 0.134 for every organ and recipe on test, and 0.000 for the stomach and gallbladder of R4. | Table 4: R4 kidney 0.003 (0.000 to 0.027), stomach 0.000, gallbladder 0.000; liver 0.134; n = 718, 1,512, 1,495, 543 | The minimum-area rules do not tell whether a small drawn liver is wrong: the user says the labeler left out small livers, and a minimum-area rule would hide exactly those. A minimum-area rule is a rule for reporting, not a correction |
| A3 | No closed negative rests on an explicit absent answer, so the false positive rate on closed negatives is the rate on all negatives, and a rate on negatives from an explicit answer does not exist. | 0 of 33,526 negative pairs from an explicit absent answer; Table 3 | This is an empty split, not evidence that the labels are right (B1) |
| A4 | R4 and R1 draw abdominal organs on images that are not abdominal at all: on breast images R4 draws a liver in 73.6% and a kidney in 84.8%, on thyroid images a liver in 96.1%. | Breast liver 0.736 (0.647 to 0.837), kidney 0.848 (0.794 to 0.888), n = 500 images, 6 datasources; thyroid liver 0.961 (0.892 to 0.987), n = 77, 1 datasource. At 5%: breast liver 0.394, kidney 0.560; thyroid liver 0.818 | No non-abdominal image was in training, so the model was never taught to draw nothing on one. Limits: 2 body parts only; 6 breast datasources; the thyroid datasource is seen in training (other images); R4 and R1 on the same images |
| A5 | On the 4 organs tested, the stomach is the organ R4 draws least on breast (13.4%) and thyroid (3.9%) images. | Breast stomach 0.134 (0.085 to 0.198), n = 500; thyroid 0.039 (0.013 to 0.108), n = 77 | The stomach is also the organ with the lowest sensitivity (0.886, value table) |
| B1 | NOT supported: "the false positive rate of the model on closed negatives is X, independent of the labeler". | No explicit absent answer exists for any of the four organs among 33,526 negatives (Table 1) | Needs evidence from outside the labeler's own finished task: the blinded read of [TASK-469 (blinded read of liver-absent test samples in a notebook)](../../../backlog/tasks/task-469%20-%20Epic-1-blinded-read-of-liver-absent-test-samples-in-a-notebook-for-the-user-50-where-the-model-drew-a-liver-and-50-where-it-did-not-no-model-output-shown-corrected-false-positive-rate.md) or another source |
| B2 | NOT supported: "the liver false positives are labeling errors" and "they are real model errors". | 226 of 543 test samples (R4) with at least 1 liver pixel; 161 at 1%, 73 at 5%, 14 at 10% | Both are possible: the tables cannot separate them. DIS-049 reached the same point (only a look at the images decides) |
| B3 | NOT supported: reading the non-abdominal rate as the model's false positive rate on abdominal images, or as a deployment rate. | Table 7 | Non-abdominal images are a different image population (other body part, other devices, no train negatives of this kind). They show that the model is not a view detector, not what it does on abdominal images |
| B4 | NOT supported: any false positive statement for the kidney alone from the test split. | Kidney 0.049 (0.000 to 0.391), n = 718 in 7 groups (R1 0.100, 0.044 to 0.444) | One or two groups decide the interval (Table 2: G1 holds 620 of the 718) |
| B5 | NOT supported: a statement on all non-abdominal body parts. | Breast and thyroid only; 4 other candidate body parts have 0 eligible images (Table 6) | The projects of prostate, spine, uterus and knee share images with abdominal projects, so the tables name no body part for their images |

## Open questions

1. **The split asked for is empty.** The most literal reading of the task gave no negative from an explicit absent answer, so closed negatives are all negatives. Recommendation: keep it so, and never call a rate on closed negatives "independent of the labeler"; report the non-abdominal images and the blinded read for that. A stricter or other reading changes what the number means, so it is the user's call.
2. **Which body parts count as non-abdominal.** Breast and thyroid only; the other four named by the tables are mixed image sets. Lung and bladder were not taken (reasons in Method). Adding them would need a body-part label that is not in the tables.
3. **The non-abdominal counts are stored in the notebook, not rerun in the default run** (a full rerun is about 27 minutes on 2 busy CPU cores, over the 10-minute limit for one foreground command). The stored counts were confirmed by a rerun of one chunk (R4, thyroid, 77 images; equal counts, by the reviewer); the other chunks (R4 breast, R1 breast and thyroid) were not rerun.
4. **Statement A2.** The user may prefer not to quote minimum-area rules for the liver, since the minimum-area rule hides small livers by construction.
