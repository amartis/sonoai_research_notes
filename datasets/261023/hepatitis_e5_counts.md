# Epic 5 hepatitis counts on sample-label index v2 (261023_plain)

[TASK-331](../../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md)
(epic 5 hepatitis count), [DEC-139](../../decisions/DEC-139-epic5-mission-liver-hepatitis.md)
(epic 5 mission, liver hepatitis; its rule 4 leaves out samples whose two labeling passes disagree, its
rule 6 holds the provisional bar), [DIS-077](../../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)
(epic 5 mission discussion; its Table 1 has the index v1 counts). Exploratory, descriptive counts.
Aggregates only: no images, file names, folder names, group ids or other identifiers. Small counts are
shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts
shown as they are).

Computed on 2026-12-09 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, from the code repo's `master` at commit 4555984. Read (list
approved with the task, [DEC-052](../../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md),
tables readable after asking): `images/taskcrops_df.pkl`, `derived/sample_label_index_v2_df.pkl` and the
strict_v1 and loose_v1 presence tables on index v2 (`derived/`), and later `labels/polygons_df.pkl` (hepatitis and liver polygons of the positives; added 2026-12-09). No table was written; no temporary file.
The counting code is a throw-away script outside the repo.

Reporting checklists (CLAIM, STARD): not applicable. This is a count of labels: no model is trained or
evaluated, no split is made, no threshold is set. No CIs on counts: every number is a count over the full
tables. The only intervals are the Wilson score confidence intervals of the reading at the end (Wilson 1927,
[doi:10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953); the DOI redirects to the publisher, whose page refused an automated request (HTTP 403), so the citation content is unverified here).

## Summary

1. **Positives: 351 under strict_v1 and under loose_v1** (n = samples; index v1: 336, DIS-077 Table 1; +15,
   +4.5%). Negatives: 15,181 (strict_v1) and 16,919 (loose_v1: 15,181 closed + 1,738 open).
2. **The samples left out by DEC-139 rule 4 are exactly the strict_v1 contested positives**: 441 samples
   each, difference 0 in both directions (Table 3). Contested positives are 441 on index v1 as well. So
   rule 4 removes nothing more from strict_v1 or loose_v1 positives and negatives: the 351 and the negatives
   are already left after it, and none of the 351 is a left-out sample.
3. **The 351 positives are thin in groups**: 24 datasource groups have a positive, 6 have at least 20, the
   largest group holds 15.4%, and the 6 groups with at least 20 hold 65.0% (Table 5). 88.6% of the
   positives come from the polygon pass alone (the polygon pass is the labeling step that gives a hepatitis polygon; the choice pass gives a per-image hepatitis choice); 3 have a choice only (no pixel target).
4. **Co-labels**: none of the 351 is cirrhosis or precirrhosis positive; 20 (5.7%) are steatosis grade 1 to 3
   positive (Table 7).
5. **Polygon size**: the median hepatitis polygon covers 18.3% of the crop (n = 348) and 102.4% of the liver polygon of the same
   labeling task (n = 280; 68 positives have none): the hepatitis polygon is about as large as the liver outline (Table 10).

## Method

