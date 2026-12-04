# Epic 10 geometry of the kidney finding outlines against the kidney outlines (261023_plain)

[TASK-417](../../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md)
(epic 10 geometry of the kidney finding outlines), [DEC-170](../../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md)
(epic 10 mission, kidney findings on ultrasound; accepted by the user on 2026-12-04; its rule 7 (the test unit is the datasource group) and rule 10 (diagnosis types in stages) need these numbers),
[DIS-097](../../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md)
(epic 10 mission discussion, whose fact F2 (a kidney outline from another labeling project sits on 99.6% of the finding crops; whether it agrees in space was not checked) this record checks). Exploratory.
Aggregates only; no images, file names, paths, datasource ids or other identifiers; counts 1 to 4 are
shown as "<5"; datasource groups are anonymous ranks (rank 1 holds the most finding crops of the five
findings; 40 groups hold at least one).

Computed on 2026-12-04 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), in memory, by `notebooks/data/e10-kidney-outline-geometry.ipynb` in the
code repo (branch `claude/dev02/data-t417-outline-geometry`, commit 21d03de; run time about 3 minutes).
Read (table list approved with TASK-417): the project dataset's taskcrops, polygons and flags tables, the
sample-label index v2 and the loose_v1 presence table on index v2 ([sample_label_presence](sample_label_presence.md)).
No table was written and no image was opened: every area comes from polygon coordinates.

Reporting checklists (CLAIM, STARD): not applicable. This is a measurement of drawn outlines: no model is
trained or evaluated, no split is made. No confidence intervals: the numbers are complete counts of the
dataset version, and the group spreads are descriptive (no test is used to decide anything).

## Method

