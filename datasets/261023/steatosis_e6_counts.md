# Epic 6 steatosis grade counts on sample-label index v2 (261023_plain)

[TASK-379](../../../backlog/tasks/task-379%20-%20Epic-6-steatosis-grade-count-on-261023-index-v2-grades-0-to-3-per-policy-datasource-group-and-labeling-project-grade-gaps-between-gradings-co-labels-with-other-diffuse-diseases-dataset-record-DEC-161.md)
(epic 6 steatosis grade count), [DEC-161](../../decisions/DEC-161-epic6-mission-hepatic-steatosis.md)
(epic 6 mission, hepatic steatosis; its rule 7 asks for this count before the topic tasks),
[DIS-093](../../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md)
(epic 6 mission discussion, its Table 1 has the index v1 counts). Exploratory, **partial**: three parts
of the task need a table that is not on its approved list (see "Not counted here"). Aggregates only; no
images, file names, group ids or other identifiers; counts 1 to 4 are shown as "<5".

Computed on 2026-12-02 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, from the code repo's `master` at commit 84e633f. Read
(table list approved with the task, [DEC-052](../../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md),
tables readable after asking): `images/taskcrops_df.pkl` and the presence tables of policies strict_v1
and loose_v1 on index v2 (`derived/`). No table was written.

Reporting checklists (CLAIM, STARD): not applicable. This is a count of labels: no model is trained or
evaluated, no split is proposed. No CIs: every number is a count over the full tables, not an estimate.

## Method

- **Sample**: an image hash plus a crop box ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
  whose rules 1 and 2 define the sample and the datasource group). Each presence row was matched to its
  sample and its datasource group by hash and box through `sonoai.data.sample_sets.build_samples`
  (every row matched; the presence table's sample number equals the sample number there).
- **States** are those of the presence policies ([sample_label_presence](sample_label_presence.md);
  [DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md), first presence policies,
  section 3 = steatosis grades). "Positive" is state `positive` only; `positive_grade_mismatch` (two
  gradings differ by one grade) is counted apart and is not a positive here. A positive "with a polygon"
  has `has_polygon` true (a pixel target exists); "choice only" has it false.
- **Labeling project of a row**: the projects of the labeling tasks in the row's basis (all basis ids were
  found in `taskcrops_df`). A row with basis tasks in two projects counts in both.
- **Grade gap and where it comes from**: the presence table's `grade_gap` column (DEC-060 section 3: the
  highest minus the lowest grade of the sample's grading tasks; filled for samples with two or more
  grading tasks). A sample is "between projects" when the tasks in the basis of its steatosis rows lie in
  two projects, "within one project" when they lie in one (a repeat labeling in that project).
- **Test part of 15% by whole groups**: the universe is the samples with a state for at least one grade
  label. 2,000 random orders of the datasource groups; whole groups are added until the test part holds at
  least 15% of the universe (as [DEC-108](../../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md),
  epic 3 split); positives per grade in the test part are counted. Seed 0. It is a reading of how the groups spread the
  grades, not a split proposal.

## Results

### Counts per grade

| Label | Positives | with a polygon | choice only | `positive_grade_mismatch` | Negatives (closed) | Positives, index v1 (DIS-093 Table 1) |
|---|---|---|---|---|---|---|
| `hepatic_steatosis__0` | 6,251 | 6,247 | <5 | 152 | 6,332 | 5,954 |
| `hepatic_steatosis__1` | 7,431 | 7,429 | <5 | 368 | 6,430 | 7,053 |
| `hepatic_steatosis__2` | 1,489 | 1,487 | <5 | 255 | 10,978 | 1,426 |
| `hepatic_steatosis__3` | 104 | 102 | <5 | 37 | 11,801 | 99 |

Table 1. Grades 0 to 3 under strict_v1 on index v2, in samples (15,309 samples have a state for at
least one grade label; one row per sample and grade). Positives are 4.4% to 5.4% above index v1 (grade 3:
104 against 99); negatives 3.4% to 4.1% above v1 (v1: 6,111, 6,220, 10,543, 11,349). Pairs with
`positive_grade_mismatch` are 812 (v1: 810), on 407 samples (v1: 406).

| Label | Positives | with a polygon | choice only | `positive_grade_mismatch` | Negatives, closed | Negatives, open | Negatives, all |
|---|---|---|---|---|---|---|---|
| `hepatic_steatosis__0` | 6,252 | 6,248 | <5 | 152 | 6,332 | 4,008 | 10,340 |
| `hepatic_steatosis__1` | 7,436 | 7,434 | <5 | 368 | 6,430 | 2,481 | 8,911 |
| `hepatic_steatosis__2` | 1,490 | 1,488 | <5 | 255 | 10,978 | 4,097 | 15,075 |
| `hepatic_steatosis__3` | 104 | 102 | <5 | 37 | 11,801 | 4,924 | 16,725 |

Table 2. The same under loose_v1 (16,972 samples with a state for at least one grade label). Positives
differ from strict_v1 by 0 to 5; loose_v1 adds the "open" negatives (a task shows the label as open and no
task contradicts), 2,481 to 4,924 per grade.

