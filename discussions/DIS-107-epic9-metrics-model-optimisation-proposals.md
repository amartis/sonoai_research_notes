---
id: DIS-107
title: Epic 9 proposals - metrics (malignancy score formula, final bar, operating point, intervals, outline level), training model choice (epic 3 model, aspect kept, pretrained start) and optimisation (epic 3 recipe, rounds of leave-one-datasource-group-out runs, cost)
status: concluded
created: 2026-12-09
outcomes: [DEC-186, DEC-187, DEC-188]
related: [DIS-096, DIS-098, DIS-099, DIS-101, DIS-094, DEC-168, DEC-171, DEC-172, DEC-173, DEC-175, DEC-176, DEC-112, DEC-114, DEC-115, DEC-109, DEC-134, DEC-157, DEC-158, DEC-184, DEC-063, DEC-179]
---
# DIS-107: Epic 9 proposals - metrics, training model choice, optimisation

Written by a research assistant session (`/assist`, theory mode, scope: epic 9) on 2026-12-09, for the
user to decide. The rules are in three proposed decisions:
[DEC-186](../decisions/DEC-186-epic9-metrics.md) (epic 9 metrics),
[DEC-187](../decisions/DEC-187-epic9-training-model-choice.md) (epic 9 training model choice) and
[DEC-188](../decisions/DEC-188-epic9-optimisation.md) (epic 9 optimisation). None is accepted yet.

## Question

Epic 9 (breast ultrasound diagnosis) has three open topics of the seven that rule 8 of
[DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission) names. Each
has a board task that waits for the user's decision:

1. **Metrics**,
   [TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md)
   (decide: epic 9 metrics): the formula of the malignancy score, the final bar, the operating point,
   the intervals, the outline level, what is reported apart, how the checkpoint is chosen.
2. **Training model choice**,
   [TASK-407](../../backlog/tasks/task-407%20-%20Decide-epic-9-training-model-choice-backbone-and-decoder-a-classification-head-on-the-lesion-start-from-the-pretrained-backbone-or-an-ultrasound-model-that-has-seen-the-public-sets-DEC-168.md)
   (decide: epic 9 model): backbone and decoder, the input, the start weights.
3. **Optimisation**,
   [TASK-408](../../backlog/tasks/task-408%20-%20Decide-epic-9-optimisation-balancing-across-sources-of-different-size-loss-weights-of-outline-and-malignancy-augmentation-for-small-images-run-length-machine-seeds-number-of-leave-one-source-out-runs-DEC-168.md)
   (decide: epic 9 optimisation): sampling, loss, augmentation, run length, machine, seeds, how many
   leave-one-datasource-group-out runs.

Why now: the data work of epic 9 is finished (sample table, fold maker, fold 1 table, outline
agreement), so these three decisions and one data task are all that stands before the first
training run.

## Facts checked

Sources: three fact sheets made by Sonnet agents on 2026-12-09 (the committed records and task
notes of epic 9; the decisions and code of epics 3, 5, 6 and 7; the two epic 9 literature studies
plus 12 abstract lookups at Europe PMC and arXiv), and four record sections read by the session. No
table and no image was read. Terms: datasource group, split and test split are the global
glossary's; source class and human reader are epic 9 terms.

**K1. Fixed already, not reopened here.** One per-pixel softmax over background, benign lesion,
malignant lesion and abscess, with no image-level head; the malignancy score is the share of
malignant probability among benign plus malignant probability, pooled over the predicted lesion,
and its exact formula is left to the metrics topic; the score is tested on lesion images only; the
scored unit is the image; if the outline is good and the score misses the bar, the named fallback
is a separate classifier on the lesion crop (rules 1, 2, 4, 6 and 7 of
[DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md), epic 9 task
definition). The bar is a fixed number on every held-out datasource group, and "meets the bar
against a tissue reference" is said only for lines whose reference type is biopsy, biopsy or
follow-up, or the pathology field of a public set (rule 10 of
[DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md),
epic 9 answers to the seven research questions; rules 4 and 5 of
[DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md), epic 9 reference
standard and reader ambiguity). A test split needs at least 50 benign and 50 malignant images;
fold 1 tests BUS-BRA; validation is the whole of BUSI_WHU (rules 8 to 10 of
[DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md), epic 9 dataset preparation
and splitting). BrEaST is sealed and scored once
([DEC-176](../decisions/DEC-176-epic9-benchmark.md), epic 9 benchmark, rule 1).

