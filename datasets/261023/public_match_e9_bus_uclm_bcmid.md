# Epic 9 fingerprint match: BUS-UCLM (validation) and BCMID (test) against the breast images of 261023 and the five breast public sets

[TASK-496](../../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md) (epic 9 fingerprint match of BUS-UCLM and BCMID),
[DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; rule 3: BUS-UCLM is a second validation split, matched first),
[DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) (BCMID as a second test for normal against abnormal; point 3: matched first).
Method of [public_match_e9.md](public_match_e9.md) ([TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), the first epic 9 fingerprint match). Aggregates only: no images, file names, paths, patient codes or other identifiers; counts of 1 to 4 are shown as "<5". Exploratory count, no model, no split decided, no confidence interval: all numbers are complete counts of the images involved.

Computed on 2026-12-11 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by `notebooks/data/e9-bus-uclm-bcmid-match.ipynb` (code repo, branch `claude/dev01/data-t496-match`). Tables read (list approved with the task): the TASK-402 match table (hashes of the five public sets, reused not rebuilt), the project fingerprint table (29,468 files of 261023, 29,320 distinct pixel hashes), the epic 9 sample table v1 (9,118 rows: 2,958 breast samples of 261023 and 6,160 public rows); the label tables of BUS-UCLM and BCMID and their image bytes, one image at a time in memory. Table written, new files in `261023_plain/derived/` ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not changed): `public_breast_image_match_bus_uclm_bcmid_v1_plain_df.pkl` and `.xlsx` (2,527 rows, 20 columns; one row per new image and matched image, or one empty row). Nothing was decoded to disk; no image was displayed.

## Method