**Unknown.** The presence tables keep no unknown rows, so unknown pairs and their reasons (including
`grade_ignored`) cannot be counted from them (see "Not counted here"). What can be said: among the
samples that have a state for some grade label, the number with no row for a given grade is, under
strict_v1, 2,574 / 1,080 / 2,587 / 3,367 for grades 0 / 1 / 2 / 3 (the sum of unknown of every reason on
graded samples), and under loose_v1 228 / 257 / 152 / 106. Index v1 had 55 samples with `grade_ignored`
per grade label (sample_label_presence, Table 3 on v1); the v2 figure is not counted yet.

### Positives per datasource group (strict_v1)

| Label | Groups with a positive | Groups with at least 20 positives | Groups with at least 5 | Largest group's share of positives | Three largest groups' share | Groups with a negative |
|---|---|---|---|---|---|---|
| `hepatic_steatosis__0` | 52 | 34 | 45 | 0.26 | 0.51 | 38 |
| `hepatic_steatosis__1` | 48 | 29 | 42 | 0.26 | 0.48 | 44 |
| `hepatic_steatosis__2` | 27 | 11 | 21 | 0.35 | 0.66 | 45 |
| `hepatic_steatosis__3` | 14 | 1 | 6 | 0.38 | 0.63 | 45 |

Table 3. Positives of each grade over datasource groups (the 55 groups of the 15,309 samples with a
grade state). Under loose_v1 the group counts are the same except groups with a negative (48, 54, 55, 55);
shares differ by at most 0.001. Grade 3 has positives in 14 groups, and only one group has 20 or more.

### Positives per labeling project (strict_v1)

| Label | Positives per labeling project (a positive drawn in two projects counts in both) | Positives in two projects | `positive_grade_mismatch` per project |
|---|---|---|---|
| `hepatic_steatosis__0` | 14: 5,078; 7: 960; 35: 230; 36: 226 | 243 | 36: 141; 35: 141; 7: 11; 14: 10 |
| `hepatic_steatosis__1` | 14: 4,658; 7: 2,542; 36: 292; 35: 290 | 351 | 36: 351; 35: 351; 7: 17; 14: 15 |
| `hepatic_steatosis__2` | 7: 904; 14: 530; 36: 54; 35: 51 | 50 | 36: 247; 35: 247; 7: 8; 14: 7 |
| `hepatic_steatosis__3` | 7: 80; 36: 14; 35: 12; 14: 10 | 12 | 35: 37; 36: 37 |

Table 4. Labeling projects behind the positives and the mismatches. Grades 0 and 1 come mostly from
project 14 (81% and 63%); grades 2 and 3 mostly from project 7 (61% and 77% of the positives; the share
counts a double positive in both projects, so it is a share of the project sums). Grade mismatches
sit almost entirely in the pair of projects 35 (choice pass) and 36 (polygon pass). Loose_v1 differs by at most 3.

### Grade gap between gradings of one sample

| Where the gradings are | Gap 0 | Gap 1 | Gap 2 or more | Samples graded more than once |
|---|---|---|---|---|
| Between two projects | 652 | 405 | not countable here | 1,057 |
| Within one project (repeat labeling) | 23 | <5 | not countable here | 25 |
| All | 675 | 407 | not countable here | 1,082 |

Table 5. Samples graded more than once by gap (DEC-060 section 3), strict_v1. Each gradings pair of
the 1,082 samples: projects 35 and 36 on 963 samples, projects 7 and 14 on 94, project 7 twice on 24, project 36
twice on 1. Under loose_v1: between 653 / 405, within 22 / <5. All of these samples lie in 8 datasource
groups (gap 1: 6 groups). The gradings of a sample's tasks were taken from the basis of its rows; one
sample shows one task only and is counted as within one project. Gap 2 or more is not in the table:
by DEC-060 both gradings are ignored, so the sample has only unknown (reason `grade_ignored`) pairs, which a
presence table leaves out.

Gap 1 is 38% of the 1,082 gradings pairs that can be counted (407), almost all between projects 35 and
36. Of the 1,057 samples graded in two projects, 405 differ by one grade (38%); within one project 2 of 25
differ.

### Co-labels (positives of a grade, strict_v1)

| Samples positive for | n | Cirrhosis: positive / negative / no row | Precirrhosis: positive / negative / no row | Hepatitis: positive / negative / no row |
|---|---|---|---|---|
| `hepatic_steatosis__0` | 6,251 | 0 / 6,199 / 52 | 0 / 226 / 6,025 | <5 / 6,198 / 52 |
| `hepatic_steatosis__1` | 7,431 | <5 / 7,364 / 63 | 0 / 292 / 7,139 | 17 / 7,351 / 63 |
| `hepatic_steatosis__2` | 1,489 | 17 / 1,452 / 20 | 0 / 54 / 1,435 | <5 / 1,464 / 22 |
| `hepatic_steatosis__3` | 104 | 21 / 77 / 6 | 0 / 14 / 90 | 0 / 104 / 0 |
| any of grades 1 to 3 | 8,379 | 35 / 8,263 / 81 | 0 / 360 / 8,019 | 20 / 8,282 / 77 |

