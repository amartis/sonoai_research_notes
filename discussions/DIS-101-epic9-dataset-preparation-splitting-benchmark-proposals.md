---
id: DIS-101
title: Epic 9 proposals - dataset preparation and splitting (datasource groups after the fingerprint match, admitted public sets, leave one datasource group out, the sample table) and the benchmark (sealed set, comparisons)
status: concluded
created: 2026-12-04
outcomes: [DEC-175, DEC-176]
related: [DIS-096, DIS-098, DIS-099, DEC-168, DEC-171, DEC-172, DEC-173, DEC-108, DEC-153, DEC-063, DEC-150]
---
# DIS-101: Epic 9 proposals - dataset preparation and splitting, and the benchmark

Written by a research assistant session (`/assist`, theory mode, scope: epic 9) on 2026-12-04, for the
user to decide. **Concluded on 2026-12-04: the user accepted every recommendation** (see
Conclusion). The rules are in [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset
preparation and splitting; accepted) and
[DEC-176](../decisions/DEC-176-epic9-benchmark.md) (epic 9 benchmark; accepted).

## Question

Two topic sessions of epic 9 (breast ultrasound diagnosis; mission
[DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), rule 8: each topic in its
own session) waited only for the fingerprint match, which was merged on 2026-12-04:

1. [TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md)
   (decide: epic 9 dataset preparation and splitting).
2. [TASK-409](../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md)
   (decide: epic 9 benchmark).

Already decided and not reopened: the rules of DEC-168; the copies inside the public set BUS-CoT are
dropped, validation in the public set BUS-BRA is by case, the duplicate groups of the public set
BUSI are the unit, the form of the criterion on the sealed external test set (rules 4 to 10 of
[DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md),
epic 9 answers to the seven research questions); the training target per label state
([DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md), epic 9 model task
definition); the reference type tag and the left-out pool of 172 samples
([DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md), epic 9 reference
standard and reader ambiguity).

## Facts checked

Sources: a fact sheet that a Sonnet agent made on 2026-12-04 from the committed records and code (no
table, no image), and the match record read by the session. Terms: datasource, datasource group,
split and test unit are the global glossary's; source class is an epic 9 term.

**J1. The fingerprint match** ([match record](../datasets/261023/public_match_e9.md), [TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md)).
Of the 8 datasource groups of the breast part of dataset version 261023 (2,958 samples), three are
exact copies of public images: two of the public set BUSI (722 and 57 samples; together they hold
every BUSI image) and one of the UDIAT datasource inside BUS-CoT (159 samples). A fourth (228
samples, no source class) has 88 samples near, not equal, to images of the TUHD datasource inside
BUS-CoT. Four datasource groups match nothing. BUS-BRA, BUSI_WHU and BrEaST match no sample of
261023 and no other public set, except that BUS-CoT holds every BUS-BRA image and fewer than 5
BrEaST images are near to 28 BUS-CoT images.

**J2. What epic 9 can use, after the match.**

| Epic 9 datasource group | Made of | Images | Benign / malignant | Reference type | Notes |
|---|---|---|---|---|---|
| A | 261023, rank 1 | 781 | no class | none | 769 tumor outlines |
| B, the BUSI family | 261023, ranks 2 and 8 (exact copies of BUSI) | 779 | 437 / 209, and 133 normal | not stated | no patient id; 153 duplicate groups; audit marks (J4); 96 of the 134 disagreements |
| C | 261023, rank 3 | 500 | no class | none | every image 128 by 128 pixels; 108 of the 140 abscess samples |
| D | 261023, rank 4 | 261 | 190 / 71 | not stated | matches nothing |
| E | 261023, rank 5 | 250 | 100 / 150 | not stated | small images (median 93 by 139 pixels) |
| F | 261023, rank 6, and the TUHD datasource inside BUS-CoT, if near matches join | 228 and 886 | TUHD: 384 / 480 | pathology field of BUS-CoT | 88 near pairs; 22 TUHD images are follow-up |
| G | 261023, rank 7 (exact copy of UDIAT) | 159 | 107 / 52 | not stated in the records | UDIAT itself is not downloaded |
| H | public set BUS-BRA | 1,875 (1,064 cases) | 1,268 / 607 | biopsy | BI-RADS category of one human reader |
| I | public set BUSI_WHU | 927 (816 patients) | 560 / 367 | not stated | matches nothing |
| J | TFUSL datasource inside BUS-CoT | 2,472 (551 patient ids) | 1,034 / 1,438 | pathology field of BUS-CoT | counts before the frames that are not B-mode are dropped |
| K | two small datasources inside BUS-CoT (Birads-ultrasound, STU-Hospital) | 100 and 42 | 45 / 55 for the first | pathology field of BUS-CoT | too small to be a test split |
| L | web and paper-figure datasources inside BUS-CoT (four) | 5,121 | 1,383 / 1,267 in the largest (3,299 images) | pathology field, with empty and "gene" values | training-only at most (rule 4 of DEC-172); most of the 2,014 images that share a hash inside BUS-CoT |
| S | public set BrEaST | 256 (256 patients) | 154 / 98, and 4 normal | biopsy or follow-up | the proposed sealed external test set |

