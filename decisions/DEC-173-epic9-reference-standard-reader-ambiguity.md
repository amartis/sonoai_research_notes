---
id: DEC-173
title: Epic 9 reference standard and reader ambiguity - the source class is the only reference of the malignancy score, results carry a reference type tag, the 28 skipped tasks are unknown, BI-RADS and an uncertain band are reporting tools
status: accepted
area: [labeling, training]
created: 2026-12-04
from: [DIS-099]
related: [DEC-168, DEC-171, DEC-172, DEC-066, DIS-096, DIS-098]
superseded_by:
---
# DEC-173: Epic 9 reference standard and reader ambiguity

**Status: accepted** by the user on 2026-12-04: "ok" to the three questions of DIS-099 (the epic 9
proposals on the reference standard: reference type, the 28 skipped tasks, BI-RADS and an uncertain
band), and yes to the check line of its suggestion (rule 10). Drafted by a research assistant session (`/assist`, theory mode) on
2026-12-04 for
[TASK-410](../../backlog/tasks/task-410%20-%20Decide-epic-9-reference-standard-and-reader-ambiguity-what-each-label-layer-is-worth-samples-where-source-and-labelers-disagree-BI-RADS-as-an-ordered-side-target-candidate-sets-an-uncertain-band-DEC-168.md)
(decide: epic 9 reference standard and reader ambiguity). Lines marked
"Assumption" are the session's.

## Context

[DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast ultrasound
diagnosis) keeps three label layers apart (its rule 2: the labels of dataset version 261023, the
source class, the BI-RADS category) and gives this topic its own session (its rule 8). Two accepted
records narrow it: [DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 model
task definition: one per-pixel softmax, no image-level output, no lesion type and no BI-RADS output
in stage 1) and [DEC-172](DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md)
(epic 9: no questions to the labeler; the 142 samples where the source class and the labeler
disagree and the 2 samples with contradicting answers are unknown). Options, facts and counts are
in [DIS-099](../discussions/DIS-099-epic9-reference-standard-reader-ambiguity-proposals.md) (epic 9
proposals: reference standard and reader ambiguity). The facts that shape this decision:

- The labels of 261023 come from one labeler from outside breast imaging, who gave outlines and no
  class benign or malignant.
- The reference standard behind a class is stated as biopsy for the public set BUS-BRA, as biopsy or
  follow-up for the public set BrEaST (the sealed external test set), as a pathology field for the
  public set BUS-CoT, and is not stated for the 1,316 class samples of 261023 and for the public
  sets BUSI and BUSI_WHU (Table 1 of DIS-099).
- A human reader's BI-RADS category reaches AUC 0.889 (95% CI 0.871 to 0.907) against biopsy on
  BUS-BRA (n = 1,875 images); 37.0% of the images are in category 4, where 59.6% are malignant.
  Human readers agree moderately on the category (kappa 0.28 to 0.61 in four studies) and do not
  reproduce 4A to 4C.

## Decision

**What each label layer is the reference for**

1. **Outline.** On 261023 the reference is the labeler's outline; on a public set it is the set's
   own mask. An outline result on 261023 is reported as "against one reader from outside breast
   imaging".
2. **Malignancy score.** The source class is the only reference. The labeler's answers and a
   BI-RADS category never make or change a class benign or malignant.
3. **BI-RADS category.** It is a human reader's opinion: the human-reader line (rule 10 of DEC-172,
   the paired comparison with a set's own human reader) and a way to cut results (rule 7 below).
   It is never a reference standard and never a training label of the malignancy score.

**Reference type**

4. **Every result line carries a reference type tag**: biopsy; biopsy or follow-up; pathology field
   of the public set; not stated. The tag is a property of the datasource. A datasource group of
   261023 that the fingerprint match ([TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), epic 9 fingerprint match of the breast images) shows
   to be a copy of a public set takes that set's tag.
5. **The bar of rule 7 of DEC-168 stays on every held-out datasource group.** The sentence "meets
   the bar against a tissue reference" is written only from lines tagged biopsy, biopsy or follow-up,
   or pathology field, and a report names those lines. On BrEaST the final test reports biopsy and
   follow-up apart if the set's clinical sheet tells them apart; the sheet is not read before the
   final test.

