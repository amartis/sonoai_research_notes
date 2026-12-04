# Epic 10 kidney labels on sample-label index v2 (261023_plain)

[TASK-416](../../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md)
(epic 10 kidney count), [DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)
(epic 10 mission, kidney findings on ultrasound; accepted by the user on 2026-12-04),
[DIS-097](../../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md)
(epic 10 mission discussion, whose facts F1 (what 261023 holds for the kidney) and F2 (several findings
on one image, and the kidney outline) this record repeats with code). Exploratory.
Aggregates only; no images, file names, paths, datasource ids or other identifiers; counts 1 to 4
are shown as "<5"; datasource groups are anonymous ranks (rank 1 is the largest of the kidney crops
that carry a finding or are finding-free, 48 datasource groups; see Tables 6 and 7).

Computed on 2026-12-04 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, by `notebooks/data/e10-kidney-counts.ipynb` in the code
repo (branch `claude/dev02/data-t416-kidney-counts`, commit 296afe4; the notebook was also run end to end as a notebook
on that commit and gives the same counts). Read (table list approved by the user for TASK-416): the project dataset's
taskcrops table, the sample-label index v2, and the presence tables of the presence policies strict_v1
and loose_v1 on index v2 ([sample_label_presence](sample_label_presence.md), policies of
[DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md), the first presence policies).
The policy posrich_v1 has no table on index v2: it was run in memory (`sonoai.data.presence.apply_policy`);
loose_v1 was run again the same way and equals the stored table (kidney and liver rows). No table was written.

Reporting checklists (CLAIM, STARD): not applicable. This is a count of labels: no model is trained
or evaluated, no split is made. No confidence intervals except where a share or a kappa is an estimate
(Table 10); the other numbers are complete counts of the dataset version, except Tables 8 and 9, which are
simulations (2,000 assignments).

## Method

- **Crop** (DIS-097's word for the sample): an image hash plus a crop box
  ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), cirrhosis sample set, whose rules 1 and 2
  define the sample and the datasource group), from `sonoai.data.sample_sets.build_samples`. All counts are crops.
  One image can carry two crops (two boxes); see "Exact duplicates".
- **States**: positive, negative or unknown (the crop has an index row for the label and no row in the presence
  table) as the presence policy gives them. Positive "with an outline" has `has_polygon` true; "choice only" is a
  positive from a per-image choice with no outline. A negative is "closed" when a labeler's closure answer
  (such as `hydronephrosis_absent`) gives it, and "open" when it rests on a visited task that left the label empty
  (loose_v1 and posrich_v1 only).
- **Finding labels**: `renal_calculus` (stone), `nephritis`, `hydronephrosis`, `nephrocystosis` (cyst) and
  `renal_carcinoma` (carcinoma). A **finding crop** has at least one positive finding label under loose_v1.
  A **kidney outline** is a positive `kidney` row with an outline. A **finding-free kidney** is a crop with a kidney
  outline and all five finding labels negative.
- **Labeling projects** are named by role: the own project of one finding (draws that finding only), the
  multi-finding outline project (2 projects; draw all five), the choice check project (2 projects; answer by choice
  only), and the anatomy projects (3; draw the kidney). A pair whose basis lies in two roles counts in both.
- **Contested** (posrich_v1 `given_contested`): one labeling task gives the finding and another answers closed or open.
- **Fold simulation**: universe = the 40 datasource groups with at least one finding crop (loose_v1 positives). For 3, 4 and
  5 folds, 2,000 random assignments (numpy `default_rng`, seed 0, a fresh generator per fold count and variant): the groups are
  put in random order and dealt round-robin, so folds differ by at most one group; every group is in the test split of one
  fold (rule 7 of DEC-170, point 7 (the test unit is the datasource group, and every group is tested once)). Per assignment
  and finding, the smallest number of positives in a fold; "best assignment found" has the largest smallest count over the
  five findings (ties: the larger sum). A second variant leaves the largest stone datasource group out of the universe. It reads how the datasource groups spread the
  findings; it is not a split proposal.

