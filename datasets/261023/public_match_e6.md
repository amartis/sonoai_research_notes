# Epic 6 fingerprint match: the four fatty liver public sets against 261023_plain

[TASK-380](../../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) (epic 6 public set fingerprint match),
[DEC-161](../../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) (epic 6 mission, hepatic steatosis;
rule 6: match the public sets to the 261023 images before any benchmark result),
[DEC-141](../../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) (the four fatty liver public sets
in the common box). Aggregates only: no images, file names, paths inside data roots, datasource ids or other
identifiers; counts 1 to 4 are shown as "<5". Exploratory count, no model, no split, no confidence interval:
all numbers are complete counts of the images involved.

Computed on 2026-12-04 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research) by `notebooks/data/e6-public-match.ipynb` in the code repo (branch
`claude/dev02/data-t380-public-match`, code repo commit 73ee008, the notebook). Tables read (list approved with the task): the 261023
image files (in memory, to fingerprint), the taskcrops table, the four public sets (in memory). Tables written, both
new files in `261023_plain/derived/` ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table
once written is not changed): `project_fingerprints_261023_plain_df.pkl` (29,468 rows, one per image file) and
`public_image_match_v1_plain_df.pkl` and `.xlsx` (89,772 rows, 14 columns). The match table is what the epic 8
data catalog takes in later ([TASK-382](../../../backlog/tasks/task-382%20-%20Epic-8-feed-the-epic-6-public-image-match-table-into-the-data-catalog-as-image-match-relations-and-compare-it-with-the-catalogs-own-exact-and-near-matches-DEC-161-rule-6-DEC-159.md)).

## Method

- **Fingerprints** (same code as the epic 2 dedup step, `sonoai.scraping.roboflow.dedup` and `fingerprint`):
  `np_md5_c3` is the hash of the decoded pixels (grey images count as 3 channels); the dHash is a 64-bit
  difference hash, taken as stored and with the EXIF orientation applied. The 261023 run took 660 s for 29,468
  image files (0 not decodable). Public images: n = 2,993 (Byra 550, BEHSOF 1,669, Bangladesh set 87, Kaggle
  normal/mild/severe upload 687), 0 not decodable; Byra frames come from the `.mat` array (10 per patient) and are
  hashed as the project hashes its pixels. Nothing was decoded to disk.
- **261023 side**: an image is one distinct `np_md5_c3_current` of the taskcrops table (29,320 images; 143,152
  crops). A **sample** is one image hash plus crop box ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
  rule 1): 31,104 samples. A **datasource group** joins datasources that share an image hash (DEC-044 rule 2): 72
  datasources, 70 datasource groups. All 29,468 fingerprinted files are images of the taskcrops table.
- **Exact**: equal `np_md5_c3`. **Near**: a dHash (stored or oriented) within Hamming distance 4 (epic 2 default)
  of a 261023 dHash; the smallest of the four distances is kept. The exact match on the original `np_md5_c3`
  column of taskcrops gives the same result as on `np_md5_c3_current` for every exact match (n = 2,763 of 2,763 exact public images).
- **Terms**: *exact match* and *near match* follow the glossary proposals T371-1 (near image match, epic 8) and
  T208-1 (project fingerprint table, epic 2) in `docs/glossary/proposals.md`. A **public set** (proposed term T380-1)
  is a downloaded public dataset of images kept in the common box, here one of the four fatty liver public sets of
  DEC-141. The **public image match table** (proposed term T380-2) is the table of this record, one row per public
  image and matched 261023 image.
- A public image counts as **exact** if any 261023 image is exact; **near only** if it has near matches but no
  exact one; **none** otherwise.

## Table 1: public images matched to 261023 images, per public set and class

| Public set | Class | Images | Exact | Near only | None |
|---|---|---|---|---|---|
| Byra | class 0 | 170 | 170 | 0 | 0 |
| Byra | class 1 | 380 | 380 | 0 | 0 |
| BEHSOF | NAFLD | 1,517 | 1,447 | 16 | 54 |
| BEHSOF | Non-NAFLD | 152 | 133 | 11 | 8 |
| Bangladesh set | normal | 11 | 11 | 0 | 0 |
| Bangladesh set | benign | 48 | 48 | 0 | 0 |
| Bangladesh set | malignant (folder spelling "malignent") | 28 | 28 | 0 | 0 |
| Kaggle upload | Normal | 217 | 174 | 0 | 43 |
| Kaggle upload | Mild | 243 | 198 | 0 | 45 |
| Kaggle upload | Severe | 227 | 174 | 0 | 53 |

Caption: public images of the four fatty liver public sets by match to the 261023 images (n = 2,993 public
images). Exact: equal `np_md5_c3`. Near only: no exact match, a dHash within Hamming distance 4. Totals per set:
Byra 550 exact; BEHSOF 1,580 exact, 27 near only, 62 none; Bangladesh set 87 exact; Kaggle upload 546 exact, 0 near
only, 141 none. Byra class values 0 and 1 as in the file (meaning not checked against the paper, see its dataset
record).

## Table 2: what the matches touch in 261023