- **Fingerprints**: as TASK-402 (same code as the epic 2 dedup step). **Exact**: equal `np_md5_c3` (hash of the decoded pixels). **Near**: dHash (64 bit, as stored and with the EXIF orientation applied) within Hamming distance 4 and a different pixel hash; the smallest of the four distances is kept.
- **New images**: BUS-UCLM 683 of 683 images (419 normal, 174 benign, 90 malignant; 38 patients). BCMID 1,049 of 1,050 ultrasound images (one image of a benign patient is an empty file (0 bytes) and is left out, see Follow-up c; normal 116, benign 643, malignant 280, category 0 "none" 10; 332 patients; the class is the patient's, from the BI-RADS category as in the dataset record).
- **Compared with**: the 29,320 distinct pixel hashes of 261023 (breast and other organs; the sample table has no hash column, so a 261023 file is linked to a datasource group only when it is in the TASK-402 match table), the 15,289 images of BUS-BRA, BUSI, BUSI_WHU, BrEaST and BUS-CoT (these hold every public image of the sample table: its 6,160 public rows; 6,159 of them link to a hash by path, <5 BUS-CoT rows did not link), between the two new sets, and inside each new set.
- **Second check (public images only)**: for each near pair of two public images, both images were read again in memory, reduced to 64 x 64 grey, and compared by Pearson correlation and by the mean absolute grey difference (0 to 255). Images of 261023 were not read (not on this task's table list), so the 261023 pairs have no second check.
- **Rule for a real near copy** (an agent's rule, proposed; set after seeing the values): exact pixel hash; or near with correlation >= 0.98 and mean grey difference <= 2. "Similar view" is correlation >= 0.95 and difference <= 4 without being real (two frames of one scan). The rest of the near pairs is chance. Reason for the thresholds: random pairs of different images (n = 300 per set) reach correlation 0.58 (BUS-UCLM) and 0.62 (BCMID) at most; the near pairs between different patients fall in two groups (below).
- **Chance estimate for the pairs to 261023**: the pair counts at distance 5 to 8, where chance dominates, are fitted on a log scale and extrapolated to distance 0 to 4 (Poisson tail for the observed count).

## Table 1: pairs of a new image and an image elsewhere, by Hamming distance (different pixel hashes)

| New set | Compared with | Images compared | Exact | d0 | d1 | d2 | d3 | d4 | d5 | d6 | d7 | d8 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BUS-UCLM | 261023 (29,320 hashes) | 29,320 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | <5 | 0 |
| BUS-UCLM | BUS-BRA, BUSI, BUSI_WHU, BrEaST, BUS-CoT | 15,289 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 15 | 12 |
| BUS-UCLM | BCMID | 1,049 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | <5 |
| BCMID | 261023 (29,320 hashes) | 29,320 | 0 | 0 | 0 | 0 | <5 | 5 | 10 | 64 | 235 | 775 |
| BCMID | BUS-BRA, BUSI, BUSI_WHU, BrEaST, BUS-CoT | 15,289 | 0 | 0 | 0 | 0 | 0 | 0 | <5 | 26 | 58 | 139 |
| BCMID | BUS-UCLM | 683 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | <5 |

Caption: number of pairs (one new image, one other image, different pixel hash) at each Hamming distance of the dHash, by new set and the images it is compared with (n of pairs: BUS-UCLM 683 x the images shown; BCMID 1,049 x the images shown). "Exact" is the pairs with equal pixel hash. The counts at distance 5 to 8 are outside the near rule and show the chance level: they rise by a factor of about 3 to 6 per distance step, so a count of a few pairs at distance 3 to 4 against 30,000 images is what chance gives.

**Reading.** BUS-UCLM has no exact and no near pair (distance 0 to 4) with any of the 29,320 hashes of 261023, the five public sets or BCMID. BCMID has no exact and no near pair with the five public sets or BUS-UCLM. BCMID has <5 + 5 = 7 near pairs (distance 3 and 4) with 7 hashes of 261023: 6 BCMID images (benign 5, malignant 1), and no exact copy.

## Table 2: the 7 near pairs of BCMID to 261023 (chance or copy)

| Quantity | Value |
|---|---|
| Near pairs, distance 0 to 2 | 0 |
| Near pairs, distance 3 and 4 | <5 and 5 (7 pairs, 6 BCMID images, 7 files of 261023) |
| Expected by chance from the fit on distance 5 to 8 (slope 1.44 per step on the log scale) | 3.8 |
| P(7 or more pairs by chance) | 0.09 |
| Linked to a breast datasource group (the 7 files are in the TASK-402 match table) | 0 of 7 |
| Second check (pixel) | not done: needs the project images (not on the table list) |

Caption: BCMID against the 29,320 distinct hashes of 261023, 30.8 million pairs. Judgement: **not judged a copy, probably chance** (my judgement, not a computed probability, fairly but not fully sure that none is a real copy: no pair at distance 0 to 2; the count at distance 3 to 4 is a little above the fit, P = 0.09; the 7 files are not known to be breast samples). Settled only by the pixel check of the 7 pairs, which needs the taskcrops table and a read of 7 project images in memory (question 1 below).

## Table 3: matches to the images epic 9 trains, validates or tests on

| New set | Images | Exact to a 261023 breast sample | Near to a 261023 file | Exact or near to a public image of the sample table | Exact or near to the other new set |
|---|---|---|---|---|---|
| BUS-UCLM | 683 | 0 | 0 | 0 | 0 |
| BCMID | 1,049 | 0 | 6 images (7 pairs), not judged, see Table 2 | 0 | 0 |

Per datasource group (A to J of the sample table, [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2) and public set of the sample table (BUS-BRA, BUSI_WHU, BUS-CoT subsets): 0 matched images in every group, for both sets, so there is no count to split by class or by fold 1 split. The split counts of the 7 BCMID pairs depend on question 1. **Per split of fold 1: not given**: the sample table has no split column (the fold table is not on this task's table list); since there are no matches, the counts per split are 0 for the five public sets and BUS-UCLM, and unknown for the 6 BCMID images until the 7 pairs are linked to samples.

## Table 4: copies inside each new set

| Set | Kind | Pairs | Images | Patients | Across patients | Across classes |
|---|---|---|---|---|---|---|
| BUS-UCLM | Exact (same pixel hash) | <5 | 8 (4 groups of 2) | <5 | all | 0 |
| BUS-UCLM | Near, real (rule above) | 5 | 10 | <5 | 0 | 0 |
| BUS-UCLM | Near, similar view | <5 | <5 | <5 | 0 | 0 |
| BCMID | Exact (same pixel hash) | 8 | 13 (6 groups: 5 of 2, 1 of 3) | 6 | 0 | 0 |
| BCMID | Near, real | 39 | 63 | 31 | 9 | 5 |
| BCMID | Near, similar view | 18 | 31 | 16 | 4 | <5 |

Caption: pairs of images inside one new set with an exact or near match (distance 0 to 4 and the second check). Pairs are unordered; an image can be in several pairs. "Across patients" and "across classes" are the pairs whose two images have different patient codes or different classes (BUS-UCLM class per image; BCMID class per patient). Near pairs judged chance: 18 (BUS-UCLM) and 490 (BCMID). BUS-UCLM: 4 exact pairs are all between images of 2 patient codes, with the same class (normal 3 pairs, malignant 1); the real near pairs are all inside one patient (benign 2, malignant 3). BCMID: the 8 exact pairs are all inside one patient (malignant 6, benign 2, no normal); of 39 real near pairs 30 are inside one patient and 9 across patients (7 images in 2 groups of copies); of those, 5 pairs join a normal patient's image to a benign patient's image (the same picture under two labels), 4 are inside one class.
Counting one image per group of copies (exact and real near, joined into groups): BUS-UCLM 18 images in 9 groups (9 would remain with one kept per group: 3 of them normal images, 2 benign, 4 malignant would go), BCMID 74 images in 34 groups (40 would go: normal 5, benign 19, malignant 16). This is information, not a proposal to drop anything.

## One line per set

- **BUS-UCLM as validation split (DEC-198 rule 3): yes, as it is.** None of its 683 images matches, exactly or near, an image of 261023, the five public sets or BCMID; it only repeats images inside itself (4 exact pairs, 5 real near pairs, all inside one patient except the exact ones, which join 2 patient codes), which does not touch the training images. How sure: high for exact copies (pixel hash on all images); medium for a modified copy (the dHash finds copies that were resized or re-saved, not cropped or flipped ones; not tested here).
- **BCMID as test split (DEC-199 point 3): yes, with one open check.** No exact or near match with the five public sets or BUS-UCLM; no exact match to 261023; 6 of its images (benign 5, malignant 1) have 7 near pairs (distance 3 to 4) to files of 261023 that are likely chance (Table 2) but are not settled without a pixel check. Normal images (116): none involved. Inside the set: 8 exact and 39 real near pairs, so images are not independent, and 5 real near pairs have a normal and a benign label for one picture (an issue for per-patient labels, not for leakage).

## Limits

- dHash on ultrasound images gives chance pairs (cause not checked): inside BCMID 980 pairs at distance 0 to 4 were judged chance. A near match here is therefore a candidate, and only the exact hash is certain.
- Copies that were cropped, flipped or rotated are not found by this method (as in TASK-402).
- 29,320 hashes of 261023 include other organs; the link to a datasource group exists only for files that matched a public image in TASK-402, so "group A to J" counts for 261023 come from the sample table, not from this match.
- The thresholds of the second check are the agent's proposal, set after seeing the values; the user may set others.

## Follow-up counts (added 2026-12-11 after the first review; the match table is not changed)

**a. The BCMID image that could not be decoded.** The file on disk is empty (0 bytes), not truncated or in another format; a second decoder (imageio, OpenCV, Pillow with truncated files allowed) has nothing to read. The download manifest also lists it with size 0 and the SHA-256 of empty input (1 of 1,051 manifest rows), so it was empty when the manifest was made, and the size check against the zip's file list passed with it. This points to an empty entry at the source, but the zip's own entry was not read again here (not verified). Its patient is benign and has 7 files, 6 of them usable (6 images). It is the only empty file of the 1,050.

**b. The 9 real near pairs across patients in BCMID.** All 9 are near pairs (none exact); they join 7 images of 7 different patients in 2 groups of copies: one group of 2 benign images, one group of 5 images (benign 3, normal 2). Class pairs: benign with normal 5, benign with benign 3, normal with normal 1. Per class: benign 5 images from 5 patients, normal 2 images from 2 patients: **2 of the 116 normal images and 2 of the 50 normal patients**. Each patient pair appears once (9 patient pairs, no pair with more than one image), so there is no sign that two codes are one patient; the pairs come from one picture shared by 5 patients and one shared by 2. Inside one patient (not counted above): 30 real near pairs and 8 exact pairs.

**c. BUS-UCLM: the 2 patient codes that share the exact copies.** One code has 4 images (normal 3, malignant 1), all 4 without marks, Doppler or combined flag; the other has 22 (malignant 12, normal 8, benign 2; 11 of them unmarked). The 4 exact pairs join the 4 images of the first code to 4 images of the second, same class each time (normal 3, malignant 1). So every image of the small code is a copy of an image of the large one: the two codes may be one patient (an inference, not checked). Of the 521 unmarked images (normal 404, benign 81, malignant 36), **11 are in exact or real near copies** (normal 5, malignant 5, benign 1); keeping one unmarked image per group of copies would remove 4 (normal 2, malignant 2). Nothing is dropped.

**d. Not settled in this follow-up (access blocked): the 7 BCMID near pairs to 261023 files and the counts per fold 1 split.** Reading the taskcrops table to link the 7 files to a project, a datasource group and the epic 9 sample table and fold 1 file was refused by the permission system in this run, so I did not do it. Until it is done: the 7 pairs are not known to be breast images or samples, and the counts per split are 0 for BUS-UCLM (no match anywhere) and unknown for the 6 BCMID images.

## Questions (for the user)

1. **Settle the 7 near pairs of BCMID?** Recommendation: yes, read the taskcrops table (path and datasource group of the 7 files; read only) and the 7 project images in memory for the pixel check (no image displayed), plus the fold 1 table to give counts per split. Why: it closes the one open point for BCMID; cost about one run of a few minutes. Best alternative: accept them as chance on the count argument of Table 2 (a judgement, not a check). Cost to reverse: none (read only).
2. **Per-patient labels in BCMID**: no action here; noted for the BCMID test design (5 real near pairs between a normal and a benign patient).