## Results

### Findings per presence policy

| Finding | Policy | Positives | Negatives, closed | Negatives, open | Unknown | Index rows |
|---|---|---|---|---|---|---|
| stone | strict_v1 | 1,903 | 8,926 | 0 | 3,744 | 14,573 |
| stone | loose_v1 | 1,903 | 8,926 | 3,123 | 621 | 14,573 |
| stone | posrich_v1 | 1,965 | 8,926 | 3,123 | 559 | 14,573 |
| nephritis | strict_v1 | 1,507 | 8,273 | 0 | 4,793 | 14,573 |
| nephritis | loose_v1 | 1,507 | 8,273 | 3,119 | 1,674 | 14,573 |
| nephritis | posrich_v1 | 1,826 | 8,273 | 3,119 | 1,355 | 14,573 |
| hydronephrosis | strict_v1 | 1,268 | 9,590 | 0 | 3,713 | 14,571 |
| hydronephrosis | loose_v1 | 1,268 | 9,590 | 3,124 | 589 | 14,571 |
| hydronephrosis | posrich_v1 | 1,289 | 9,590 | 3,124 | 568 | 14,571 |
| cyst | strict_v1 | 354 | 10,527 | 0 | 3,691 | 14,572 |
| cyst | loose_v1 | 354 | 10,527 | 3,124 | 567 | 14,572 |
| cyst | posrich_v1 | 363 | 10,527 | 3,124 | 558 | 14,572 |
| carcinoma | strict_v1 | 144 | 10,731 | 0 | 3,695 | 14,570 |
| carcinoma | loose_v1 | 144 | 10,731 | 3,124 | 571 | 14,570 |
| carcinoma | posrich_v1 | 153 | 10,731 | 3,124 | 562 | 14,570 |