| Public set | Exact: 261023 images = samples | Exact: datasources | Exact: datasource groups | Exact: crops | Exact and near: samples | Exact and near: datasources | Exact and near: groups |
|---|---|---|---|---|---|---|---|
| Byra | 544 | <5 | <5 | 6,637 | 636 | 5 | <5 |
| BEHSOF | 1,559 | <5 | <5 | 12,710 | 1,559 | <5 | <5 |
| Bangladesh set | 87 | <5 | <5 | 614 | 181 | 5 | 5 |
| Kaggle upload | 425 | 5 | 5 | 1,808 | 1,171 | 8 | 8 |
| Byra and BEHSOF | 2,103 | <5 | <5 | 19,347 | 2,195 | 6 | <5 |
| All four | 2,567 | 9 | 7 | 21,441 | 3,416 | 14 | 12 |

Caption: 261023 samples, datasources, datasource groups and crops matched by each public set (n = 31,104 samples,
72 datasources, 70 datasource groups, 143,152 crops in 261023). Every matched image holds one sample, so samples
equal images. The 550 Byra images hold 544 distinct hashes (6 repeats inside the file), so 544 samples. "Exact and
near" adds the 261023 images that are near to any public image, including those near to a public image that
also matched exact.

**Share of each touched group matched** (Table 2b: groups by the share of their samples that matched, counts only):

| Share of the group's samples matched | Byra and BEHSOF, exact | All four sets, exact | All four sets, exact and near |
|---|---|---|---|
| up to 0.05 | 0 | 0 | <5 |
| above 0.05 to 0.25 | 0 | <5 | <5 |
| above 0.25 to 0.5 | 0 | <5 | 6 |
| above 0.5 to 1.0 | <5 | <5 | <5 |
| Groups touched | <5 | 7 | 12 |

Caption (Table 2b): datasource groups touched, by the share of their samples matched (n = 70 datasource groups
in 261023). Counts of 1 to 4 are shown as "<5"; per-group shares are not given. Both groups touched by Byra and
BEHSOF exact matches have at least half of their samples matched.

## Table 3: near pairs (public image, 261023 image) by Hamming distance

| Public set | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Byra | 2,817 | 3,141 | 7,998 | 20,662 | 42,865 |
| BEHSOF | 153 | 280 | 330 | 347 | 510 |
| Bangladesh set | <5 | 9 | 13 | 63 | 94 |
| Kaggle upload | 791 | 773 | 981 | 1,710 | 3,166 |

Caption: pairs of a public image and a 261023 image of different `np_md5_c3` whose dHash is within the distance
shown (n = 1,521 public images with a near pair; the number of near 261023 images per such public image has
median 12, 25th to 75th percentile 3 to 79, maximum 302). The pair counts include public images that also match
exact.

Reading: dHash within distance 4 is not specific on ultrasound (grey images with dark margins): a public image has a
median of 12 near 261023 images, and distance 0 pairs exist between images of different pixel hashes. Treat near
matches as candidates to a reader or a stricter test, not as copies; exact is the safe copy criterion.

## Table 4: public sets against each other and inside each set

| Pair (A in B) | Exact | Near only | Reverse exact | Reverse near only |
|---|---|---|---|---|
| Byra, BEHSOF, Kaggle, Bangladesh (all pairs except below) | 0 | 0 | 0 | 0 |
| Bangladesh set in Kaggle upload | 48 | 8 | 48 | 7 |

| Public set | Images | Distinct `np_md5_c3` | Images sharing a hash inside the set |
|---|---|---|---|
| Byra | 550 | 544 | 12 |
| BEHSOF | 1,669 | 1,646 | 46 |
| Bangladesh set | 87 | 87 | 0 |
| Kaggle upload | 687 | 564 | 221 |

Caption: overlap among the four public sets (images of A with an exact or near-only match in B, n as in Table 1)
and repeats inside each set. Of the 87 Bangladesh images, 48 are exact copies of Kaggle upload images (the upload
holds repeats, so the 48 map to fewer Kaggle hashes).

## Reading for DEC-161 rule 6

- **Byra and BEHSOF are not unseen by 261023.** All 550 Byra images (100%) and 1,580 of 1,669 BEHSOF images
  (94.7%) are exact copies of 261023 images; 27 more BEHSOF images are near only and 62 have no match. The
  Bangladesh set (87 of 87) and 546 of 687 Kaggle upload images are also in 261023. So a benchmark on Byra or BEHSOF
  is not external for a model trained on 261023 unless the matched samples are left out.
- **Samples DEC-161 rule 6 keeps out of training and validation**: 2,103 of 31,104 samples (6.8%) on exact matches to
  Byra or BEHSOF (544 and 1,559); 2,195 (7.1%) when near matches count too, which adds 92 candidate samples; with
  all four sets, 2,567 (8.3%) exact and 3,416 (11.0%) exact and near. The Byra and BEHSOF samples sit in
  <5 datasource groups, so whole-group exclusion from training (the split unit, DEC-044 rule 2) removes at least those
  groups; their size is a matter for the epic 6 split decision ([TASK-384](../../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md), epic 6 dataset preparation and splitting decision), not decided here.
- **Not decided here**: the rule for near matches (candidates, see Table 3) and whether the Bangladesh and Kaggle
  matches are also kept out. The label of a matched 261023 sample is not read here; this record counts images only.

Reporting checklists (CLAIM, STARD): not applicable, no model is trained or evaluated.
