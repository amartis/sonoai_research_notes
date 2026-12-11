---
id: DEC-175
title: Epic 9 dataset preparation and splitting - datasource groups after the fingerprint match, clinical public sets admitted, leave one datasource group out with BUS-BRA first, validation on a whole datasource group, one sample table
status: accepted
area: [datasets, training]
created: 2026-12-04
from: [DIS-101]
related: [DEC-168, DEC-171, DEC-172, DEC-173, DEC-108, DEC-153, DEC-063, DEC-053, DIS-096]
superseded_by:
---
# DEC-175: Epic 9 dataset preparation and splitting

**Status: accepted** by the user on 2026-12-04 (consult session), with every recommendation of
DIS-101. Drafted by a research assistant session (`/assist`, theory mode) on 2026-12-04 for
[TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md)
(decide: epic 9 dataset preparation and splitting). Lines marked "Assumption" are the session's.
Rules 3 and 4 carry the counts of
[TASK-431](../datasets/public/breast_e9_buscot_datasources.md) (epic 9 count per datasource inside
BUS-CoT), which came after DIS-101 was written and change no recommendation.

**Changed on 2026-12-10** by [DEC-198](DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; accepted):
rule 10 (validation is one whole datasource group) gets a second validation split, the public set BUS-UCLM,
for normal against abnormal.

## Context

[DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast ultrasound
diagnosis) lets epic 9 train on dataset version 261023 and on admitted public sets (its rule 3),
asks for a fingerprint match before any split (rule 4) and makes the datasource group the test unit
(rule 6). The match is done: of the 8 datasource groups of the breast part of 261023, two are exact
copies of the public set BUSI, one of the UDIAT datasource inside the public set BUS-CoT, and one is
near to the TUHD datasource inside BUS-CoT; the public sets BUS-BRA, BUSI_WHU and BrEaST match no
sample of 261023. Options, facts and counts are in
[DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (epic 9
proposals: dataset preparation and splitting, benchmark); the letters A to L and S below are the
datasource groups of its Table 1.

## Decision

**Datasource groups**

1. **Joining.** Datasources that share an image by an exact match are one datasource group, and the
   public copy is dropped: the sample of 261023 stays, with the labeler's labels. Datasources linked
   by near matches are one datasource group for splitting and drop nothing.
2. **The groups** are those of Table 1 of DIS-101: the two copies of BUSI in 261023 are one
   datasource group, the BUSI family (B); the copy of UDIAT is its own (G); the datasource group of
   261023 with near matches and the TUHD datasource inside BUS-CoT are one (F); every other
   datasource group of 261023 (A, C, D, E), BUS-BRA (H), BUSI_WHU (I) and each remaining datasource
   inside BUS-CoT stand alone.

**Admitted data**

3. **Admitted for training in stage 1:** the breast samples of 261023; BUS-BRA; BUSI_WHU; the
   clinical datasources TFUSL and TUHD inside BUS-CoT, with the images that have a lesion mask and a
   class benign or malignant (TASK-431 count: TFUSL 2,397 images, 1,016 benign / 1,381 malignant;
   TUHD 677, 325 / 352). All are CC BY 4.0. The two small clinical datasources inside BUS-CoT give
   no usable image (Birads-ultrasound has no lesion mask, STU-Hospital no class) and are not used.
   The public copy of BUSI adds no image and is not a training datasource.
4. **Not in the first runs:** the web and paper-figure datasources inside BUS-CoT (5,121 images, of
   which 2,131 have a lesion mask and a class: Web data 2,113, ROCO 18).
   One later paired run, with and without them, is a question of the optimisation topic.
5. **Left out, besides the pool of rule 6 of [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md)** (the 172 samples of 261023 that are unknown
   for both outputs), and counted apart: a sample whose class by the path differs from the class of
   its matched public image; the BUSI images that the public audit list marks as armpit, as in two
   class folders, or with a biopsy needle; frames that a datasource marks as Doppler, elastography or
   not breast; the 28 BUS-CoT images near to images of BrEaST. Images with callipers, text or
   pictograms stay in and carry a flag where a datasource marks them.
6. **Duplicates.** One image per duplicate group in training, a duplicate group never in two splits
   (rule 7 of [DEC-172](DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) for BUSI); the same for images that share a pixel hash inside BUS-CoT.
7. **Normal images.** The 147 "no breast disease" samples with no contradicting source class train
   as background whenever their datasource group trains.

**Splits**

8. **Leave one datasource group out.** A datasource group is a test split once if it has at least
   50 benign and 50 malignant images after everything left out (Assumption: the number). Candidates:
   B, D, E, F, G, H, I, J (J is TFUSL; F counts TUHD's 677 usable images). The other datasource
   groups only train.
9. **BUS-BRA is the first fold.** The other folds follow after its result; the number of folds and
   seeds is set by the optimisation topic.
10. **Validation is one whole datasource group:** BUSI_WHU; in the fold that tests BUSI_WHU,
    BUS-BRA. The checkpoint and every threshold are chosen there, never on a test split.
11. **Scoring in the BUSI family** uses one image per duplicate group. Its lines carry the notes "no
    patient id" and "reference not stated".

**Tables and the pool**

12. **The epic 9 sample table** is one new table in `derived/` of `261023_plain`, never changed
    after writing ([DEC-053](DEC-053-table-naming-and-preservation.md), tables are not changed once
    written): one row per breast sample of 261023 and per admitted public image, with where the
    image is read from, datasource, epic 9 datasource group, patient or case id where one exists,
    source class and where it was read, reference type tag (rule 4 of DEC-173), label state,
    left-out reason, duplicate group, marks and original image size. The sealed external test set is
    not in it. The source class of 261023 is read from the path and checked against the matched
    public class. Writing the table needs the user's ok on the table list of its task.
13. **Fold files** are new small tables next to it: image, fold, role.
14. **One training run reads project images through the dataset reader and public images from the
    public root** ([DEC-063](DEC-063-public-non-patient-datasets-root.md): public sets may be on the
    GPU box). BUS-CoT is unpacked in the public folder first (approved by the user on 2026-12-03).
15. **One input size for every image**, set by the model topic; small images are scaled up.

## Consequences

- Follow-on tasks, created with the acceptance on 2026-12-04: [TASK-435](../../backlog/tasks/task-435%20-%20Epic-9-sample-table-one-row-per-breast-sample-of-261023-and-per-admitted-public-image-with-datasource-group-source-class-reference-type-label-state-left-out-reason-duplicate-group-and-marks-dataset-record-DEC-175-rule-12.md) (epic 9 sample table, data);
  [TASK-436](../../backlog/tasks/task-436%20-%20Epic-9-fold-maker-leave-one-datasource-group-out-validation-on-a-whole-named-datasource-group-duplicate-groups-kept-whole-a-minimum-per-class-for-a-test-split-synthetic-tests-DEC-175-rules-8-to-11-13.md) (fold maker, method: the split code has no leave-one-group-out loop); [TASK-437](../../backlog/tasks/task-437%20-%20Epic-9-segmentation-path-reads-public-images-and-masks-from-the-public-root-next-to-project-images-by-the-sample-tables-read-from-column-synthetic-tests-DEC-175-rule-14.md) (the
  segmentation path reads public images and masks, method); [TASK-438](../../backlog/tasks/task-438%20-%20Epic-9-unpack-the-stage-1-members-of-the-public-set-BUS-CoT-in-the-common-box-public-folder-keeping-10-GB-free-update-its-public-set-record-DEC-175-rule-14.md) (unpack the stage 1 members of
  BUS-CoT, infra); [TASK-440](../../backlog/tasks/task-440%20-%20Epic-9-fold-1-file-run-the-fold-maker-on-the-epic-9-sample-table-with-BUS-BRA-as-the-test-split-and-BUSI_WHU-as-the-validation-split-counts-per-role-class-and-datasource-group-DEC-175-rules-9-10-13.md) (fold 1 file, data, after TASK-435 and TASK-436); [TASK-439](../../backlog/tasks/task-439%20-%20Epic-9-reference-standard-of-UDIAT-and-of-the-TFUSL-and-TUHD-datasources-inside-BUS-CoT-from-their-papers-with-DOI-and-quoted-sentence-record-DIS-101-open-question-3-DEC-173-rule-4.md) (reference
  standard of UDIAT, TFUSL and TUHD from their papers, data).
- Up to 8 training runs per seed for the full design; one for the first result.
- BUSI_WHU never trains: it is the validation split in 7 folds and the test split in one.
- For the metrics topic: intervals resample cases or patients where a datasource has them and images
  elsewhere; whether the bar applies at the 50-per-class limit.
- Not counted yet: the left-out pool per datasource group and class, and callipers or text outside
  BUSI. The sample table task gives the first; the second stays open.
