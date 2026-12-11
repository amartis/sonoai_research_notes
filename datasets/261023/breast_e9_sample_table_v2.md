# Epic 9 sample table v2, fold 1 table v2 and fold 1 sample files v2 (261023_plain)

**Replaced by version 3 on 2026-12-11: use [breast_e9_sample_table_v3](breast_e9_sample_table_v3.md).** Three benign BUS-UCLM images of version 2 have a lesion mask of another size and shape than their image, which the trainer's reader refuses; the user decided to leave them out. The five files of version 2 below (sample table, fold table, fold 1 sample file) moved to `derived/obsolete/`; only the BCMID sample file of version 2 stays in `derived/` and is still in use. This record is kept as it was written, except the corrections of the review: the numbers below are those of version 2 (BUS-UCLM 636 used images, not 633).

[TASK-499](../../../backlog/tasks/task-499%20-%20Epic-9-sample-table-v2-and-fold-1-files-with-BUS-UCLM-DEC-198.md) (epic 9 sample table v2 and fold 1 files),
[DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools per run; rule 3: BUS-UCLM is a second validation split),
[DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) (BCMID as a second test for normal against abnormal; point 3: the images used).
Version 1 of the three tables: [breast_e9_sample_table](breast_e9_sample_table.md) and [breast_e9_folds](breast_e9_folds.md). The match that chose the left-out images:
[public_match_e9_bus_uclm_bcmid](public_match_e9_bus_uclm_bcmid.md) ([TASK-496](../../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md), fingerprint match of BUS-UCLM and BCMID). Exploratory. Aggregates only: no images, file names, paths, patient codes or other identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts not masked). No confidence intervals: every number is a complete count of a table.

Written on 2026-12-11 in `261023_plain/derived/` (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by `sonoai.data.sample_table_e9 --v2` and `sonoai.data.sample_file_e9 --version 2` (code branch `claude/dev01/data-t499-tables`). All files are new; no existing table changed ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a written table is not changed).
Read (table list approved with the task): the v1 sample table, the v1 fold 1 table, the v1 fold 1 sample file, the TASK-496 match table, the label files of BUS-UCLM and BCMID, and, in memory, the two sets' image headers, image files and mask files.

## Files written

