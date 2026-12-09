---
id: DIS-103
title: Epic 6 grading variability - the grading level shift between labeling projects, what is left after it, and how training and testing handle both
status: open
created: 2026-12-09
outcomes: [DEC-181]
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
- **Grading level shift**: the part of it that has a direction, a labeling project calling a grade
  cut-off more often than another project on the same samples. It is given per cut-off ("grade 1 or
  more", "grade 2 or more", "grade 3"), because it is not one constant. The user's "consistent shift".
- **Grading noise**: what is left when the level shift is taken out.

## Facts checked

All numbers are aggregates computed on 2026-12-09 on `261023_plain` (plain style for local research),
in memory, by two read-only analysis agents of the /assist session. The scripts are not in the repo
yet; a board task turns them into a notebook and a dataset record (see "Open questions"). Tables
read: the taskcrops table, the sample-label index v2 table, the two presence tables on index v2, the
public image match table of [TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) (epic 6 fingerprint match of the public fatty liver sets), and
the class, fat value and patient fields of the Byra public set. No image was opened.

"Raw grade" below is the grade of one labeling task by the grade rule of section 3 (steatosis grades)
of [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) (first presence policies of
261023): the chosen grade or the highest drawn grade. Raw grades keep the samples that the presence
policies drop or mark when two gradings differ.

| Pair of labeling projects | Samples (datasource groups) | Same grade | Within one grade | Mean difference in grades (95% CI over samples) | Quadratic weighted kappa (95% CI over samples) |
|---|---|---|---|---|---|
| 35 (choice pass) and 36 (polygon pass) | 995 (4) | 57.9% | 96.9% | 36 higher by 0.41 (0.37 to 0.44) | 0.624 (0.589 to 0.658) |
| 7 and 14 | 94 (1) | 81.2% | 100% | 14 lower by 0.10 (0.02 to 0.19) | 0.602 (0.439 to 0.755) |
| 7 graded twice | 35 (5) | 94.3% | 100% | 0.06 (0.00 to 0.14) | 0.849 (0.615 to 1.0) |

Table 1. Two gradings of the same sample, per pair of labeling projects, raw grades. These are all the
pairs that exist: no sample links project 7 or 14 with project 35 or 36. The 94 samples of the pair 7
and 14 are all copies of Byra images (96 pairs of labeling tasks, since 2 samples have 3 tasks). In
the pair 35 and 36, project 36 is higher on 396 samples and lower on 23; all 31 gaps of two or more
grades go the same way. The intervals are over samples and are too narrow: the 995 samples lie in 4
datasource groups (one holds 507), several samples can come from one patient, and 261023 has no
patient field. Over the 4 datasource groups the mean difference ranges from +0.13 to +0.84 grade,
always with the same sign. Read the numbers as a description of these groups.

| Grade cut-off | Share positive, project 35 / 36 | Kappa of the two projects at this cut-off (95% CI over samples) | Samples positive in 35 only / in 36 only |
|---|---|---|---|
| grade 1 or more | 63.8% / 75.9% | 0.653 (0.600 to 0.698) | 14 / 134 |
| grade 2 or more | 10.8% / 33.2% | 0.342 (0.286 to 0.397) | 9 / 232 |

Table 2. The grading level shift per cut-off between projects 35 and 36 (n = 995 samples). Project 36
calls "grade 2 or more" on three times as many samples as project 35. On a probit scale the two
shifts are 0.35 and 0.80 standard deviations of a latent severity; that the upper one is larger holds
only if both projects spread their grades equally (an assumption: a wider spread in project 36 gives
the same shares). For the pair 7 and 14 (n = 96 pairs of labeling tasks, one datasource group, weak)
project 14 calls "grade 1 or more" less often (probit shift 0.40, interval 0.21 to 0.64) and no shift
shows at "grade 2 or more" (interval -0.78 to +0.45).

Further facts:

1. **Level against noise.** In the pair 35 and 36 the disagreement of 42.1% splits into 22.4% level
   difference (quantity disagreement) and 19.7% without direction (allocation disagreement, which
   ignores the order of the grades). The best monotone remap of project 36's grades onto project 35's
   (0 to 0, 1 to 1, 2 to 1, 3 to 2) lifts "same grade" from 57.9% to 75.7%; it is chosen on the same
   samples and merges two grades, so 75.7% is an upper bound. The repeat inside project 7 agrees in
   94.3% (n = 35); it is probably the same labelers soon after, so it is a lower bound of the noise.
2. **Not an artefact of the highest drawn grade.** Project 36 never draws two grades in one task;
   restricting to tasks with one grade on both sides keeps all 995 pairs.
3. **Selection through routing.** Project 36 saw only regions where project 35 chose a liver disease
   ([labeling QA measures](../datasets/261023/labeling_qa_measures.md), section 4). Regions project 35
   found free of liver disease have no second grade. So 0.624 is the agreement of these two passes on
   flagged regions, not a general reader agreement. Whether project 36's labelers saw project 35's
   answer is not recorded. Labeler identity is not in the data: the labeling project is the unit.
4. **strict_v1 hides the shift.** The strict presence policy marks the 407 samples with a gap of one
   grade as `positive_grade_mismatch` and ignores the 31 with a gap of two or more
   ([steatosis count record](../datasets/261023/steatosis_e6_counts.md), [TASK-379](../../backlog/tasks/task-379%20-%20Epic-6-steatosis-grade-count-on-261023-index-v2-grades-0-to-3-per-policy-datasource-group-and-labeling-project-grade-gaps-between-gradings-co-labels-with-other-diffuse-diseases-dataset-record-DEC-161.md)), so the grades it
   keeps agree by construction.
5. **Public sets inside 261023.** All 550 Byra images and 1,580 of 1,669 BEHSOF images are exact
   copies of 261023 images ([public match record](../datasets/261023/public_match_e6.md), TASK-380).
   Rule 6 (public matches kept out) of DEC-161 keeps their samples out of training and validation:
   2,014 graded samples, 2,013 of them graded by project 7 and 95 by project 14. They fill two
   datasource groups almost entirely (100% and 88% of the graded samples of those groups).

| Labeling project | Graded samples (datasource groups) | Grade 0 | Grade 1 | Grade 2 | Grade 3 |
|---|---|---|---|---|---|
| 14 | 9,207 (41) | 4,177 | 4,461 | 559 | 10 |
| 7 | 2,705 (9) | 319 | 1,658 | 657 | 71 |
| 35 (choice pass) | 1,407 (4) | 496 | 729 | 161 | 21 |
| 36 (polygon pass) | 1,150 (4) | 273 | 480 | 289 | 108 |

Table 3. Graded samples per labeling project and raw grade after the public copies are taken out
(13,474 graded samples in 54 datasource groups; n per cell is a count of samples). Every datasource
group is then graded by one project, or by 35 and 36 together: 41 groups by project 14 only, 9 by
project 7 only, 4 by both passes. No sample is graded by both 7 and 14 any more. The lower cut-off
is carried by project 14, grade 3 almost only by project 7 (65% of its 71 in one datasource group)
and by the polygon pass. A project's level cannot be told apart from the disease mix of its
datasources.

| Reader grades against the Byra class | Project 7 | Project 14 |
|---|---|---|
| "Grade 1 or more" against class 1: sensitivity / specificity | 97.9% / 43.1% | 93.8% / 70.0% |
| AUC of the grade per patient (mean grade of the patient's samples) | 0.832 | 0.913 |
| Spearman of the patient's mean grade and fat value (95% CI over patients) | 0.702 (0.541 to 0.815) | 0.767 (0.641 to 0.871) |
| Share graded 2 or more at fat value 61 to 85 | 0.23 (n = 100 samples) | 0.19 (n = 16 samples) |

Table 4. Reader grades of 261023 against the biopsy-based class and fat value of the Byra public set
(55 patients, 17 of class 0; class 1 is a fat value of 5 or more in the file; the abstract of the Byra
paper, DOI 10.1007/s11548-018-1843-2, says "more than 5% of hepatocytes with steatosis"; the unit of
the fat value is unverified, [TASK-381](../../backlog/tasks/task-381%20-%20Epic-6-first-Byra-plot-fat-value-per-patient-against-the-class-0-1-and-what-the-class-and-the-fat-value-mean-from-the-Byra-paper-DEC-161.md), the first Byra plot). Both projects call "grade 1 or more" below
the biopsy cut-off; grade 2 or more is rare even at the highest fat values. The two projects graded
different images (about 10 against about 2 per patient) and class 0 has 17 patients, so the two AUC
values are not a shown difference. On BEHSOF (clinical label, no patient field) "grade 1 or more" by
project 7 has sensitivity 97.2% and specificity 19.4% for NAFLD (n = 108 non-NAFLD samples).

## Options considered

The analyst's reading: the two effects differ in kind. Grading noise inside one project is small.
The grading level shift is large, sits at the cut-offs, and belongs to the labeling project (or to
the way a pass asks its question). And it is not only between the two passes: projects 7 and 14,
which give the training labels, differ at "grade 1 or more" by about as much, on thin evidence. The
order of images by severity is what the projects share. So the handling keeps the order, reads
results per cut-off and per labeling project, and treats one common grade scale as something to be
measured with a bridge set, not assumed.

| # | Question | Analyst's recommendation | Best alternative and when it would win |
|---|---|---|---|
| 1 | What the reported grade means | One severity score read at ordered cut-offs. No grade is remapped. Every result is given per cut-off and per labeling project of the test labels, the AUC first because it does not move with a level shift; the split holds datasource groups of project 14 and of project 7 on the test side. A result says "as graded in project N" | One declared scale for all projects with pooled results: wins only if the bridge set of question 2 shows the projects' levels agree |
| 2 | A bridge set | One reader grades about 600 images, grade choice only, blind to earlier grades: drawn from the datasource groups of project 14, of project 7 and of the two passes, with equal numbers per existing grade where they exist, and about 50 images graded twice. It is the only way to compare the level of the projects and to give the test one common reference | No bridge set: wins if no reader has the time. Then no statement compares grades across labeling projects and the grade scale stays a mixture of two projects' habits |
| 3 | The samples graded twice | The four datasource groups of the two passes stay out of training and form the reader variability test (the model against each pass next to pass against pass, on the same 995 samples; AUC per cut-off, and kappa before and after the model's cut-offs are fitted to the pass). The reader grades on Byra copies are reported (the shift between 7 and 14, a reader line next to the model) and never change training labels, cut-offs or the choice of a model | Use the 94 Byra copies graded by both 7 and 14 to correct project 7's grades: wins if question 2 is refused and a correction is wanted. Then Byra is no longer untouched and every report says so |

Table 5. The three questions put to the user on 2026-12-09, each with the analyst's recommendation.

A second opinion (a fresh Opus agent that saw the facts and the first proposal, 2026-12-09) changed
the proposal in five places: projects 7 and 14 are no longer called one reference grading; results
are never pooled over labeling projects and the split takes the labeling project as a stratum; the
reader variability test gives the AUC first and the kappa also after fitting the cut-offs, because a
model trained on other projects' grading differs from a pass in domain and in habit at once; the
bridge set grew from about 450 to about 600 images with repeats and a draw by existing grade, since
150 images per project give an interval of about 0.35 probit units between projects, as wide as the
shift itself; and the statements on Table 2 and on the intervals were corrected as written above.

Methods looked up (abstracts read by a literature agent on 2026-12-09; details beyond the abstract
unverified): rater confusion models (Dawid and Skene 1979, DOI 10.2307/2346806; Tanno et al. 2019,
arXiv 1902.03680), a per-annotator layer (Rodrigues and Pereira 2018, arXiv 1709.01779), individual
labeler heads (Guan et al. 2018, arXiv 1703.08774), ordinal outputs (CORAL, arXiv 1901.07884; CORN,
arXiv 2111.08851) and adjudicated reference standards (Krause et al. 2018, arXiv 1710.01711). All
rater models need the labeler group as an input, and none can separate a group's shift from its
data source without samples graded by both. After the public copies are out, no such samples exist
for projects 7 and 14. That is why question 1 does not put a rater model first; a model with
cut-offs per labeling project is an experiment for the optimisation topic once a bridge set exists.

## Literature

Looked up on 2026-12-09 by a literature agent. "Verified" means the abstract (Europe PMC) or the
full text was fetched and states the claim; nothing beyond that was read. The search was not
exhaustive (the index answered unreliably).

| Finding | Source | Status |
|---|---|---|
| Three radiologists graded 168 adults on static images in four grades: pairs of readers gave the same severity in 47% to 59% (weighted kappa 0.40 to 0.54); the same reader on a second reading in 55% to 68% (kappa 0.51 to 0.63) | Strauss et al. 2007, AJR, DOI 10.2214/ajr.07.2123 | verified, abstract |
| Two radiologists, 113 adults, four grades: agreement between readers 39% to 40% (kappa 0.21 to 0.23) | Int J Clin Exp Med 2014, PMC4307502 (first author not checked) | verified, abstract |
| Meta-analysis of 49 studies (4,720 people): kappa between readers 0.44 to 1.00, mostly for presence or absence; against biopsy, moderate to severe fatty liver is found with sensitivity 84.8% (95% CI 79.5 to 88.9) and specificity 93.6% (87.2 to 97.0) | Hernaez et al. 2011, Hepatology, DOI 10.1002/hep.24452 | verified, abstract |
| Against biopsy in 73 patients: sensitivity for any steatosis 60.9%, and 100% at 20% fat or more; ultrasound underestimates steatosis below 20% fat | Dasarathy et al. 2009, J Hepatol, DOI 10.1016/j.jhep.2009.09.001 | verified, abstract |
| In 61 patients with biopsy the visual grade (three steps) matched the histology grade in 51.7% | AJR 2017, DOI 10.2214/ajr.16.16726 (first author unverified) | verified, abstract |
| The Byra set: 55 severely obese patients before bariatric surgery, 10 consecutive frames each, one scanner; the reference is a wedge biopsy read by one pathologist; the fat value is the percentage of hepatocytes with fat and fatty liver is above 5% (38 of 55); the paper's own model reaches AUC 0.977 | Byra et al. 2018, Int J CARS, DOI 10.1007/s11548-018-1843-2 | verified, full text; the field names of the file not verified |
| Deep learning studies on B-mode steatosis use a biopsy, MRI fat fraction, or reader grades confirmed by two readers as the reference; none found that models readers who disagree | Byra et al. 2018 (above); Chou et al. 2021, DOI 10.1097/jcma.0000000000000585; Byra et al. 2022, DOI 10.1002/jum.15693 | verified, abstracts |
| An adjudicated reference lowers grading errors, and a small adjudicated tuning set raised a model's AUC from 0.934 to 0.986 (diabetic retinopathy grading) | Krause et al. 2018, Ophthalmology, DOI 10.1016/j.ophtha.2018.01.034 | verified, abstract |

Table 6. What published studies say about readers who grade steatosis on B-mode ultrasound, and
about reference standards. No study found reports a signed difference between readers or corrects
one; the studies give kappa and percent agreement only.

Reading: the agreement of the two passes of 261023 (57.9% same grade) lies inside the published
range for two readers (39% to 64%). The published same-reader agreement (55% to 68%) is far below
the 94.3% of the repeat inside project 7, which supports reading that repeat as a lower bound of the
noise. Visual grades are weakest at low fat, which fits the readers' calls on Byra class 0.

## Conclusion

Open. The user's answers and the decision follow.

## Open questions

- A board task that turns the two analysis scripts into a notebook and a dataset record (grading
  variability measures of 261023), so that the numbers above have a committed source.
- For the dataset preparation topic ([TASK-384](../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md), the decision task on epic 6 dataset preparation and
  splitting): the labeling project as a stratum of the split; whether the two datasource groups that
  are almost entirely public copies leave training as whole groups (72 graded samples are not copies).
- For the metrics topic ([TASK-385](../../backlog/tasks/task-385%20-%20Decide-epic-6-metrics-score-and-bar-per-cut-off-grade-agreement-weighted-kappa-model-against-readers-checkpoint-selection-intervals-over-groups-DEC-161.md), the decision task on epic 6 metrics): "grade 2 or more" is the
  cut-off where the two passes agree least (kappa 0.342) and which the Byra fat value supports
  least; grade 3 has 71 samples in project 7 and 10 in project 14; whether a bar can rest on either.
- Whether the shift comes from the readers or from the way a pass asks (a dedicated liver pass
  against a general pass): projects 7 and 36 are dedicated passes and both call a grade more often
  than their partner. Two pairs only; not testable without labeler identity or a bridge set.