- **Finding crop**: a sample (an image hash plus a crop box, [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
  cirrhosis sample set, rule 1) positive for one of the five kidney findings (stone `renal_calculus`,
  `nephritis`, `hydronephrosis`, cyst `nephrocystosis`, `renal_carcinoma`) under loose_v1 on index v2.
  There are about 3,600 crops and about 5,200 crop-finding pairs (a crop with two findings gives two pairs; 1,112
  crops carry two or more findings, [DIS-097](../../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md) F2).
- **Outline**: one polygon (one drawn shape). Coordinates are percent of the crop, so with the crop
  size in pixels (the box of the taskcrops table; image size is a column of the same table) every area
  and length can be read in pixels of the source image. This assumes the outline coordinates are
  percent of the crop box (not checked against an image).
- **Kidney outline from another labeling project**: the polygons with the label `kidney` of a labeling
  project other than the one that holds the finding outline. Several kidney polygons on a crop are
  united (Table 6 shows what they are).
- **Share inside** = area of (finding outline inside the kidney outline) / area of the finding outline.
  **Inside** (a word of this record) = share inside of at least 0.95 (my choice of threshold, to allow for hand-drawn edges;
  shares at 0.90 and 0.99 are in Table 2). **Area ratio** = finding outline area / kidney outline area.
- Areas are rasterised on the crop's own pixel grid (longest side capped at 800 cells). On a coarser grid
  (250 cells) the "inside" call agrees for 99.0% of 600 sampled pairs (largest change in a share 0.048), and the median area ratio changes by 2.3%.
- **Invalid outlines**: 0 finding outlines have fewer than 3 points or no area; 46 of 21,776 kidney outlines
  (0.2%) cross themselves. Leaving out the 17 pairs with a self-crossing outline or kidney outlines from more than one task changes the headline share
  inside (0.95) from 77.35% to 77.47% (0.1 points), so they stay in.
- **Not compared**: a pair is not compared when the crop has no finding outline (positive from a choice
  only) or no kidney outline from another labeling project.
- Datasource groups: the group rule of DEC-044 (rule 2); "groups with at least 10" are groups with 10 or more compared pairs of that finding.

## Results

### What could be compared

| Finding | Compared pairs |
|---|---|
| stone | 1,902 |
| nephritis | 1,495 |
| hydronephrosis | 1,268 |
| cyst | 352 |
| carcinoma | 144 |
| all five | 5,161 |

Table 1. Crop-finding pairs of the five kidney findings (loose_v1, index v2; about 5,200 pairs in all) that could be
compared with the kidney outline. About 15 pairs could not be compared, nearly all of them nephritis; no other
finding has 5 or more. They split between no finding outline (the labelers chose the finding without outlining it) and no kidney
outline of another labeling project, and each reason holds 5 or more. By crop (about 3,600 crops), about 15 have no comparable pair at all; the
rest, 3,592, have at least one.

### Share inside the kidney outline (scope item 1: share of the finding outline inside the kidney outline)

| Finding | Compared pairs | Median share | 10th percentile | Inside (>= 0.95): n | Inside (>= 0.95) share | >= 0.90 share | >= 0.99 share | Under half inside: n |
|---|---|---|---|---|---|---|---|---|
| stone | 1,902 | 1.000 | 0.973 | 1,770 | 0.931 | 0.961 | 0.861 | <5 |
| nephritis | 1,495 | 0.941 | 0.827 | 628 | 0.420 | 0.743 | 0.038 | 9 |
| hydronephrosis | 1,268 | 1.000 | 1.000 | 1,253 | 0.988 | 0.994 | 0.975 | <5 |
| cyst | 352 | 0.975 | 0.626 | 211 | 0.599 | 0.702 | 0.420 | 21 |
| carcinoma | 144 | 1.000 | 0.957 | 130 | 0.903 | 0.944 | 0.750 | <5 |
| all five | 5,161 | 1.000 | 0.891 | 3,992 | 0.773 | 0.888 | 0.618 | about 40 |

Table 2. Share of the finding outline's area that lies inside the kidney outline of another labeling
project, per finding (compared pairs; shares of n are of the row's compared pairs; complete counts,
no interval; shares of pairs with under half inside are left out, so that no count under 5 can be worked back out). By crop (n = 3,592 crops with a comparable pair), 2,454 crops (68.3%) have every finding
outline inside (share >= 0.95) and about 35 crops (about 1%) carry an outline with under half inside; about 15
crops could not be compared (Table 1).

Reading of Table 2: stone, hydronephrosis and carcinoma outlines lie inside the kidney outline for
90 to 99% of the pairs. The nephritis outline is the exception: only 42.0% are inside at 0.95 because the
outline is about the size of the kidney itself and spills over its edge (Tables 3 and 7); 74.3% reach 0.90. Cyst outlines
are inside for 59.9% and have the longest tail: 21 of the about 40 pairs under half inside are cysts and 9 are nephritis.

| Finding | Groups with a compared pair | Groups with at least 10 | Crops in those groups | Group medians of the share (lowest to highest) | Inside (>= 0.95) share per group (lowest to highest) |
|---|---|---|---|---|---|
| stone | 23 | 10 | 1,850 | 1.00 to 1.00 | 0.64 to 1.00 |
| nephritis | 33 | 19 | 1,436 | 0.81 to 0.98 | 0.01 to 0.83 |
| hydronephrosis | 25 | 10 | 1,235 | 1.00 to 1.00 | 0.93 to 1.00 |
| cyst | 24 | 5 | 287 | 0.63 to 1.00 | 0.00 to 0.88 |
| carcinoma | 16 | 3 | 103 | 1.00 to 1.00 | 0.94 to 1.00 |

Table 3. Share inside per datasource group, per finding: groups with at least 10 compared pairs only.
The pairs under half inside lie in 7 groups (nephritis) and 6 (cyst); the other findings have fewer than 5 such pairs. No single group causes them. For nephritis and cyst the share inside depends strongly on the group
(nephritis from 0.01 to 0.83 inside at 0.95), which is a drawing difference between groups, not a difference of disease (reading, not tested).

### Area ratio (scope item 2: finding outline area over kidney outline area)

| Finding | n | 5th | 25th | Median | 75th | 95th percentile | Share of pairs with ratio above 1 |
|---|---|---|---|---|---|---|---|
| stone | 1,902 | 0.020 | 0.032 | 0.048 | 0.088 | 0.169 | 0.000 |
| nephritis | 1,495 | 0.801 | 0.964 | 1.016 | 1.073 | 1.257 | 0.585 |
| hydronephrosis | 1,268 | 0.046 | 0.085 | 0.154 | 0.297 | 0.461 | 0.000 |
| cyst | 352 | 0.042 | 0.100 | 0.127 | 0.156 | 0.254 | 0.000 |
| carcinoma | 144 | 0.057 | 0.073 | 0.093 | 0.138 | 0.230 | 0.000 |

Table 4. Area ratio (finding outline area over kidney outline area), quantiles per finding, compared
pairs. The nephritis outline is as large as the kidney outline (median 1.016; larger than the kidney outline in 58.5% of pairs).

For hydronephrosis, the values are spread over a factor of 10 (5th to 95th percentile 0.046 to 0.461;
26 pairs between 0.01 and 0.03, 390 between 0.03 and 0.1, 539 between 0.1 and 0.3, 313 between 0.3 and 1).
That is enough spread to order, but the groups differ: in the 10 groups with at least 10 hydronephrosis pairs the
group medians run from 0.058 to 0.405 (median of the group medians 0.154), a difference between groups with p < 0.001 (Kruskal-Wallis), and
52.2% (95% CI 48.0 to 57.0%, bootstrap over crops, seed 0, 2,000 resamples) of the variance of log10 ratio lies between those same 10 groups (eta squared, n = 1,235 pairs). No table holds a hydronephrosis grade (F1 (nothing is graded) of DIS-097, the epic 10 mission discussion), so
whether the ratio follows severity or the drawing style of a group cannot be told here.

### Stone size (scope item 3: stone outline size in pixels and as a share of the kidney outline)

| Measure (largest outline of the crop) | n | Smallest | 5th | 25th | Median | 75th | 95th percentile | Under 5 px | Under 10 px |
|---|---|---|---|---|---|---|---|---|---|
| longest side of the bounding box, px | 1,902 | 18.1 | 57.2 | 84.0 | 101.5 | 119.2 | 155.7 | 0 | 0 |
| equivalent diameter, px | 1,902 | 11.2 | 40.8 | 57.7 | 68.0 | 79.1 | 108.5 | 0 | 0 |
| share of the kidney outline | 1,902 | not applicable | 0.020 | 0.032 | 0.048 | 0.088 | 0.169 | not applicable | not applicable |

Table 5. Stone outline size on the 1,902 stone crops with an outline and a kidney outline (largest
outline of the crop; over all 1,976 stone outlines the smallest is 18.1 px longest side and the median 99.8 px).
Pixels are pixels of the source image (crop box in image pixels). No stone outline is under 5 or under 10 pixels
across; the smallest is 18.1 px. The stones are not tiny at source resolution; at a model input of 256 pixels the median
stone (about 100 of 924 px of the crop's short side) would span about 28 px (arithmetic, not measured).

| Datasource group rank | Stone crops compared | Median longest side, px | Median crop short side, px | Median image height x width, px | Distinct image sizes |
|---|---|---|---|---|---|
| 1 | 952 | 105 | 924 | 924 x 1232 | 4 |
| 2 | 647 | 100 | 924 | 924 x 1232 | 7 |
| 3 | 59 | 122 | 553 | 553 x 800 | 5 |
| 4 | 58 | 83 | 512 | 512 x 512 | 2 |
| 5 | 25 | 111 | 770 | 770 x 1030 | 25 |
| 7 | 27 | 59 | 590 | 590 x 730 | 1 |
| 8 | 11 | 81 | 720 | 972 x 720 | 1 |
| 9 | 18 | 97 | 768 | 768 x 1024 | 3 |
| 10 | 34 | 42 | 338 | 610 x 840 | 1 |
| 11 | 19 | 227 | 1,024 | 2136 x 1024 | 6 |

Table 5b. Stone outline size and image size per datasource group (rank 1 holds the most finding crops of
all five findings; the 10 of 23 groups with stone crops that hold at least 10 compared stone crops; the ranks not listed hold fewer).
No group has a median stone under 10 pixels. The two largest groups (1,599 of 1,902 stone crops, 84%) share
the image size 924 x 1232.

### Outlines per finding on one crop (scope item 4: separate outlines per finding on one crop)

| Finding | Crops with an outline | One outline | Two or more | Share with two or more | Most on one crop |
|---|---|---|---|---|---|
| stone | 1,902 | 1,889 | 13 | 0.007 | 3 |
| nephritis | 1,502 | 1,496 | 6 | 0.004 | 2 |
| hydronephrosis | 1,268 | 1,257 | 11 | 0.009 | 2 |
| cyst | about 350 | about 340 | 13 | 0.037 | 4 |
| carcinoma | 144 | not shown | <5 | not shown | 2 |

Table 6. Separate outlines of one finding on one positive crop. One outline is the rule for every finding (96% to 99.6% for the four findings shown; carcinoma has fewer than 5 crops with more than one):
several stones or cysts on one crop are rare in the outlines. On the kidney: of about 11,170 crops with a kidney outline, 830 carry
one outline, about 10,200 carry two, 129 four and a few more; in all but <5 of the about 10,200 two-outline crops the smaller
outline (median 0.29 of the larger one's area) lies at least 95% inside the larger one, so the two are nested, not
two kidneys, and the union is the larger outline. What the inner outline marks is not recorded here.

### Hydronephrosis and nephritis on the same crop (scope item 5: how far the two outlines overlap)

| How the two outlines sit | Crops | Share of the 741 |
|---|---|---|
| hydronephrosis inside a nephritis outline that covers the whole kidney (at least 0.9 of hydronephrosis inside nephritis; nephritis at least 0.9 of the kidney) | 687 | 0.927 |
| hydronephrosis inside a smaller nephritis outline | 42 | 0.057 |
| partial overlap | 12 | 0.016 |

Table 7. The 741 crops (the three other cases of the outline sit, the same area with intersection over union at least 0.8, nephritis inside hydronephrosis, and almost no overlap, hold none of them) with hydronephrosis and nephritis together (all have both outlines): how far the two
outlines overlap. The share of the hydronephrosis outline inside the nephritis outline has median 1.00 (10th percentile 1.00);
the share of the nephritis outline inside the hydronephrosis outline has median 0.23 (10th to 90th percentile 0.09 to 0.44);
intersection over union has median 0.23. The nephritis outline is 1.01 of the kidney outline (median; 10th to 90th percentile 0.93 to 1.10) while
the hydronephrosis outline is 0.24 (0.09 to 0.44); the nephritis outline lies 0.95 inside the kidney outline (median).
The pattern is the same in all 6 groups with at least 10 of these crops: the first row holds 0.82 to 1.00 of each group's crops (ranks 1 to 5: 94 of 115, 167 of 181, 201 of 209, 88 of 91, 110 of 116; the sixth group, 13 of 13).

## Reading

For the model task definition topic (the epic 10 task: one score per finding, outlines, the kidney
outline, the area ratio):

- The kidney outline can serve as a region for the focal findings. Stone, hydronephrosis and carcinoma
  outlines lie inside it for 90 to 99% of the pairs; for hydronephrosis the median share inside is 1.00. A
  kidney crop from the kidney outline plus a margin of a few percent holds the finding in nearly all cases. Cysts are the
  weak case (59.9% inside; 6 groups hold the 21 low pairs).
- The `nephritis` outline is a drawing of the whole kidney (area ratio median 1.016, larger than the kidney outline
  in 58.5% of pairs), not a localised area. An outline score for it measures the kidney outline, not a lesion;
  a score per image fits it, an outline score does not.
- Stones are not tiny at source resolution (smallest outline 18.1 px, none under 10 px; median 101.5 px,
  4.8% of the kidney outline area); a size floor of 5 or 10 pixels removes nothing. Whether they stay visible after a
  resize to the model input is a separate question.
- The hydronephrosis area ratio has a wide spread, so it could order severity within a datasource group, but 52% (95% CI 48 to 57%, 10 groups) of
  its variance lies between groups. Cut points set on all groups together would mostly sort by group. A grade table
  is needed to test the ratio as a severity (DEC-170 rule 10, diagnosis types in stages).
- Outlines per crop are one in 96 to 99.6% of the crops; a count of stones or cysts per crop is not a usable target.

For the reference standard and reader ambiguity topic:

- 741 crops carry hydronephrosis and nephritis together, but the two outlines do not mark two
  places: the hydronephrosis outline lies inside the nephritis outline on 729 of 741 crops (98.4%), and on 687 (92.7%) the
  nephritis outline covers the whole kidney. Each of the two labeling projects drew its own outline, so this co-occurrence says that
  the nephritis labelers outlined the whole kidney when the kidney showed hydronephrosis, among other findings
  (reading; no reader notes survive, F1 (what 261023 holds for the kidney) of DIS-097). A nephritis positive on those crops is therefore a statement about the
  kidney as an organ, and nephritis and hydronephrosis are not two independent findings there.
- Nephritis outlines differ between datasource groups (share inside at 0.95 from 0.01 to 0.83 per group). The drawing habit differs by group, which is an ambiguity of the reference standard that no table here resolves.

Not done here: reading the kidney outline against the finding outline for the about 15 crops that could not be compared,
a check of the outline coordinates against the image (no image is opened), and any grade or severity table (none exists).
