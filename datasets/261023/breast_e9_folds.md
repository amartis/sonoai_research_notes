# Epic 9 fold table v1, fold 1 (261023_plain)

[TASK-440](../../../backlog/tasks/task-440%20-%20Epic-9-fold-1-file-run-the-fold-maker-on-the-epic-9-sample-table-with-BUS-BRA-as-the-test-split-and-BUSI_WHU-as-the-validation-split-counts-per-role-class-and-datasource-group-DEC-175-rules-9-10-13.md) (epic 9 fold 1 file), [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md)
(epic 9 dataset preparation and splitting; rule 9 makes BUS-BRA the first fold, rule 10 makes BUSI_WHU the validation split, rule 13 asks for fold files as new small tables next to the sample table). Exploratory. Aggregates only: no images, file names, paths or identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md)).

Written on 2026-12-09 in `261023_plain/derived/` (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), local research on machine01), as one `.pkl` and one `.xlsx`, both new; no existing table changed ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a written table is not changed). Read: the epic 9 sample table v1 ([breast_e9_sample_table](breast_e9_sample_table.md)). Made by `sonoai.data.splitting.make_fold` (the fold maker of [TASK-436](../../../backlog/tasks/task-436%20-%20Epic-9-fold-maker-leave-one-datasource-group-out-validation-on-a-whole-named-datasource-group-duplicate-groups-kept-whole-a-minimum-per-class-for-a-test-split-synthetic-tests-DEC-175-rules-8-to-11-13.md), epic 9 fold maker) with the settings: validation split BUSI_WHU; in the fold that tests BUSI_WHU, the validation split is BUS-BRA; 50 as the test-split minimum per class, no group excluded, order by the table's `order` column. No code was added; a short script outside the repository called the maker and wrote the files with `create_files` (refuses an existing file). No image was opened.

Reporting checklists (CLAIM, the checklist for AI studies in medical imaging; STARD, the checklist for diagnostic accuracy studies): not applicable; no model is trained or evaluated. No confidence intervals: all numbers are complete counts of the table.

## Terms

- **Datasource group**: the letters A to J of Table 1 of [DIS-101](../../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (epic 9 proposals), which join datasources that share an image; H is BUS-BRA, I is BUSI_WHU, J is TFUSL, B holds the two BUSI copies of 261023, F holds project rank 6 and TUHD (more in the sample table record). Source class: benign, malignant, normal or none, as in the sample table record.
- **Role** (a word of this record): what an image is used for in one fold: train, validation split, test split, or left out. The test split and the validation split are each one whole datasource group.
- **Fold**: one assignment of every image to a role. Fold 1 has the test split H (BUS-BRA) and the validation split I (BUSI_WHU).
- **Left out** (a word of this record): the role of rows that are not used. The task text says these rows are "in no role"; here they carry the role "left out", so every row has one role.
- **Duplicate group**: rows with the same image content; rule 6 of DEC-175 trains one image per group, so the later copies of a group get the role "left out" (the first copy in the sample table's `order` trains).
- **BUS-CoT**: a public breast ultrasound set made of several datasources, of which TFUSL and TUHD are admitted.

## Result

The table `e9_fold_table_v1_fold1` has 9,118 rows, one per row of the sample table, and the columns image, fold, test_group, role and one_per_duplicate. Fold 1: the test split is datasource group H (BUS-BRA), the validation split is datasource group I (BUSI_WHU). BrEaST (the sealed public test set) is not in the sample table, and neither are the web and paper-figure datasources of BUS-CoT, so none of them has a row here and none is in any role.

### Table 1. Rows per role and source class, fold 1 (n = 9,118 rows)

| Role | Benign | Malignant | Normal | No class | Rows |
|---|---|---|---|---|---|
| train | 1,951 | 2,069 | 70 | 1,509 | 5,599 |
| validation | 560 | 367 | 0 | 0 | 927 |
| test | 1,268 | 607 | 0 | 0 | 1,875 |
| left out | 301 | 331 | 63 | 22 | 717 |
| total | 4,080 | 3,374 | 133 | 1,531 | 9,118 |

### Table 2. Rows per role and datasource group, fold 1 (n = 9,118 rows)

| Group | Train | Validation | Test | Left out | Rows |
|---|---|---|---|---|---|
| A | 781 | 0 | 0 | 0 | 781 |
| B | 452 | 0 | 0 | 327 | 779 |
| C | 500 | 0 | 0 | 0 | 500 |
| D | 235 | 0 | 0 | 26 | 261 |
| E | 234 | 0 | 0 | 16 | 250 |
| F | 860 | 0 | 0 | 254 | 1,114 |
| G | 153 | 0 | 0 | 6 | 159 |
| H | 0 | 0 | 1,875 | 0 | 1,875 |
| I | 0 | 927 | 0 | 0 | 927 |
| J | 2,384 | 0 | 0 | 88 | 2,472 |

### Table 3. Train rows per datasource group and source class, fold 1 (n = 5,599 train rows)

| Group | Benign | Malignant | Normal | No class |
|---|---|---|---|---|
| A | 0 | 0 | 0 | 781 |
| B | 265 | 117 | 70 | 0 |
| C | 0 | 0 | 0 | 500 |
| D | 176 | 59 | 0 | 0 |
| E | 96 | 138 | 0 | 0 |
| F | 297 | 335 | 0 | 228 |
| G | 105 | 48 | 0 | 0 |
| J | 1,012 | 1,372 | 0 | 0 |

### Why 717 rows are left out

556 rows are left out in the sample table itself (its Table 2 gives the reasons). The other 161 rows are later copies of a duplicate group in a training group (B 131, F 17, J 13); each group trains once. No left-out row of the sample table has another role, and no duplicate group has a row in the test or validation split (those groups lie in B, F and J), so the test and validation splits are whole groups.

## Checks of the fold maker (`check_folds`)

All pass (no message): one row per image of the sample table; one test split and one validation split, each one datasource group; those two groups have no row in another role; no left-out row of the sample table has a role; each duplicate group has at most one training row; H passes the test-split minimum (rule 8 of DEC-175, a datasource group is a test split only with at least 50 benign and 50 malignant images: H has 1,268 benign and 607 malignant, one per duplicate group) and so does I (560 and 367; BUSI_WHU is the validation split, not a test split, in fold 1).

Two choices of TASK-436 (the epic 9 fold maker; noted on this task) change no role on this data: counting a duplicate group once for the test-split minimum changes nothing, because H has no duplicate group; and writing "left out" for rows of the sample table that are left out (the task text says "in no role") is a name only, 556 rows.

## Limits

- Only fold 1. The other folds follow after its result (rule 9 of DEC-175, the order of folds: BUS-BRA first, the rest after its result).
- The test-split minimum of 50 per class is an assumption of rule 8 of DEC-175 (the test-split minimum per class).
- A training run that reads images needs the sample table joined with this fold table; no task does that yet (gap noted on TASK-440).