Table 1. The five kidney finding labels of 261023, index v2 (crops), per presence policy. Index rows are the crops with an
index row for the label (a labeling task visited them). Crops with at least one finding positive: 3,606 under strict_v1 and
loose_v1, 3,934 under posrich_v1 (328 more, the contested crops). The positives are the same under strict_v1 and loose_v1;
posrich_v1 adds only the contested pairs (62, 319, 21, 9 and 9 for the five findings in the order of the table). No pair is a grade mismatch ("positive_grade_mismatch", a presence state for steatosis grade labels, where two labelers' gradings differ by one level; none here).
Almost all positives have an outline: the positives from a per-image choice with no outline are under 0.5% of the positives of a finding under strict_v1 and loose_v1 and under 1% under posrich_v1 (not split further here). The share of closed
negatives among the negatives under loose_v1 is 74.1% (stone), 72.6% (nephritis), 75.4% (hydronephrosis), 77.1% (cyst) and 77.5% (carcinoma).

| Finding | Own project: positive | Own project: negative | Multi-finding outline project: positive | Multi-finding outline project: negative | Choice check project: positive | Choice check project: negative (loose_v1 only) |
|---|---|---|---|---|---|---|
| stone | 1,856 | 8,254 | 46 | 672 | 47 | 3,795 |
| nephritis | 1,395 | 7,918 | 107 | 355 | 112 | 3,474 |
| hydronephrosis | 1,253 | 8,848 | 15 | 742 | 15 | 3,866 |
| cyst | 346 | 9,766 | 8 | 761 | 8 | 3,885 |
| carcinoma | about 140 | 9,966 | <5 | 765 | <5 | 3,889 |

Table 2. Pairs per labeling project role of the basis (loose_v1; the labeled tasks a presence row rests on; a pair with
basis in two roles counts in both, so the columns add to more than Table 1). The own projects hold 98% of the positives for
stone (1,856 of 1,903) and 93% for nephritis. Under strict_v1 the same positives and the same negatives stand for the own
and multi-finding projects, and the choice check projects give no negative (the open negatives of loose_v1 only).

### Finding-free kidneys

| Count (crops) | strict_v1 | loose_v1 | posrich_v1 |
|---|---|---|---|
| Kidney outline | 10,799 | 10,799 | 10,943 |
| ... with at least one finding positive | 3,593 | 3,593 | 3,907 |
| ... finding-free (all five negative) | 6,202 | 6,214 | 6,277 |

Table 3. Kidney outlines and finding-free kidneys per policy (crops). Of the 10,799 kidney outline crops (loose_v1), 3,593 carry a
finding, 6,214 are finding-free and 992 have no positive finding and at least one finding unknown (stone 63, nephritis 1,027,
hydronephrosis 37, cyst 12, carcinoma 22 unknown among the 10,799; all five known for 9,683 crops). All 10,799 kidney positives have an outline. The 6,202 finding-free kidneys of
strict_v1 are the loose_v1 ones with all five negatives closed; the 12 others have an open negative for every finding (the same 12 crops). Per finding, among the 6,214: 6,202 closed and 12 open.
The negatives of the finding-free kidneys rest on the own projects (5,914 crops for each finding), the multi-finding outline projects (288) and the choice check projects (300); the roles overlap. A liver label is positive on 3,995 of the 6,214 (64%).

### Several findings on one crop

| | stone | nephritis | hydronephrosis | cyst | carcinoma |
|---|---|---|---|---|---|
| stone | 1,903 | 430 | 480 | 145 | 60 |
| nephritis | 430 | 1,507 | 741 | 56 | 86 |
| hydronephrosis | 480 | 741 | 1,268 | 31 | 77 |
| cyst | 145 | 56 | 31 | 354 | 6 |
| carcinoma | 60 | 86 | 77 | 6 | 144 |

Table 4. Crops carrying both findings (loose_v1 positives); the diagonal is the finding's own count. Of the 3,606 finding crops, 2,494 carry
one finding, 737 two, 293 three and 82 four or five: 1,112 (31%) carry two or more, 375 three or more. The share of a finding's crops that also carry another
finding is 36% (stone), 57% (nephritis), 69% (hydronephrosis), 51% (cyst) and 63% (carcinoma).

| Finding | Crops | Liver positive on the same crop | Share |
|---|---|---|---|
| stone | 1,903 | 748 | 39% |
| nephritis | 1,507 | 608 | 40% |
| hydronephrosis | 1,268 | 601 | 47% |
| cyst | 354 | 52 | 15% |
| carcinoma | 144 | 83 | 58% |
| any of the five | 3,606 | 1,365 | 38% |

Table 5. A liver label on the same crop as a finding (loose_v1; the liver label is positive).

### Concentration and the whole-datasource-group folds

| Finding (loose_v1 positives) | n | Datasource groups with it | Largest datasource group's share | Largest three groups' share | Groups with at least 10 | Groups with at least 25 |
|---|---|---|---|---|---|---|
| stone | 1,903 | 23 | 0.50 | 0.87 | 10 | 7 |
| nephritis | 1,507 | 33 | 0.21 | 0.46 | 19 | 13 |
| hydronephrosis | 1,268 | 25 | 0.39 | 0.75 | 10 | 6 |
| cyst | 354 | 24 | 0.38 | 0.70 | 5 | 4 |
| carcinoma | 144 | 16 | 0.31 | 0.72 | 3 | 3 |
| any of the five | 3,606 | 40 | 0.37 | 0.66 | 22 | 16 |
| finding-free kidney | 6,214 | 42 | 0.19 | 0.42 | 35 | 28 |

Table 6. Concentration of the findings and of the finding-free kidneys in datasource groups (crops). 48 datasource
groups hold a finding crop or a finding-free kidney. The largest stone datasource group is rank 1 (the largest of the 48): it holds 952
stone, 138 nephritis, 500 hydronephrosis, 136 cyst and 28 carcinoma crops and 515 finding-free kidneys.

| Rank of datasource group | Stone | Nephritis | Hydronephrosis | Cyst | Carcinoma | Any of the five | Finding-free |
|---|---|---|---|---|---|---|---|
| 1 | 952 | 138 | 500 | 136 | 28 | 1,334 | 515 |
| 2 | 11 | 79 | 0 | 0 | 0 | 90 | 1,195 |
| 3 | 647 | 213 | 241 | 65 | 44 | 743 | 343 |
| 4 | 0 | 72 | 0 | 46 | 0 | 118 | 745 |
| 5 | 27 | 24 | 14 | 15 | 31 | 101 | 659 |
| 6 to 10 (5 groups) | 105 | 398 | 253 | 15 | 15 | 503 | 1,453 |
| 11 to 48 (38 groups) | 161 | 583 | 260 | 77 | 26 | 717 | 1,304 |

Table 7. Crops per finding and datasource group (anonymous rank), loose_v1. Ranks 6 to 48 are summed so that no cell is under 5; the per-rank table is in the notebook.
Ranks 12 and 13 hold 168 to 174 finding crops each and no finding-free kidney.

| Folds | Finding | Smallest test-split positives, median | 5th to 95th percentile | Draws with fewer than 10 | Best assignment found |
|---|---|---|---|---|---|
| 3 | stone | 94 | 32 to 177 | 0% | 165 |
| 3 | nephritis | 306 | 131 to 449 | 0% | 365 |
| 3 | hydronephrosis | 141 | 23 to 328 | 0.5% | 246 |
| 3 | cyst | 43 | 17 to 88 | 0.4% | 57 |
| 3 | carcinoma | 17 | 5 to 42 | 19.2% | 47 |
| 4 | stone | 48 | 13 to 95 | 2.2% | 91 |
| 4 | nephritis | 159 | 69 to 291 | 0% | 327 |
| 4 | hydronephrosis | 35 | 9 to 158 | 5.8% | 177 |
| 4 | cyst | 21 | 8 to 44 | 8.4% | 28 |
| 4 | carcinoma | 7 | <5 to 18 | 62.0% | 28 |
| 5 | stone | 27 | 5 to 59 | 10.8% | 45 |
| 5 | nephritis | 92 | 40 to 196 | 0.05% | 162 |
| 5 | hydronephrosis | 17 | <5 to 57 | 21.9% | 52 |
| 5 | cyst | 13 | <5 to 26 | 29.6% | 20 |
| 5 | carcinoma | <5 | <5 to 11 | 90.9% | 15 |

Table 8. Folds over whole datasource groups, all 40 datasource groups with a finding (n of assignments = 2,000 per fold count, seed 0): the smallest number of
positives per finding in a fold (its test split). Percentiles are of the assignments, not a confidence interval. "Best assignment found" is the one assignment
(of 2,000) whose smallest count over the five findings is largest; its smallest count per finding is shown. All five findings with at least 10 positives in every fold: 80.4% of the
assignments at 3 folds, 35.5% at 4, 6.7% at 5; at least 25: 28.2%, 0.4% and 0%.

| Folds | Finding | Smallest test-split positives, median | 5th to 95th percentile | Draws with fewer than 10 | Best assignment found |
|---|---|---|---|---|---|
| 3 | stone | 74 | 29 to 117 | 0.2% | 94 |
| 3 | nephritis | 265 | 115 to 403 | 0% | 421 |
| 3 | hydronephrosis | 75 | 19 to 228 | 0.8% | 166 |
| 3 | cyst | 33 | 16 to 59 | 0.5% | 36 |
| 3 | carcinoma | 13 | <5 to 25 | 31.8% | 34 |
| 4 | stone | 40 | 12 to 71 | 3.1% | 38 |
| 4 | nephritis | 134 | 62 to 265 | 0% | 73 |
| 4 | hydronephrosis | 28 | 8 to 119 | 7.7% | 24 |
| 4 | cyst | 17 | 7 to 32 | 12.0% | 21 |
| 4 | carcinoma | 6 | <5 to 13 | 76.3% | 20 |
| 5 | stone | 21 | <5 to 46 | 15.8% | 31 |
| 5 | nephritis | 78 | 32 to 154 | 0.1% | 56 |
| 5 | hydronephrosis | 15 | <5 to 37 | 28.7% | 20 |
| 5 | cyst | 11 | <5 to 21 | 40.8% | 19 |
| 5 | carcinoma | <5 | 0 to 8 | 97.8% | 13 |

Table 9. The same simulation with the largest stone datasource group (rank 1) left out of the universe (39 groups; stone 951, nephritis 1,369, hydronephrosis 768, cyst 218,
carcinoma 116 positives left), 2,000 assignments per fold count. All five findings at least 10 in every fold: 67.6% of the assignments at 3 folds, 20.6% at 4, 1.5% at 5; at least 25:
4.7%, 0% and 0%. The best assignment is chosen for the largest smallest count over the five findings, so a finding can have a smaller count than in Table 8's best assignment,
and (nephritis at 4 and 5 folds) a smaller one than the median of other assignments.

Only the 3-fold design holds 10 or more test positives for every finding in most assignments (80.4%); at 4 and 5 folds carcinoma is the limit (median 7 at 4 folds, below 5 at 5 folds), then cyst and hydronephrosis.

### Two labeling tasks on the same finding, and contested crops

| Finding | Base: crops with two or more answers | Share agreeing (95% CI) | Disagree (contested) | Cohen's kappa (95% CI), about 780 crops with two different projects | Scott's pi (95% CI), about 880 crops with exactly two answers |
|---|---|---|---|---|---|
| stone | about 880 | 93.0% (91.1 to 94.5) | 62 | 0.57 (0.47 to 0.66) | 0.56 (0.46 to 0.66) |
| nephritis | about 880 | 63.9% (60.7 to 67.0) | 319 | 0.23 (0.19 to 0.27) | 0.15 (0.08 to 0.22) |
| hydronephrosis | about 880 | 97.6% (96.4 to 98.4) | 21 | 0.58 (0.39 to 0.73) | 0.58 (0.40 to 0.73) |
| cyst | about 880 | 99.0% (98.1 to 99.5) | 9 | 0.63 (0.37 to 0.84) | 0.66 (0.40 to 0.85) |
| carcinoma | about 880 | 99.0% (98.1 to 99.5) | 9 | 0.47 (0.13 to 0.73) | 0.47 (0.13 to 0.75) |

Table 10. Agreement of the labeling tasks that answered the same finding for the same crop (crops without a sample quality skip; an answer is given, closed or open; "agree" =
all answering tasks give it, or none does). The base is about the same 880 crops for every finding: about 780 crops answered by one multi-finding outline project task and one choice check project task, and about 100 crops
answered by two tasks of one own project (repeat labeling). The base crops lie in 7 datasource groups (the largest holds 41%). Share: Wilson interval over crops. **Cohen's kappa** (positive against absent, each rater with its own marginals)
is reported for the about 780 crops where the two raters are fixed and different (the multi-finding outline project against the choice check project). **Scott's pi** (both raters' marginals pooled; shown for comparison, and it is what the first run of this record reported as "kappa") is over all crops with exactly two answering tasks, where the same-project pairs
have no fixed rater order. Both intervals are bootstraps over crops (1,000 draws, seed 0) and ignore that the crops cluster in 7 datasource groups, so they are too narrow. The disagreeing crops are the contested crops of posrich_v1
(62, 319, 21, 9 and 9 pairs on 376 distinct crops, equal pair by pair). For stone, nephritis and hydronephrosis the disagreement is mostly a multi-finding outline project giving the finding that a choice check project did not (53 of 62, 310 of 319 and 16 of 21).

