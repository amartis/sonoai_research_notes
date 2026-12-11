# Epic 9 fingerprint match: BUS-UCLM (validation) and BCMID (test) against the breast images of 261023 and the five breast public sets

[TASK-496](../../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md) (epic 9 fingerprint match of BUS-UCLM and BCMID),
[DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; rule 3: BUS-UCLM is a second validation split, matched first),
[DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) (BCMID as a second test for normal against abnormal; point 3: matched first).
Method of [public_match_e9.md](public_match_e9.md) ([TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), the first epic 9 fingerprint match). Aggregates only: no images, file names, paths, patient codes or other identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts not masked). Exploratory count, no model, no split decided, no confidence interval: all numbers are complete counts of the images involved.

Computed on 2026-12-11 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by `notebooks/data/e9-bus-uclm-bcmid-match.ipynb` (code repo, branch `claude/dev01/data-t496-match`). Tables read (list approved with the task): the TASK-402 match table (hashes of the five public sets, reused not rebuilt), the project fingerprint table (29,468 files of 261023, 29,320 distinct pixel hashes), the epic 9 sample table v1 (9,118 rows: 2,958 breast samples of 261023 and 6,160 public rows); the label tables of BUS-UCLM and BCMID and their image bytes, one image at a time in memory. Table written, new files in `261023_plain/derived/` ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not changed): `public_breast_image_match_bus_uclm_bcmid_v1_plain_df.pkl` and `.xlsx` (2,527 rows, 20 columns; one row per BUS-UCLM or BCMID image and matched image, or one empty row). Nothing was decoded to disk; no image was displayed.

## Method

