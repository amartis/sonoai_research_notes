# Epic 9 outline agreement: the labeler's tumor outline of 261023_plain against the masks of BUSI

[TASK-432](../../../backlog/tasks/task-432%20-%20Epic-9-outline-agreement-the-labelers-tumor-outline-of-261023-against-the-masks-of-the-public-set-BUSI-on-the-copied-images-overlap-per-image-by-class-and-lesion-size-dataset-record-DEC-173-rule-1.md) (epic 9 outline agreement),
[DEC-173](../../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard and reader
ambiguity; rule 1: on 261023 the labeler's outline is the outline reference),
[public_match_e9.md](public_match_e9.md) (the fingerprint match of [TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), epic 9 fingerprint match, whose exact matches give the pairs).
Aggregates only: no images, file names, paths, datasource ids or other identifiers; small counts are shown as they are
([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts in committed text; the "<5" wording of the task's acceptance check 4 is superseded). Exploratory: no model, no split.

Computed on 2026-12-09 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style
for local research) by `notebooks/data/e9-outline-agreement.ipynb` (code repo, branch `claude/dev01/data-t432-outline-agreement`).
Tables read (the list of the task): taskcrops, polygons, the sample-label index v2 (one row per sample and label with the labeler's
answers counted), the strict_v1 presence table v2 (per sample and label: positive, negative or no state, and whether a polygon exists), the
public breast image match table (TASK-402); BUSI mask files in memory. No table written, nothing decoded to disk, no ultrasound image file opened or shown.

## Method

- **Terms.** **Outline agreement** = Dice and intersection over union (IoU) of the labeler's tumor outline against the BUSI mask of the
  same image (BUSI: Al-Dhabyani et al., "Dataset of breast ultrasound images", Data in Brief 28, 2020, article 104863,
  [doi:10.1016/j.dib.2019.104863](https://doi.org/10.1016/j.dib.2019.104863), DOI checked against the PubMed and PMC listing). **No outline** = the labeler gave
  no tumor outline on the image: answered "no breast disease", or the image has no tumor state (skipped). A **BUSI mask** is the tumor
  shape file of BUSI; a normal image has an empty one. `np_md5_c3` is the hash of the decoded pixels used for the exact match.

- **Pairs.** The 780 BUSI images are all exact copies (equal `np_md5_c3`) of 779 samples of 261023 (two BUSI images share one pixel hash, so one sample serves two images and counts twice: 2 of the 533 pairs below),
  in two datasource groups of 261023 (anonymous: group 1 with 722 samples, group 2 with 57). In all 779 samples the crop is the whole
  image, so the labeler's polygons (percent of the crop) are percent of the BUSI image. **Near matches:** BUSI has 376 near pairs on 288
  BUSI images, but all 288 are also exact copies and every near partner sample is itself an exact copy of a BUSI image; there is no
  near-only pair, so no Dice is computed on near matches.
- **Labeler's outline.** Outline = tumor polygons of the sample's labeling tasks, drawn filled on the image grid as the training code draws
  them (`targets.polygons_px`, PIL), several polygons united. A sample has an outline if strict_v1 gives tumor positive with polygon.
  Otherwise the sample is counted as no outline, by the labeler's answer (no breast disease; skipped, no tumor state).
  Outlines with zero polygon area: 0 of 541 (none had to be left out of Dice).
- **BUSI mask.** The mask files of the image, read in memory, threshold above 127, united when an image has more than one (17 images).
  All masks have the size of the image (0 pairs needed resizing; a nearest-neighbour resize was coded for that case).
- **Measures.** Dice = 2|A and B| / (|A| + |B|) and intersection over union (IoU) per image. Median Dice and median IoU, each with a 95% bootstrap interval
  (2,000 resamples of images, seed 0); shares with a 95% Wilson interval. Both treat images as independent, so intervals are too narrow
  where one datasource group dominates (group 1 holds 91% of the pairs) and for images of one patient (BUSI has no patient id here).
- **Dice cut-offs 0.5 and 0.8** are descriptive (a share of pairs below or above a round value), not thresholds from a validation.
- **Choices the task text left open (mine, reversible by re-running):** union of several outlines and of several masks; tumor size =
  mask area as a share of the image, in thirds of the pairs (cut points 2.8% and 8.8%); BUSI masks (not the outlines) give the size.

## Table 1: labeler's outline and BUSI mask present, per BUSI class (n = 780 BUSI images)

| BUSI class | Images | Outline and mask | Outline, empty mask | No outline, mask | No outline, empty mask |
|---|---|---|---|---|---|
| benign | 437 | 375 | 0 | 62 | 0 |
| malignant | 210 | 158 | 0 | 52 | 0 |
| normal | 133 | 0 | 8 | 0 | 125 |

Caption: which of the labeler's outline and the BUSI mask is present, per source class of BUSI (the class word of its folder). "No outline" is: labeler answered no breast
disease (96 benign or malignant images with a mask, 125 normal), or no tumor state (skipped, 18 malignant or benign images with a mask: 17 malignant, 1 benign).
Normal images have an empty mask (no tumor). 8 of 133 normal images (6.0%) carry a tumor outline of the labeler; 114 of 647 images with a tumor
mask (17.6%) have no outline, 96 of them "no breast disease". So the labeler agrees with the source on presence for 533 + 125 = 658 of 780 images (84.4%).

## Table 2: Dice of the labeler's outline against the BUSI mask (pairs with both: n = 533)

| Group | n | Dice median (95% CI) | Q1 to Q3 | IoU median (95% CI) | Dice below 0.5 (95% CI) | Dice 0.8 or more (95% CI) |
|---|---|---|---|---|---|---|
| All pairs | 533 | 0.88 (0.87 to 0.89) | 0.77 to 0.92 | 0.78 (0.77 to 0.79) | 9.9% (7.7 to 12.8) | 71.1% (67.1 to 74.8) |
| Class benign | 375 | 0.90 (0.89 to 0.91) | 0.84 to 0.93 | 0.82 (0.80 to 0.83) | 5.6% (3.7 to 8.4) | 83.5% (79.4 to 86.9) |
| Class malignant | 158 | 0.76 (0.72 to 0.80) | 0.56 to 0.86 | 0.62 (0.56 to 0.67) | 20.3% (14.7 to 27.2) | 41.8% (34.4 to 49.6) |
| Third small (mask under 2.8% of the image) | 178 | 0.88 (0.87 to 0.88) | 0.82 to 0.90 | 0.78 (0.77 to 0.79) | 3.4% (1.6 to 7.2) | 80.3% (73.9 to 85.5) |
| Third middle | 177 | 0.89 (0.87 to 0.90) | 0.72 to 0.92 | 0.80 (0.77 to 0.82) | 11.3% (7.4 to 16.8) | 68.9% (61.8 to 75.3) |
| Third large (above 8.8%) | 178 | 0.87 (0.84 to 0.91) | 0.69 to 0.94 | 0.77 (0.73 to 0.83) | 15.2% (10.6 to 21.2) | 64.0% (56.8 to 70.7) |
| Datasource group 1 | 484 | 0.88 (0.87 to 0.89) | 0.78 to 0.92 | 0.79 (0.78 to 0.80) | 10.3% (7.9 to 13.4) | 72.5% (68.4 to 76.3) |
| Datasource group 2 | 49 | 0.83 (0.78 to 0.85) | 0.68 to 0.88 | 0.71 (0.64 to 0.74) | 6.1% (2.1 to 16.5) | 57.1% (43.3 to 70.0) |
| Images with more than one mask | 17 | 0.85 (0.75 to 0.89) | 0.75 to 0.89 | 0.74 (0.60 to 0.80) | 5.9% (1.0 to 27.0) | 58.8% (36.0 to 78.4) |

Caption: Dice per image, labeler outline against the united BUSI masks, on exact copies (BUSI images with a tumor mask and an outline;
n per row, rows overlap). 9 of the 533 pairs (1.7%) share no pixel (Dice 0). The 516 images with one mask give the same result as all
(median 0.88). Median CIs (Dice and IoU): bootstrap; shares: Wilson. The 0.5 and 0.8 cut-offs are descriptive. Thirds are of the 533 pairs. The small group 2 and the 17 multi-mask images are too small for more than a rough reading.

## Table 3: Dice by class and third of tumor size (n = 533)

| Class, third | n | Dice median (95% CI) | Dice below 0.5 (95% CI) | Dice 0.8 or more (95% CI) |
|---|---|---|---|---|
| benign, small | 169 | 0.88 (0.87 to 0.88) | 2.4% (0.9 to 5.9) | 82.8% (76.4 to 87.8) |
| benign, middle | 116 | 0.91 (0.90 to 0.92) | 4.3% (1.9 to 9.7) | 87.9% (80.8 to 92.7) |
| benign, large | 90 | 0.94 (0.92 to 0.94) | 13.3% (7.8 to 21.9) | 78.9% (69.4 to 86.0) |
| malignant, small | 9 | 0.73 (0.69 to 0.89) | 22.2% (6.3 to 54.7) | 33.3% (12.1 to 64.6) |
| malignant, middle | 61 | 0.69 (0.66 to 0.75) | 24.6% (15.5 to 36.7) | 32.8% (22.3 to 45.3) |
| malignant, large | 88 | 0.80 (0.76 to 0.84) | 17.0% (10.6 to 26.2) | 48.9% (38.7 to 59.1) |

Caption: Dice median (bootstrap 95% CI) and shares of pairs below 0.5 and at 0.8 or more (Wilson 95% CI), by class and third of tumor size (n per row; 9 to 169 pairs; the malignant small cell is too small to read, its intervals are wide). Malignant tumors are
larger (median mask share 11.1% of the image against 3.2% for benign), so the thirds mix with the classes; the class gap
remains inside the middle and large thirds.

## Reading for the metrics topic ([TASK-406](../../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md), epic 9 metrics)

This is a reading, not a decision; no outline level or ceiling is set here.

- **Shape.** The labeler's outlines and the BUSI masks overlap well on benign tumors (median Dice 0.90, 5.6% of pairs below 0.5)
  and less on malignant tumors (median 0.76, 20.3% below 0.5). Over all pairs the median is 0.88 Dice and 0.78 IoU. A model's Dice on
  261023 outlines is therefore measured against a reference whose two outlines of the same tumor already differ by about this much; how that
  weighs on the metric is for TASK-406.
- **Presence.** 114 of 647 images with a BUSI tumor mask (17.6%) have no labeler outline (96 "no breast disease", 18 skipped), and 8 of 133
  normal images (6.0%) have a tumor outline. A task that takes outline presence as the label inherits this disagreement.
- **Limits.** The BUSI masks are one team's outlines, not a truth: this compares two sets of outlines, not accuracy. One public set, two
  datasource groups, group 1 holds 91% of the pairs. BUSI images are small (median 474 x 564 px; the labeler's polygons are drawn in percent
  of the image). Intervals ignore clustering by patient (BUSI has no patient id here; several images of one patient are likely but unverified)
  and BUSI is reported to hold duplicated and questionable images (a letter to the editor of the BUSI paper, doi:10.1016/j.dib.2023.109247, unverified here),
  so the intervals are too narrow. One labeler, so no spread between labelers is measured.