| Group of datasource groups (anonymous ranks) | Stone | Nephritis |
|---|---|---|
| Rank 11 | 14 | 103 |
| Rank 15 | 43 | 126 |
| Three other ranks (6, 24, 30) | 5 | 90 |

Table 11. Contested pairs (posrich_v1) per datasource group for stone and nephritis (crops; anonymous ranks; the three smallest groups are summed). Five datasource groups hold all contested stone and all
contested nephritis crops; the largest holds 69% of the contested stone and 40% of the contested nephritis pairs. The contested pairs of hydronephrosis, cyst and carcinoma (21, 9 and 9) lie in 3 datasource groups each;
the per-group split is not given because its cells are under 5.

### Skip states and quality rows

| Finding | Index rows (about) | Skipped crops (unknown, not a conflict) | Conflict (contested pairs) |
|---|---|---|---|
| stone | 14,570 | 559 | 62 |
| nephritis | 14,570 | 1,355 | 319 |
| hydronephrosis | 14,570 | 568 | 21 |
| cyst | 14,570 | 558 | 9 |
| carcinoma | 14,570 | 562 | 9 |

Table 12. Why the index rows without a presence row are unknown under loose_v1 (crops). "Conflict" is one task giving the finding while another answers closed or open (the contested pairs of Table 10); "skipped" are the
other unknown crops. Most skipped crops are a sample quality skip (the quality item is on the sample, so it skips every finding of that sample): at least 98% for stone, hydronephrosis, cyst and carcinoma, and about 40% for nephritis, whose own
project also has about 800 task skips. Task skips of the other four findings: fewer than 12 each; no group skip for any finding
([DEC-101](../../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), group skip and sample-label index v2). No finding crop has a quality item; 77 finding crops have a task skip or a group skip on a finding row.

