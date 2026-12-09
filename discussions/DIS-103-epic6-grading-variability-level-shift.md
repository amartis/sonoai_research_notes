---
id: DIS-103
title: Epic 6 grading variability - the grading level shift between labeling projects, what is left after it, and how training and testing handle both
status: open
created: 2026-12-09
outcomes: []
related: [DEC-161, DEC-060, DEC-173, DEC-177, DIS-093]
---
# DIS-103: Epic 6 grading variability and the grading level shift

## Question

Point B of epic 6 (hepatic steatosis), the topic of [TASK-389](../../backlog/tasks/task-389%20-%20Decide-epic-6-grading-variability-its-name-how-to-measure-it-within-and-between-labeling-projects-agreement-with-Byra-the-training-style-for-gradings-that-differ-DEC-161.md) (the decision task on epic 6 grading
variability) under rule 7 (seven topics) of [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md)
(epic 6 mission). A steatosis grade (0 to 3) in dataset 261023 is a reader's judgement. Two gradings
of one sample differ, and one labeling project grades higher than another. The user asked on
2026-12-09 how the consistent shift and the grading variability should be handled. Three things are
to settle: what the two effects are and how large; what the grade score of the model then means; how
training, validation and testing treat gradings that differ.

Proposed epic terms (for the epic 6 terms file, not yet written):

- **Grading variability**: any difference between two gradings of the same sample. The umbrella.
- **Grading level shift**: the part of it that has a direction, a labeling project placing a grade
  cut-off lower or higher than another project. It is given per cut-off (grade 0 against 1, 1 against
  2, 2 against 3), because it is not one constant. The user's "consistent shift".
- **Grading noise**: what is left when the level shift is taken out.

## Facts checked

All numbers are aggregates computed on 2026-12-09 on `261023_plain` (plain style for local research),
in memory, by a read-only analysis agent of the /assist session. The script is not in the repo yet;
a board task turns it into a notebook and a dataset record (see "Open questions"). Tables read: the
taskcrops table, the sample-label index v2 table, the two presence tables on index v2, the public
image match table of [TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) (epic 6 fingerprint match of the public fatty liver sets), and the
class, fat value and patient fields of the Byra public set. No image was opened.

"Raw grade" below is the grade of one labeling task by the grade rule of section 3 (steatosis grades)
of [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) (first presence policies of
261023): the chosen grade or the highest drawn grade. Raw grades keep the samples that the presence
policies drop or mark when two gradings differ.

| Pair of labeling projects | Samples (datasource groups) | Same grade | Within one grade | Mean difference in grades (95% CI over samples) | Quadratic weighted kappa (95% CI) |
|---|---|---|---|---|---|
| 35 (choice pass) and 36 (polygon pass) | 995 (4) | 57.9% | 96.9% | 36 higher by 0.41 (0.37 to 0.44) | 0.624 (0.589 to 0.658) |
| 7 and 14 | 94 (1) | 81.2% | 100% | 14 lower by 0.10 (0.02 to 0.19) | 0.602 (0.439 to 0.755) |
| 7 graded twice | 35 (5) | 94.3% | 100% | 0.06 (0.00 to 0.14) | 0.849 (0.615 to 1.0) |

Table 1. Two gradings of the same sample, per pair of labeling projects, raw grades. These are all the
pairs that exist: no sample links project 7 or 14 with project 35 or 36. The 94 samples of the pair 7
and 14 are all copies of Byra images. In the pair 35 and 36, project 36 is higher on 396 samples and
lower on 23; all 31 gaps of two or more grades go the same way. Both tests of equal grade use
(Stuart-Maxwell) and of symmetry (Bowker) reject for the first two pairs (p below 0.01) and not for
the repeat.

| Grade cut-off | Shift of project 36 against project 35 (95% CI over samples) | Kappa of the two projects at this cut-off (95% CI) | Share positive, project 35 / 36 |
|---|---|---|---|
| grade 0 against 1 | -0.35 (-0.42 to -0.28) | 0.653 (0.600 to 0.698) | 63.8% / 75.9% |
| grade 1 against 2 | -0.80 (-0.91 to -0.71) | 0.342 (0.286 to 0.397) | 10.8% / 33.2% |
| grade 2 against 3 | -0.81 (-1.07 to -0.62) | not computed | not computed |

