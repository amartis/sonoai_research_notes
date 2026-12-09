---
id: DEC-181
title: Epic 6 grading variability - the grading level shift is measured per cut-off, results are read per cut-off and per labeling project, the groups graded by two passes become the reader variability test, a bridge set gives one common reference
status: proposed
area: [labeling, training, datasets]
created: 2026-12-09
from: [DIS-103]
related: [DEC-161, DEC-060, DEC-173, DIS-093]
superseded_by:
---
# DEC-181: Epic 6 grading variability and the grading level shift

Proposed on 2026-12-09; not accepted. The three questions of Table 5 (the questions put to the user)
of [DIS-103](../discussions/DIS-103-epic6-grading-variability-level-shift.md) (epic 6 grading
variability discussion) decide rules 4, 5, 8 and 9 below; the text gives the analyst's
recommendation for each, after a second opinion.

## Context

Rule 7 (seven topics) of [DEC-161](DEC-161-epic6-mission-hepatic-steatosis.md) (epic 6 mission,
hepatic steatosis) leaves to this topic how training, validation and test handle gradings that
differ, and rule 3 (labels) of the same decision keeps the grade rules of section 3 (steatosis
grades) of [DEC-060](DEC-060-first-presence-policies-of-261023.md) (first presence policies of
261023) only until this topic decides. The facts are in DIS-103. Between labeling projects 35
(choice pass) and 36 (polygon pass) the same grade is given on 57.9% of 995 samples; project 36 calls
"grade 2 or more" on 33.2% of them and project 35 on 10.8%. A repeat inside project 7 agrees on
94.3% of 35 samples. Once the copies of public sets are out, every datasource group is graded by one
labeling project or by the two passes together, so no sample links projects 7 and 14, which give the
training labels; the only such samples were 94 copies of Byra images, where project 14 calls "grade
1 or more" less often than project 7.

## Decision

1. **Terms** (epic 6 terms). *Grading variability*: any difference between two gradings of the same
   sample. *Grading level shift*: the part with a direction, a labeling project calling a grade
   cut-off more often than another on the same samples; always given per cut-off. *Grading noise*:
   what is left when the level shift is taken out.
2. **The unit is the labeling project.** Labeler identity is not in the data. A statement about a
   level shift names two labeling projects and a cut-off, never "the readers" in general.
3. **How it is measured.** On samples graded by two labeling tasks, from the grade of each task (the
   chosen grade or the highest drawn grade, section 3 of DEC-060), with the samples whose gradings
   differ kept. Per pair of labeling projects: n samples and datasource groups; the confusion matrix;
   same grade and within one grade; quadratic weighted kappa; per cut-off the share positive of each
   project and the kappa. Grading noise is given as the agreement of repeats inside one project (a
   lower bound) and as the disagreement without direction. Intervals are taken over datasource
   groups where there are enough of them; otherwise the numbers are called descriptive. One dataset
   record holds these numbers and is the source every report quotes.
4. **What the reported grade means.** The model gives one severity score, read at ordered cut-offs
   ("grade 1 or more", "grade 2 or more", "grade 3"). No grade of any project is remapped onto
   another project's scale, and projects 14 and 7 are not declared one scale: a result says "as
   graded in project N". Every result is given per cut-off and per labeling project of the test
   labels, never only pooled. The split therefore holds datasource groups of project 14 and of
   project 7 on the test side (the labeling project is a stratum of the split; the split itself is
   the dataset preparation topic's, [TASK-384](../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md), the decision task on epic 6 dataset preparation and
   splitting). The form of the output head is the model task topic's ([TASK-383](../../backlog/tasks/task-383%20-%20Decide-epic-6-model-task-definition-ordered-grade-score-four-class-softmax-or-binary-heads-at-grade-1-and-grade-2-image-level-head-or-pixel-target-read-as-an-image-score-side-classes-DEC-161.md), the decision task on
   the epic 6 model task definition).
5. **The datasource groups graded by the two passes are test data.** The four datasource groups
   whose grades come from projects 35 and 36 never enter training or validation. They are the
   *reader variability test*. On the 995 samples graded by both passes a report gives, side by
   side, the model against pass 35, the model against pass 36 and pass 35 against pass 36: the AUC
   per cut-off first, then the quadratic weighted kappa twice, with the model's own cut-offs and
   with cut-offs fitted to the pass on part of the four groups and scored on the rest. The second
   kappa separates the model's level from its errors; the first mixes them with an unseen domain,
   and is never read alone.
6. **Gradings that differ are kept, each as its own reference.** A sample with two gradings is
   scored against each grading; no consensus grade is built and no sample is dropped for a grade
   gap. Epic 6 therefore reads the grade of each labeling task and not the state
   `positive_grade_mismatch` of DEC-060 section 3, which stays as it is for other uses.
7. **Measures that do not move with a level shift come first.** Every report gives, per cut-off and
   per labeling project of the test labels, the AUC of the severity score. Grade agreement
   (quadratic weighted kappa) is given next to the reader values of the dataset record of rule 3
   (0.624 between the two passes on 995 flagged samples; 0.849 for the repeat inside project 7 on 35
   samples). The bars are the metrics topic's ([TASK-385](../../backlog/tasks/task-385%20-%20Decide-epic-6-metrics-score-and-bar-per-cut-off-grade-agreement-weighted-kappa-model-against-readers-checkpoint-selection-intervals-over-groups-DEC-161.md), the decision task on epic 6 metrics). No
   statement compares grade levels across labeling projects without the bridge set of rule 9.
8. **Byra copies: reported, never used to train.** Rule 4 (Byra held out) of DEC-161 holds. The
   261023 reader grades of Byra images are reported: the level shift between projects 7 and 14 on
   the 94 samples both graded, and a *reader line* next to the model on Byra (the same biopsy
   reference: AUC per patient and rank correlation with the fat value, per labeling project). They
   never change a training label, a cut-off or the choice of a model. The same holds for BEHSOF with
   the grades of project 7.
9. **A bridge set.** One reader grades about 600 images, grade choice only and blind to the earlier
   grades: drawn from the datasource groups of project 14, of project 7 and of the two passes, with
   equal numbers per existing grade where they exist (grades 2 and 3 drawn more often than their
   share, with weights kept), and about 50 images graded twice so that the bridge reader's own noise
   is known. It gives the level shift between all labeling projects per cut-off and one common
   reference for the test split. Bridge grades of training groups may later correct training labels
   only by a new decision. The reader and the date are the user's to name.

## Consequences

- Departs from rule 3 (labels) of DEC-161 as that rule foresaw: epic 6 no longer drops or marks
  samples for a grade gap (rule 6).
- 1,407 graded samples of the choice pass and 1,150 of the polygon pass, in four datasource groups,
  leave the training pool (rule 5): about 10% of the 13,474 graded samples that remain once the
  public copies are out. Training then has 9,207 graded samples of project 14 and 2,705 of project
  7, less their test and validation groups.
- Claim (a) of rule 1 (mission) of DEC-161, agreement with readers on datasource groups not seen in
  training, is read per labeling project.
- A model with cut-offs per labeling project on a shared score is not the first design. It returns
  as an experiment of the optimisation topic once the bridge set exists.
- Follow-on tasks, created on acceptance: the dataset record and notebook of rule 3; the reader
  variability test and the reader line as evaluation functions with synthetic tests (rules 5 and
  8); the bridge set of rule 9 (the sample draw, a labeling project, the reader's time).
- For the dataset preparation topic (TASK-384): the labeling project as a stratum; grade 3 has 71
  samples in project 7 (65% in one datasource group) and 10 in project 14.