Table 6. Other diffuse labels on the positives of each grade. "Positive" includes `positive_grade_mismatch`
(none occurs on these label pairs for the three others, as they have no grade). The count of a sample
positive for two or more of grades 1 to 3 (a sample positive for several grades) is not a column. 20% of
grade 3 positives (21 of 104) are also cirrhosis positive, against 1% of grade 1 (<5 of 7,431); precirrhosis
is known (negative) for few samples (it was labeled in few projects) and never positive on a steatosis
positive. Loose_v1 gives the same except "no row" counts shrink (for example cirrhosis on grade 1: <5 positive, 7,426 negative, 6
no row).

### Hepatorenal contrast marked impossible

Not counted: the answer `hepatorenal_contrast_impossible` is a tag with role `other` in
`configs/data/choice_labels.yaml`, not a content label, so the presence tables have no row for it. The
related content label `hepatorenal_contrast_possible` has 4,300 positives (strict_v1) and, under loose_v1,
7,841 open negatives; its closed negatives are 0, so the presence tables cannot tell "impossible
chosen" from "not asked". The count needs the flags table (see below).

### Test part of 15% by whole groups

| Class | Test positives, median | 5th percentile | 95th percentile | Draws with fewer than 10 | Draws with none | Positives in all groups |
|---|---|---|---|---|---|---|
| `hepatic_steatosis__0` | 1,117 | 500 | 2,173 | 0% | 0% | 6,251 |
| `hepatic_steatosis__1` | 1,282 | 682 | 2,614 | 0% | 0% | 7,431 |
| `hepatic_steatosis__2` | 205 | 46 | 635 | 0.3% | 0% | 1,489 |
| `hepatic_steatosis__3` | 14 | 0 | 56 | 38% | 9.8% | 104 |
| grade 2 or 3 | 238 | 49 | 675 | 0.2% | 0% | 1,593 |

Table 7. Positives in a random test part of at least 15% of the 15,309 samples with a grade state, by
whole datasource groups (55 groups; the largest holds 20% of the samples; the test part takes a median of
10 groups), 2,000 draws, seed 0, strict_v1. Loose_v1 (16,972 samples) gives the same picture (grade 3:
median 14, 5th percentile 0, 38% of draws below 10, 9.4% with none; grade 2: median 195).

## Reading

- **Grades 0, 1 and 2 have enough positives for a test part of 15% by whole groups**: a median 1,117,
  1,282 and 205 test positives, and fewer than 10 in at most 0.3% of draws. Grade 2 has 5th percentile 46.
- **Grade 3 is the limit.** 104 positives (strict_v1), in 14 groups, one group with 20 or more, and the
  largest group holds 38%. A random test part holds a median 14 grade 3 positives and fewer than 10 in 38%
  of draws (none in 9.8%). A per-grade bar on grade 3 is not possible with a random group split; a
  split that is chosen must set a minimum of grade 3 positives in test, which then removes most of the
  grade 3 training data (as the epic 7 tumor count showed). "Moderate or severe" (grade 2 or 3, 1,593
  positives) is stable. This answers the question DEC-161 left for the count: the cut-off "grade 2
  or more" can carry a bar; a result for grade 3 alone cannot, unless the user accepts a wide interval.
- **The grade spread depends on the project.** Grades 0 and 1 come mostly from project 14; grades 2 and 3
  mostly from project 7, so a datasource group split is also a labeling project split; a project's own
  grading level (the shift DIS-093 point B names) is tangled with grade in the training data.
- **Gradings that differ**: 1,082 samples were graded twice, 38% of those between projects differ by
  one grade. They sit in 8 groups, so they cannot be spread over a group split: whichever side holds them
  holds nearly all of them. Gap 2 or more (the counts the task also wants) is open.
- **Cirrhosis co-labels**: 20% of grade 3 positives are cirrhosis positive. A steatosis grade model
  trained on these images also sees cirrhosis; the cirrhosis label of epic 3 is a separate model.

## Not counted here

These parts of TASK-379 need a table that is not on the approved list. Each is a question to the user
(table, read only, why):

1. **Unknown pairs by reason and gap 2 or more**: the sample-label index v2 file (`derived/`) holds the
   unknown rows; the presence tables do not. Alternative: recompute the index in memory from the facts
   table with the registered policies (the way index v2's own record did), which needs `labels/flags_df.pkl`
   too.
2. **Hepatorenal contrast impossible**: `labels/flags_df.pkl` (read), to count the samples whose tasks chose
   the tag `hepatorenal_contrast_impossible`, per grade.

## Limitations

- The grading projects of a sample are read from the basis of its steatosis rows; a task whose answer
  never decides a row does not show (one sample in strict_v1 shows one task only).
- Positives are samples, not images of patients: several samples may come from one patient; patients are not
  counted ([DEC-052](../../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md)).
- The test simulation draws random group orders; the reading does not say which split to use.