Table 2. The grading level shift per cut-off between projects 35 and 36 (n = 995 samples), from an
ordered probit with one latent severity per sample and cut-points per project (assumption: equal
latent variance in both projects; latent correlation 0.86). The unit is one standard deviation of
the latent severity; a negative value means project 36 places the cut-off lower and so grades higher.
The shift is not one constant: it is more than twice as large at the upper cut-offs. For the pair 7
and 14 (n = 96 task pairs, weak) the shift at grade 0 against 1 is +0.40 (+0.21 to +0.64, project 14
places the cut-off higher) and at grade 1 against 2 it is -0.11 (-0.78 to +0.45).

Further facts:

1. **Level against noise.** In the pair 35 and 36 the disagreement of 42.1% splits into 22.4% level
   difference (quantity disagreement) and 19.7% without direction (allocation disagreement). The best
   monotone remap of project 36's grades onto project 35's (0 to 0, 1 to 1, 2 to 1, 3 to 2) lifts
   "same grade" from 57.9% to 75.7%. The repeat inside project 7 agrees in 94.3% (n = 35, weak).
2. **Same sign in every datasource group.** The shift of project 36 against 35 is +0.13 to +0.84 grade
   in the four datasource groups (n = 61 to 507 per group) and follows the grade mix of the group.
3. **Not an artefact of the highest drawn grade.** Project 36 never draws two grades in one task;
   restricting to tasks with one grade on both sides keeps all 995 pairs.
4. **Who grades what.** Under strict_v1 (the strict presence policy): project 14 grades 9,129 samples
   in 41 datasource groups (mean grade 0.60), project 7 grades 3,359 samples in 11 groups (mean 1.24),
   projects 35 and 36 about 585 each in 4 groups. 50 of the 55 datasource groups get their grades from
   one project only. So for most of the data a project's level cannot be told apart from the disease
   mix of its datasources.
5. **strict_v1 hides the shift.** It marks the 407 samples with a gap of one grade as
   `positive_grade_mismatch` and ignores the 31 with a gap of two or more
   ([steatosis count record](../datasets/261023/steatosis_e6_counts.md), [TASK-379](../../backlog/tasks/task-379%20-%20Epic-6-steatosis-grade-count-on-261023-index-v2-grades-0-to-3-per-policy-datasource-group-and-labeling-project-grade-gaps-between-gradings-co-labels-with-other-diffuse-diseases-dataset-record-DEC-161.md)), so the grades it
   keeps agree by construction.
6. **Routing.** Project 36 saw only regions where project 35 chose a liver disease
   ([labeling QA measures](../datasets/261023/labeling_qa_measures.md), section 4). Whether its
   labelers saw project 35's answer is not recorded. Labeler identity is not in the data: the
   labeling project is the unit.
7. **Public sets inside 261023.** All 550 Byra images and 1,580 of 1,669 BEHSOF images are exact
   copies of 261023 images ([public match record](../datasets/261023/public_match_e6.md), TASK-380).
   Byra images were graded by project 7 (542 samples, 55 patients) and project 14 (95 samples, 55
   patients); BEHSOF by project 7 only (1,471 samples). Rule 6 (public matches kept out) of DEC-161
   keeps these samples out of training and validation: about 2,010 of project 7's 3,359 graded samples.