- **Fingerprints**: as TASK-402 (the first epic 9 fingerprint match; same code as the epic 2 dedup step). **Exact**: equal `np_md5_c3` (hash of the decoded pixels). **Near**: dHash (64 bit, as stored and with the EXIF orientation applied) within Hamming distance 4 and a different pixel hash; the smallest of the four distances is kept.
- **Images of the two public sets**: BUS-UCLM 683 of 683 images (419 normal, 174 benign, 90 malignant; 38 patients). BCMID 1,049 of 1,050 ultrasound images (one image of a benign patient is an empty file (0 bytes) and is left out, see Follow-up a below; normal 116, benign 643, malignant 280, category 0 "none" 10; 332 patients; the class is the patient's, from the BI-RADS category as in the dataset record).
- **Compared with**: the 29,320 distinct pixel hashes of 261023 (breast and other organs; the sample table has no hash column, so a 261023 file is linked to a datasource group only when it is in the TASK-402 match table), the 15,289 images of BUS-BRA, BUSI, BUSI_WHU, BrEaST and BUS-CoT (these hold every public image of the sample table: its 6,160 public rows; 6,159 of them link to a hash by path, 1 BUS-CoT row did not link), between BUS-UCLM and BCMID, and inside each of the two sets.
- **Second check (public images only)**: for each near pair of two public images, both images were read again in memory, reduced to 64 x 64 grey, and compared by Pearson correlation and by the mean absolute grey difference (0 to 255). Images of 261023 were not read (not on this task's table list), so the 261023 pairs have no second check.
- **Rule for a real near copy** (an agent's rule, proposed; set after seeing the values): exact pixel hash; or near with correlation >= 0.98 and mean grey difference <= 2. "Similar view" is correlation >= 0.95 and difference <= 4 without being real (two frames of one scan). The rest of the near pairs is chance. Reason for the thresholds: random pairs of different images (n = 300 per set) reach correlation 0.58 (BUS-UCLM) and 0.62 (BCMID) at most; among the 445 near pairs of BCMID between different patients, 9 have correlation >= 0.98 and difference <= 2 and 4 are in the similar-view band; the other 432 are chance (5 of them reach correlation 0.95 to 0.98 but a difference above 4).
- **Chance estimate for the pairs to 261023**: the pair counts at distance 5 to 8, where chance dominates, are fitted on a log scale and extrapolated to distance 0 to 4 (Poisson tail for the observed count).

## Table 1: pairs of a BUS-UCLM or BCMID image and an image elsewhere, by Hamming distance (different pixel hashes)

| Public set | Compared with | Images compared | Exact | d0 | d1 | d2 | d3 | d4 | d5 | d6 | d7 | d8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BUS-UCLM | 261023 (29,320 hashes) | 29,320 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 | 0 |
| BUS-UCLM | BUS-BRA, BUSI, BUSI_WHU, BrEaST, BUS-CoT | 15,289 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 12 |
| BUS-UCLM | BCMID | 1,049 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| BCMID | 261023 (29,320 hashes) | 29,320 | 0 | 0 | 0 | 0 | 2 | 5 | 10 | 64 | 235 | 775 |
| BCMID | BUS-BRA, BUSI, BUSI_WHU, BrEaST, BUS-CoT | 15,289 | 0 | 0 | 0 | 0 | 0 | 0 | 2 | 26 | 58 | 139 |
| BCMID | BUS-UCLM | 683 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |

Caption: number of pairs (one BUS-UCLM or BCMID image, one other image, different pixel hash) at each Hamming distance of the dHash, by public set and the images it is compared with; each pair is counted once, from the side of the BUS-UCLM or BCMID image (n of pairs: BUS-UCLM 683 x the images shown; BCMID 1,049 x the images shown). "Exact" is the pairs with equal pixel hash. The counts at distance 5 to 8 are outside the near rule and show the chance level: they rise by a factor of about 3 to 6 per distance step, so a count of a few pairs at distance 3 to 4 against 30,000 images is what chance gives.

**Reading.** BUS-UCLM has no exact and no near pair (distance 0 to 4) with any of the 29,320 hashes of 261023, the five public sets or BCMID. BCMID has no exact and no near pair with the five public sets or BUS-UCLM. BCMID has 7 near pairs (2 at distance 3, 5 at distance 4) with 6 hashes of 261023: 6 BCMID images (benign 5, malignant 1), and no exact copy.

## Table 2: the 7 near pairs of BCMID to 261023 (6 files; chance or copy)

| Quantity | Value |
|---|---|
| Near pairs, distance 0 to 2 | 0 |
| Near pairs, distance 3 and 4 | 2 at distance 3 and 5 at distance 4 (7 pairs, 6 BCMID images, 6 distinct files of 261023) |
| Expected by chance from the fit on distance 5 to 8 (slope 1.44 per step on the log scale) | 3.8 |
| P(7 or more pairs by chance) | 0.09 |
| The 6 files in the taskcrops table (read 2026-12-11, read only) | 6 of 6, in 29 taskcrop rows of 10 labeling projects (others than breast project 29) and 4 datasource ids |
| Rows of the breast project 29 with these hashes | 0 |
| Rows of the epic 9 sample table v1 (9,118) or the fold 1 file (8,401) with these hashes | 0 and 0 |
| Second check (pixel) | not done and not needed: no project image was read |

Caption: BCMID against the 29,320 distinct hashes of 261023, 30.8 million pairs. Judgement: **not judged a copy, probably chance** (my judgement, not a computed probability, fairly but not fully sure that none is a real copy: no pair at distance 0 to 2; the count at distance 3 to 4 is a little above the fit, P = 0.09; the 6 files are not breast images of the project: see the rows above). Whether chance or copy, **the 7 pairs cannot leak into epic 9**: none of the 6 files, and no file with the same pixel hash, is a breast sample, a row of the sample table v1 or a row of the fold 1 file (train, validation or test).

## Table 3: matches to the images epic 9 trains, validates or tests on

| Public set | Images | Exact to a 261023 breast sample | Near to a 261023 file | Exact or near to a public image of the sample table | Exact or near to the other public set (BUS-UCLM or BCMID) |
|---|---|---|---|---|---|
| BUS-UCLM | 683 | 0 | 0 | 0 | 0 |
| BCMID | 1,049 | 0 | 6 images (7 pairs), not judged, see Table 2 (the 7 near pairs of BCMID to 261023) | 0 | 0 |

Per datasource group (A to J of the sample table, [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2) and public set of the sample table (BUS-BRA, BUSI_WHU, BUS-CoT subsets): 0 matched images in every group, for both sets, so there is no count to split by class. **Per split of fold 1 (the fold 1 sample file v1 of the epic 9 recipe: train 5,599, validation 927, test 1,875 rows)**: matched images in train, validation and test are 0 for BUS-UCLM and 0 for BCMID (the 7 near pairs reach no row of the fold 1 file). The sample table itself has no split column; the split comes from the fold 1 file.

## Table 4: copies inside each of the two public sets

| Set | Kind | Pairs | Images | Patients | Across patients | Across classes |
|---|---|---|---|---|---|---|
| BUS-UCLM | Exact (same pixel hash) | 4 | 8 (4 groups of 2) | 2 | all 4 | 0 |
| BUS-UCLM | Near, real (rule above) | 5 | 10 | 4 | 0 | 0 |
| BUS-UCLM | Near, similar view | 1 | 2 | 1 | 0 | 0 |
| BCMID | Exact (same pixel hash) | 8 | 13 (6 groups: 5 of 2, 1 of 3) | 6 | 0 | 0 |
| BCMID | Near, real | 39 | 63 | 31 | 9 | 5 |
| BCMID | Near, similar view | 18 | 31 | 16 | 4 | 1 |

Caption: pairs of images inside one public set (BUS-UCLM or BCMID) with an exact or near match (distance 0 to 4 and the second check). Pairs are unordered; an image can be in several pairs. "Across patients" and "across classes" are the pairs whose two images have different patient codes or different classes (BUS-UCLM class per image; BCMID class per patient). Near pairs judged chance: 18 (BUS-UCLM) and 490 (BCMID). **Counting rule for all pairs inside a set in this record: each unordered pair once** (the match table holds each pair twice, once from each image, so its 980 chance rows for BCMID are 490 pairs). BUS-UCLM: 4 exact pairs are all between images of 2 patient codes, with the same class (normal 3 pairs, malignant 1); the real near pairs are all inside one patient (benign 2, malignant 3). BCMID: the 8 exact pairs are all inside one patient (malignant 6, benign 2, no normal); of 39 real near pairs 30 are inside one patient and 9 across patients (7 images in 2 groups of copies); of those, 5 pairs join a normal patient's image to a benign patient's image (the same picture under two labels), 4 are inside one class.
Counting one image per group of copies (exact and real near, joined into groups): BUS-UCLM 18 images in 9 groups (9 would remain with one kept per group: 3 of them normal images, 2 benign, 4 malignant would go), BCMID 74 images in 34 groups (40 would go: normal 5, benign 19, malignant 16). This is information, not a proposal to drop anything.

## One line per set

- **BUS-UCLM as validation split ([DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md), epic 9 two checkpoint pools, rule 3: BUS-UCLM is matched before it is used): yes, as it is.** None of its 683 images matches, exactly or near, an image of 261023, the five public sets or BCMID; it only repeats images inside itself (4 exact pairs, 5 real near pairs, all inside one patient except the exact ones, which join 2 patient codes), which does not touch the training images. How sure: high for exact copies (pixel hash on all images); medium for a modified copy (the dHash finds copies that were resized or re-saved, not cropped or flipped ones; not tested here).
- **BCMID as test split ([DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md), BCMID as a second test, point 3: matched before use): yes, after leaving out the 7 images below (user decision).** No exact or near match with the five public sets or BUS-UCLM; no exact match to 261023; 6 of its images (benign 5, malignant 1) have 7 near pairs (distance 3 to 4) to files of 261023 that are not breast images and not in epic 9 (Table 2: the 7 near pairs of BCMID to 261023), so they cannot leak. Normal images (116): none involved. Inside the set: 8 exact and 39 real near pairs, so images are not independent, and 5 real near pairs have a normal and a benign label for one picture (an issue for per-patient labels, point 5 of DEC-199: the number of images per patient is a confounder; not for leakage).

## Limits

- dHash on ultrasound images gives chance pairs (cause not checked): inside BCMID 490 pairs (each pair once) at distance 0 to 4 were judged chance. A near match here is therefore a candidate, and only the exact hash is certain.
- Copies that were cropped, flipped or rotated are not found by this method (as in [TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), the first epic 9 fingerprint match).
- **Fold 1 coverage.** The 5,818 public rows of the fold 1 file all have a hash among the 15,289 public images. Its 2,583 project rows (training only) are covered because the fingerprint table holds every file of 261023, not by a row-by-row link of each row to a hash.
- 29,320 hashes of 261023 include other organs; the link to a datasource group exists only for files that matched a public image in TASK-402, so "group A to J" counts for 261023 come from the sample table, not from this match.
- The thresholds of the second check are the agent's proposal, set after seeing the values; the user may set others.

## Follow-up counts (added 2026-12-11 after the first review; the match table is not changed)

**a. The BCMID image that could not be decoded.** The file on disk is empty (0 bytes), not truncated or in another format; a second decoder (imageio, OpenCV, Pillow with truncated files allowed) has nothing to read. The download manifest also lists it with size 0 and the SHA-256 of empty input (1 of 1,051 manifest rows; the 1,051 rows are the 1,050 images and the label table), so it was empty when the manifest was made, and the size check against the zip's file list passed with it. The download script compared every file's size with the zip's own file list, so the entry is empty at the source (statement of the download, [TASK-503](../../../backlog/tasks/task-503%20-%20Epic-9-dataset-record-of-the-public-set-BCMID-DEC-199.md); the zip entry was not read again here). Its patient is benign and has 7 files, 6 of them usable (6 images). It is the only empty file of the 1,050.

**b. The 9 real near pairs across patients in BCMID.** All 9 are near pairs (none exact); they join 7 images of 7 different patients in 2 groups of copies: one group of 2 benign images, one group of 5 images (benign 3, normal 2). Class pairs: benign with normal 5, benign with benign 3, normal with normal 1. Per class: benign 5 images from 5 patients, normal 2 images from 2 patients: **2 of the 116 normal images and 2 of the 50 normal patients**. Each patient pair appears once (9 patient pairs, no pair with more than one image), so there is no sign that two codes are one patient; the pairs come from one picture shared by 5 patients and one shared by 2. Inside one patient (not counted above): 30 real near pairs and 8 exact pairs.

**c. BUS-UCLM: the 2 patient codes that share the exact copies.** One code has 4 images (normal 3, malignant 1), all 4 without marks, Doppler or combined flag; the other has 22 (malignant 12, normal 8, benign 2; 11 of them unmarked). The 4 exact pairs join the 4 images of the first code to 4 images of the second, same class each time (normal 3, malignant 1). So every image of the small code is a copy of an image of the large one: the two codes may be one patient (an inference, not checked). Of the 521 unmarked images (normal 404, benign 81, malignant 36), **11 are in exact or real near copies** (normal 5, malignant 5, benign 1); keeping one unmarked image per group of copies would remove 4 (normal 2, malignant 2). Nothing is dropped.

**d. The 7 near pairs to 261023 (read 2026-12-11 by code with the user's ok: the taskcrops table and the fold 1 file; no image read).** The 7 pairs reach 6 distinct files, all found in the taskcrops table (29 rows, 10 labeling projects, none the breast project 29, 4 datasource ids). None of them, and no image with the same pixel hash, is a row of the epic 9 sample table v1 or of the fold 1 file (0 of 9,118; 0 of 8,401). So these pairs cannot leak into epic 9, chance or not. Counts per fold 1 split for BUS-UCLM and BCMID: 0 in train, validation and test.

## User decisions of 2026-12-11 and the rule that selects the images

- **(b) BCMID test: the 7 images that are near copies across patients are left out of the test** (user decision; the 9 real near pairs of Follow-up b).
- **(c) BUS-UCLM validation: the 4 images of the patient code with fewer images, exact copies of images under another code, are left out of validation** (user decision).
- Nothing is deleted from the match table or the dataset; [TASK-499](../../../backlog/tasks/task-499%20-%20Epic-9-sample-table-v2-and-fold-1-files-with-BUS-UCLM-DEC-198.md) (epic 9 sample table v2) applies the rule. **Rule in code terms, on the match table `public_breast_image_match_bus_uclm_bcmid_v1_plain_df`:**
  - (b) rows with `public_set == 'BCMID'`, `ref_block == 'self'`, `judged == 'near, real'` and `patient != ref_patient`; the images to leave out are the distinct `public_key` of those rows. Checked: **7 images** (benign 5, normal 2; 7 patients).
  - (c) rows with `public_set == 'BUS-UCLM'`, `ref_block == 'self'`, `match_kind == 'exact'` and `patient != ref_patient`, keeping the rows whose `patient` has fewer images in the table than `ref_patient` (count of distinct `public_key` per `patient` within BUS-UCLM); the images to leave out are the distinct `public_key` of those rows. Checked: **4 images** (the other 4 images of these pairs, in the larger code, stay). All 4 are unmarked, so none is also a Doppler or combined image.
  - Both rules run in the notebook (section 10) and give exactly 7 and 4.

**Usable images after the rules (counts per class and patients):**

| Set | Rule | Class | Images | Patients |
|---|---|---|---|---|
| BCMID | without the 10 of patient label "none", the 1 empty file and the 7 | normal | 114 | 50 |
| BCMID | same | benign | 638 | 213 |
| BCMID | same | malignant | 280 | 63 |
| BCMID | same | all | 1,032 | 326 |
| BUS-UCLM | without Doppler and combined images and the 4 | normal | 410 | 34 |
| BUS-UCLM | same | benign | 156 | 24 |
| BUS-UCLM | same | malignant | 70 | 16 |
| BUS-UCLM | same | all | 636 | 37 |
| BUS-UCLM | same, and only images without marks | normal | 401 | 34 |
| BUS-UCLM | same | benign | 81 | 18 |
| BUS-UCLM | same | malignant | 35 | 12 |
| BUS-UCLM | same | all | 517 | 36 |

Caption: images left after the user's decisions (b) and (c). BCMID: 1,050 files minus 10 (category none), 1 empty, 7 (n = 1,032); the patients column counts patients with at least one usable image. BUS-UCLM: 683 minus 43 Doppler or combined and the 4 (n = 636); without marks 521 minus 4 (n = 517). Patients per class do not add up to the total (a patient can have several classes).

## Open points

- Per-patient labels in BCMID: 5 real near pairs join a normal and a benign patient's image (2 normal images and 2 normal patients are involved); noted for the BCMID test design (DEC-199 point 5). The question of the 7 near pairs to 261023 is closed (Follow-up d).
