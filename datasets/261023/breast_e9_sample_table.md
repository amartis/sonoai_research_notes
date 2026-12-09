# Epic 9 sample table v1 (261023_plain)

[TASK-435](../../../backlog/tasks/task-435%20-%20Epic-9-sample-table-one-row-per-breast-sample-of-261023-and-per-admitted-public-image-with-datasource-group-source-class-reference-type-label-state-left-out-reason-duplicate-group-and-marks-dataset-record-DEC-175-rule-12.md) (epic 9 sample table), [DEC-175](../../decisions/DEC-175-epic9-dataset-preparation-splitting.md)
(epic 9 dataset preparation and splitting; rule 12 (the epic 9 sample table) asks for this one table: one row per breast sample and per admitted public image, never changed after writing), [DIS-101](../../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md)
(epic 9 proposals; its Table 1 names the datasource groups A to J and ranks the 261023 datasources by size, rank 1 the largest). Exploratory. Aggregates only: no images, file names, paths,
datasource ids or other identifiers; small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md)).

Built and written on 2026-12-09 in `261023_plain/derived/` (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md),
plain style for local research), as one `.pkl` and one `.xlsx`, by `sonoai.data.sample_table_e9` (branch
`claude/dev02/data-t435-sample-table`, commit f096a69). Both files are new; no existing table changed ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md)). Read (table list
approved by the user): the project dataset's taskcrops table, sample-label index v2, the strict_v1 presence table on it (strict_v1: the presence policy of [DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md), the first presence policies, which calls a label negative only when a closure answer closes it; [sample_label_presence](sample_label_presence.md)),
the public breast image match table of [TASK-402](../../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md), the metadata of BUS-BRA, BUSI_WHU, BUSI (Kaggle copy) and BUS-CoT, and the
BUSI public audit list (Pawlowska et al., Mendeley Data, DOI 10.17632/k8t3gnx9h6.1, CC BY 4.0; sha256 checked against the pin in the module).
No image was opened. BrEaST, the sealed external public test set of epic 9, is not in the table.

Reporting checklists (CLAIM, STARD): not applicable; this is a table of labels and sources, no model is trained or evaluated.
No confidence intervals: all numbers are complete counts of the table.

## Terms

- **Presence state**: positive, negative or unknown, per label (here breast tumor and breast abscess), as the presence policy gives it.
- **Closed negative**: a negative given by a closure answer of the labelers (for example "no breast disease" closes tumor and abscess).
- **Source class**: benign, malignant or normal as the datasource gives it (the whole word in a project sample's path, the set's own table for a public image), else none; epic 9 term, see the [glossary](../../../docs/glossary/epic9-breast-ultrasound-diagnosis.md). It is not a labeler's label.
- **Label state**: the case of rule 3 (training target per label state) of [DEC-171](../../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) that a row falls in: tumor with source class, tumor without source class, abscess, or no lesion.
- **seg_breast_v1**: the epic 9 task kind of [TASK-430](../../../backlog/tasks/task-430%20-%20Epic-9-task-kind-softmax-over-background-benign-lesion-malignant-lesion-and-abscess-with-allowed-class-sets-a-tumor-outline-with-no-source-class-leaves-the-class-open-synthetic-tests-DEC-171.md) (breast lesion segmentation and diagnosis); it reads the two presence-state columns and the source class.
- **Duplicate group**: rows with the same image content (BUSI audit list groups; equal pixel hash inside BUS-CoT); rule 6 of DEC-175 trains one image per group.
- **Public sets and datasources**: BUS-BRA, BUSI_WHU and BUSI are public breast sets; BUS-CoT is a public set made of several datasources, of which TFUSL and TUHD are admitted; BrEaST is the sealed public test set.

## Result

9,118 rows, 24 columns: 2,958 project rows (one per breast sample of 261023) and 6,160 public rows (BUS-BRA 1,875, BUSI_WHU 927,
and from BUS-CoT the TFUSL datasource 2,472 and the TUHD datasource 886; TUHD joins project group F). Used 8,562 rows; left out 556.
Source class of all rows: benign 4,080, malignant 3,374, normal 133, none 1,531.

