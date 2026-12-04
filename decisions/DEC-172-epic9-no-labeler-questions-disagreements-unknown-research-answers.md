---
id: DEC-172
title: Epic 9 - no questions to the labeler, samples where the label layers disagree are unknown, and the answers to the seven research questions of the first data tasks
status: accepted
area: [labeling, datasets, training]
created: 2026-12-03
from: [DIS-098]
related: [DEC-168, DEC-171, DEC-173, DIS-096]
superseded_by:
---
# DEC-172: Epic 9 - no questions to the labeler, disagreements are unknown, answers to the seven research questions

**Status: accepted** by the user on 2026-12-03, as answers to Proposal 1 and Proposal 3 of
[DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md)
(epic 9 proposals: questions for the labelers, task definition, research questions). Written by a
research assistant session (`/assist`, theory mode). Lines marked "Assumption" are the session's.

## Context

[DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast ultrasound
diagnosis) keeps three label layers apart (its rule 2): the labels of dataset version 261023, the
source class (the class the datasource states) and the BI-RADS category. On 261023 the first two
disagree on 142 of 2,958 breast samples: 134 samples have a source class benign or malignant and
the answer "no breast disease", 8 have the source class normal and a tumor outline. 2 more samples
carry a tumor outline together with "no breast disease", and 28 tasks were skipped (Tables 1 and 2
of DIS-098). DIS-098 proposed a sheet of nine questions for the labeler and a blind second reading
of the disagreeing samples; the user chose the option without them. DIS-098 also gave a
recommendation for each of the seven research questions that the first epic 9 data tasks raised;
the user accepted all seven.

Facts the user gave on 2026-12-03: the breast labels of 261023 come from **one labeler**, whose
main field is abdominal ultrasound, with long experience. The date of the labeling is not recorded
and no decision here depends on it.

## Decision

**The labeler ([TASK-403](../../backlog/tasks/task-403%20-%20Decide-epic-9-questions-for-the-labelers-of-the-breast-labeling-project-what-tumor-covered-cysts-whether-the-source-class-was-visible-the-samples-where-source-and-labelers-disagree-DEC-168.md), decide: questions for the labelers)**

1. **No questions and no second reading.** The sheet of nine questions of DIS-098 is not sent, and
   the disagreeing samples are not read again.
2. **A disagreement is unknown.** The 142 samples where the source class and the labeler disagree,
   and the 2 samples with a tumor outline together with "no breast disease", are unknown for both
   outputs (outline and malignancy score): not trained, not scored, and counted apart in every
   report. This is fixed here and no longer waits for the reference standard and reader ambiguity
   topic. A later use of these samples needs a new DEC. (Added 2026-12-04: rule 10 of [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md), epic 9
   reference standard and reader ambiguity, is such a use: one check line in the reports, outside
   the main score.)
3. **The 28 skipped tasks** stay out of training and of every score until the reference standard
   and reader ambiguity topic decides on them (they have a source class and no answer of the
   labeler; Assumption: the user's choice names the disagreements, not the skips). (Added
   2026-12-04: decided by rule 6 of DEC-173, the skipped tasks are unknown for both outputs.)

**Dataset preparation ([TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md), decide: dataset preparation and splitting)**

4. **BUS-CoT copies (research question 1).** The 2,818 images of the public set BUS-CoT that are
   copies of the public sets BUS-BRA, BUSI and UDIAT are dropped, and each remaining datasource
   inside BUS-CoT is its own datasource. BUS-CoT is not kept whole: by rule 4 of DEC-168
   (datasources that share an image form one datasource group) it would join BUS-BRA, BUSI, UDIAT
   and one datasource group of 261023 into one datasource group, and BUS-BRA could never be held
   out alone. The datasources inside BUS-CoT that are made of web and paper figures (5,121 images)
   are training-only at most.
5. **BUS-BRA validation (research question 2).** Validation is made by case, never by the shipped
   image-level validation flags. In epic 9's own runs BUS-BRA is one datasource group, wholly in or
   wholly out; its shipped test folds serve only the comparison with published numbers.
6. **BUS-CoT counts that do not reconcile (research question 5)** are not a blocker for stage 1,
   which uses the masks and the benign or malignant field, not the lesion count or the type names.
   Counted is what is used: images with a mask and a class, after dropping the copies and the
   frames that are not B-mode.
7. **BUSI duplicates, preparation side (research question 4).** The unit is the duplicate group of
   BUSI's public audit list (153 groups, 346 images, 193 beyond the first of each): a group is
   never in two splits, and one image per group is in training.

**Benchmark and metrics ([TASK-409](../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md), decide: benchmark; [TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md), decide: metrics)**

8. **BUSI duplicates, report side (research question 4).** Reports give 153 groups, 346 images and
   193 removable images as this project's own count; "155 (19%)" is quoted only as published and
   not reproduced. The analysis of what the copies do to a random split runs once the stage 1
   pipeline exists.
9. **BrEaST, the sealed external test set (research question 6).** Its 4 normal images are out of
   the malignancy test. The score is per image (one image per patient; the class is per case).
   With 98 malignant images the 95% interval of an AUC near 0.85 is about plus or minus 0.05
   (formula estimate, G9 of DIS-098), so the criterion on BrEaST has the form "AUC at least the
   bar, and the lower end of the 95% interval at least the bar minus 0.05". The metrics topic sets
   the bar itself.
10. **The bar and the human reader (research question 7).** The bar stays a fixed number on every
    held-out datasource group. Where a set holds its own reader's BI-RADS category, the paired
    comparison of the model with that reader is a second, reported line and not a pass rule, and
    the specificity at the reader's sensitivity (93.2% on BUS-BRA) is reported next to the 0.95
    sensitivity point.

Research question 3 (the 2 samples with a tumor outline and "no breast disease") is rule 2.

## Consequences

- TASK-403 (decide: questions for the labelers) is answered with no labeler contact. What "tumor"
  and "no breast disease" meant to the labeler stays unknown: whether a simple cyst or a typical
  fibroadenoma was outlined, whether the file or folder name with the class was visible, where an
  outline runs. Every outline result on 261023 states this limit, and that the outlines are one
  reader's, from outside breast imaging. Reader repeatability cannot be measured on 261023.
- 144 samples (4.9% of 2,958) are out of training and scoring by rule 2, and 28 more by rule 3.
  The loss is uneven: 97 of the 142 disagreements lie in the one datasource group of 261023 that
  copies BUSI, and the 134 disagreements with a source class benign or malignant are 73 benign and
  61 malignant.
- The reference standard and reader ambiguity topic ([TASK-410](../../backlog/tasks/task-410%20-%20Decide-epic-9-reference-standard-and-reader-ambiguity-what-each-label-layer-is-worth-samples-where-source-and-labelers-disagree-BI-RADS-as-an-ordered-side-target-candidate-sets-an-uncertain-band-DEC-168.md))
  no longer decides on the disagreements. It keeps: what each label layer is worth given one
  labeler from another field, the 28 skips, BI-RADS as a side target, an uncertain band.
- Rules 4 to 10 are inputs that the DECs of the dataset preparation, metrics and benchmark topics
  take over; those topic sessions do not reopen them without the user.
- Rule 3 of [DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 model task
  definition, training target per label state) is worded to match rules 2 and 3 here.