*Table 1. The datasource groups epic 9 would work with. Ranks are the anonymous ranks of the
[breast count record](../datasets/261023/breast_e9_counts.md); public counts from the
[inventory](../datasets/public/breast_e9_inventory.md). Class counts are before the left-out pool
(172 samples of 261023) and before frames that are not B-mode are dropped; the counts per datasource
inside BUS-CoT after dropping are the open data task for BUS-CoT.*

**J3. Other epics split by whole datasource groups, test and validation both.** Epic 3 and epic 7
search one split with a test split and a validation split of whole datasource groups, with minimum
positives per class ([DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) and
[DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)). No epic has
pooled public sets with project data for training; DEC-168 rule 3 is the first. The split code
(`src/sonoai/data/splitting.py`) finds one searched split and has no leave-one-group-out loop.

**J4. Marks in BUSI's public audit list:** 70 images of the armpit, 19 images that sit in two class
folders, 7 images with a biopsy needle, 11 Doppler frames; text, callipers or pictograms on about a
quarter of the listed rows. For BUS-CoT its modality field marks 528 Doppler, 331 not-breast and 44
elastography frames. For the other datasource groups of 261023, for BUS-BRA and for BUSI_WHU no
count of callipers or text exists.

**J5. Reading images.** A reader that takes an image either from the project dataset (plain on
machine01, enc1 in memory elsewhere) or from the public root exists for the box detector only; the
segmentation path reads the project dataset only. Public sets may be on the GPU box and RunPod
([DEC-063](../decisions/DEC-063-public-non-patient-datasets-root.md), public datasets root). BUS-CoT
is still an archive of about 7 GB; the user approved unpacking it on 2026-12-03.