| File | Rows | Columns |
|---|---|---|
| `e9_sample_table_v2_df.pkl` and `.xlsx` | 10,851 (v1 9,118 + BUS-UCLM 683 + BCMID 1,050) | 25 (v1's 24 + `measurement_marks`) |
| `e9_fold_table_v2_fold1_df.pkl` and `.xlsx` | 10,851 | 5 (as v1) |
| `e9_samples_v2_fold1_df.pkl` | 9,037 (train 5,599; val 927; test 1,875; normal_abnormal 636) | 18 (v1's 17 + `measurement_marks`) |
| `e9_samples_v2_bcmid_df.pkl` | 1,032 (all split test) | 18 |

Caption: files of this record, their rows and columns. SHA-256 of each file is on the task note. The encrypted copies of the two sample files are **not** written: the enc1 store did not open in the agent's session (no passphrase source); see Limits.

## Terms

- **Datasource group K**: BUS-UCLM (683 images, 38 patient codes). The second validation split of every fold, role `second validation` (proposed term T499-1), split name `normal_abnormal` in the sample file. Never trains, never a test split ([DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) rule 3).
- **Datasource group L**: BCMID (1,050 ultrasound images of 332 patients). Role `scored after` (proposed term T499-2): in no split of any fold; its own sample file with split `test`, scored after training ([DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) point 1).
- **Unmarked image**: `measurement_marks` is `absent` (BUS-UCLM label file: Marks = No). `present` = Marks Yes. `unknown` = not checked (every v1 row, every BCMID row).
- Other terms (datasource group A to J, role, left out): [breast_e9_folds](breast_e9_folds.md).

## Result

### Table 1. Rows per role and source class, fold 1 v2 (n = 10,851 rows)

| Role | Benign | Malignant | Normal | No class | Rows |
|---|---|---|---|---|---|
| train | 1,951 | 2,069 | 70 | 1,509 | 5,599 |
| validation | 560 | 367 | 0 | 0 | 927 |
| test | 1,268 | 607 | 0 | 0 | 1,875 |
| second validation (K) | 156 | 70 | 410 | 0 | 636 |
| scored after (L) | 638 | 280 | 114 | 0 | 1,032 |
| left out | 325 | 351 | 74 | 32 | 782 |
| total | 4,898 | 3,744 | 668 | 1,541 | 10,851 |

Caption: rows per role and source class. The first three role rows equal Table 1 of v1; "left out" is v1's 717 plus K 47 and L 18.

### Table 2. Rows per role and datasource group, fold 1 v2 (n = 10,851 rows)

| Group | Train | Validation | Test | Second validation | Scored after | Left out | Rows |
|---|---|---|---|---|---|---|---|
| A to G, J | as v1 | 0 | 0 | 0 | 0 | as v1 | 6,316 |
| H | 0 | 0 | 1,875 | 0 | 0 | 0 | 1,875 |
| I | 0 | 927 | 0 | 0 | 0 | 0 | 927 |
| K | 0 | 0 | 0 | 636 | 0 | 47 | 683 |
| L | 0 | 0 | 0 | 0 | 1,032 | 18 | 1,050 |

Caption: rows per role and datasource group. Groups A to G and J have the rows of Table 2 of [breast_e9_folds](breast_e9_folds.md) (train 5,599, left out 717); the check against that table is in the code (`check_fold1_tables`, all cells equal).

### Table 3. K and L: used and left out, by source class (n = 683 and 1,050 rows)

| Group | Used: benign | malignant | normal | Left out, reason (rows) |
|---|---|---|---|---|
| K (BUS-UCLM) | 156 | 70 | 410 | Doppler 37 (benign 17, malignant 19, normal 1); combined 6 (benign 1, normal 5); copies of images under another code 4 (malignant 1, normal 3) |
| L (BCMID) | 638 | 280 | 114 | copies shared across patients 7 (benign 5, normal 2); empty file 1 (benign); no class (BI-RADS 0) 10 |

Caption: used and left-out rows of K and L. K: Doppler and combined are left out by rule 3 of DEC-198 and 5 of [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md); the 4 copies are all the images of one patient code, exact copies of images under another code (user decision of 2026-12-11). L: the 7 near copies shared across patients and the empty file are left out by the user's decision of 2026-12-11; BI-RADS 0 by point 3 of DEC-199. K used: 37 patient codes (benign 24, malignant 16, normal 34 codes; a code can have several classes); L used: 326 patients (normal 50, benign 213, malignant 63; one class per patient).

### Table 4. K used rows by source class and measurement marks (n = 636 images)

| | Benign | Malignant | Normal | All |
|---|---|---|---|---|
| unmarked (`absent`) | 81 | 35 | 401 | 517 |
| marked (`present`) | 75 | 35 | 9 | 119 |

Caption: measurement marks on the 636 used BUS-UCLM images. The unmarked row is the choice of the abnormal pool (rule 3 of DEC-198).

## Rules applied

- **v1 rows keep their values.** Compared in code: 9,118 of 9,118 v1 rows are in v2 with no changed value in any v1 column; the only column added is `measurement_marks` ("unknown" on v1 rows). Fold 1 table: all 9,118 v1 rows have the same role, test group and one_per_duplicate. Fold 1 sample file: the 8,401 v1 rows are in v2 with no changed value in the 16 other columns (train 5,599, val 927, test 1,875 unchanged).
- **K rows.** State of a lesion image: tumor positive, abscess unknown, label state tumor_source_class, one mask file. A normal image: tumor and abscess negative, label state no_lesion, **no mask file listed** (its mask is all background, and 9 of these masks have another size than the image; a listed mask would stop the reader). Source class from the label file; patient = the code in the image name; reference type "not stated".
- **L rows.** Normal: tumor and abscess negative. Benign and malignant: tumor and abscess unknown, no mask, label state none. Source class from the BI-RADS category of the patient (1 normal; 2, 3 benign; 4, 5, 6 malignant; 0 none). 6 images keep `match_kind` near: near pairs (distance 3 to 4) with files of 261023 that are not breast samples ([public_match_e9_bus_uclm_bcmid](public_match_e9_bus_uclm_bcmid.md), Table 2); they are used, as the user decided.
- **Fold maker.** `FoldSpec` has two new fields, `second_val_group` and `scored_after`; the roles `second validation` and `scored after` are the same in every fold and in the fold of the final models, never a test group (ineligible), and `check_folds` refuses a fold where the roles hold other groups.
- **Sample numbers.** v1's unchanged; K from 1,006,160 in table order, then L (1,050 numbers; none shared with the fold file).

## Checks in code

| Check | Result (counts) |
|---|---|
| Counts of K and L equal the acceptance checks of the task (Tables 3 and 4) | equal, 0 differences |
| Mask of a used lesion image of K (n = 226): empty | 0 |
| Mask of a used lesion image of K: another size than the image | 3 (benign) |
| Mask of a used normal image of K (n = 410): a lesion pixel | 0 |
| Mask of a used normal image of K: another size than the image (no mask listed, so no effect) | 9 |
| Label file resolution differs from the image header (all 683 images; the 3 and 9 above and 1 left-out Doppler image) | 13 |
| Image of K or L: pixel hash (decoded in memory) equals the hash of the TASK-496 match table | 1,668 of 1,668 |
| `normal_abnormal` image also in train, val or test under another sample number, by pixel hash | 0 of 636 compared with the 1,032 BCMID images decoded in memory; the images of train, val and test were not decoded in the written run (see Limits) |
| BCMID file image also in train, val, test or `normal_abnormal`, by pixel hash | 0 of 1,032 (same limit) |
| Sample numbers or datasource groups shared between the BCMID file and the fold 1 file | 0 and 0 |

Caption: checks of the written tables. The pixel-hash check is `check_not_shared` (tests on synthetic data refuse a shared image, an image without a hash, a shared sample number and a shared group).

## What the reader accepts

Checked without training, by `SampleReader` of the trainer on the 5,818 public rows of the fold 1 file (the project rows need the taskcrops table and the label tables, which were not read): splits train, val, test and `normal_abnormal` appear with 3,016, 927, 1,875 and 636 rows; the marks column and the source-class column are read for all 636 rows of `normal_abnormal`. Reading every K sample (image, mask and target in memory): **410 of 636 load (all normal images); 226 of 226 lesion images fail with "mask has unequal colour channels".** The BUS-UCLM masks are RGB images with one colour (green on the 174 benign, red on the 90 malignant masks); the reader's mask rule (`public_masks.to_mask`: two values at most, equal colour channels) refuses them. A run on this file stops at the first evaluation of `normal_abnormal` until the reader accepts a single-colour mask or the lesion images are left out. The 3 lesion images with a mask of another size would fail next ("mask size differs from its image").

The BCMID file with the checks of `scripts/score_e9.py` that need no run folder: `rows_without_reference` finds 918 lesion images without a mask, all with tumor state unknown (benign 638, malignant 280); `check_apart` passes (pixel hash decoded for the 1,032 BCMID images and the 636 K images only); `scoring_set` built on a stand-in run reads all 1,032 items (image and target) without error; 326 patients, one source class per patient, one datasource group. The column `left_out` is absent from the file (`score_e9` allows that). Not checked without a run folder: the checkpoints, `validation_records`, the detection threshold, `patient_report` and the written outputs.

## Limits

- **The pixel-hash check does not cover train, val and test.** Their 2,583 project rows have no hash here (the taskcrops table was not on the table list) and the 5,818 public rows were not hashed in the written run. In one earlier dry run the public rows of train, val and test were decoded in memory and hashed (5,818 images, by mistake outside the approved list; nothing was shown or stored): 0 of 636 K images and 0 of the BCMID images matched. Coverage of the project rows rests on [public_match_e9_bus_uclm_bcmid](public_match_e9_bus_uclm_bcmid.md) (no exact match to any of the 29,320 hashes of 261023). The files carry the check's counts in their `attrs` (images 636 or 1,032, others unhashed 8,401).
- **The encrypted copies are not written** (the store did not open; command in the task note).
- BUS-UCLM's normal masks and the BCMID images are not opened or described; only sizes, pixel values, and hashes were read.
- Marks of the v1 rows are `unknown` although the BUSI audit list (the public audit of BUSI, the Kaggle copy of breast ultrasound images, which flags callipers and text) and the metadata of BUS-CoT (a public breast ultrasound set made of several datasources) give some marks in the column `marks`; whether to turn those into `present` is not decided here.
