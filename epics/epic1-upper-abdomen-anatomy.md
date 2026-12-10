# Epic 1: upper-abdomen anatomy segmentation

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-12-10, research assistant session: DEC-190 accepted, statements without additional labeling (value table, human reference lines) |
| Mission DEC | [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) (mission of epic 1) |
| Terms file | [epic1-upper-abdomen-anatomy.md](../../docs/glossary/epic1-upper-abdomen-anatomy.md) |
| Board label | `epic1` |

## Goal and bar

A first working 2D model that outlines large upper-abdomen organs on B-mode crops of dataset 261023, shown to work on datasource groups not seen in training or model selection ([DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md)). Organs: liver, kidney, stomach, gallbladder ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md), model task). The model task and the bar's later details are in the point decisions below.

| Criterion (test split) | Bar |
|---|---|
| W1, organs are outlined: mean DSC (Dice similarity coefficient) on samples with the organ present | liver at least 0.85; each other organ at least 0.70 |
| W2, no phantom organs: share of samples with the organ known absent where nothing is predicted | at least 0.90 per organ |
| W3, generalises: validation DSC minus test DSC | at most 0.10 |

Table: provisional bar of [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md); how it is scored and judged is [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (metrics). The epic succeeds if any recipe meets the bar ([DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md), model choice).

## Serves and uses

- **Served by [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) (epic 4 mission) says it downloads public datasets that can support epic 1. Nothing is downloaded until its storage rule is decided.
- **Used by [epic 3](epic3-spot-liver-diseases.md)** (methods): [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) (epic 3 task form) uses this epic's allowed-class sets, and [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model) takes the loss, optimiser and augmentation settings from epic 1. [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) (epic 3 mission) says epic 3 does not depend on epic 1's verdict.
- **Used by [epic 5](epic5-liver-hepatitis.md)** (liver hepatitis): its questions and answers are references for the epic 5 topics ([DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md), epic 5 mission discussion); epic 5 does not depend on this epic's verdict ([DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md), epic 5 mission).

## Points

| Point | State | Record |
|---|---|---|
| Model task | decided | [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md); [DEC-070](../decisions/DEC-070-anatomy-label-set-task-states-in-sample-file.md) (states in the sample file) |
| Data preparation | decided | [DEC-069](../decisions/DEC-069-epic1-data-preparation.md); [DEC-068](../decisions/DEC-068-us-mild-v2-zero-image-and-background-outside-the-crop.md) (crop fill) |
| Splitting | decided | [DEC-071](../decisions/DEC-071-epic1-splitting-parameterised-split-method.md) (method), [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md) (values) |
| Metrics | decided | [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) |
| Model choice | decided | [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) |
| Optimisation | decided | [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) |
| Brightness robustness (added later) | decided | [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md) |

Table: the six points of [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) and one added point.

**Results so far.** All six recipes have run once (seed 0). The [analysis note of 2026-11-24](../journal/2026/2026-11-24-epic1-six-runs-analysis-claude.md) reports that none meets the bar. With the stomach set aside, the recipes it calls R4 and R5 fail only W2 for liver (0.584 and 0.670 against 0.90; test split, 543 samples with liver absent). This is an analysis note, not an experiment record, and setting the stomach aside is not a decision. [DIS-049](../discussions/DIS-049-epic1-low-test-w2-liver-label-check.md) (low test W2 liver) suspects label errors; this is not proven.

**Since then.** The six runs are recorded in [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (six recipes at seed 0). [DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md) (epic 1 value case) adds reference lines: the labeler against their own repeat outline has a mean Dice of 0.895 for the liver (36 pairs), 0.889 for the kidney (13 pairs) and 0.698 for the stomach (6 pairs), beside 0.907, 0.910 and 0.618 for R4 on the test split (different images). It also found that all 735 images of AUL (public liver set) are in dataset 261023, 567 of them in the epic 1 train split, and that the tables do not say what the 11 test datasource groups are.

**Statements without additional labeling (2026-12-10).** Two kept analyses give the statements the numbers support, each with n, 95% confidence interval, caveat and the notebook section that computes it: [the value table](../datasets/261023/anatomy_e1_value_table.md) (from the EXP-005 per-sample records; notebook `notebooks/data/e1-value-table.ipynb`) and [the human reference lines](../datasets/261023/anatomy_e1_human_lines.md) (repeat-labeling Dice and our labeler against the annotators of the public liver set AUL; notebook `notebooks/data/e1-outline-human-lines.ipynb`). For recipe R4 on the test split (2,168 samples, 11 datasource groups not in train or val): mean Dice liver 0.907, kidney 0.910, gallbladder 0.838; sensitivity 0.998, 0.991, 0.981; share of outlines with Dice at least 0.80: 0.929, 0.946, 0.825; paired gain over R1 (TransUNet) +0.016, +0.031, +0.104. Human lines for the liver, on other images: 0.895 (36 repeat-labeling pairs), 0.911 (98 cross-project repeats), 0.904 (726 AUL images, labeler against AUL's annotators). Not supported: liver recognition (false positive rate 0.416 on 543 liver-absent test samples, 542 of them kidney views; 0.071 on val), any statement on the stomach, the origin of the 11 test datasource groups. Scoring code for what is still open (kidney length agreement, a boundary metric, public test sets): `src/sonoai/evaluation/outline_metrics.py`, `src/sonoai/training/public_anatomy.py`, `scripts/eval_public.py`.

**Value report (2026-12-10).** [Upper-abdomen anatomy model: value report](../datasets/261023/anatomy_e1_value_report.md) gathers the findings under DEC-190 (epic 1 value case) for buyers and partners, with eight charts: outline quality beside the agreement of two human outlines, the quality of our labels, the model against AUL's outside annotators on val images (no test result), and the weak points (stomach, organs drawn on non-abdominal images, organ-absent labels that are only missing outlines). Two notebooks wait for the team lead: the blinded read of 100 liver-absent test images (`notebooks/data/e1-liver-absent-blinded-read.ipynb`) and the gallery of example images (`notebooks/data/e1-value-report-gallery.ipynb`). [DEC-193](../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) (epic 1 public hold-out: the AUL datasource group as test, R4 and R1 retrained) is proposed and waits for the team lead's answer.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-170 (Losses refuse a task whose target form does not match: class-id losses refuse a label-set task, label-set losses refuse a class-id task (DEC-066 bitmasks read as class ids, or class ids as bitmasks)) | Review | the user's review |
| TASK-197 (Epic 1 runs on RunPod: R1 to R6 at seed 0, then seeds 1 and 2 of the best recipe; shift test; EXP record with the DEC-076 verdict per recipe (DEC-080)) | Review | the user's review |
| TASK-464 (Epic 1 model runtime and size on synthetic input: parameter count, weight size, time per image on CPU and GPU at the recipe's input size, and an export check, for the partner claims of DEC-190) | Review | the user's review |
| TASK-465 (Epic 1 test split through the public test entry point: kidney and liver long-axis limits of agreement in percent, a boundary metric per organ, and organ detection false positive and false negative rates against levels set in advance (DEC-190)) | Review | the user's review |
| TASK-468 (Epic 1 false positive rate that does not rest on not-drawn labels: how the organ-absent labels arose, the model on off-target images, and area floors) | Review | the user's review |
| TASK-469 (Epic 1 blinded read of liver-absent test samples in a notebook for the user: 50 where the model drew a liver and 50 where it did not, no model output shown; corrected false positive rate) | Review | the user's review |
| TASK-470 (Epic 1 AUL images of the val split, liver: the model against our labeler and against AUL's annotators, beside our labeler against AUL's annotators) | Review | the user's review |
| TASK-472 (Epic 1 value report: notebook that draws the report's charts from aggregate numbers and per-sample records, saved as vector files beside the report) | Review | the user's review |
| TASK-473 (Epic 1 value report: gallery notebook for the user that shows example images with the outlines of the model, our labeler and AUL's annotators, chosen by a fixed rule) | Review | the user's review |
| TASK-196 (RunPod for epic 1 (parent of TASK-196.01 and TASK-196.02; DEC-080 rule 5)) | To Do | dependency TASK-196.02 is To Do |
| TASK-196.02 (RunPod for epic 1, later: TensorBoard SSH tunnel and 1-epoch timing runs of R1 and R4 (DEC-080 rule 5)) | To Do | nothing (ready) |
| TASK-232 (Liver-negative audit of the TASK-197 runs R1 and R4: failure rate per datasource group and spleen state on val and test, and a training-dynamics count of train liver negatives fit late or never; aggregate dataset record (DIS-049)) | To Do | touches overlap In Progress TASK-032 |
| TASK-233 (Blinded re-read of test liver negatives in Label Studio: 40 both-fail and 40 both-pass samples of R1 and R4, no model output; liver visible, spleen visible, kidney side; dataset record (DIS-049)) | To Do | touches overlap In Progress TASK-032 |
| TASK-462 (Epic 1 scores on the sealed public test sets: exact image match first, then R4, R1, R5 and R6 scored once through the public test entry point; experiment record (DEC-190)) | To Do | dependency TASK-461 is Parked; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362 |
| TASK-182 (Label-set evaluation reads each organ's presence state from the sample file instead of from the bitmask target (two edge cases differ), via a TaskSamples accessor (DEC-076)) | Triage | triage; touches overlap In Progress TASK-392 |
| TASK-265 (Epic 1 candidate builder reads the presence table by policy only: pass the config's index tag to presence_name (DEC-101)) | Triage | triage |
| TASK-467 (Epic 1 kidney outlines with one polygon inside another: hole, inner region or duplicate, and what the training target does with them) | Triage | triage |
| TASK-186 (DINOv3 ConvNeXt-B weights on the GPU box: download timm/convnext_base.dinov3_lvd1689m on machine01 with aria2c, copy to the box's Hugging Face cache, check offline loading there with the transunet weights (DEC-077)) | Parked | a decision to unpark it |
| TASK-198 (Decide: an overfit check per epic 1 recipe before its full run (DEC-080 rule 6)) | Parked | a decision to unpark it; label needs-decision |
| TASK-199 (Decide: sigmoid comparison run of the best epic 1 recipe, one sigmoid per organ with unknown outputs masked (DEC-066 rule 7, DEC-080 rule 6)) | Parked | a decision to unpark it; dependency TASK-197 is Review; label needs-decision |
| TASK-461 (Decide: epic 1 value case (DEC-190) - accept or change it, who must be convinced, and which public sets are sealed test sets for epic 1 (URI-CAD or Open Kidney for the kidney outline; organ-class sets for organ detection)) | Parked | a decision to unpark it; label needs-decision |
| TASK-463 (Decide: epic 1 value case, the studies that need people or GPU time - a planned second read with accept-or-edit verdicts and time, open-weight models on our test split, the UltraBench 2 fine-tuning protocol without AUL (DEC-190 rule 6)) | Parked | a decision to unpark it; label needs-decision |
| TASK-071 (TrainRecipe.loss_args: recipe field for the loss weights, recorded in recipe.json (DEC-080 rule 2, DEC-006)) | Done | - |
| TASK-157 (Label-set losses for the anatomy task: per-pixel allowed-class bitmask target builder, marginalized cross-entropy, marginalized Dice and leaf-Dice, synthetic tests (DEC-066)) | Done | - |
| TASK-158 (us_mild_v2: same steps as us_mild_v1, but outside the original crop box the image is 0 and the target is the task's background (class id 0, or label set {background} = 1), so label-set targets never get the empty set) | Done | - |
| TASK-159 (Anatomy label-set task seg_anatomy_v2: background, liver, kidney, stomach, gallbladder; target is each pixel's DEC-066 label set from the sample file's organ-state columns and the polygons; evaluation refuses label-set tasks until point 4 (DEC-070)) | Done | - |
| TASK-161 (Glossary rows for the label-set terms of DEC-066 (label set, label-set losses, positive without polygon), from the TASK-157 terms review) | Done | - |
| TASK-162 (Glossary rows for target fill and jitter band (DEC-068), from the TASK-158 terms review) | Done | - |
| TASK-163 (Epic 1 anatomy candidate builder: G+Q+C+S exclusion flags at a 224 px minimum side, counts per flag, organ, state and datasource group, first-set polygon overlap and in-crop polygon area report, sonoai-data command, synthetic tests (DEC-069)) | Done | - |
| TASK-164 (Epic 1 anatomy candidate table on 261023_plain: run the TASK-163 builder at 224 px, dataset record with counts per flag, organ, state and datasource group, polygon overlap and in-crop area (DEC-069)) | Done | - |
| TASK-166 (Parameterised split method: test by datasource groups with every class's positive rate balanced, val by image stratified by positive pattern, feasibility report, sonoai-data command, synthetic tests (DEC-071)) | Done | - |
| TASK-167 (Epic 1 split feasibility report on 261023: run the TASK-166 report on the anatomy candidate table at tolerances 1, 2, 3 and 5 points; dataset record for the user to set tolerances and minimum counts (DEC-071)) | Done | - |
| TASK-168 (Freeze the epic 1 sample file on 261023 with the user's tolerances and minimum counts: split, state columns, enc1 copy, dataset record with counts per split and class (DEC-071, DEC-070)) | Done | - |
| TASK-173 (Epic 1 sample file readable by the sample reader: sample and taskcrops_ids columns (found in TASK-166)) | Done | - |
| TASK-179 (Epic 1 sample file v3 on 261023: build candidate table v2 (sample, taskcrops_ids), re-freeze with split spec v3, check the split equals v2 for every sample, move v1 candidates and v2 samples to derived/obsolete/ (TASK-173, DEC-071)) | Done | - |
| TASK-180 (Label-set evaluation for seg_anatomy_v2: per-sample W1 Dice and W2 clean score per organ by state, per-sample records, selection keys, metrics registered on the task, evaluation refusal removed; synthetic tests (DEC-076)) | Done | - |
| TASK-181 (Epic 1 metrics report: W1, W2, W3 table with cluster-bootstrap 95% CIs (test by datasource group, val by image), per-group table and the DEC-076 verdict wording, from per-sample records and the sample file; synthetic tests (DEC-076)) | Done | - |
| TASK-183 (Epoch table and TensorBoard view show W1 and W2 for label-set evaluation records (today they show only the loss and empty FDSC fields)) | Done | - |
| TASK-185 (Epic 1 models: dinov3_convnext_seg (DINOv3 ConvNeXt-B encoder with an MLP, U-Net-style or UPerNet decoder, input normalised inside the model) and an input-normalisation option for transunet; synthetic tests (DEC-077)) | Done | - |
| TASK-191 (Augmentation us_bright_v1: us_mild_v2 with a gain step and wide offset, contrast and gamma ranges for brightness robustness; synthetic tests (DEC-079)) | Done | - |
| TASK-192 (Per-image percentile normalisation as a reader step percentile_v1 (Data.normalize, default off): after the us_bright_v1 brightness steps in training, right after the read otherwise; percentiles over the original crop box; synthetic tests (DEC-080 rule 3, DEC-079)) | Done | - |
| TASK-193 (Brightness shift test: grid bright_grid_v1 on the checkpoint selected on val, per-sample records per level, W1 and W2 drops per organ with paired cluster-bootstrap CIs; synthetic tests (DEC-079)) | Done | - |
| TASK-194 (AdamW path for the DINOv3 recipes: AdamW, head and encoder parameter groups, layer-wise lr factor per ConvNeXt stage, encoder frozen then warmed up, cosine schedule; synthetic tests (DEC-080 rule 1)) | Done | - |
| TASK-195 (Epic 1 recipes R1 to R6 for seg_anatomy_v2 and their RunPod plans: models of DEC-077, optimisation of DEC-080, us_bright_v1 with percentile_v1, leaf_dice_ce 0.5/0.5, batch 32, 30 epochs, fp32; load test without training (DEC-080, DEC-077)) | Done | - |
| TASK-196.01 (RunPod for epic 1, R1 essentials: run.sh for plans and the user runbook (DEC-080 rule 5)) | Done | - |
| TASK-457 (Epic 1 run loading in the package: load a run folder's recipe and selected checkpoint from src/sonoai/evaluation, built without the pretrained-weight download (DEC-190)) | Done | - |
| TASK-458 (Epic 1 public test reader and scoring entry point: public outline sets and public organ-class sets through the training input pipeline, Dice with a boundary metric, organ detection and long-axis agreement; synthetic tests (DEC-190)) | Done | - |
| TASK-459 (Epic 1 value table from the EXP-005 per-sample records: organ detection sensitivity and specificity per organ, R4 against R1 with paired intervals, results without the near-linked test groups, beside the reference lines (DEC-190)) | Done | - |
| TASK-460 (Epic 1 human reference lines for organ outlines: the labeler's repeat Dice as a kept record, and the labeler's liver outlines against the public outlines of AUL on the shared images (DEC-190)) | Done | - |

*Table: the 49 board tasks labelled epic1, 22 open and 27 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-170 (Losses refuse a task whose target form does not match: class-id losses refuse a label-set task, label-set losses refuse a class-id task (DEC-066 bitmasks read as class ids, or class ids as bitmasks)) | @method | none found | - | - | - |
| TASK-197 (Epic 1 runs on RunPod: R1 to R6 at seed 0, then seeds 1 and 2 of the best recipe; shift test; EXP record with the DEC-076 verdict per recipe (DEC-080)) | @exp | claude/exp-t197-epic1-runs | 2026-11-23 14:09 | no | no board note yet |
| TASK-464 (Epic 1 model runtime and size on synthetic input: parameter count, weight size, time per image on CPU and GPU at the recipe's input size, and an export check, for the partner claims of DEC-190) | @method | claude/dev02/method-t464-runtime-size | 2026-12-10 06:16 | yes, not local | no next step in the last note; it begins: [dev02/method-t464-runtime-size] Review fixes: table caption and spelled-out headers here and in the final summary (this... |
| TASK-465 (Epic 1 test split through the public test entry point: kidney and liver long-axis limits of agreement in percent, a boundary metric per organ, and organ detection false positive and false negative rates against levels set in advance (DEC-190)) | @exp | claude/dev02/exp-t465-test-split | 2026-12-10 07:17 | yes, not local | no next step in the last note; it begins: [dev02/data-t465-levels-notebook] Review fixes in EXP-009 (text only, no number, level or fixed choice changed): source ... |
| TASK-468 (Epic 1 false positive rate that does not rest on not-drawn labels: how the organ-absent labels arose, the model on off-target images, and area floors) | @data | claude/dev02/data-t468-false-positive-rate | 2026-12-10 07:58 | yes, not local | no next step in the last note; it begins: [dev02/data-t468-false-positive-rate] Review fixes: done. Record, notebook markdown and glossary rows reworded as the re... |
| TASK-469 (Epic 1 blinded read of liver-absent test samples in a notebook for the user: 50 where the model drew a liver and 50 where it did not, no model output shown; corrected false positive rate) | @data | claude/dev02/data-t469-blinded-read | 2026-12-10 07:47 | yes, not local | no next step in the last note; it begins: [dev02/data-t469-blinded-read] Review fixes 1 to 9 done: simulate-without-dry-run guard (assert and raise), neutral clos... |
| TASK-470 (Epic 1 AUL images of the val split, liver: the model against our labeler and against AUL's annotators, beside our labeler against AUL's annotators) | @data | claude/dev02/data-t470-aul-val-three-way | 2026-12-10 07:52 | yes, not local | no next step in the last note; it begins: [dev02/data-t470-aul-val-three-way] Review fixes: done. Record captions, terms, shares per class, reason the 67 AUL imag... |
| TASK-472 (Epic 1 value report: notebook that draws the report's charts from aggregate numbers and per-sample records, saved as vector files beside the report) | @data | claude/dev02/data-t472-report-figures | 2026-12-10 08:10 | yes, not local | no next step in the last note; it begins: [dev02/data-t472-report-figures] Review fixes: done. Eight layout and wording fixes from review, no number changed; char... |
| TASK-473 (Epic 1 value report: gallery notebook for the user that shows example images with the outlines of the model, our labeler and AUL's annotators, chosen by a fixed rule) | @data | claude/dev02/data-t473-report-gallery | 2026-12-10 08:21 | yes, not local | no next step in the last note; it begins: [dev02/data-t473-report-gallery] Step 2: done. Review fixes: SAVE_DIR guard refuses all sonoai.paths roots, serve_imgs, ... |

*Table: work in progress on epic 1, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. [TASK-197](../../backlog/tasks/task-197%20-%20Epic-1-runs-on-RunPod-R1-to-R6-at-seed-0-then-seeds-1-and-2-of-the-best-recipe-shift-test-EXP-record-with-the-DEC-076-verdict-per-recipe-DEC-080.md) (epic 1 runs on RunPod): shift test, seeds 1 and 2 of the best recipe, experiment record.
2. [TASK-232](../../backlog/tasks/task-232%20-%20Liver-negative-audit-of-the-TASK-197-runs-R1-and-R4-failure-rate-per-datasource-group-and-spleen-state-on-val-and-test-and-a-training-dynamics-count-of-train-liver-negatives-fit-late-or-never-aggregate-dataset-record-DIS-049.md) (liver-negative audit), then [TASK-233](../../backlog/tasks/task-233%20-%20Blinded-re-read-of-test-liver-negatives-in-Label-Studio-40-both-fail-and-40-both-pass-samples-of-R1-and-R4-no-model-output-liver-visible-spleen-visible-kidney-side-dataset-record-DIS-049.md) (blinded re-read of test liver negatives).
3. A consult session on [DIS-052](../discussions/DIS-052-epic1-next-recipes-after-six-seed0-runs.md) (next recipes), which suggests settling "liver absent" first.
4. The value case of [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (accepted 2026-12-10: six value claims with reference lines): [TASK-459](../../backlog/tasks/task-459%20-%20Epic-1-value-table-from-the-EXP-005-per-sample-records-organ-detection-sensitivity-and-specificity-per-organ-R4-against-R1-with-paired-intervals-results-without-the-near-linked-test-groups-beside-the-reference-lines-DEC-190.md) (value table from the existing per-sample records) and [TASK-460](../../backlog/tasks/task-460%20-%20Epic-1-human-reference-lines-for-organ-outlines-the-labelers-repeat-Dice-as-a-kept-record-and-the-labelers-liver-outlines-against-the-public-outlines-of-AUL-on-the-shared-images-DEC-190.md) (human reference lines for organ outlines) are ready; [TASK-461](../../backlog/tasks/task-461%20-%20Decide-epic-1-value-case-DEC-190-accept-or-change-it-who-must-be-convinced-and-which-public-sets-are-sealed-test-sets-for-epic-1-URI-CAD-or-Open-Kidney-for-the-kidney-outline-organ-class-sets-for-organ-detection.md) (decide: accept the value case, the audience, the public test sets) waits for the user. The audience is buyers and partners (the user, 2026-12-10; rule 8 of DEC-190), so [TASK-464](../../backlog/tasks/task-464%20-%20Epic-1-model-runtime-and-size-on-synthetic-input-parameter-count-weight-size-time-per-image-on-CPU-and-GPU-at-the-recipes-input-size-and-an-export-check-for-the-partner-claims-of-DEC-190.md) (model runtime and size on synthetic input) is ready too, and the liver-negative audit and re-read of item 2 decide whether an organ recognition claim can be made (liver false positive rate 41.6% on the test split).

## Open issues

- [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (epic 1 value case) was accepted on 2026-12-10; its kidney outline test set, Open Kidney, waits for the user's registration, and the organ-class public sets for organ detection are not chosen.
- AUL (public liver set) cannot test epic 1 as unseen data: all its images are in 261023 ([DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md), fact F2). 14.2% of the epic 1 train samples are exact copies of public images.
- The origin of the 11 test datasource groups is not in the tables, and 23.4% of the test images have near-duplicate links to train or val images; what the links mean is open ([DIS-109](../discussions/DIS-109-epic1-value-case-prove-value-of-anatomy-model-with-numbers.md), fact F4).
- [DIS-048](../discussions/DIS-048-epic1-confusion-matrix-for-label-set-targets.md) (confusion matrix for epic 1 targets) is open: [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) sets the layout and six kinds; whether to re-evaluate the selected checkpoints of the Epic 1 runs and add the record to the trainer is not decided.
- [DIS-052](../discussions/DIS-052-epic1-next-recipes-after-six-seed0-runs.md) (next recipes) is open: no decision and no task came from it.
- [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md) section 5 says a later epic may use the organ masks; it names no epic.

## Scope map

Read in this order.

1. Mission: [DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md).
2. Accepted decisions: [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md), [DEC-068](../decisions/DEC-068-us-mild-v2-zero-image-and-background-outside-the-crop.md), [DEC-069](../decisions/DEC-069-epic1-data-preparation.md), [DEC-070](../decisions/DEC-070-anatomy-label-set-task-states-in-sample-file.md), [DEC-071](../decisions/DEC-071-epic1-splitting-parameterised-split-method.md), [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md), [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md), [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md), [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md), [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md). For RunPod runs: [DEC-083](../decisions/DEC-083-runpod-enc1-images-from-s3-and-encrypted-checkpoint-backups.md), [DEC-088](../decisions/DEC-088-runpod-presigning-role-1h-refresh-loop.md).
3. Dataset records: [candidates](../datasets/261023/anatomy_e1_candidates.md), [split](../datasets/261023/anatomy_e1_split.md).
4. Terms: [epic 1 terms](../../docs/glossary/epic1-upper-abdomen-anatomy.md).
5. Code and configs: `src/sonoai/data/anatomy_candidates.py`, `src/sonoai/tasks/seg_anatomy_ls.py`, `src/sonoai/models/dinov3_convnext_seg.py`, `src/sonoai/evaluation/epic1_report.py`, `configs/data/anatomy_e1.yaml`, `configs/data/splits/anatomy_e1.yaml`, `configs/train/recipes/seg_anatomy_v2/`, `configs/train/plans/seg_anatomy_v2/`.
