---
id: DEC-181
title: Epic 6 grading variability - the grading level shift is measured per cut-off, the reported grade follows the grading of the training projects, the groups graded by two passes become the reader variability test, Byra stays untouched
status: proposed
area: [labeling, training, datasets]
created: 2026-12-09
from: [DIS-103]
related: [DEC-161, DEC-060, DEC-173, DIS-093]
superseded_by:
---
# DEC-181: Epic 6 grading variability and the grading level shift

Proposed on 2026-12-09; not accepted. The three questions of Table 4 (the questions put to the user)
of [DIS-103](../discussions/DIS-103-epic6-grading-variability-level-shift.md) (epic 6 grading
variability discussion) decide rules 4, 5, 8 and 9 below; the text gives the analyst's
recommendation for each.

## Context

Rule 7 (seven topics) of [DEC-161](DEC-161-epic6-mission-hepatic-steatosis.md) (epic 6 mission,
hepatic steatosis) leaves to this topic how training, validation and test handle gradings that
differ, and rule 3 (labels) of the same decision keeps the grade rules of section 3 (steatosis
grades) of [DEC-060](DEC-060-first-presence-policies-of-261023.md) (first presence policies of
261023) only until this topic decides. The facts are in DIS-103: between labeling projects 35
(choice pass) and 36 (polygon pass) the same grade is given on 57.9% of 995 samples and project 36
grades higher by 0.41 grade; the shift is more than twice as large at the cut-offs "grade 1 against
2" and "grade 2 against 3" as at "grade 0 against 1"; a repeat inside project 7 agrees on 94.3% of 35
samples; 50 of 55 datasource groups are graded by one labeling project only; no sample links the
projects 7 and 14 with the projects 35 and 36; and the only samples graded by both 7 and 14 are 94
copies of Byra images, which rule 6 (public matches kept out) of DEC-161 keeps out of training.

## Decision

1. **Terms** (epic 6 terms). *Grading variability*: any difference between two gradings of the same
   sample. *Grading level shift*: the part with a direction, a labeling project placing a grade
   cut-off lower or higher than another; always given per cut-off. *Grading noise*: what is left when
   the level shift is taken out.
2. **The unit is the labeling project.** Labeler identity is not in the data. A statement about a
   level shift names two labeling projects and a cut-off, never "the readers" in general.
3. **How it is measured.** On samples graded by two labeling tasks, from the grade of each task (the
   chosen grade or the highest drawn grade, section 3 of DEC-060), with the samples whose gradings
   differ kept. Per pair of labeling projects: n samples and datasource groups; the confusion matrix;
   same grade and within one grade; quadratic weighted kappa; per cut-off the share positive of each
   project, the kappa, and the shift of the cut-point from an ordered probit with one latent severity
   per sample. Grading noise is given as the disagreement without direction (allocation
   disagreement) and as the agreement of repeats inside one project. One dataset record holds these
   numbers and is the source every report quotes.
4. **What the reported grade means.** The model gives one severity score, read at ordered cut-offs
   ("grade 1 or more", "grade 2 or more", "grade 3"). The cut-offs follow the grading of the labeling
   projects that give the training labels, projects 14 and 7: the *reference grading*. No grade of
   any project is remapped onto another project's scale. A result says "as graded by projects 14 and
   7", not "the steatosis grade". The form of the output head is the model task topic's
   ([TASK-383](../../backlog/tasks/task-383%20-%20Decide-epic-6-model-task-definition-ordered-grade-score-four-class-softmax-or-binary-heads-at-grade-1-and-grade-2-image-level-head-or-pixel-target-read-as-an-image-score-side-classes-DEC-161.md), the decision task on the epic 6 model task definition); this rule fixes only that
   results are read per cut-off.
5. **The datasource groups graded by projects 35 and 36 are evaluation data.** The four datasource
   groups whose grades come from projects 35 and 36 never enter training. They are the *reader
   variability test*: on the samples graded by both passes (995), the model against pass 35, the
   model against pass 36 and pass 35 against pass 36 are reported side by side, per cut-off and as
   quadratic weighted kappa. Which of the four groups serve validation and which the test split is
   the dataset preparation topic's ([TASK-384](../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md), the decision task on epic 6 dataset preparation and
   splitting).
6. **Gradings that differ are kept, each as its own reference.** In evaluation a sample with two
   gradings is scored against each grading; no consensus grade is built and no sample is dropped for
   a grade gap. Epic 6 therefore reads the grade of each labeling task and not the state
   `positive_grade_mismatch` of DEC-060 section 3, which stays as it is for other uses. In training,
   a sample graded twice inside the training projects takes both grades as a soft label.
7. **Measures that do not move with a level shift come first.** Every report gives, per cut-off and
   per labeling project of the test labels, the AUC of the severity score. Grade agreement
   (quadratic weighted kappa) is given next to the reader values of the dataset record of rule 3:
   0.624 (95% CI 0.589 to 0.658, n = 995) between the two passes and 0.849 (0.615 to 1.0, n = 35)
   for the repeat inside project 7. The bars are the metrics topic's ([TASK-385](../../backlog/tasks/task-385%20-%20Decide-epic-6-metrics-score-and-bar-per-cut-off-grade-agreement-weighted-kappa-model-against-readers-checkpoint-selection-intervals-over-groups-DEC-161.md), the decision task
   on epic 6 metrics). No statement compares grade levels across the two project families (7 and 14
   against 35 and 36) without the bridge set of rule 9.
8. **Byra stays untouched.** Rule 4 (Byra held out) of DEC-161 holds without exception: neither the
   biopsy labels nor the 261023 reader grades of Byra images enter training, a remap or the choice
   of the reference grading. The reference grading of rule 4 rests on which projects give the
   training labels, not on Table 3 (reader grades against the Byra class) of DIS-103. The reader
   grades of projects 7 and 14 on the Byra images are reported as a *reader line* next to the model:
   the same images, the same biopsy reference, AUC per patient and rank correlation with the fat
   value. The same holds for BEHSOF with the grades of project 7.
9. **A bridge set.** One reader grades a stratified sample of about 450 images, grade choice only and
   blind to the earlier grades: about 150 each from datasource groups graded by project 14, by
   project 7, and by projects 35 and 36, drawn from the validation and test side once the split
   exists. It gives the level shift between the two project families and one common reference on
   the test side. The reader and the date are the user's to name.

## Consequences

- Departs from rule 3 (labels) of DEC-161 as that rule foresaw: epic 6 no longer drops or marks
  samples for a grade gap (rule 6).
- About 585 samples per pass under strict_v1 (the strict presence policy) leave the training pool
  (rule 5), about 4% of the graded samples; the grade 2 and 3 positives among them are few (about
  65 under strict_v1) and are the ones the two passes disagree on most.
- The per-project cut-off model (each labeling project with its own cut-points on a shared score)
  is not the first design. It returns as an experiment only if a bridge set exists and the 35 and 36
  groups are needed in training.
- Follow-on tasks, created on acceptance: the dataset record and notebook of rule 3; the reader
  line of rule 8 as a small evaluation function with synthetic tests; the bridge set of rule 9 (a
  labeling project and its sample draw) after the split.
- For the dataset preparation topic (TASK-384): the count of grade 2 and 3 positives left for
  training after rule 6 (public matches kept out) of DEC-161 and rule 5 of this decision.
