# Epic 9 sample table v3, fold 1 table v3 and fold 1 sample file v3 (261023_plain): the version to use

[TASK-499](../../../backlog/tasks/task-499%20-%20Epic-9-sample-table-v2-and-fold-1-files-with-BUS-UCLM-DEC-198.md) (epic 9 sample table v2 and fold 1 files),
[DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools per run; rule 3: BUS-UCLM is a second validation split),
[DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md) (BCMID as a second test for normal against abnormal; point 3: the images used).
**Version 3 is the version to use. Version 2 ([breast_e9_sample_table_v2](breast_e9_sample_table_v2.md)) is replaced and moved to `derived/obsolete/`**: 3 benign BUS-UCLM images in v2 have a lesion mask of another size and shape than their image, which the trainer's reader refuses at every evaluation of the second validation split; the user decided on 2026-12-11 to leave them out. Version 1 of the tables: [breast_e9_sample_table](breast_e9_sample_table.md) and [breast_e9_folds](breast_e9_folds.md). The match that chose the other left-out images: [public_match_e9_bus_uclm_bcmid](public_match_e9_bus_uclm_bcmid.md) ([TASK-496](../../../backlog/tasks/task-496%20-%20Epic-9-match-BUS-UCLM-against-the-breast-images-DEC-198-rule-3.md), fingerprint match of BUS-UCLM and BCMID). Exploratory. Aggregates only: no images, file names, paths, patient codes or other identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts not masked). No confidence intervals: every number is a complete count of a table.

