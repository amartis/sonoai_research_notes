# Epic 9 breast labels on sample-label index v2 (261023_plain)

[TASK-400](../../../backlog/tasks/task-400%20-%20Epic-9-breast-count-on-261023-index-v2-tumor-abscess-and-no-disease-per-policy-datasource-group-and-image-size-the-source-class-read-from-the-path-against-the-labelers-answers-dataset-record-DEC-168.md)
(epic 9 breast count), [DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md)
(epic 9 mission, breast ultrasound diagnosis), [DIS-096](../../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md)
(epic 9 mission discussion, whose facts F1 (what 261023 holds for breast) and F2 (the breast datasource groups are partly copies of public sets and carry the source's class) this record repeats with code). Exploratory.
Aggregates only; no images, file names, paths, datasource ids or other identifiers; counts 1 to 4
are shown as "<5"; datasource groups are anonymous ranks (rank 1 is the largest of the breast
labeling project).

Computed on 2026-12-03 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, by `notebooks/data/e9-breast-counts.ipynb` in the code
repo (branch `claude/dev02/data-t400-breast-counts`, commit 4cfc868; re-run on this commit, the counts are unchanged from the first run). Read (table list approved by
the user for TASK-400): the project dataset's taskcrops table, the sample-label index v2, and the presence tables of
the presence policies strict_v1 and loose_v1 on index v2 ([sample_label_presence](sample_label_presence.md)).
No table was written; the source class stays in memory.

Reporting checklists (CLAIM, STARD): not applicable. This is a count of labels: no model is trained
or evaluated, no split is made. No confidence intervals: the numbers are complete counts of the
dataset version, except Table 5, which is a simulation (2,000 draws).

## Method

- **Sample**: an image hash plus a crop box ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
  cirrhosis sample set, whose rules 1 and 2 define the sample and the datasource group), from
  `sonoai.data.sample_sets.build_samples`. All counts are samples.
- **States**: positive, negative or unknown (the sample has an index row for the label and no row in
  the presence table) as the presence policy gives them. A positive "with an outline" has
  `has_polygon` true; "choice only" (a word of this record) means a positive from a per-image choice
  with no outline.
- **Breast labeling project**: the labeling project that holds the breast labels; its samples are the
  2,958 samples with an index row from it. Its 2,958 samples lie in 8 datasource groups (sizes 781,
  722, 500, 261, 250, 228, 159, 57; ranks 1 to 8). Rank 9 below means one further datasource group
  outside it.
- **`breast_disease_no`** (the labelers' answer "no breast disease"): a "closure answer" (a word of
  this record: an answer that closes the other labels of the labeling project, here role absence,
  it closes tumor and abscess), not a class in the presence table.
  It is counted from the index (a closure of kind absent on a breast row of the project). Under
  strict_v1 it is the "closed negative" (a word of this record: a negative given by a closure answer) of `breast_tumor` and `breast_abscess`.
- **Source class** ([glossary](../../../docs/glossary/epic9-breast-ultrasound-diagnosis.md), epic 9
  terms): the whole word benign, malignant or normal (not case-sensitive) in the sample's path; none
  if no such word. It is the datasource's class, not a label of the labelers, and its reference
  standard is not read here.
- **Test split simulation**: universe = the 2,958 samples of the breast labeling project. 2,000 random
  orders of the 8 datasource groups (numpy `default_rng`, seed 0); whole datasource groups (the test
  units) are added until the test split holds at least 15% of the universe (rule of [DEC-108](../../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md),
  epic 3 split by whole datasource groups). It reads how the datasource groups spread the labels; it is not a split proposal.

## Results

### Classes per presence policy

| Class | Policy | Positives | with outline | choice only | Negatives | Unknown | Index rows |
|---|---|---|---|---|---|---|---|
| `breast_tumor` | strict_v1 | 2,512 | 2,509 | <5 | 281 | 4,404 | 7,197 |
| `breast_tumor` | loose_v1 | 2,512 | 2,509 | <5 | 4,320 | 365 | 7,197 |
| `breast_abscess` | strict_v1 | 140 | 140 | 0 | 283 | 6,774 | 7,197 |
| `breast_abscess` | loose_v1 | 140 | 140 | 0 | 6,692 | 365 | 7,197 |
| `breast_cyst` | strict_v1 | 0 | 0 | 0 | 0 | 4,239 | 4,239 |
| `breast_cyst` | loose_v1 | 0 | 0 | 0 | 3,902 | 337 | 4,239 |
| `breast_disease_no` (answer given) | both | 283 | not applicable | not applicable | not applicable | not applicable | 2,958 (project) |

Table 1. The breast classes of 261023, index v2 (samples). The row "`breast_disease_no` (answer given)"
counts the samples with that answer; `breast_disease_no` is not a class of the presence table.
`breast_cyst` has a label name and is
never given; its 3,902 loose_v1 negatives are all "open negatives" (a word of this record: a negative given only because the sample has no positive, with no question asked) on images of other organs. No
positive is a grade mismatch (a presence state for steatosis grade labels, where two gradings differ by one level; none here). Positives are the same under both presence policies (0 for `breast_cyst`). The 3 choice-only
tumor positives lie in a labeling project of other organs (below), outside the breast labeling
project. Two samples carry both a tumor outline and the answer "no breast disease" (the labelers
contradict themselves); no abscess sample carries it. Closure answers left undecided in the breast
labeling project: 0.

| Class and state (strict_v1) | Breast labeling project | Labeling project of other organs |
|---|---|---|
| `breast_tumor` positive | 2,509 | <5 |
| `breast_tumor` negative | 281 | 0 |
| `breast_abscess` positive | 140 | 0 |
| `breast_abscess` negative | 283 | 0 |

Table 2. Strict_v1 pairs per labeling project of the basis (the labeled tasks a presence row rests on; a pair with basis in two projects would
count in both; none does here). Under loose_v1 the same positives stand, and the negatives split by
labeling project as in Table 6.

### Concentration and the whole-datasource-group test split

| Class (strict_v1 positives; for the answer, samples) | n | Datasource groups with it | Largest datasource group's share | Datasource groups with at least 10 | Datasource groups with at least 25 |
|---|---|---|---|---|---|
| `breast_tumor` | 2,512 | 9 | 0.31 | 8 | 8 |
| `breast_abscess` | 140 | 5 | 0.77 | 3 | 1 |
| `breast_disease_no` | 283 | 7 | 0.76 | 5 | 1 |

Table 3. Concentration of the classes in datasource groups (samples; strict_v1 positives, and for the
answer "no breast disease" the samples with the answer). The largest share is that of the largest
datasource group among those with the class.

| Rank of datasource group | Samples of the breast project | Tumor | Abscess | `breast_disease_no` |
|---|---|---|---|---|
| 1 | 781 | 769 | 0 | 12 |
| 2 | 722 | 491 | 0 | 216 |
| 3 | 500 | 392 | 108 | 0 |
| 4 | 261 | 230 | 5 | 20 |
| 5 | 250 | 233 | <5 | 12 |
| 6 | 228 | 204 | 14 | 10 |
| 7 | 159 | 141 | 12 | 6 |
| 8 | 57 | 49 | 0 | 7 |
| 9 (outside the project) | 0 | <5 | 0 | 0 |

Table 4. Positives per class and datasource group (anonymous rank), strict_v1, samples.

| Class | Test positives, median | 5th percentile | 95th percentile | Draws with fewer than 10 |
|---|---|---|---|---|
| `breast_tumor` | 540 | 392 | 999 | 0% |
| `breast_abscess` | 13 | 0 | 120 | 42.5% |
| `breast_disease_no` | 25 | 0 | 233 | 15.7% |

Table 5. Positives in a random test split of whole datasource groups with at least 15% of the 2,958
samples of the breast labeling project (the test split holds a median 722 samples; 5th to 95th
percentile 477 to 1,066), 2,000 draws, seed 0, strict_v1. n of draws = 2,000; the percentiles are of
the draws, not a confidence interval. The 3 tumor positives of rank 9 are not in the universe.

Only tumor holds at least 10 test positives on a whole-datasource-group split in every draw. Abscess falls under
10 test positives in 42.5% of draws, and the answer "no breast disease" in 15.7%; both are tied to
one or two datasource groups (abscess: rank 3 holds 108 of 140; the answer: rank 2 holds 216 of 283).

### Negatives per labeling project and kind of closure

| Negatives (labeling project; closed or open) | strict_v1 | loose_v1 |
|---|---|---|
| `breast_tumor`, in the breast labeling project, closed (answer "no breast disease") | 281 | 281 |
| `breast_tumor`, in the breast labeling project, open | 0 | 140 |
| `breast_tumor`, on images of other organs (labeling project of other organs), open | 0 | 3,899 |
| `breast_abscess`, in the breast labeling project, closed | 283 | 283 |
| `breast_abscess`, in the breast labeling project, open | 0 | 2,507 |
| `breast_abscess`, on images of other organs, open | 0 | 3,902 |

Table 6. Negatives per labeling project and kind of closure (samples). The open negatives in the breast labeling project are the
samples of the other class: under loose_v1 the 140 abscess samples are tumor negatives and the 2,509
tumor samples with an outline plus 3 are abscess negatives (all 2,512 tumor positives are abscess
negatives under loose_v1; 2 of them are closed negatives under strict_v1). Under strict_v1 a tumor
positive has an abscess state "unknown" except those 2. Tumor-only samples for abscess: 2,512
(loose_v1 negatives), of which 2,510 are unknown under strict_v1. The 3,899 and 3,902 open negatives
on other organs cannot be called "no breast disease": no breast question was asked of them.

### Image size and skip states

| Samples | n | Median height | Median width | Share 128 by 128 | Share with crop short side under 64 |
|---|---|---|---|---|---|
| all of the breast labeling project | 2,958 | 434 | 557 | 0.17 | 0.002 |
| tumor positive | 2,512 | 432 | 558 | 0.16 | 0.002 |
| abscess positive | 140 | 128 | 128 | 0.77 | 0 |
| `breast_disease_no` | 283 | 471 | 561 | 0 | 0 |

Table 7. Image size per class (pixels; the crop short side is the shorter side of the sample box).
The smallest image side is 57 pixels (all), 75 (abscess), 99 ("no breast disease").

| Rank of datasource group | n | Median height | Median width | Share 128 by 128 | Distinct sizes |
|---|---|---|---|---|---|
| 1 | 781 | 473 | 673 | 0 | 363 |
| 2 | 722 | 474 | 564 | 0 | 592 |
| 3 | 500 | 128 | 128 | 1 | 1 |
| 4 | 261 | 318 | 299 | 0 | 235 |
| 5 | 250 | 93 | 139 | 0 | 46 |
| 6 | 228 | 642 | 702 | 0 | 217 |
| 7 | 159 | 440 | 516 | 0 | 97 |
| 8 | 57 | 468 | 564 | 0 | 56 |

Table 8. Image size per datasource group. Only rank 3 has images that are all 128 by 128 pixels. It
holds 108 of the 140 abscess samples (77%) and 392 tumor samples, and no "no breast disease" answer:
abscess and size are tied to one datasource group. Rank 5 has small images too (median 93 by 139).

Skip states (a word of this record: the ways a labeler skipped a sample) in the breast labeling
project (2,958 samples): 0 samples with a quality skip, 0 with a group skip
([DEC-101](../../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), group skip and sample-label index v2;
labeling-group skip), 28 with a task skip. Tumor is unknown under strict_v1 for 168 of them: the 140 abscess samples
(no tumor outline, no closure) and the 28 skipped samples.

### Source class against the label state

| Source class | n | Tumor outline | Abscess outline | "No breast disease" | Other |
|---|---|---|---|---|---|
| benign | 834 | 734 | 17 | 73 | 10 |
| malignant | 482 | 400 | <5 | 61 | 20 |
| normal | 133 | 8 | 0 | 125 | 0 |
| none | 1,509 | 1,365 | 122 | 22 | 0 |

Table 9. The source class read from the path against the label state of the labelers (strict_v1, index
v2), n = 2,958. Each sample is in one cell: "other" holds the 28 skipped samples and the 2 samples
with both a tumor outline and "no breast disease". A source class exists for 1,449 of 2,958 samples
(49%): in 5 of the 8 datasource groups (ranks 2, 4, 5, 7, 8; no sample has two class words); the other
3 (ranks 1, 3, 6; 1,509 samples) carry none. 142 samples are a disagreement: 134 the source calls
benign or malignant and the labelers called "no breast disease" (73 + 61), and 8 the source calls
normal and carry a tumor outline.

| Rank | benign | malignant | normal | none |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 781 |
| 2 | 437 | 152 | 133 | 0 |
| 3 | 0 | 0 | 0 | 500 |
| 4 | 190 | 71 | 0 | 0 |
| 5 | 100 | 150 | 0 | 0 |
| 6 | 0 | 0 | 0 | 228 |
| 7 | 107 | 52 | 0 | 0 |
| 8 | 0 | 57 | 0 | 0 |

Table 10. Source class per datasource group (anonymous rank). Rank 2 is the only one with all three
classes; rank 8 has only malignant. Of the benign or malignant samples, 1,316 in all (benign 834,
malignant 482), 1,134 have a tumor outline, at least 17 an abscess outline (malignant: <5), and 134 the
answer "no breast disease".

### Exact duplicates

The 2,958 breast samples have 2,958 distinct pixel hashes (`np_md5_c3_current`): 0 hashes on two or
more samples, so none inside a datasource group and none across datasource groups. None of the hashes is on a
sample outside the breast labeling project, and every `taskcrops_df` row on these hashes (2,958)
belongs to the breast labeling project. Re-saved or resized copies would not show in this check; a
datasource that is a copy of a public set is a different question (a fingerprint match).

## Differences from DIS-096

| Item | DIS-096 | This record | Cause |
|---|---|---|---|
| Breast samples; classes; source class (benign 834, malignant 482, normal 133) | as above | same | none |
| Table 9 cells and the 142 disagreements (DIS-096 Table 2, source class counts) | as in DIS-096 | same, cell by cell | none |
| Tumor test positives, median (5th to 95th percentile) | 575 (392 to 1,002) | 540 (392 to 999) | the random orders differ (a different draw procedure or seed use); tumor positives are spread over 8 datasource groups, so the median is a step of the sum of group sizes. The tails and the abscess and answer rows agree (13, 0 to 120, 42.5% against 43%; 25, 0 to 233, 15.7% against 16%) |
| Abscess datasource groups with a positive | 5 | 5 | none |

Table 11. Differences from DIS-096 (epic 9 mission discussion) facts F1 and F2.

## Reading

- **Classes that can hold at least 10 test positives on a whole-datasource-group split.** Tumor: 2,512 positives in 9 datasource
  groups, 8 with at least 25; every draw of a 15% test split holds 10 or more test positives. Abscess
  (140, 5 datasource groups, 77% in rank 3, whose images are all 128 by 128 pixels) and "no breast disease"
  (283, 7 datasource groups, 76% in rank 2, Table 4) fall under 10 test positives in
  42.5% and 15.7% of draws: a whole-datasource-group test split cannot hold 10 test positives for them without a choice of
  which datasource group is in the test split. `breast_cyst` has no sample.
- **Image size is a shortcut for abscess.** The datasource group that holds most abscess samples is the datasource group with
  the smallest, uniform images: a model could read image size for abscess. Rank 5 is small too.
- **Source class.** It exists for 1,449 of 2,958 samples (49%), in 5 of 8 datasource groups, and
  disagrees with the labelers on 142 samples (5% of all; 10% of the 1,449 samples that have a source
  class). It is a layer of its own ([DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), the epic 9 mission, keeps three label layers apart): it is not a label of the
  labelers, and its reference standard is not read here.
- **No duplicates and no second reading.** No exact duplicate of a hash; no tumor sample has an
  abscess outline.
- **Negatives.** The only true breast normals by the labelers are the 283 closed answers (281 for
  tumor); the loose_v1 negatives are open and mostly (3,899 and 3,902) on images of other organs.

What this record does not decide: which policy, which positives and which negatives a training set
uses, how the 142 disagreements are treated, and any split rule. Those are choices for the topic
tasks of epic 9 ([DEC-168](../../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md)).
