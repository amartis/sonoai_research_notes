# Epic 9 training sample file, fold 1 (261023_plain)

[TASK-456](../../../backlog/tasks/task-456%20-%20Epic-9-training-sample-file-of-fold-1-join-of-the-sample-table-and-the-fold-table-for-the-segmentation-reader-with-its-encrypted-copy-found-in-TASK-440.md) (epic 9 training sample file of fold 1), [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md)
(epic 9 dataset preparation and splitting; rule 9 makes BUS-BRA the first fold, rule 10 makes BUSI_WHU the validation split, rule 13 asks for fold files next to the sample table). Exploratory. Aggregates only: no images, file names, paths or identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md)).

**State: the plain file and its encrypted copy are written.** Written on 2026-12-10 on machine01 with the user's ok, as one new `.pkl` in `derived/` (8,401 rows, SHA-256 `7c21fcb21069f2716fb48d8ec19c8b300b8771f8e3ff43dd9cd2126419f45cb2`; plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), local research on machine01): both tables read through `sonoai.paths`, the join made in memory, counts printed and equal to the fold record. The user made the encrypted copy on the same day (it needs the passphrase). Read: the epic 9 sample table v1 ([breast_e9_sample_table](breast_e9_sample_table.md)) and the fold table v1 of fold 1 ([breast_e9_folds](breast_e9_folds.md)). No image was opened. Reporting checklists (CLAIM, STARD): not applicable, no model is trained or evaluated. No confidence intervals: all numbers are complete counts.

## What is made

Module `sonoai.data.sample_file_e9` (`python -m sonoai.data.sample_file_e9`, branch `claude/dev02/data-t456-sample-file`). It joins the two tables on `image` into the sample file that the segmentation reader (`SampleReader`, [TASK-437](../../../backlog/tasks/task-437%20-%20Epic-9-segmentation-path-reads-public-images-and-masks-from-the-public-root-next-to-project-images-by-the-sample-tables-read-from-column-synthetic-tests-DEC-175-rule-14.md), public images in the segmentation path) reads as `Data(split='derived/<name>.pkl')`. Chosen name: `derived/e9_samples_v1_fold1_df.pkl` (the table naming of [DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md): logic, version, fold, datastyle).

- **Roles to splits.** Role train becomes split train, validation becomes val, test stays test. Every other role (left out, scored apart) is dropped, because the reader has no left-out filter.
- **Refused.** An image in one table only or repeated; a role outside the fold maker's role words; more than one fold number; a row left out in the sample table that has a role; a datasource group with rows in two of train, val and test; a duplicate group with rows in two splits or two train rows.
- **Columns kept** (the sample table's own names): `sample`, `taskcrops_ids`, `split`, `read_from`, `public_image`, `public_masks`, `width`, `height`, `state_breast_tumor`, `state_breast_abscess`, `source_class` (what the reader and the task kind `seg_breast_v1` need); `datasource`, `datasource_group`, `duplicate_group`, `patient_id`, `reference_type`, `label_state` (sampler and epic 9 report). `image` is not kept; `sample` links back to the sample table. The table's `attrs` hold the dataset, the fold number and the SHA-256 of both input files. `patient_id` is set on the 5,818 public rows and null on the 2,583 project rows.
- **Modes.** Dry run by default (counts only); `--write` creates the plain file once (`create_files` refuses an existing file); `--enc-copy-only` puts the file's bytes into the enc1 store with `write_enc_copy` as epic 7 does, and refuses when the file's `attrs` differ from the current input files.

## Dry run (n = 9,118 joined rows; 8,401 in the file)

Rows per role, source class and datasource group equal Tables 1 and 2 of [breast_e9_folds](breast_e9_folds.md) cell by cell (the module compares them and exits with an error on any difference). Rows per split:

### Table 1. Rows of the sample file per split and origin (n = 8,401)

| Split | Datasource groups | Project rows | Public rows | Rows |
|---|---|---|---|---|
| train | A to G, J | 2,583 | 3,016 | 5,599 |
| val | I (BUSI_WHU) | 0 | 927 | 927 |
| test | H (BUS-BRA) | 0 | 1,875 | 1,875 |

The reader's own checks accept the rows in memory: `check_sample_file` (unique sample numbers, splits, the public columns, no taskcrops ids on public rows) and `check_target_columns` for `seg_breast_v1` (the three sample columns present; an empty taskcrops frame stands in for the clash test, as no other table was read). 717 rows are dropped (all left out); none is scored apart. 139 train rows have a duplicate group, one train row each; val and test have none.

### Table 2. Training rows per sampler class and steps per epoch (n = 5,599 train rows)

| Sampler class (column = value) | Train rows | Share of train |
|---|---|---|
| source_class = benign | 1,951 | 34.8% |
| source_class = malignant | 2,069 | 37.0% |
| state_breast_abscess = positive | 140 | 2.5% |

Steps per epoch at batch 32: 174 (5,599 // 32; the sampler of [DEC-115](../../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) draws as many samples as train holds, and the loader drops the last short batch). The classes overlap: of the 140 abscess-positive rows, 122 have no source class, 17 are benign and 1 is malignant; they sit in groups C (108), F (14), G (12), D (5) and E (1). 1,457 train rows are in none of the three classes (no source class and no abscess outline, or normal).

## Limits and open points

- **Abscess state on val and test.** `state_breast_abscess` is `unknown` for all 927 val and 1,875 test rows (public rows carry the setting `unknown` of the sample table), and for the public train rows; positives and negatives exist only in the project rows (140 positive, 92 negative of 232 labelled; 2,351 unknown in train). The abscess class cannot be scored on val or test.
- Fold 1 only; the other folds follow with the fold table command of [TASK-489](../../../backlog/tasks/task-489%20-%20Epic-9-fold-table-command-for-all-folds-rebuild-fold-1-write-folds-2-to-7-and-the-final-fold-refuse-a-scored-apart-pair-whose-test-group-no-fold-tests-found-in-TASK-440-split-from-TASK-456.md) (epic 9 fold table command). The comparison with the fold record is wired for fold 1 only.
- The `.xlsx` twin of the sample table is not repeated for this file (a training file, read by code).
- The encrypted copy is not yet compared with the plain file: the first run on the pod compares its SHA-256 ([EXP-013](../../experiments/EXP-013-epic9-round1-fold1-seed0.md), epic 9 round 1).