**K2. The provisional bar** (rule 7 of DEC-168, the epic 9 mission): an AUC (area under the receiver
operating characteristic curve) of the malignancy score of at least 0.85 with a 95% confidence
interval, on each held-out datasource group and on the sealed set; specificity reported at the
threshold that gives 0.95 sensitivity on validation; the outline scored by Dice with no bar yet.
On BrEaST the criterion has the form "AUC at least the bar, and the lower end of the 95% confidence
interval at least the bar minus 0.05" (rule 9 of DEC-172, the epic 9 research answers).

**K3. The data as it stands** ([sample table record](../datasets/261023/breast_e9_sample_table.md),
[fold record](../datasets/261023/breast_e9_folds.md)). The epic 9 sample table has 9,118 rows, 8,562
used. Fold 1: 5,599 training images (1,951 benign, 2,069 malignant, 70 normal, 1,509 with no source
class), 927 validation images (560 benign, 367 malignant), 1,875 test images (1,268 benign, 607
malignant, 1,064 cases). The 140 abscess samples are all in training, 108 of them in one datasource
group.

| Group | What it is | Benign / malignant, used | Reference type | Can be a test split |
|---|---|---|---|---|
| A | 261023, tumor outlines with no source class | none (781 images) | none | no: no class |
| B | 261023, exact copy of the public set BUSI | 265 / 117, and 70 normal | not stated | yes |
| C | 261023, every image 128 by 128 pixels, most abscess samples | none (500 images) | none | no: no class |
| D | 261023, matches no public set | 176 / 59 | not stated | yes |
| E | 261023, matches no public set, small images | 96 / 138 | not stated | yes |
| F | 261023 group joined with the TUHD datasource inside BUS-CoT | 297 / 335, and 228 with no class | pathology field of BUS-CoT | yes |
| G | 261023, exact copy of UDIAT | 105 / 48 | not stated | no: 48 malignant |
| H | public set BUS-BRA | 1,268 / 607 | biopsy | yes (fold 1) |
| I | public set BUSI_WHU | 560 / 367 | not stated | yes |
| J | TFUSL datasource inside BUS-CoT | 1,012 / 1,372 | pathology field of BUS-CoT | yes |
| S | public set BrEaST, sealed | 154 / 98 | biopsy or follow-up | sealed, scored once |

Table 1. The datasource groups of the epic 9 sample table (letters of Table 1 of
[DIS-101](DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md), epic 9 proposals on
dataset preparation and benchmark) with the used benign and malignant counts of fold 1's training
roles and of the test and validation groups. Seven groups meet the test minimum of 50 per class (B,
D, E, F, H, I, J), not eight: group G has 48 malignant images after the left-out rows. Two tests
have a biopsy reference (H and the sealed set S) and two the pathology field of a public set (F, J).

**K4. How wide the intervals will be.** A formula estimate by this session (normal approximation of
the AUC variance, per image, at an AUC of 0.85; not checked against a bootstrap): the 95% confidence
interval is about plus or minus 0.02 on H (BUS-BRA), 0.015 on J, 0.03 on F and I, 0.05 on B, E and
the sealed set S, and 0.065 on D (59 malignant). A patient-level interval is wider.

**K5. The human-reader line on BUS-BRA**
([record](../datasets/public/breast_e9_busbra_reader_line.md)): the BI-RADS category (Breast Imaging
Reporting and Data System) of the set's own human reader against the biopsy result gives an AUC of
0.889 (95% confidence interval 0.871 to 0.907; n = 1,875 images, 1,064 cases). At "category 4 or
higher": sensitivity 93.2% (91.0 to 95.0), specificity 77.6% (75.2 to 79.8). At "category 3 or
higher": 98.4% and 43.5%. The reader saw more than one image per case.