**Abscess setting of public rows:** unknown. The public sets never offered abscess, so outside the lesion mask the allowed-class
set keeps abscess (rule 3 of [DEC-066](../../decisions/DEC-066-epic1-model-task-label-set-softmax.md), the Epic 1 sample-label rules); the user decided this on 2026-12-09. The alternative (negative) would
have set 6,160 public rows negative and changed nothing else.
A matched public class of "other" (empty, follow-up or unknown) counts as a class mismatch with the source class of the project sample (1 row in this table).

### Table 1. Rows per datasource group, source class and use (n = 9,118 rows; 8,562 used, 556 left out)

| Datasource group | Made of (project rank = the datasource rank of Table 1 of DIS-101) | Benign | Malignant | Normal | No class | Rows | Used |
|---|---|---|---|---|---|---|---|
| A | project rank 1 | 0 | 0 | 0 | 781 | 781 | 781 |
| B | project (BUSI copies) | 437 | 209 | 133 | 0 | 779 | 583 |
| C | project rank 3 | 0 | 0 | 0 | 500 | 500 | 500 |
| D | project rank 4 | 190 | 71 | 0 | 0 | 261 | 235 |
| E | project rank 5 | 100 | 150 | 0 | 0 | 250 | 234 |
| F | project rank 6 and TUHD | 384 | 480 | 0 | 250 | 1,114 | 877 |
| G | project rank 7 | 107 | 52 | 0 | 0 | 159 | 153 |
| H | BUS-BRA | 1,268 | 607 | 0 | 0 | 1,875 | 1,875 |
| I | BUSI_WHU | 560 | 367 | 0 | 0 | 927 | 927 |
| J | TFUSL | 1,034 | 1,438 | 0 | 0 | 2,472 | 2,397 |

Group F has 228 project rows and 886 TUHD rows; its 250 no class rows are 228 project rows and 22 TUHD rows. Used by class: benign 3,869, malignant 3,086, normal 98, none 1,509.

### Table 2. Left out rows per reason (n = 9,118 rows; 556 left out). "First": rows whose first reason in the order of the table is this one (the 556 add up here); "Any": rows that carry this reason, also when another reason comes first

| Reason (order: the left-out pool of rule 6 of [DEC-173](../../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md), the labeler-answer rules; then rule 5 of DEC-175, what is left out and counted apart) | First | Any |
|---|---|---|
| skipped by a labeler | 28 | 28 |
| answers contradict (outline with "no breast disease") | 2 | 2 |
| labeler against source class (disagreement) | 142 | 142 |
| source class differs from the matched public class | 1 | 1 |
| BUSI audit: armpit | 44 | 70 |
| BUSI audit: two class folders | 10 | 18 |
| BUSI audit: needle | 6 | 7 |
| Doppler frame | 195 | 195 |
| elastography frame | 16 | 16 |
| not breast | 66 | 66 |
| near the sealed test set BrEaST | 28 | 28 |
| no lesion mask | 1 | 1 |
| no benign or malignant class | 17 | 22 |
| image not decodable | 0 | 1 |
| total | 556 | |

### Table 3. Left out rows (n = 556) per datasource group and source class, by first reason

| Group, class | Left out | Reasons (count) |
|---|---|---|
| B benign | 88 | disagreement 61, armpit 8, Doppler 10, two class folders 6, skipped 1, contradict 1, class mismatch 1 |
| B malignant | 73 | disagreement 35, skipped 17, armpit 12, needle 4, two class folders 3, Doppler 1, contradict 1 |
| B normal | 35 | armpit 24, disagreement 8, needle 2, two class folders 1 |
| D benign | 14 | disagreement 10, skipped 4 |
| D malignant | 12 | disagreement 10, skipped 2 |
| E benign | 4 | skipped 4 |
| E malignant | 12 | disagreement 12 |
| F benign | 85 | Doppler 54, near BrEaST 26, elastography 5 |
| F malignant | 130 | Doppler 116, elastography 9, not breast 3, near BrEaST 2 |
| F no class | 22 | no class 17, Doppler 3, elastography 2 |
| G benign | 2 | disagreement 2 |
| G malignant | 4 | disagreement 4 |
| J benign | 18 | not breast 13, Doppler 5 |
| J malignant | 57 | not breast 50, Doppler 6, no mask 1 |