### Kidney outline of each finding crop

| Source of the kidney outline (crops) | stone | nephritis | hydronephrosis, cyst and carcinoma (pairs) | any of the five (crops) |
|---|---|---|---|---|
| With a kidney outline, drawn in an anatomy project | all 1,903 | at least 99% of 1,507 | at least 99% of 1,766 | 3,593 of 3,606 |
| ... of these, the kidney also given by a choice check project (no outline there) | 47 | 103 | 25 | 155 |
| With a kidney outline drawn in a project that holds a finding | 0 | 0 | 0 | 0 |

Table 13. Where the kidney outline of a finding crop (loose_v1) comes from. Every kidney outline of a finding crop is drawn in an anatomy project, never in the project that holds the finding (the anatomy projects are
other labeling projects than the finding's). The 3,593 crops with an outline are 99.6% of the 3,606 finding crops; the other 13 have no usable outline. The finding-and-crop pairs where a choice check project also gives
the kidney label are 175 (47 + 103 + 25), on 155 crops; those are labels by choice, not outlines. Whether a kidney outline and a finding outline agree in space is not counted here (see [kidney_e10_outline_geometry](kidney_e10_outline_geometry.md)).

### Exact duplicates

The 9,820 kidney crops (finding or finding-free) have 9,713 distinct pixel hashes (`np_md5_c3_current`): 107 hashes are on two crops (214 crops; one image, two boxes),
each inside one datasource and one datasource group. Across datasource groups there is none, by construction (a shared hash joins the datasources into one group, rule 2 of DEC-044).
Of the 3,606 finding crops, 3,585 hashes are distinct and 21 hashes are on two finding crops (42 crops); 91 finding crops share a hash with a crop that is not a finding crop (another box on the same image).
On 5 of the duplicate hashes the two boxes carry different findings; 9 of the 6,214 finding-free kidneys share a hash with a finding crop. Re-saved or resized copies would not show in this check.

## Differences from DIS-097

| Item | DIS-097 | This record | Cause |
|---|---|---|---|
| Finding crops (stone, nephritis, hydronephrosis, cyst, carcinoma) | 1,903, 1,507, 1,268, 354, 144 | same | none |
| Crops with at least one finding; datasource groups | 3,606; 40 | 3,606; 40 | none |
| Finding-free kidneys; groups; largest share | 6,214; 42; 19.2% | 6,214; 42; 19.2% | none |
| Datasource groups with nephritis | 34 | 33 | 34 is the number of datasources with the finding; two of them are in one datasource group. The other findings agree (23, 25, 24, 16) |
| Largest and largest three shares; contested crops | as in DIS-097 Table 1 | same, cell by cell | none |
| Closed share of the negatives | 74 to 77% | 72.6 to 77.5% | nephritis (72.6%) and carcinoma (77.5%) lie just outside the rounded range |
| Pairs; 2 or more and 3 or more findings | 741, 480, 430, 145, 86; 1,112 and 375 | same | none |
| Kidney outline from another labeling project | 3,593 of 3,606 | 3,593 | none |
| Kidney outline "inside the finding projects" | 175 crops (4.9%) | 175 pairs on 155 crops, by choice, no outline | 175 is the number of finding-and-crop pairs; the kidney label there is a choice answer of a check project, not an outline |
| Liver label on the same crop | 39 to 58% (15% cyst) | 39, 40, 47, 58% (15% cyst) | none |

Table 14. Differences from DIS-097 (epic 10 mission discussion) facts F1 and F2. The test-split counts of F2 (41, 82, 13, 40 and 20 crops for hydronephrosis, nephritis, cyst, stone and carcinoma: the crops that the test split of the epic 1 anatomy split, upper-abdomen anatomy, holds) were not re-counted.

## Reading

- **Which findings can hold a bar under whole-group folds.** Taking 10 positives in every fold as a yardstick (the epic 9 breast count record, [breast_e9_counts](breast_e9_counts.md), counts the share of assignments with fewer than 10 test positives per class; 10 is a yardstick, not a metric chosen for epic 10), nephritis holds it in every
  fold at 3 and 4 folds in every assignment (33 groups, none above 21%), stone and hydronephrosis in most (stone below 10 in 0%, 2.2% and 10.8% of the assignments at 3, 4 and 5 folds, hydronephrosis 0.5%, 5.8%, 21.9%),
  cyst less (0.4%, 8.4%, 29.6%), and carcinoma only at 3 folds, and then in 81% of the assignments (below 10 in 19.2%; median 17; at 4 folds median 7, at 5 folds <5).
  The carcinoma count (144 crops in 16 groups, the largest three 72%) is the limit for the design. The "best assignment" shows a ceiling, not a fair expectation: the best 3-fold assignment gives 47 carcinoma and 57 cyst crops in the smallest fold.
- **Stone is one datasource group.** Rank 1 holds half of the stone crops (952 of 1,903), 39% of hydronephrosis and 515 finding-free kidneys. Leaving it out cuts the test positives
  (Table 9: stone median 74, 40 and 21 at 3, 4 and 5 folds) and makes 5 folds not workable for carcinoma (median <5, 97.8% of assignments under 10). A score of the whole set measures that group for stone and hydronephrosis;
  per-group scores need groups with both positives and negatives (datasource groups with at least 10 positives: 10 stone, 19 nephritis, 10 hydronephrosis, 5 cyst, 3 carcinoma).
- **Nephritis is the least agreed label.** Where two labeling projects answered the same crop the agreement is 63.9% (Cohen's kappa 0.23; Scott's pi 0.15) against 93% to 99% for the other findings (Cohen's kappa 0.47 to 0.63). The base is only about 880 crops in 7 datasource groups, and the disagreements are almost all a multi-finding
  outline project that gives the finding and a choice check project that does not: the two projects ask different questions (an outline against a choice), so this is an upper bound on how far a second human reader would differ, not a reader-to-reader number.
  The base of the human line of rule 11 of DEC-170 (point 11, benchmark, its first human line over crops that two labeling tasks answered) is therefore small and concentrated.
- **Several findings per crop.** 31% of finding crops carry two or more findings; 57% of nephritis and 69% of hydronephrosis crops carry another finding, so one score per finding is trained on overlapping crops (the pairs table is the base for the model task topic).
- **Kidney outline.** 99.6% of the finding crops have a kidney outline, all from the anatomy projects (a second labeling project, not the finding's); 6,214 finding-free kidneys exist, 6,202 of them with closed negatives for all five findings.
- **Duplicates.** No duplicate across datasource groups; 107 images have two crops. Crops are not independent samples of patients: there is no patient key.

What this record does not decide: which policy, positives and negatives a training set uses, how many folds, whether the largest stone group stays in the test split, which of the 10 positives is a bar, and how the contested crops are treated.
Those are the choices of the topic tasks of epic 10 ([DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)).