**Unclear samples**

6. **The 28 skipped tasks are unknown for both outputs**, as the disagreements of rule 2 of
   DEC-172: not trained, not scored, counted apart in every report. The left-out pool of 261023 is
   then 172 samples (142 disagreements, 2 contradicting answers, 28 skips; 5.8% of 2,958). This
   answers rule 3 of DEC-172 and the last bullet of rule 3 of DEC-171.

**BI-RADS, candidate sets and an uncertain band**

7. **No BI-RADS target in stage 1.** The category cuts the results where a set holds it: the
   malignancy AUC of the model inside the human reader's category 4, and sensitivity and specificity
   of model and reader side by side at "category 4 or higher". Only the steps 2 to 3, 4 and 5 are
   used; 4A to 4C never. An ordered side target is a question for a second stage, with its own DEC.
8. **No candidate set beyond rule 3 of DEC-171** (a tumor outline with no source class is {benign
   lesion, malignant lesion}). Pairs of lesion types that B-mode cannot separate return with the DEC
   that opens lesion types (rule 8 of DEC-171).
9. **No "uncertain" output of the model; reports read the malignancy score in three zones.** A low
   and a high threshold, both fixed on validation data and never on a test split, cut the score into
   low, uncertain and high. A report gives per held-out datasource group the share of images in the
   uncertain zone, the malignant share in the low zone and the benign share in the high zone, next
   to the human reader's values where a set holds the reader's category. The metrics topic sets the
   two thresholds.

**The left-out samples**

10. **A check line on the left-out samples.** Every report that gives the malignancy AUC on a
    held-out datasource group of 261023 gives one more line: the AUC of the malignancy score on the
    left-out samples of that datasource group that have a source class benign or malignant (162
    over the five datasource groups: 134 disagreements and 28 skips), against the source class,
    with its 95% interval, the count per class, and the warning that some of these images may show
    no lesion. The line has no bar and enters neither the main score nor the choice of a checkpoint
    or a threshold. Where a datasource group has too few left-out samples for an interval, the
    line gives the counts and no AUC (Assumption: the metrics topic sets the minimum). This is the
    later use for which rule 2 of DEC-172 (a disagreement is unknown) asks a new DEC; the samples
    stay untrained and out of the main score.

## Consequences

- The reference type tag becomes a column of the source class table of 261023 and of each public
  set's image list; that table is a task of the dataset preparation topic ([TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md), decide: epic 9
  dataset preparation and splitting).
- For the metrics topic ([TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md), decide: epic 9 metrics): the two thresholds of rule 9; the cuts
  of rule 7 as report lines; whether an outline result on 261023 counts toward an outline level.
- One follow-on data task, created with the acceptance and run after TASK-402 (fingerprint match):
  the overlap of the labeler's tumor outline with the masks of the public set BUSI on the images of
  the datasource group of 261023 that copies BUSI (about 480 samples, if the match confirms the
  copy). It measures what the outlines of 261023 are worth, which DEC-172 states only as a limit. It is [TASK-432](../../backlog/tasks/task-432%20-%20Epic-9-outline-agreement-the-labelers-tumor-outline-of-261023-against-the-masks-of-the-public-set-BUSI-on-the-copied-images-overlap-per-image-by-class-and-lesion-size-dataset-record-DEC-173-rule-1.md) (epic 9 outline agreement). Added on 2026-12-04, after the fingerprint match was merged: two datasource groups of 261023 are exact copies of BUSI (779 samples together), so about 530 samples have both outlines; a third datasource group is an exact copy of the UDIAT datasource inside the public set BUS-CoT (159 samples).
- 16.6% of the malignant and 9.8% of the benign class samples of 261023 are in the left-out pool
  (fact H7 of DIS-099, the epic 9 proposals on the reference standard), so the malignancy test on
  261023 may be easier than the datasource groups are. Rule 10 makes this visible in every report.
  Its line is a note for the metrics topic, which builds the report.
- No new training code and no new labels follow from this decision; rule 10 adds one line to the
  evaluation report.