Groups A, C, H and I have no left out row.

### Table 4. Test split limit of rule 8 of DEC-175 (a datasource group is a test split only with at least 50 benign and 50 malignant images): used images only (n = 8,562), counted one per duplicate group

| Group | Benign | Malignant | Passes |
|---|---|---|---|
| A | 0 | 0 | no |
| B | 265 | 117 | yes |
| C | 0 | 0 | no |
| D | 176 | 59 | yes |
| E | 96 | 138 | yes |
| F | 297 | 335 | yes |
| G | 105 | 48 | no (malignant below 50) |
| H | 1,268 | 607 | yes |
| I | 560 | 367 | yes |
| J | 1,012 | 1,372 | yes |

The table has 424 rows in duplicate groups (300 of them used; 152 groups in B, 25 in F, 13 in J); the first used copy of a group trains (rule 6 of DEC-175).

### Table 5. Presence states (positive, negative or unknown per label) that seg_breast_v1 reads: rows used (n = 8,562), all rows (n = 9,118) in brackets; the abscess columns follow the setting "unknown" for public rows

| Group | Tumor positive | Tumor negative | Tumor unknown | Abscess positive | Abscess negative | Abscess unknown |
|---|---|---|---|---|---|---|
| A | 769 (769) | 12 (12) | 0 | 0 | 12 (12) | 769 (769) |
| B | 485 (540) | 98 (221) | 0 (18) | 0 | 98 (223) | 485 (556) |
| C | 392 (392) | 0 | 108 (108) | 108 (108) | 0 | 392 (392) |
| D | 230 (230) | 0 (20) | 5 (11) | 5 (5) | 0 (20) | 230 (236) |
| E | 233 (233) | 0 (12) | 1 (5) | 1 (1) | 0 (12) | 233 (237) |
| F | 853 (1,090) | 10 (10) | 14 (14) | 14 (14) | 10 (10) | 853 (1,090) |
| G | 141 (141) | 0 (6) | 12 (12) | 12 (12) | 0 (6) | 141 (141) |
| H | 1,875 | 0 | 0 | 0 | 0 | 1,875 |
| I | 927 | 0 | 0 | 0 | 0 | 927 |
| J | 2,397 (2,471) | 0 | 0 (1) | 0 | 0 | 2,397 (2,472) |

Abscess positives are the 140 of 261023 (C 108, D 5, E 1, F 14, G 12; all are used). Closed abscess negatives over all rows are 283
(A 12, B 223, D 20, E 12, F 10, G 6), all project rows; the 98 used normal images of group B are among them. Public rows add no
positive and no closed negative.

Label states of the used rows (rule 3 of [DEC-171](../../decisions/DEC-171-epic9-model-task-definition-disease-scope.md), the training target per label state): tumor with source class 6,937 (B 485, D 230, E 233,
F 649, G 141, H 1,875, I 927, J 2,397), tumor without source class 1,365 (A 769, C 392, F 204), abscess 140 (C 108, D 5, E 1, F 14, G 12),
no lesion 120 (A 12, B 98, F 10); together the 8,562 used rows.

## Limits

- The abscess value of public rows is a setting, not an observation.
- Image sizes of 3,357 BUS-CoT rows and 4 BUS-BRA rows differ between the set's own table and the image header; the header value is stored. One BUS-CoT header was unreadable.
- Label states, left-out reasons and counts are reproducible with `python -m sonoai.data.sample_table_e9` (dry run, no `--write`).