**K6. The labeler's outline against the public mask**
([outline agreement record](../datasets/261023/breast_e9_outline_agreement.md)): on 533 copied
images the median Dice is 0.88 (95% confidence interval 0.87 to 0.89); benign 0.90 (n = 375, 5.6% of
pairs below 0.5), malignant 0.76 (n = 158, 20.3% below 0.5). So two humans agree clearly less on
malignant outlines, and an outline reference on 261023 is one labeler's.

**K7. What the literature gives for the bar** (each number verified in an abstract or in the epic 9
studies, which hold the DOI).
- Human readers alone: mean AUC 0.83 (95% confidence interval 0.78 to 0.89; 15 readers, 900
  lesions), 0.87 with an AI aid (DOI 10.2214/ajr.19.21872). Ten breast radiologists on a private
  set: 0.924 (DOI 10.1038/s41467-021-26023-2).
- Models across public sets: the mean AUC falls from 0.801 inside a set to 0.719 on a set not seen
  in training; the best pair reaches 0.905 and the worst 0.513; giving the model the lesion crop
  instead of the whole image raised the mean AUC on unseen sets from 0.666 to 0.805
  (DOI 10.3390/diagnostics16101537). Each of these models was trained on one set, not on several.
- A model that learns outline and class together, trained on one set: AUC 0.818 on unseen sets
  against 0.791 for a class-only model (arXiv 2511.15968; reported by its own authors only).
- Cleared products state a standalone AUC of 0.882 on 900 lesions (sponsor-written summary K190442,
  from the epic 9 public sets and benchmark study; not fetched again).
- No published result was found that tests on BUS-BRA or BrEaST as a set not seen in training and
  prints AUC, sensitivity and specificity (Europe PMC and arXiv, top 8 hits of two queries).

**K8. Operating point in the literature.** Reader studies use the boundary between BI-RADS category
3 and 4A; category 3 allows at most 2% malignant lesions (American College of Radiology 2013, as
cited in the epic 9 clinical study). No paper was found that justifies one fixed sensitivity for a
model. Calibration moves between sets: the expected calibration error on unseen sets was 0.180 and
0.150 after temperature scaling (DOI 10.3390/diagnostics16101537).

**K9. Outline in the literature.** Inside one set, Dice is about 0.90 (BUS-BRA, 5 folds: 0.904 and
0.911, DOI 10.3390/diagnostics16081203). On a set not seen in training it is 0.56 to 0.79: the same
two models on BUSI 0.671 and 0.558; a model trained on one set and tested on the others 0.764 on
average (arXiv 2511.15968).

**K10. Open ultrasound models.** Every open-weight ultrasound model in the epic 9 public sets and
benchmark study has seen BUSI; most have seen BUS-BRA or UDIAT; UltraSam has seen BrEaST. All but
SAMUS and MedSAM carry a non-commercial licence. No study was found that compares an
ultrasound-pretrained backbone with a general one on a breast set not seen in training.