- **Sample, datasource group**: an image hash plus crop box, and its group, as
  [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rules 1 and 2 (through
  `sonoai.data.sample_sets.build_samples`; every index sample matched). Counts are in samples; groups are shown as counts and shares only.
- **Policies** strict_v1 and loose_v1 ([DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md),
  first presence policies) on index v2. The registered policy code was run again in memory over the
  hepatitis row of every sample that offers it (25,395 samples, 59 groups); the result equals the stored
  presence tables on sample, state and reason (strict_v1 15,532 rows, loose_v1 17,270 rows; 0 differences).
  A "positive" is state `positive`, reason `given`; the posrich_v1 count in Table 1 is also run in memory.
- **Passes** (DEC-139 rule 4, samples whose two passes disagree are left out): the **choice pass** is the labeling
  step that gives a per-image hepatitis choice (labeling projects 35 and 49); the **polygon pass** is the labeling step
  that gives a hepatitis polygon (projects 7, 14, 36 and 52). A pass **gives** hepatitis when one of its labeling tasks answers `given`; it is **present and
  does not give** when one of its tasks answers `closed` or `open` (a task that answers `none`, for
  example a skip, is not counted as present). In the data the choice pass is project 35 only and the
  polygon pass is projects 7, 14 and 36.
- **Left out by DEC-139 rule 4 (samples whose two passes disagree are left out)**: one pass gives and the other is present and does not (both directions). Polygons
  of other diffuse diseases are not read, as the rule says.
- **Contested positives** (strict_v1): reason `conflict` on the hepatitis row (a task gives, another
  answers `closed` or `open`).
- **Four parts of the negatives** ([DEC-103](../../decisions/DEC-103-epic3-negatives-and-contested-labels.md)
  rule 2): the other labels' strict_v1 states, the first part that matches: cirrhosis (cirrhosis positive); other
  diffuse disease (steatosis grade 1 to 3 positive or `positive_grade_mismatch`, or precirrhosis positive);
  none (steatosis grade 0 positive and cirrhosis negative); not known (the rest). The hepatitis state is the
  policy's own (negative) for the negatives counted; the hepatitis positive part cannot occur.
- **Test part of 15% by whole groups** (reading only, as the steatosis count, seed 0): universe = samples
  with a hepatitis state under the policy; 2,000 random orders of the groups; whole groups are added until
  the test part holds at least 15% of the universe (as [DEC-108](../../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md),
  epic 3 split). It is a reading of how the groups spread the positives, not a split proposal: a sizing by random draws of whole groups, not the split method (that is the topic of [TASK-334](../../../backlog/tasks/task-334%20-%20Decide-epic-5-dataset-preparation-and-splitting-label-policies-and-their-order-which-negatives-count-and-their-report-parts-input-size-and-resize-mode-split-by-whole-datasource-groups-with-its-limits-reuse-of-the-epic-3-test-groups-DEC-139.md), epic 5 dataset preparation and splitting).

## Results

### Positives, negatives and index v1

| Count (samples) | strict_v1, index v2 | loose_v1, index v2 | Index v1 (DIS-077 Table 1, epic 5 mission discussion) |
|---|---|---|---|
| Hepatitis positive | 351 | 351 | 336 (strict_v1) |
| Hepatitis negative | 15,181 | 16,919 (closed 15,181, open 1,738) | 13,883 (strict_v1) |
| Contested positive (unknown `conflict`) | 441 | 441 | 441 |
| Positive in posrich_v1 (positive + contested) | 792 | 792 | 777 |
| Unknown, all reasons | 9,863 | 8,125 | 11,176 (strict_v1) |
| Samples that offer hepatitis (n) | 25,395 | 25,395 | not in a record |
| Samples with a hepatitis state | 15,532 | 17,270 | not in a record |

Table 1. Hepatitis under the two policies on index v2, against index v1 (n = samples; a sample has one
hepatitis row). Positives rose by 15 (+4.5%) and negatives by 1,298 (+9.4%) from v1 to v2 (strict_v1);
the cause was not traced (index v2 differs from v1 in its skips, see [sample_label_index_v2](sample_label_index_v2.md)).
Contested positives did not change. Unknown on v2 (strict_v1): quality skip 2,516, no answer 5,168, no
closure 1,738 and the 441 contested; loose_v1 has no "no closure" (those 1,738 are open negatives).
Positives are 351 under strict_v1 and loose_v1 alike: no conformance check fails for a positive.

### Positives by pass

| Positives (samples) | strict_v1 and loose_v1 (n = 351) | Share, % |
|---|---|---|
| Choice pass only (project 35 gives; polygon pass has no task on the sample or answers none) | 3 | 0.9 |
| Polygon pass only (projects 7, 14, 36 give; choice pass has no task or answers none) | 311 | 88.6 |
| Both passes give (agree) | 37 | 10.5 |
| With a polygon (a pixel target exists) | 348 | 99.1 |

Table 2. Hepatitis positives by the pass that gives them (n = 351). The strict_v1 and loose_v1 positives
are the same samples in count and in these splits. Before any policy, over all 25,395 samples that offer
hepatitis, the choice pass gives on 376 samples, the polygon pass on 456 and both on 37 (choice only 339,
polygon only 419); the differences to the 351 positives are the contested ones and quality-skipped samples.

### Samples left out by DEC-139 rule 4

| Direction (samples) | Left out, not quality-skipped | Also on quality-skipped samples | Strict_v1 contested positives |
|---|---|---|---|
| Choice pass gives, polygon pass present and does not | 333 | 3 | 333 |
| Polygon pass gives, choice pass present and does not | 108 | 0 | 108 |
| **Total** | **441** | 3 | **441** |

Table 3. Samples left out by DEC-139 rule 4 (samples whose choice pass and polygon pass disagree on hepatitis are left out), both directions, and the strict_v1 contested positives (n = samples).
**They are the same 441 samples: in the set left out and not in the contested set, 0; in the contested set
and not in the set left out, 0.** loose_v1 contested (441) and the posrich_v1 `given_contested` (441) are
the same samples. 3 more samples meet DEC-139 rule 4 but carry a quality skip, so every policy already has them
as unknown; counted with them the rule names 444. The contested pairs are one pair of projects: every
choice-side give is project 35 and every polygon-side give is project 36; they lie in 4 datasource groups. The 333 and 108 compare with DIS-077 Table 1 (the epic 5 mission discussion; index v1, choice
and polygon pass on the same regions: choice only 335, polygon only 108, both 37): the same order of size,
different unit (regions against samples). Samples where both passes give: 37, all positives.

### Positives and negatives after DEC-139 rule 4

| Count (samples) | strict_v1 | loose_v1 |
|---|---|---|
| Positives | 351 | 351 |
| of them left out by DEC-139 rule 4 | 0 | 0 |
| Negatives | 15,181 | 16,919 |
| of them left out by DEC-139 rule 4 | 0 | 0 |
| Positives and negatives left after the rule | 351 and 15,181 | 351 and 16,919 |

Table 4. After DEC-139 rule 4 (samples whose two passes disagree are left out). A left-out sample has a giving task and a task that closes or leaves open, so
neither policy makes it a positive or a negative; the rule changes no count of Table 1.

### Datasource groups (per policy)

| Groups | strict_v1 | loose_v1 |
|---|---|---|
| With a hepatitis state | 55 | 55 |
| With a positive | 24 | 24 |
| With at least 5 positives | 17 | 17 |
| With at least 20 positives (positives in them) | 6 (228 of 351, 65.0%) | 6 (228 of 351, 65.0%) |
| With 1 to 4 positives | 7 | 7 |
| Largest group's share of the positives | 15.4% (54 of 351) | 15.4% (54) |
| Three largest groups' share of the positives | 41.3% | 41.3% |
| With a negative | 55 | 55 |
| With a positive and a negative | 24 | 24 |
| Largest group's share of the negatives | 19.9% (of 15,181) | 18.1% (of 16,919) |
| Groups with a choice-only / polygon-only / both-pass positive | 2 / 20 / 4 | 2 / 20 / 4 |

Table 5. Hepatitis over datasource groups. The six largest groups hold 54, 47, 44, 34, 26 and 23 positives.
Positives are in 24 of the 55 groups; 17 of them have at least 5.

### Positives per labeling project (a positive given in two projects counts in both)

| Labeling project | Role | Positives (n = 351) | Share, % |
|---|---|---|---|
| 14 | polygon pass | 280 | 79.8 |
| 35 | choice pass | 40 | 11.4 |
| 36 | polygon pass | 37 | 10.5 |
| 7 | polygon pass | 31 | 8.8 |

Table 6. Labeling projects behind the positives (strict_v1 and loose_v1 equal). Project pairs: 14 alone 280,
7 alone 31, 35 and 36 together 37, 35 alone 3. Project 14 gives 79.8% of the positives; projects 35 and 36, the
pair that DEC-139 (epic 5 mission) compares, share 37. A group split is also close to a project split (see the reading).

### Co-labels of the positives

| Label of the same sample (state) | strict_v1 (n = 351): positive / negative / no row | loose_v1 (n = 351): positive / negative / no row |
|---|---|---|
| `hepatic_cirrhosis` | 0 / 345 / 6 | 0 / 351 / 0 |
| `hepatic_precirrhosis` | 0 / 37 / 314 | 0 / 37 / 314 |
| `hepatic_steatosis__0` | 1 / 315 / 35 | 1 / 339 / 11 |
| `hepatic_steatosis__1` | 17 / 315 / 19 | 17 / 323 / 11 |
| `hepatic_steatosis__2` | 3 / 314 / 34 | 3 / 336 / 12 |
| `hepatic_steatosis__3` | 0 / 315 / 36 | 0 / 340 / 11 |
| Any steatosis grade 1 to 3 positive | 20 | 20 |
| Any co-label row missing (all six absent) | 6 | 0 |

Table 7. Other diffuse labels on the 351 positives, each label in the presence table of the same policy
("positive" includes `positive_grade_mismatch`; none occurs on a hepatitis positive). 5.7% of the
positives (20 of 351) also have a steatosis grade 1 to 3 positive (17 grade 1, 3 grade 2); none is
cirrhosis positive. Precirrhosis was labelled
on few samples: 314 positives have no row.

### Negatives in the four parts of DEC-103 rule 2 (epic 3 negatives)

| Part (samples) | strict_v1 negatives (n = 15,181) | Share, % | loose_v1 negatives (n = 16,919) | Share, % |
|---|---|---|---|---|
| Cirrhosis | 1,341 | 8.8 | 1,350 | 8.0 |
| Other diffuse disease | 8,784 | 57.9 | 8,845 | 52.3 |
| None | 4,605 | 30.3 | 4,605 | 27.2 |
| Not known | 451 | 3.0 | 2,119 | 12.5 |

Table 8. Hepatitis negatives in the four parts of DEC-103 rule 2 (epic 3 negatives: cirrhosis, other diffuse disease, none, not known; other labels read at strict_v1; for
loose_v1 the 1,738 open negatives mostly fall in "not known": 1,668 more than strict_v1). 66.7%
of strict_v1 negatives (10,125 of 15,181) have another diffuse disease (cirrhosis, steatosis grade 1 to 3
or precirrhosis); a hepatitis score must therefore separate hepatitis from steatosis and cirrhosis
livers, not only from healthy livers.

## Reading (counts only; no decision on data, labels, splits or metrics)

| Test part of at least 15% of the samples by whole groups, 2,000 draws, seed 0 | strict_v1 | loose_v1 |
|---|---|---|
| Universe (samples with a hepatitis state; groups) | 15,532; 55 | 17,270; 55 |
| Largest group's share of the universe | 19.4% | 17.7% |
| Test positives, median (5th to 95th percentile) | 58 (1 to 143) | 57 (1 to 142) |
| Test negatives, median (5th to 95th percentile) | 2,591 (2,265 to 4,607) | 2,944 (2,531 to 4,749) |
| Groups in the test part, median (5th to 95th percentile) | 10 (3 to 17) | 9 (3 to 17) |
| Draws with fewer than 10 / fewer than 30 test positives, % | 10.4 / 26.1 | 9.6 / 27.7 |
| Draws with no test positive, % | 5.0 | 5.0 |
| Positives left for training and validation at the median draw | 293 | 294 |

Table 9. Positives in a random test part of 15% by whole datasource groups, as in DEC-108 (epic 3 split) but as a sizing, not its method (n = 351 positives in 24 groups; the DEC-139 rule 6 bar is sensitivity at least 0.80, specificity at least 0.90). The
numbers differ little between the policies.

- **Positives and groups for a 15% test part.** A random test part by whole groups holds a median of 58
  positives (n of 351 positives), but a wide spread: 10% of the draws give fewer than 10 and 5% none,
  because 24 groups hold the positives and 6 of them hold 65%. A test part with at least a stated number of
  positives would need a rule on the groups; if the six groups with 20 or more positives were all in the
  test part, 123 positives would remain for training and validation.
- **The DEC-139 rule 6 bar** (epic 5 mission, provisional bar; sensitivity at least 0.80, specificity at least 0.90). Specificity has
  enough samples: about 2,600 negatives in a median test part, a 95% Wilson score confidence interval of about +-1.2 points
  at 0.90. Sensitivity has few: at a median 58 positives an observed 0.80 has a 95% Wilson score confidence interval of
  0.68 to 0.88, so the lower end is below 0.80; the lower end reaches 0.80 only when the observed value is
  higher: 0.914 (53 of 58) gives 0.814 to 0.963, while 0.90 on 50 positives (45 of 50) just misses it
  (0.786 to 0.957; 46 of 50 = 0.92 gives 0.812 to 0.968). With 20 positives an observed 0.90 has 0.70 to 0.97, with 10
  positives 0.60 to 0.98. A bar read as "the 95% confidence interval clears 0.80" looks reachable only with at least about 50
  test positives and an observed sensitivity of about 0.92 or more; a bar read on the point estimate is possible but weak. Whether the
  model can reach 0.80 / 0.90 cannot be read from counts: the labels have no clinical confirmation, the two
  passes have the lowest agreement of all labels (Cohen's kappa 0.055 on index v1 regions, DIS-077 Table 1, the epic 5 mission discussion),
  and 441 samples are left out by the disagreement, so the target is a reader's judgement on a small, group-concentrated set.
- **Mission rule** (a consequence in DEC-139, the epic 5 mission: "if the first count shows too few positives, the mission comes back
  to the user before any split is made"): the counts above are for the user; nothing is decided here.

## Hepatitis polygon size

| Measure (strict_v1 and loose_v1 positives with a polygon) | n | Median | 25th percentile | 75th percentile |
|---|---|---|---|---|
| Hepatitis polygon area, share of the crop | 348 | 18.3% | 12.8% | 26.6% |
| Hepatitis polygon area, share of the liver polygon of the same labeling task | 280 | 102.4% | 101.4% | 103.5% |
| Liver polygon area, share of the crop (same 280) | 280 | 18.4% | not computed | not computed |

Table 10. Hepatitis polygon size. Read from the polygon table (`labels/polygons_df.pkl`, read only, in memory, added to the
approved list on 2026-12-09). Polygon area by the shoelace formula in percent of the crop, summed over the hepatitis
polygons of the one labeling task that gives the positive (every one of the 348 positives has exactly one such task and at least
one hepatitis polygon; 370 hepatitis polygons in all). The 3 positives with a choice only have no polygon and are not in
the 348. **68 of the 348 had no liver polygon in that labeling task** (liver polygons of other tasks of the sample were not
used), so the liver share has n = 280. In 261 of the 280 the hepatitis polygon is larger than the liver polygon
(share above 100%): the hepatitis polygon is in practice the liver outline, slightly larger. A pixel target for
hepatitis is therefore nearly the whole liver, not a lesion. Polygons of one task were summed without removing
overlap.

## Not counted here

1. The counts per labeling project hold for the positives only; per-project negatives were not asked.

## Limitations

- Passes are taken from the labeling project, as DEC-139 (epic 5 mission) names them; "present" needs a closed or open
  answer, so a task that is visited and skipped does not count as disagreeing. A looser reading of "present"
  could add samples; not counted.
- The test-part reading is random orders of groups with a 15% sample threshold on the samples that have a
  state, not the epic 3 split procedure of DEC-108 in full.
- Samples are not patients: several samples can come from one patient; patients are not identified in the data.