Written on 2026-12-11 in `261023_plain/derived/` (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research) by `sonoai.data.sample_table_e9 --v2` and `sonoai.data.sample_file_e9 --version 3` (code branch `claude/dev01/data-t499-tables`). All files are new; no existing table changed ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a written table is not changed). The five version 2 files moved to `derived/obsolete/` after version 3 was written and checked (the user approved the move); the BCMID sample file of version 2 stays in `derived/`, unchanged.
Read (table list approved with the task, and the session's standing ok for reading tables, [DEC-167](../../decisions/DEC-167-assist-session-type-research-assistant.md), assist session type): the v1 sample table, fold table and sample file, the TASK-496 match table, the label files of BUS-UCLM and BCMID, the [TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md) match table of the five public breast sets and the project fingerprint table (both for hashes only), and, in memory, the two sets' image headers, image files and mask files.

## Files

| File | Rows | Columns | SHA-256 |
|---|---|---|---|
| `e9_sample_table_v3_df.pkl` | 10,851 (v1 9,118 + BUS-UCLM 683 + BCMID 1,050) | 25 (v1's 24 + `measurement_marks`) | f4b2d98e7083834a264d0d1d7c6b3a1a43e798aa718f5334537337db1a1c2413 |
| `e9_sample_table_v3_df.xlsx` | 10,851 | 25 | 1f64c97451d54f379cc659135fb4e9a5bbe24e90353cf191c8c1a0c5c40fc9cf |
| `e9_fold_table_v3_fold1_df.pkl` | 10,851 | 5 (as v1) | 9b0a78b3c078a7b173f797400e9b1b48fa43db33c3f2de5f6c0faca4f9d840da |
| `e9_fold_table_v3_fold1_df.xlsx` | 10,851 | 5 | bb22dc78883761c767db3b77fc77c87114a6b7c24e34c3ceb3ec2162e2cd1147 |
| `e9_samples_v3_fold1_df.pkl` | 9,034 (train 5,599; val 927; test 1,875; normal_abnormal 633) | 18 (v1's 17 + `measurement_marks`) | 4b6b8f6500bedd9498b640842d926e598f3e8d35fa5b35993ac91d305b4eed48 |
| `e9_samples_v2_bcmid_df.pkl` (version 2, not rewritten) | 1,032 (all split test) | 18 | c975c8c9c8c70bffef2f5651642d6d5798db9a68ef77fa2e170c3bf0d2110eb4 |

Caption: files of this record. The encrypted copies of the fold 1 file v3 and the BCMID file are not written by the agent (the enc1 store does not open in an agent session); the user runs them, commands on the task note.

## Terms

- **Datasource group K**: BUS-UCLM (683 images, 38 patient codes). The second validation split of every fold, role `second validation` (proposed term T499-1), split name `normal_abnormal` in the sample file. Never trains, never a test split (rule 3 of [DEC-198](../../decisions/DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md)).
- **Datasource group L**: BCMID (1,050 ultrasound images of 332 patients). Role `scored after` (proposed term T499-2): in no split of any fold; its own sample file with split `test`, scored after training (point 1 of [DEC-199](../../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md)).
- **Unmarked image**: `measurement_marks` is `absent` (BUS-UCLM label file: Marks = No). `present` = Marks Yes. `unknown` = not checked (every v1 row, every BCMID row).
- Other terms (datasource group A to J, role, left out): [breast_e9_folds](breast_e9_folds.md).

## Result

### Table 1. Rows per role and source class, fold 1 v3 (n = 10,851 rows)

| Role | Benign | Malignant | Normal | No class | Rows |
|---|---|---|---|---|---|
| train | 1,951 | 2,069 | 70 | 1,509 | 5,599 |
| validation (I) | 560 | 367 | 0 | 0 | 927 |
| test (H) | 1,268 | 607 | 0 | 0 | 1,875 |
| second validation (K) | 153 | 70 | 410 | 0 | 633 |
| scored after (L) | 638 | 280 | 114 | 0 | 1,032 |
| left out | 328 | 351 | 74 | 32 | 785 |
| total | 4,898 | 3,744 | 668 | 1,541 | 10,851 |

Caption: rows per role and source class. The first three role rows equal Table 1 of v1; "left out" is v1's 717 plus K 50 and L 18.

### Table 2. Rows per role and datasource group, fold 1 v3 (n = 10,851 rows)

| Group | Train | Validation | Test | Second validation | Scored after | Left out | Rows |
|---|---|---|---|---|---|---|---|
| A to G, J | as v1 | 0 | 0 | 0 | 0 | as v1 | 6,316 |
| H | 0 | 0 | 1,875 | 0 | 0 | 0 | 1,875 |
| I | 0 | 927 | 0 | 0 | 0 | 0 | 927 |
| K | 0 | 0 | 0 | 633 | 0 | 50 | 683 |
| L | 0 | 0 | 0 | 0 | 1,032 | 18 | 1,050 |

Caption: rows per role and datasource group. Groups A to G and J have the rows of Table 2 of [breast_e9_folds](breast_e9_folds.md) (train 5,599, left out 717); the code compares every cell of Tables 1 and 2 with the record (`check_fold1_tables`): all equal.

### Table 3. K and L: used and left out, by source class (n = 683 and 1,050 rows)

| Group | Used: benign | malignant | normal | Left out, first reason (rows) |
|---|---|---|---|---|
| K (BUS-UCLM) | 153 | 70 | 410 | Doppler 37 (benign 17, malignant 19, normal 1); combined 6 (benign 1, normal 5); copies of images under another code 4 (malignant 1, normal 3); lesion mask of another size than its image 3 (benign) |
| L (BCMID) | 638 | 280 | 114 | copies shared across patients 7 (benign 5, normal 2); empty file 1 (benign); no class (BI-RADS 0) 10 |

Caption: used and left-out rows of K and L. K: Doppler and combined are left out by rule 3 of DEC-198 and rule 5 of [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation and splitting); the 4 copies are all the images of one patient code, exact copies of images under another code (user decision of 2026-12-11); the 3 benign images of one patient code have a mask that is 14% to 16% off the image's aspect ratio and 121 to 138 pixels taller and 64 to 66 wider than the image (user decision of 2026-12-11; the rule in code is "a used lesion image whose mask header size differs from its image header size"). A fourth benign image with the same fault is already left out as Doppler. L: the 7 near copies shared across patients and the empty file are left out by the user's decision of 2026-12-11; BI-RADS 0 by point 3 of DEC-199. K used: 37 patient codes (benign 23, malignant 16, normal 34 codes; a code can have several classes); L used: 326 patients (normal 50, benign 213, malignant 63; one class per patient).

### Table 4. K used rows by source class and measurement marks (n = 633 images)

| | Benign | Malignant | Normal | All |
|---|---|---|---|---|
| unmarked (`absent`) | 79 | 35 | 401 | 515 |
| marked (`present`) | 74 | 35 | 9 | 118 |

Caption: measurement marks on the 633 used BUS-UCLM images. The unmarked row is the choice of the abnormal pool (rule 3 of DEC-198).

## Differences from version 2 (compared in code)

- Sample table: the same 10,851 rows and 25 columns; 4 rows differ, all in `left_out_reasons` and 3 of them also in `left_out` (the 3 benign images, now `mask_size_differs`; the fourth is the Doppler image, whose reasons gain the same word, its role stays `left out`). No other value differs.
- Fold table: 3 rows differ, all from `second validation` to `left out`.
- Fold 1 sample file: 3 rows fewer (9,037 to 9,034; `normal_abnormal` 636 to 633); the other 9,034 rows have no changed value in any of the 18 columns.
- Against v1: no v1 row changed in any column (one column added, `measurement_marks`, "unknown"); the fold roles of the 9,118 v1 rows and the 8,401 rows of the v1 sample file are the same.
- The BCMID file of v2 is unchanged (same 1,032 rows and SHA-256), its attrs name the v2 input tables, which are now in `derived/obsolete/`; the code reads them there.

## Rules applied

- **K rows.** A lesion image: tumor positive, abscess unknown, label state tumor_source_class, one mask file. A normal image: tumor and abscess negative, label state no_lesion, **no mask file listed** (its mask is all background; 9 of these masks have another size than the image and would stop the reader). Source class from the label file; patient = the code in the image name; reference type "not stated". A Yes/No cell of the label file must be Yes, Y, No or N (`yes()` refuses any other value; the file has one "Y").
- **L rows.** Normal: tumor and abscess negative. Benign and malignant: tumor and abscess unknown, no mask, label state none. Source class from the BI-RADS category of the patient (1 normal; 2, 3 benign; 4, 5, 6 malignant; 0 none). 6 images keep `match_kind` near: near pairs (distance 3 to 4) with files of 261023 that are not breast samples ([public_match_e9_bus_uclm_bcmid](public_match_e9_bus_uclm_bcmid.md), Table 2); they are used, as the user decided.
- **Fold maker.** `FoldSpec` has two new fields, `second_val_group` and `scored_after`; the roles are the same in every fold and in the fold of the final models, never a test group, and `check_folds` refuses a fold where the roles hold other groups.
- **Sample numbers.** v1's unchanged; K from 1,006,160 in table order, then L; none shared with the fold file.

## Checks in code

| Check | Result (counts) |
|---|---|
| Counts of K and L equal the acceptance checks (Tables 3 and 4) | equal, 0 differences |
| Used lesion image of K (n = 223): mask empty / mask size differs from image | 0 / 0 |
| Used normal image of K (n = 410): a lesion pixel in its mask | 0 |
| Used lesion image of K: a mask the trainer's reader refuses | 0 (one pure colour per mask, 0 and 255 only; green on the 153 benign, red on the 70 malignant masks) |
| Image of K or L: pixel hash decoded in memory equals the hash of the TASK-496 match table | 1,668 of 1,668 (v2 run; the 3 left-out images are among them) |
| `normal_abnormal` image (n = 633): pixel hash equal to a hash of group L (1,032 images, decoded in memory) | 0 |
| `normal_abnormal` image: pixel hash equal to any of 11,485 hashes of the TASK-402 match table (the five public breast sets and the project hashes it matched) | 0 |
| `normal_abnormal` image: pixel hash equal to any of the 29,320 hashes of the project fingerprint table (every file of 261023) | 0 |
| BCMID file image (n = 1,032): the same three comparisons (with K, 636 images in the v2 tables the file was made from) | 0, 0, 0 |
| Sample numbers or datasource groups shared between the BCMID file and the fold 1 file | 0 and 0 |

Caption: checks of the written tables. The pixel-hash check (`check_not_shared`, `check_against_tables`) compares pixel hashes (`md5_c3` of the decoded pixels) only; resized or re-encoded copies are the work of the match tables. **Coverage of train, val and test:** their images are not decoded. The two hash tables hold a hash for every file of the project dataset (29,320 distinct hashes of 29,468 files, a superset of the project rows) and for every image of BUS-BRA, BUSI, BUSI_WHU, BUS-CoT and BrEaST (BUSI: the Kaggle copy of breast ultrasound images; BUS-CoT: a public breast ultrasound set made of several datasources, of which the datasources TFUSL and TUHD are admitted for training; BrEaST: the sealed public test set, never trained on), so no row of train, val or test is missing from them; TASK-496 found 0 exact matches of BUS-UCLM or BCMID with them by the same hashes. The two tables use the same hash function: 1,026 hashes occur in both, and the hash of the K and L images computed here equals the one TASK-496 stored for each of the 1,668 images. Tests on synthetic data refuse a shared image, an image without a hash, a shared sample number and a shared group.

## What the reader accepts

Checked without training, by `SampleReader` of the trainer (with the single-colour mask rule of [TASK-507](../../../backlog/tasks/task-507%20-%20Epic-9-mask-reader-accepts-single-colour-masks-BUS-UCLM.md), mask reader for single-colour masks) on the 5,818 public rows of the fold 1 file v3 (the project rows need the taskcrops table and the label tables, which were not read): splits train, val, test and `normal_abnormal` appear with 3,016, 927, 1,875 and 633 rows; the marks column and the source-class column are read for all 633 rows of `normal_abnormal`. **Reading every sample of `normal_abnormal` (image, mask and target in memory): 633 of 633 load** (223 lesion images and 410 normal images). The 5,818 public rows are the public rows of train, val and test as in v1.

The BCMID file with the checks of `scripts/score_e9.py` that need no run folder: `rows_without_reference` finds 918 lesion images without a mask, all with tumor state unknown (benign 638, malignant 280); `check_apart` passes; `scoring_set` on a stand-in run reads all 1,032 items (image and target); 326 patients, one source class per patient, one datasource group. The column `left_out` is absent from the file (`score_e9` allows that). Not checked without a run folder: the checkpoints, validation records, the detection threshold, `patient_report` and the written outputs.

## Limits

- Marks of the v1 rows are `unknown` although the BUSI audit list (the public audit of BUSI images, which flags callipers and text) and the BUS-CoT metadata give some marks in the column `marks`; whether to turn those into `present` is not decided here.
- The label file gives 856x606 for every BUS-UCLM image and every mask is that size; 670 images are, 13 are not (3 left out here, 1 Doppler, 9 normal with no mask listed).
- BUS-UCLM's masks and the BCMID images are not opened or described; only sizes, pixel values and hashes were read.
- The encrypted copies are the user's step.