**K11. What epics 3 and 7 use.** Model `dinov3_convnext_seg` with the U-Net-style decoder, DINOv3
ConvNeXt-B from its pretrained weights, input 512 by 512 (rule 1 of
[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3
model and optimisation; [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md),
epic 7 model). Recipe: cross-entropy 0.5 plus Dice 0.5, repeat-factor sampling with t = 0.2,
augmentation `us_bright_v1` with the reader step `percentile_v1`, 20 epochs, batch 32, bf16, AdamW,
encoder frozen for 1,000 steps and warmed up for 1,000 more (DEC-115 rules 2 to 6). Two resize
modes exist: stretch, and fit-scale, which keeps the aspect ratio and pads
([DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md), epic 3 input
and resize modes). One epic 3 run of 11,329 training samples took about 98 minutes on one RunPod
L40S card (48 GB) and cost about 1.80 USD.

**K12. What the four epic 3 runs taught**
([DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md), what the four epic 3
runs show). A threshold fitted on validation did not hold on test: the specificity fell by 0.12 to
0.31 from validation to test, against an allowed 0.10. Validation Dice peaked at epochs 6 to 13 and
then fell. The checkpoint choice was partly luck (validation specificity moved between 0.70 and 0.86
over epochs 8 to 20).

**K13. Shape and orientation carry the diagnosis.** In the epic 9 clinical study, a non-parallel
orientation is 69% malignant and a parallel one 78% benign, an irregular shape 62% malignant and an
oval one 84% benign; human readers agree best on orientation and shape (section on descriptors).

**K14. What the code offers and lacks.** On master: the task kind `seg_breast_v1`, the reader of
public images and masks, the fold maker, the sample table builder. Missing: the pooled malignancy
score, an epic 9 report (the epic 3 and epic 7 reports demand their own classes; their bootstrap
resamples datasource groups, not patients), a recipe and a run plan for `seg_breast_v1`, the fold
tables of folds 2 to 7, and the training sample file ([TASK-456](../../backlog/tasks/task-456%20-%20Epic-9-training-sample-file-of-fold-1-join-of-the-sample-table-and-the-fold-table-for-the-segmentation-reader-with-its-encrypted-copy-found-in-TASK-440.md), epic 9 training sample file, in
Triage).

**K15. The reference tag of groups F and J is weak.** The
[reference standards record](../datasets/public/breast_e9_reference_standards.md) ([TASK-439](../../backlog/tasks/task-439%20-%20Epic-9-reference-standard-of-UDIAT-and-of-the-TFUSL-and-TUHD-datasources-inside-BUS-CoT-from-their-papers-with-DOI-and-quoted-sentence-record-DIS-101-open-question-3-DEC-173-rule-4.md), epic 9
reference standards of UDIAT, TFUSL and TUHD, in Review) finds no source that states biopsy for the
two datasources of BUS-CoT behind J and F; it gives the tag "pathology field of the public set" a
medium confidence for J and low to medium for F. The datasource behind J is a teaching library
(2,472 images of 551 patient identifiers). When J is held out, F's part of the same public set
trains, and the other way round.

## Proposal 1: metrics (TASK-406)

Full rules: DEC-186 (epic 9 metrics, proposed).

1. **Score formula.** The predicted lesion is every pixel whose highest class is benign lesion or
   malignant lesion. The malignancy score is the sum of the malignant probability over these pixels
   divided by the sum of benign plus malignant probability over them. With no such pixel, the same
   ratio is taken over all pixels and the image is marked "no lesion predicted". Fixed now, not
   chosen on validation.
2. **Final bar: AUC at least 0.85, with a three-way verdict per test.** "Met": AUC at least 0.85
   and the lower end of its 95% confidence interval at least 0.80. "Missed": the upper end of the
   interval is below 0.85. "Not settled": everything else. No run is added to change a verdict.
   - Why 0.85 stays: it lies between the readers alone in the literature (0.83) and BUS-BRA's own
     reader (0.889), so a model below it has no claim as an aid; the published mean of 0.719 on
     unseen sets comes from models trained on one set, and this model trains on eight groups.
   - The risk, said plainly: 0.85 on unseen groups is above most published results. A miss is
     possible, and the fallback of DEC-171 rule 7 (a classifier on the lesion crop) is the planned
     answer, with published support (K7: 0.666 to 0.805).
3. **Claim 1 of the mission is judged on the two biopsy-referenced tests:** BUS-BRA (group H, three
   seeds) and the sealed set BrEaST (S, three seeds of the final model). The mission's claim names
   a biopsy reference, and the tag of F and J is weak (K15). F and J are reported as a second line,
   B, D, E and I as a third, all against the same rule.
   - By a formula estimate, a model whose true AUC is 0.87 on both tests comes out "met" in about
     77% of cases, one of 0.89 in about 96%, one exactly at 0.85 in about 25%. The sealed set, with
     98 malignant images, carries nearly all of that chance.
4. **Operating point, and a condition of its own.** The threshold is the highest one that gives a
   sensitivity of at least 0.95 on the validation split. At this threshold the test sensitivity on
   BUS-BRA must be at least 0.90; the specificity is reported with no bar, next to the human
   reader's line. It is a result of its own, no part of claim 1, and a miss opens threshold and
   calibration work, not the fallback. Reason: AUC alone hides the failure that sank the four epic
   3 runs (K12), and calibration moves between sets (K8). The 0.90 is this session's judgement.
5. **Intervals.** Percentile bootstrap, 2,000 replicates, over patients where the sample table has a
   patient or case identifier for the whole group, over duplicate groups where it has none, over
   images otherwise; every line names its unit. No interval over datasource groups: seven groups
   with mixed reference types give a mean and a range.
6. **Outline level:** mean Dice at least 0.75 on a held-out public group scored against the set's
   own masks. It is the level of DEC-171 rule 7 (judged on H) and the bar of claim 2 of the mission
   (H, J and S). The share of images below 0.5 is reported per class next to the labeler-against-
   mask shares (K6), with no cap: on malignant lesions two humans already disagree that much in one
   case of five. Results against the labeler's outline of 261023 count toward no level.
7. **Reported apart, no bar:** the three score zones, the cuts by the human reader's category, the
   check line, the abscess line the user agreed on 2026-12-09, lesion against normal, BrEaST by
   biopsy and by follow-up, images with several outlines, the AUC without the lesions a public set
   calls a cyst, the images with no lesion predicted, the AUC on images whose predicted lesion
   overlaps the reference, and the AUC of the predicted lesion area alone (a check that the score
   is more than lesion size).
8. **Group G** (the copy of UDIAT, 48 malignant) is held out together with group D and reported
   with no verdict; its outline result can stand next to published UDIAT results. This departs from
   rule 8 of DEC-175 (epic 9 dataset preparation: a group below the minimum only trains) for this
   one group, and DEC-186 says so.
9. **Checkpoint.** One checkpoint per run: the highest validation AUC among epochs whose validation
   Dice is within 0.02 of the run's best; the last epoch is reported next to it.
10. **Test looks.** A recipe is changed on validation results only; every scoring of a test split is
    listed in the report. BrEaST is scored in one event, by the final models.

## Proposal 2: training model choice (TASK-407)

Full rules: DEC-187 (epic 9 training model choice, proposed).

1. The model of epics 3 and 7 (K11): `dinov3_convnext_seg`, U-Net-style decoder, DINOv3 ConvNeXt-B
   from its pretrained weights, four output classes through `seg_breast_v1`, no image-level head.
2. Input 512 by 512 with the **aspect ratio kept** (fit-scale). Stretching changes lesion shape and
   orientation, which carry the diagnosis (K13). Epic 3 left stretch against fit-scale open for the
   liver; for the breast there is a clinical reason to decide it.
3. No start from an ultrasound-pretrained model in stage 1: each has seen a test set of epic 9
   (K10), and there is no evidence that it helps on an unseen set.
4. No start from a checkpoint of epic 1, 3 or 7 in stage 1; one later paired run may test it.

## Proposal 3: optimisation (TASK-408)

Full rules: DEC-188 (epic 9 optimisation, proposed).

1. The epic 3 recipe as written (K11), with three changes: repeat-factor sampling over the label
   states benign, malignant and abscess; the freeze and warm-up steps halved to 500 and 500,
   because fold 1 has half of epic 3's training samples (about 3,500 steps in 20 epochs); the
   resize mode of Proposal 2.
2. No balancing across datasource groups in the first rounds: one published audit found it "mixed or
   null" while pooling all sources helped (DOI 10.1007/s10278-026-02226-1, outline only). It is the
   first change to try if the outline falls short.
3. Rounds, each on one RunPod L40S card, each run approved by the user:

| Round | Runs | What it answers | Estimated cost |
|---|---|---|---|
| 1 | fold 1 (test BUS-BRA), seed 0: 1 run | does the recipe train; first held-out result | about 1 USD, 50 minutes |
| 2 | the other six folds, seed 0: 6 runs | the bar on every held-out group | about 6 USD |
| 3 | fold 1, seeds 1 and 2: 2 runs | the verdict on BUS-BRA over three seeds | about 2 USD |
| 4 | fold 1 with the web and paper-figure datasources added: 1 run | the paired run of DEC-175 | about 1.50 USD |
| Final | the final model on all groups but the validation group, three seeds: 3 runs, then BrEaST in one scoring event | the sealed test | about 3.50 USD |

Table 2. The proposed rounds of epic 9 runs. Costs are this session's estimates, scaled by training
samples from the one measured epic 3 run (98 minutes, 1.80 USD for 11,329 samples); about 14 USD
and 12 hours of card time in total for 13 runs.

4. Gates fixed before round 1, read on BUS-BRA after rounds 2 and 3: an outline below its level
   opens recipe work on validation; an outline at its level with a "missed" score opens the
   fallback of DEC-171 rule 7; a "not settled" score goes to the user; a missed operating-point
   condition opens threshold work and holds nothing back; both met freezes the recipe.

## Second opinion

One fresh Opus agent read the first draft of the three decisions against the accepted decisions and
the code on 2026-12-09, without this session's reasoning. What it changed:

| Finding | Change made |
|---|---|
| The sensitivity condition turned claim 1 ("the score separates") into a calibration test and sent a miss to the wrong fallback | it is now a result of its own, judged on BUS-BRA only, and a miss opens threshold work (DEC-186 rule 6) |
| Four tests that must all pass on a point estimate fail a good model by chance in about 3 cases of 10 | three-way verdict, claim 1 on the two biopsy-referenced tests, the chance table written into DEC-186 |
| Two of the four tests rested on a reference tag of low to medium confidence (K15) | F and J are a reported second line |
| The cap of 15% of images below a Dice of 0.5 was at the level of human disagreement | the cap is dropped; the share is reported next to the human shares |
| Only fold 1 had three seeds while the sealed set had one | three seeds for both tests of the verdict, fixed in advance |
| Holding out group G changes rule 8 of DEC-175 without saying so | DEC-186 rule 8 names the departure |
| Three reports that accepted decisions ask for were missing (cysts, several outlines, BrEaST by reference) | added to DEC-186 rule 12 |
| The fold sizes in DEC-188 were wrong (most folds are larger than fold 1) | corrected, costs recomputed |

Table 3. The findings of the second opinion and what was changed. Confirmed in code by the same
agent: the fit-scale mode serves project and public images through one path; freeze and warm-up are
counted in steps; 20 epochs of fold 1 at batch 32 are 3,480 steps; the repeat-factor sampler can
take the label states. Not possible in the fold maker today: a fold with no test group (the final
model), and a second group left out as an extra held-out group (group G).

## Conclusion

The user accepted the three proposals on 2026-12-10 as DEC-186 (epic 9 metrics), DEC-187 (epic 9 training model choice) and DEC-188 (epic 9 optimisation). What follows: the pooled score and an
epic 9 report (method), a recipe and run plans for `seg_breast_v1` (method), two additions to the
fold maker (method), the round 1 run (exp), and TASK-456 (epic 9 training sample file), whose fold
1 part depends on none of the three decisions and can start as soon as its table list is approved.

## Open questions

1. **How the public images reach the RunPod pod.** Public sets may be copied to RunPod for training
   ([DEC-063](../decisions/DEC-063-public-non-patient-datasets-root.md), public non-patient datasets
   root; [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md), storage rule
   for public ultrasound sets), but no command does it yet, and rule 14 of DEC-175 (epic 9 dataset
   preparation) needs the public root next to the encrypted project images. An infra task.
2. **Patient identifiers of five 261023 groups** (A, C, D, E, G): the records do not say whether the
   sample table has them; it decides the interval unit of Proposal 1 point 5 for groups D and E.
3. **The reference of the validation group.** BUSI_WHU's reference type is "not stated", and every
   threshold is fitted on it. The operating-point condition of Proposal 1 point 4 measures the
   effect; it does not remove it.
4. **Three numbers are judgement, with no published level:** the outline level of 0.75, the 0.90 of
   the operating-point condition, and the 0.02 Dice window of the checkpoint rule.
5. **The tag of groups F and J** (K15) waits for the user's review of TASK-439 (epic 9 reference
   standards); if it is raised to a biopsy reference, a later decision may add them to claim 1.
6. **Two kinds of model stand behind claim 1:** BUS-BRA is scored by models that did not train on
   it, BrEaST by final models that trained on BUS-BRA. The report says so; whether one sentence may
   cover both is a wording question for the report.