| Reader grades against the Byra class | Project 7 | Project 14 |
|---|---|---|
| "Grade 1 or more" against class 1: sensitivity / specificity | 97.9% / 43.1% | 93.8% / 70.0% |
| AUC of the grade per patient (mean grade of the patient's samples) | 0.832 | 0.913 |
| Spearman of the patient's mean grade and fat value (95% CI over patients) | 0.702 (0.541 to 0.815) | 0.767 (0.641 to 0.871) |
| Share graded 2 or more at fat value 61 to 85 | 0.23 (n = 100 samples) | 0.19 (n = 16 samples) |

Table 3. Reader grades of 261023 against the biopsy-based class and fat value of the Byra public set
(55 patients, 17 of class 0; class 1 is a fat value of 5 or more in the file; the abstract of the Byra
paper, DOI 10.1007/s11548-018-1843-2, says "more than 5% of hepatocytes with steatosis"; the unit of
the fat value is unverified, [TASK-381](../../backlog/tasks/task-381%20-%20Epic-6-first-Byra-plot-fat-value-per-patient-against-the-class-0-1-and-what-the-class-and-the-fat-value-mean-from-the-Byra-paper-DEC-161.md), the first Byra plot). Both projects call "grade 1 or more" below
the biopsy cut-off, project 7 more often; grade 2 or more is rare even at the highest fat values.
Caveats: 17 class 0 patients; project 14 graded about 2 samples per patient, project 7 about 10.
On BEHSOF (clinical label, no patient field) "grade 1 or more" by project 7 has sensitivity 97.2% and
specificity 19.4% for NAFLD (n = 108 non-NAFLD samples).

Literature: see "Literature" below (added when the lookup returned).

## Options considered

The analyst's reading of the facts: the two effects are different in kind. Grading noise inside a
project is small. The grading level shift is large, sits at the cut-offs and belongs to the labeling
project (or to the way a pass asks its question). An order of images by severity is shared between
projects (latent correlation 0.86) even where the cut-offs are not. So the handling keeps the order
and names one convention for the cut-offs, instead of treating all grades as one scale.

| # | Question | Analyst's recommendation | Best alternative and when it would win |
|---|---|---|---|
| 1 | What the reported grade means, and where the samples graded by two projects go | The model learns one severity score, read at ordered cut-offs. The cut-offs follow the grading of projects 14 and 7, which give the training labels (about 95% of the graded samples). No label is remapped. The four datasource groups of projects 35 and 36 go to the evaluation side as the reader variability test: the model against each pass, next to pass against pass, on the same 995 samples | Per-project cut-offs inside the model (each project keeps its own cut-points on a shared score, one project is the reference at test time), with the 35 and 36 groups in training: wins if their samples are needed in training, or if a bridge between the project families exists (question 2) |
| 2 | A bridge set | One reader grades a stratified sample of a few hundred images (grade choice only, blind to the earlier grades), spread over the projects 7, 14 and 35 or 36. It is the only way to compare the level of the two project families and to give the test one common reference | No bridge set: wins if no reader has the time. Then no statement compares grades across project families, and results are given per labeling project of the test labels |
| 3 | Byra's reader grades | Rule 4 (Byra held out) of DEC-161 stays strict: neither the biopsy labels nor the reader grades of Byra images enter training, label remapping or the choice of a reference. The reader grades become a "reader line" next to the model on Byra (the same images, the same biopsy reference) | Use the 94 Byra samples graded by both project 7 and project 14 to estimate their shift: wins if question 2 is refused and the shift between 7 and 14 must be corrected. Then Byra is no longer untouched and the report says so |

Table 4. The three questions put to the user on 2026-12-09, each with the analyst's recommendation.

Methods looked up (abstracts read by a literature agent on 2026-12-09; details unverified beyond the
abstract): rater confusion models (Dawid and Skene 1979, DOI 10.2307/2346806; Tanno et al. 2019,
arXiv 1902.03680), a per-annotator layer (Rodrigues and Pereira 2018, arXiv 1709.01779), individual
labeler heads (Guan et al. 2018, arXiv 1703.08774), ordinal outputs (CORAL, arXiv 1901.07884; CORN,
arXiv 2111.08851) and adjudicated reference standards (Krause et al. 2018, arXiv 1710.01711). All
rater models need the labeler group as an input, and none can separate a group's shift from its
data source without samples graded by both. That is why question 1 does not put a rater model first.

## Literature

(To be added.)

## Conclusion

Open. The user's answers and the DEC follow.

## Open questions

- A board task that turns the analysis into a notebook and a dataset record (grading variability
  measures of 261023), so that the numbers above have a committed source.
- For the dataset preparation topic ([TASK-384](../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md), the decision task on epic 6 dataset preparation and
  splitting): rule 6 (public matches kept out) of DEC-161 removes about 2,010 of project 7's graded
  samples, among them several hundred of its grade 2 positives; the count of grade 2 and 3 positives
  left for training is not known yet.
- For the metrics topic ([TASK-385](../../backlog/tasks/task-385%20-%20Decide-epic-6-metrics-score-and-bar-per-cut-off-grade-agreement-weighted-kappa-model-against-readers-checkpoint-selection-intervals-over-groups-DEC-161.md), the decision task on epic 6 metrics): "grade 2 or more" is the
  cut-off where the passes agree least (kappa 0.342) and which the Byra fat value supports least;
  whether a bar can rest on it.
- Whether the shift comes from the readers or from the way a pass asks (a dedicated liver pass
  against a general pass): projects 7 and 36 are dedicated passes and both grade higher than their
  partner. Two pairs only; not testable without labeler identity or a bridge set.
