# Epic 1 sample file v4 on 261023: the AUL datasource group moved to the test split

[TASK-481 (epic 1 sample file v4)](../../../backlog/tasks/task-481%20-%20Epic-1-sample-file-v4-the-AUL-datasource-group-moved-to-the-test-split-with-the-leak-check-and-the-val-minimum-counts-DEC-193.md) made sample file v4 as [DEC-193 (epic 1 public hold-out: the AUL datasource group moves to test, R4 and R1 retrained)](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) asks (rules 1 to 4). Facts and options: [DIS-111 (epic 1 public hold-out discussion)](../../discussions/DIS-111-epic1-public-hold-out-retrain-with-aul-group-as-test.md). The version 3 file and its columns: [anatomy_e1_split.md](anatomy_e1_split.md) (record of the epic 1 split, sections "Sample file version 3"). Aggregates only: no images, file names, folder names or identifiers; datasource groups are given as counts.

**Terms used.** *AUL* = the public liver ultrasound set with liver and mass outlines by its own annotators; its images are exact copies of images in 261023. *Datasource group* = datasources joined because an image occurs under both ([DEC-044 (cirrhosis sample set: quality filter and split; its rule 2 defines datasource groups)](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2). *Positive* and *negative* = organ state values in the `state_*` columns; any other state is unknown. *Minimum counts* = at least 200 positives and 300 negatives per organ in val ([DEC-075 (epic 1 split values)](../../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md)).

## What v4 is

Sample file v4 is sample file v3 with the split of the AUL datasource group's samples set to `test`. The leak check found no sample to drop, so v4 has the same 20,011 rows as v3, in the same order, with the same 14 columns and column types. It is a new file; v3 stays unchanged ([DEC-053 (tables are not changed once written)](../../decisions/DEC-053-table-naming-and-preservation.md)). It is **not** a new draw of the split method ([DEC-071 (parameterised split method)](../../decisions/DEC-071-epic1-splitting-parameterised-split-method.md)): no split spec or search was run. Two test parts (proposed term T481-1: a named part of the test split, here "test, 11 groups" and "test, AUL hold-out") are reported apart ([DEC-193](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) rule 2): "test, 11 groups" (the v3 test split, unchanged, so it stays comparable with [EXP-005 (six epic 1 recipes at seed 0)](../../experiments/EXP-005-epic1-six-recipes-seed0.md)) and "test, AUL hold-out" (the moved group). No number pools the two test parts.

## How it was made

Notebook `notebooks/data/e1-sample-file-v4.ipynb` (committed without outputs; switch `WRITE`, default off). Tables read (plain style, through `sonoai.paths`, approved with the task): the v3 sample file, `images/taskcrops_df.pkl` of `261023_plain`, and the data catalog through `sonoai.catalog` (image membership and relations). The one table written, once, as a new file: `derived/anatomy_e1_samples_v4_261023_plain_df.pkl` in `261023_plain`, with the writer of the split freeze (`pickle.dumps(df, protocol=HIGHEST_PROTOCOL)`, `create_files`: refused when the file exists). No enc1 copy was made. No image was opened; the pixel hashes (`np_md5_c3`) come from the catalog and `taskcrops_df`.

1. **Input check.** The sha256 of v3 equals the one pinned in the epic 1 recipe (`configs/train/recipes/seg_anatomy_v2/261120_epic1.py`).
2. **The AUL group by code.** Catalog membership of the AUL datasource gives 735 pixel hashes; they match 5,241 crops of `taskcrops_df`, all in one datasource; 668 samples of v3 contain one of them, and all 668 are in one datasource group, which holds no other sample.
3. **Leak check** (Table 2). Samples of other groups with the pixel hash of an AUL-group image, on `np_md5_c3` and on `np_md5_c3_current` (the key that joins datasources into groups), counted per split; near image matches (proposed term T371-1: two distinct images whose dHash, a 64-bit perceptual hash, differs by at most 4 bits) from the catalog relation `near_duplicate_of` (dHash Hamming distance at most 4) between an AUL image and an image of a sample of another group.
4. **v4.** The 668 samples set to `test`; no row dropped; every other value kept.

## Results

Table 1. The AUL datasource group in sample file v3 and v4, by split. n = 668 samples (all in one datasource group).

| Split | v3 | v4 |
|---|---|---|
| train | 567 | 0 |
| val | 101 | 0 |
| test | 0 | 668 |

Table 2. Leak check of the AUL group, by what is counted. Exact copies are samples of other datasource groups; near image matches are catalog relations at Hamming distance at most 4 from an AUL image to an image of a sample of another group. A near image match is counted once per AUL image and split of the linked sample, so the split columns can add to more than the total.

| What is counted | Train | Val | Test | Total |
|---|---|---|---|---|
| Samples of other groups that are exact copies of an AUL-group image (n = 19,343 samples of other groups) | 0 | 0 | 0 | 0 |
| Crops of other datasources with an AUL pixel hash (n = 5,241 crops with an AUL hash) | n/a | n/a | n/a | 0 |
| AUL images of the group's samples with a near image match to a sample of the split (n = 668 images) | 10 | 3 | 47 | 55 images, 97 matches; 11 images with a match to train or val |
| All 735 AUL images with a near image match to a sample of the split (n = 735 images, 67 of them in no sample) | 12 | 3 | 52 | 61 images, 110 matches; 13 images with a match to train or val |

The exact-copy count is 0, so 0 samples are dropped (limit set by the task: 20). Near image matches change no split ([DEC-193 (epic 1 public hold-out)](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) rule 4): the result is given with them, and the images with a match to train or val stay in the hold-out. The count that matters for the hold-out is the one for the 668 AUL images of the group's samples: 55 images, 11 with a match to a train or val sample (10 train, 3 val; 47 with a match to test). It equals F4 (the near-match fact of [DIS-111 (epic 1 public hold-out discussion)](../../discussions/DIS-111-epic1-public-hold-out-retrain-with-aul-group-as-test.md): 55 images, 11 to train or val). The count for all 735 AUL images is higher (61 and 13) because 67 AUL images are in no sample of the sample file. Near image matches are unspecific on liver images ([public_match_e6.md](public_match_e6.md), epic 6 public image match).

Table 3. Samples per split in v3 and v4, and the test share. n = 20,011 samples.

| Split | v3 | v4 | Share of samples in v4 (%) |
|---|---|---|---|
| train | 14,836 | 14,269 | 71.3 |
| val | 3,007 | 2,906 | 14.5 |
| test, 11 groups | 2,168 | 2,168 | 10.8 |
| test, AUL hold-out | 0 | 668 | 3.3 |
| test, both test parts | 2,168 | 2,836 | 14.2 |

The test share of 14.2% is above the 13% limit of DEC-075 (epic 1 split values); the departure is accepted in rule 3 of DEC-193 for v4 only.

Table 4. Positive / negative samples per organ and split, v3 and v4. n = 20,011 samples; other states (unknown) are not counted.

| Organ | train v3 | train v4 | val v3 | val v4 | test v3 (= test, 11 groups) | test, AUL hold-out |
|---|---|---|---|---|---|---|
| liver | 11,283 / 3,108 | 10,716 / 3,108 | 2,288 / 630 | 2,187 / 630 | 1,617 / 543 | 668 / 0 |
| kidney | 7,340 / 4,010 | 7,292 / 4,010 | 1,486 / 836 | 1,481 / 836 | 1,063 / 718 | 53 / 0 |
| stomach | 2,646 / 7,824 | 2,508 / 7,824 | 539 / 1,617 | 520 / 1,617 | 367 / 1,512 | 157 / 0 |
| gallbladder | 1,583 / 9,317 | 1,519 / 9,317 | 316 / 1,916 | 301 / 1,916 | 268 / 1,495 | 79 / 0 |

The AUL group adds no negative sample to test and takes none from train or val. The AUL hold-out has no negative for any organ, so a score on it for specificity or for false positives is not possible; only the positive samples are scored.

Table 5. Minimum counts of DEC-075 (epic 1 split values) in the v4 val split (at least 200 positives and 300 negatives per organ). Changed nothing; reported only.

| Organ | Positives in val | Negatives in val | Met |
|---|---|---|---|
| liver | 2,187 | 630 | yes |
| kidney | 1,481 | 836 | yes |
| stomach | 520 | 1,617 | yes |
| gallbladder | 301 | 1,916 | yes |

## Checks

- Every row outside the AUL group is identical to v3 (n = 19,343 of 20,011 rows, all 14 columns, `pandas.testing.assert_frame_equal` with exact comparison); the 668 AUL rows differ from v3 in `split` only.
- Columns, column order, column types, the index type (a plain range) and the pickle protocol (5) equal those of v3. The bytes of v3 do not come back identical from a read and write with the same call (equal strings are shared objects in the original; same content), so the schema is proved by code on the table, not by bytes.
- The "test, 11 groups" test part equals the v3 test split, row for row.
- The attributes stored in the file (`attrs`) differ from v3: v3 holds the split spec and its search statistics, which do not describe v4; v4 holds the dataset name, the name and sha256 of v3, the rule, and the counts moved (668) and dropped (0).
- The notebook with `WRITE` off recomputes v4 and asserts that the file equals it (table, attributes and bytes); run twice after the write, passed.

## The file

| Item | Value |
|---|---|
| Name | `derived/anatomy_e1_samples_v4_261023_plain_df.pkl` in `261023_plain` |
| sha256 | `96908b90c4d9e5632586983a16f894a0a067a5122ef1ea28b225f2622563381d` (computed on the written file; equals the recomputed table) |
| Size | 2,949,457 bytes |
| Rows and columns | 20,011 samples, 14 columns (as v3) |
| Version 3 sha256 (input) | `fdf85557fa5c825f0c85f1b71522476bb73c82b2c88fa33889b56dd07000fa32` |
| Enc1 copy | none made |

## Departures from earlier decisions

The test share of 14.2% is above the 13% limit of DEC-075 (epic 1 split values), and v4 is not a draw of the split method of DEC-071 (epic 1 splitting: a parameterised split method); both are accepted in rule 3 of DEC-193 (epic 1 public hold-out) for v4 only. The AUL group is one datasource group, so the datasource-group rule of DEC-044 (cirrhosis sample set: quality filter and split, rule 2) is kept.

## Limits and not checked

- Samples of one datasource group are not independent; this record gives counts, no confidence intervals.
- The near image match counts rest on the catalog relations `near_duplicate_of` as recorded; near image matches are unspecific on liver images, so they are a count, not a finding of shared patients.
- Whether an enc1 copy of v4 is needed for the GPU box or RunPod: not made; the training task decides ([DEC-193 (epic 1 public hold-out)](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) rule 5, retraining). The recipe files still point to v3; they were not edited.
- Reporting checklists (CLAIM, STARD): not applicable (no model).

## Next step

Recipes for R4 and R1 on v4 take the sha256 above ([DEC-193](../../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md) rule 5). The AUL three-way comparison on the hold-out follows [TASK-470 (AUL images, three-way comparison)](../../../backlog/tasks/task-470%20-%20Epic-1-AUL-images-of-the-val-split-liver-the-model-against-our-labeler-and-against-AULs-annotators-beside-our-labeler-against-AULs-annotators.md) as an experiment record with levels set in advance (rule 6).