**J6. How precise a test on one datasource group is.** By the Hanley and McNeil formula, at an AUC
of 0.85 the 95% interval is about plus or minus 0.075 with 50 malignant and 50 benign images, 0.07
with 50 and 100, and 0.05 with 98 and 154 (the sealed set; session's calculation, formula estimate).

**J7. Benchmark sources** ([public sets and benchmark study](../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md); all
numbers as reported, none re-run). Across public sets, one study reports a mean AUROC of 0.801 inside
a set and 0.719 across sets, with the best transfer 0.905 (BUS-BRA to BUSI crops). Open-weight
models: none gives a validated malignancy score; the segmentation models have seen our public sets
(UltraSam: BrEaST, BUS-BRA, UDIAT, BUSI; SAMUS: BUSI, UDIAT) and work from prompts. A random split
of BUSI puts 32.5% of the test images next to a copy in training. The human-reader line on BUS-BRA
is AUC 0.889 (95% CI 0.871 to 0.907; n = 1,875 images).

## Proposal 1: datasource groups and which data is admitted (TASK-405)

**1a. Joining.** An exact match makes one datasource group, and the public copy is dropped (the
261023 sample stays, with the labeler's labels). **Recommendation for near matches: they join for
splitting and drop nothing.** So group F is rank 6 of 261023 together with TUHD: never on two sides
of a split. Why: a near pair may be one picture saved twice; joining costs one group, a leak costs
the test. Best alternative: near matches do not join; it wins if a check of the 88 pairs by a person
shows different pictures. Cost to reverse: low, a column.

**1b. Admitted for training.**

| Option | For | Against |
|---|---|---|
| A. BUS-BRA, BUSI_WHU and the clinical datasources inside BUS-CoT (TFUSL, TUHD, the two small ones); the web and paper-figure datasources stay out of the first runs | Every admitted image comes from a clinic with a class; CC BY 4.0; a clean baseline | 5,121 images unused at first |
| B. A, and the web and paper-figure datasources from the start, in training only | More data and more variety | Figures carry arrows, text and crops; empty and "gene" class values; most repeats inside BUS-CoT are here; if the result is poor, the cause is not separable |
| C. Only 261023 and BUS-BRA | Simplest pool | Too few datasource groups with a class to hold one out in turn |

*Table 2. Options for the public sets admitted for training.*

**Recommendation: A**, with the web and paper-figure datasources as one later paired run (with and
without them), decided in the optimisation topic. The public copy of BUSI is not a training
datasource of its own: 261023 holds every BUSI image. TFUSL and TUHD are admitted only if the count
for the datasources inside BUS-CoT confirms images with a mask and a class. **Cost to reverse:** a
filter and a new run.

**1c. Left out besides the pool of 172** (unknown for both outputs, counted apart): a sample whose
class by the path differs from the class of the matched public image; the BUSI images that the audit
list marks as armpit, as in two class folders, or with a biopsy needle; frames that a datasource
marks as Doppler, elastography or not breast. Images with callipers, text or pictograms stay in;
where a datasource marks them, the sample table carries the flag and a report can cut by it. No
audit of marks by reading images is planned now. Why: an armpit image shows a lymph node, not a
breast lesion; a needle shows that a biopsy was done; both are few (under 100 images together).

**1d. Normal images.** The only breast normals are the 147 "no breast disease" samples with no
contradicting source class, 125 of them in the BUSI family. All enter training when their datasource
group does. The lesion-present score can be tested only when the BUSI family is held out; it has no
bar (rule 2 of DEC-171).

## Proposal 2: the test design (TASK-405)

| Option | What it means | For | Against |
|---|---|---|---|
| A. Leave one datasource group out, each eligible group once | Up to 8 training runs: B, D, E, F, G, H, I, J are the test split in turn | The mission's question (an unseen datasource group) is answered for every group; shows the spread between datasource groups | Up to 8 runs per seed |
| B. One searched split, as epics 3 and 7 | Test and validation are fixed sets of whole datasource groups; one run | One run; code exists | One number for a mix of datasource groups; the bar "on each held-out datasource group" then rests on few images per group |
| C. Hold out BUS-BRA only | One run, the biopsy group with the human-reader line | Cheapest meaningful test | Says nothing about the project's own datasource groups |

*Table 3. Options for the test design.*

**Recommendation: A, run in stages.** The first run holds out BUS-BRA (group H: biopsy reference,
1,064 cases, the human-reader line to compare with). The other folds follow if that run is worth
continuing; how many folds and seeds is a question of the optimisation topic. A datasource group is
a test split only with at least 50 benign and 50 malignant images after everything left out
(Assumption; J6 gives the interval this buys). Group G is at that limit.

**Validation.**

| Option | For | Against |
|---|---|---|
| A. One whole datasource group: BUSI_WHU (group I); in the fold that tests BUSI_WHU, BUS-BRA | The threshold for 0.95 sensitivity and the checkpoint are chosen on a datasource group the model has not seen, which is what the test asks; as epics 3 and 7 | BUSI_WHU (927 images) never trains; one group's habits steer the choice |
| B. 15% of the patients or cases inside each training datasource group | Every datasource group trains | Thresholds are tuned on familiar data and are likely too optimistic on an unseen group; no patient id in the BUSI family and in most of 261023 |

*Table 4. Options for the validation split.*

**Recommendation: A.** Best alternative: B; it wins if a run shows that losing BUSI_WHU from
training costs more AUC than the thresholds gain. Cost to reverse: a new fold file and new runs.

Inside one datasource group nothing is split, so patients stay together by construction. Intervals
resample cases or patients where a datasource has them (BUS-BRA, BUSI_WHU, parts of BUS-CoT) and
images elsewhere; the metrics topic writes that rule.

## Proposal 3: the sample table and the pool (TASK-405)

- **One new table, the epic 9 sample table**, in `derived/` of `261023_plain` (a new file, never
  changed after writing; the match table of TASK-402 already holds rows of public images there). One
  row per breast sample of 261023 and per admitted public image: where the image is read from
  (project dataset or public root), datasource, epic 9 datasource group, patient or case id where
  one exists, source class and where it was read (path, match, the public set's own table),
  reference type tag (rule 4 of DEC-173), label state, left-out reason, duplicate group, marks. The
  sealed set is not in it. **Writing it needs the user's ok on its table list**, given with the task.
- **The source class of 261023 is read from the path**, as the breast count record did, and checked
  against the class of the matched public image for the 938 matched samples.
- **Fold files** are small tables next to it, one row per image and fold with the role (train,
  validation, test), written by a fold maker that the split code lacks (J3).
- **One training run reads both places**: project images through the dataset reader (enc1 on the GPU
  box), public images from the public root. The segmentation path needs that second branch and
  readers for the public masks (J5). BUS-CoT is unpacked first (approved on 2026-12-03).
- **Image size.** One input size for every image, set by the model topic. The 128-pixel datasource
  group (C) and the small images of group E are scaled up; the table keeps the original size so a
  report can cut by it.

## Proposal 4: the benchmark (TASK-409)

**4a. Sealed external test set: BrEaST.** The match clears it: no exact and no near match with
261023, BUS-BRA, BUSI or BUSI_WHU. The 28 BUS-CoT images that are near to BrEaST images are dropped
from every training and validation split. One final test, in the form of rule 9 of DEC-172.

**4b. Which comparisons run in stage 1.**

| Option | What it means | For | Against |
|---|---|---|---|
| A. External results only | Our held-out results next to published cross-set numbers (as reported), and the human-reader line; no model of others is run, and we do not train inside one public set | Compares like with like: unseen data against unseen data; no extra runs | No number that can sit beside the many published within-set results |
| B. A, and BUS-BRA's own 5-fold protocol | 5 more runs trained and tested inside BUS-BRA | A like-for-like number against within-set papers | Measures what the mission does not ask; 5 runs |
| C. A, and an open-weight segmentation model as outline comparator now | SAMUS or UltraSam scored on the sets it has not seen | Third comparison of rule 10 of DEC-168 from the start | No such model gives a malignancy score; they need prompts; each has seen part of our public sets |

*Table 5. Options for the stage 1 benchmark.*

**Recommendation: A.** The open-weight comparison of rule 10 of DEC-168 is kept for the outline
only, after the first held-out result exists, with a model scored only on public sets it has not
seen and with no prompt taken from the reference mask. Best alternative: B; it wins when a paper is
written and reviewers ask for the within-set number. Cost to reverse: none, runs can be added.

**4c. The rest, with no option list.** When BUS-BRA is held out, the model is also scored per
shipped test fold next to the human reader (the reader's AUC per fold runs from 0.858 to 0.922).
BrEaST's own BI-RADS category gives a second human-reader line at the final test. The report on the
copies inside BUSI comes after stage 1, as its own experiment task: the same recipe trained on the
BUSI family alone, 5 folds by image against 5 folds by duplicate group. Numbers of products and
reader studies are context. The benchmark is an independent report, as rule 1 of
[DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)
(epic 7 benchmark).

## Conclusion

The user answered "ok" on 2026-12-04 in a consult session, to three questions that restated the
recommendations; DEC-175 and DEC-176 are accepted.

- **Proposals 1a to 1d (data admitted and datasource groups): recommendations accepted.** Near
  matches join for splitting and drop nothing; option A for training (261023, BUS-BRA, BUSI_WHU and
  the clinical datasources inside BUS-CoT; web and paper figures later as one paired run); the
  left-out list of 1c; normal images train with their datasource group.
- **A fact changed before the answer.** The count per datasource inside BUS-CoT
  ([record](../datasets/public/breast_e9_buscot_datasources.md), [TASK-431](../../backlog/tasks/task-431%20-%20Epic-9-count-per-datasource-inside-the-public-set-BUS-CoT-usable-images-with-mask-and-class-after-dropping-the-copies-lesion-types-against-the-100-lesion-gate-DEC-172-rule-4-DEC-171-rule-8.md)) came after this record
  was written: the two small clinical datasources (group K) give no usable image (Birads-ultrasound
  has no lesion mask, STU-Hospital has no class); usable images with a mask and a class are TFUSL
  2,397 (1,016 benign / 1,381 malignant) and TUHD 677 (325 / 352); the web and paper-figure
  datasources give 2,131, not 5,121. Written into rules 3, 4 and 8 of DEC-175 before acceptance; no
  recommendation changes.
- **Proposal 2 (test design and validation): recommendations accepted.** Leave one datasource group
  out in stages, BUS-BRA first, at least 50 benign and 50 malignant images for a test split
  (Assumption, kept); validation on the whole of BUSI_WHU (BUS-BRA in the fold that tests BUSI_WHU).
- **Proposal 3 (sample table and pool): accepted**, with the table lists of the follow-on tasks.
- **Proposal 4 (benchmark): recommendations accepted.** BrEaST sealed; stage 1 compares external
  results only; open-weight outline comparator and the BUSI copies report after the first held-out
  result.
- **Open questions below.** 1 goes to TASK-406 (decide: epic 9 metrics) and 2 to TASK-408 (decide:
  epic 9 optimisation), as written. 3: the reference standards become [TASK-439](../../backlog/tasks/task-439%20-%20Epic-9-reference-standard-of-UDIAT-and-of-the-TFUSL-and-TUHD-datasources-inside-BUS-CoT-from-their-papers-with-DOI-and-quoted-sentence-record-DIS-101-open-question-3-DEC-173-rule-4.md) (from the papers);
  the 88 near pairs are not checked by eye (joining is already the safe choice, and the check means
  a person looking at patient images). 4: the left-out pool per datasource group and class comes
  from [TASK-435](../../backlog/tasks/task-435%20-%20Epic-9-sample-table-one-row-per-breast-sample-of-261023-and-per-admitted-public-image-with-datasource-group-source-class-reference-type-label-state-left-out-reason-duplicate-group-and-marks-dataset-record-DEC-175-rule-12.md) (epic 9 sample table); callipers and text outside BUSI stay uncounted.

Follow-on tasks: TASK-435 (sample table), [TASK-436](../../backlog/tasks/task-436%20-%20Epic-9-fold-maker-leave-one-datasource-group-out-validation-on-a-whole-named-datasource-group-duplicate-groups-kept-whole-a-minimum-per-class-for-a-test-split-synthetic-tests-DEC-175-rules-8-to-11-13.md) (fold maker), [TASK-437](../../backlog/tasks/task-437%20-%20Epic-9-segmentation-path-reads-public-images-and-masks-from-the-public-root-next-to-project-images-by-the-sample-tables-read-from-column-synthetic-tests-DEC-175-rule-14.md) (segmentation path reads
public images and masks), [TASK-438](../../backlog/tasks/task-438%20-%20Epic-9-unpack-the-stage-1-members-of-the-public-set-BUS-CoT-in-the-common-box-public-folder-keeping-10-GB-free-update-its-public-set-record-DEC-175-rule-14.md) (unpack BUS-CoT), TASK-439 (reference standards), [TASK-440](../../backlog/tasks/task-440%20-%20Epic-9-fold-1-file-run-the-fold-maker-on-the-epic-9-sample-table-with-BUS-BRA-as-the-test-split-and-BUSI_WHU-as-the-validation-split-counts-per-role-class-and-datasource-group-DEC-175-rules-9-10-13.md)
(fold 1 file).

## Open questions

1. For the metrics topic ([TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md), decide: epic 9 metrics): the interval rule per datasource group
   (cases, patients or images); whether the bar applies to a held-out datasource group at the
   50-per-class limit.
2. For the optimisation topic ([TASK-408](../../backlog/tasks/task-408%20-%20Decide-epic-9-optimisation-balancing-across-sources-of-different-size-loss-weights-of-outline-and-malignancy-augmentation-for-small-images-run-length-machine-seeds-number-of-leave-one-source-out-runs-DEC-168.md), decide: epic 9 optimisation): the number of folds and
   seeds; the paired run with the web and paper-figure datasources.
3. Unverified: the reference standard of UDIAT and of the clinical datasources inside BUS-CoT (the
   papers were not read in full); whether the 88 near pairs of group F are the same pictures.
4. Not counted yet: the left-out pool per datasource group and class; callipers and text outside
   BUSI.
