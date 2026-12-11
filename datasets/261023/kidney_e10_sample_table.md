# Epic 10 sample table v1 (261023_plain): origin check, three folds and validation splits

[TASK-505](../../../backlog/tasks/task-505%20-%20Epic-10-sample-table-and-three-folds-origin-check-of-the-two-stone-heavy-groups-kept-kidney-crops-with-a-state-per-finding-the-copy-of-Open-Kidney-held-out-seeded-fold-search-dataset-record-DEC-201.md)
(epic 10 sample table and three folds), [DEC-201](../../decisions/DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md)
(epic 10 dataset preparation and splitting: rule 1 the samples, rule 2 the copy of Open Kidney held out, rules 3 to 5 the
three folds by a seeded search, rule 7 the origin check, rule 11 the URI-CAD near crops, rule 13 one sample table in
`derived/`), rule 6 of [DEC-205](../../decisions/DEC-205-epic10-optimisation-recipe-rounds-seeds.md) (epic 10 optimisation:
the largest stone group is never a validation group) and rule 12 of
[DEC-203](../../decisions/DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10 metrics: the contested
crops are scored only for the human-line comparison). Open Kidney is the public kidney outline set; URI-CAD is the sealed
external kidney test set. The human-line comparison scores the model against each of the two labeling projects on the
crops both answered (rule 9 of [DEC-202](../../decisions/DEC-202-epic10-benchmark-uri-cad-mapping-human-line-open-kidney.md),
epic 10 benchmark). A crop is contested when two labeling projects gave different answers for the same finding.
Exploratory. Aggregates only: no images, file names, paths, datasource ids or other identifiers; small counts are shown
as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md)).

The five findings are written as [DEC-195](../../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md)
(reported meaning of the kidney labels) Table 1 says: stone (label `renal_calculus`: a bright focus read as a stone, with
or without a shadow); diffuse parenchymal change, as the labeler saw it (label `nephritis`); hydronephrosis (any dilation
of the renal pelvis or calyces, a slight one included); cyst (label `nephrocystosis`, polycystic kidneys included); renal
mass (label `renal_carcinoma`: solid, or a cyst with solid parts, angiomyolipoma included).

Computed on 2026-12-11 on `261023_plain` (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md)),
by `sonoai.data.sample_table_e10` (`--origin-check`, `--dry-run`, `--dry-run --apart`, then `--write`; branch
`claude/dev02/data-t505-sample-table`, commits 0ff25586 and 440c4513; review fixes in 37248c99 rebuild the same table).
Read (table list approved with the task): the taskcrops table, sample-label index v2, the strict_v1 presence table on it,
the epic 10 relabeling list v1, the project fingerprint table of
[TASK-380](../../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md)
(epic 6 fingerprint match) and the public kidney image match table of
[TASK-420](../../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md)
(epic 10 public kidney match, record [kidney_e10_public_match](kidney_e10_public_match.md)). No image was opened.

**Written** (the user's ok of 2026-12-11, given on the condition that the joined run meets every floor; it does): the
epic 10 sample table v1, `261023_plain/derived/epic10_sample_table_v1_df.pkl` and `.xlsx`, both new, written once
([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), a table once written is not changed): 10,891 rows,
15 columns (`sample`, `taskcrops_ids`, `datasource`, `datasource_group`, five `state_<label>` columns,
`kidney_outline`, `role_mark`, `test_fold`, `role_fold1` to `role_fold3`). It is the joined run (Table 3). Read back
after the write: 10,891 rows in both files, every check passed. No existing table changed. The encrypted copy is the
user's step.

**Decided by the user on 2026-12-11** (relayed in the task): the two stone groups in one fold (rule 7, origin check, of
DEC-201, epic 10 dataset preparation); the 30-positive floor as a hard condition of the search, ties by the next-lowest
share, round-robin deal; validation about 15% of all kept kidney crops (12% to 18% accepted), at least 10 positives of
every finding, the largest stone group never a validation group. **Pending:** the validation objective (Method), which
departs from rule 5 of DEC-201.

Reporting checklists (CLAIM, Checklist for Artificial Intelligence in Medical Imaging; STARD, Standards for Reporting of
Diagnostic Accuracy Studies): not applicable; labels, sources and a split, no model. No confidence intervals: all numbers
are complete counts of the dataset version.

## Terms

- **Kept kidney crop**: a kidney crop that [DEC-192](../../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md)
  (absent and contested answers) and [DEC-196](../../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md)
  (a skipped finding task leaves out that finding only) keep; 10,521, as in [kidney_e10_counts_after_dec196](kidney_e10_counts_after_dec196.md)
  (the record of [TASK-485](../../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md),
  epic 10 kidney count after DEC-196). A crop here is a sample: an image hash plus a crop box
  ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), sample and datasource group rules,
  rule 1). Glossary proposal T505-3.
- **State per finding**: positive, closed negative (a clicked absent answer) or unknown, strict_v1 (the presence policy of
  [DEC-060](../../decisions/DEC-060-first-presence-policies-of-261023.md)). Shown in the tables as positive / closed negative / unknown.
- **Test unit**: a datasource group (rule 2 of DEC-044, sample and datasource group rules: datasources that share an image
  hash), or the two joined stone groups; global term of
  [DEC-071](../../decisions/DEC-071-epic1-splitting-parameterised-split-method.md) (parameterised split). The code calls it
  a fold unit.
- **Largest and second-largest stone group**: the two datasource groups with the most stone positives: 952 and 647 of the
  1,903 strict_v1 stone positives of all crops of index v2 (84.0%; before DEC-192, absent and contested answers, leaves out
  contested and blank crops; [kidney_e10_outline_geometry](kidney_e10_outline_geometry.md), Table 5b). On the kept kidney
  crops they hold 952 and 647 of 1,876; the test units without the copy of Open Kidney hold 1,858 (1,876 less its 18).
- **Fold role**: train, validation, test, or held out (in that fold the row is not trained on, validated on or tested;
  not a held-out test set; glossary proposal T505-1). **Role mark** (glossary proposal T505-2): a column that names why a
  row's roles are fixed: copy of Open Kidney, URI-CAD near, contested.

## Method

- **Rows.** One per kept kidney crop, less the 6 crops with all five findings closed negative and no kidney outline
  (rule 1 of DEC-201, epic 10 dataset preparation), plus one marked row per contested kidney crop (376; equal to the
  contested crops of the relabeling list v1): 10,515 + 376 = 10,891 rows. The 83 kidney crops left out for a blank finding
  are not rows.
- **Role marks.** Copy of Open Kidney: the one datasource group whose images are exact copies of Open Kidney images
  (464 rows): held out in all three folds, no test fold. URI-CAD near: the kept crops on the 4 kidney images of 261023 that
  are near candidates of a URI-CAD image (4 rows, 3 groups): test in the fold that tests their group, held out in the
  other two. Contested: held out in all three folds, with the fold that tests their group as their test fold (for the
  human-line comparison only, rule 12 of DEC-203, epic 10 metrics).
- **Test folds.** 20,000 seeded deals (numpy `default_rng(0)`, one permutation per try, test units dealt round-robin to
  three folds, as the fold simulation of the TASK-485 record, epic 10 kidney count after DEC-196). Share = a finding's
  positives in a test fold over its positives in all test units (the copy of Open Kidney and the contested rows do not
  count). Among the deals where every test fold has at least 30 positives of every finding, the one whose sorted shares
  are largest, compared from the lowest up; ties to the earlier try. The joined pair is taken from the kept rows; a tie,
  or a pair other than the origin check's, is refused.
- **Validation split of fold f.** Among the test units of its training side, without the test unit of the largest stone
  group: 20,000 seeded orders (`default_rng([0, f])`); in each, the first test units whose kept kidney crops come closest
  to 15% of the 10,515 kept rows, within 12% to 18%; among those with at least 10 positives of every finding, the one whose
  findings are spread most like its crops: the smallest largest gap between a finding's share (validation positives over
  the training side's positives) and the crop share (validation crops over the training side's crops). Ties go to the
  higher lowest share, then the earlier try. The 4 URI-CAD near rows do not count here (they are never validation).
  **This departs from rule 5 of DEC-201 (epic 10 dataset preparation), which asks for the same search as the test folds.**
  Reason: that search, maximising the lowest share, moved 188 of the 245 stone positives of fold 2's training side into
  validation. The user's decision is pending; changing it means a sample table v2 before any epic 10 run.
- **Checks** (`check_table`, all passed on the written table): states and roles from their lists; one row per crop; the
  copy of Open Kidney and the contested rows held out everywhere; no URI-CAD near row in training or validation; every
  other row tested in its group's fold only; a contested row's test fold equal to its group's; no datasource group in two
  roles of one fold; the floors; validation 12% to 18% of the kept rows; the largest stone group in no validation split;
  joined groups in one fold.

## Origin check of the two stone groups (rule 7 of DEC-201)

| Comparison | Images | Nearest image at distance 0 | Near (distance 4 or less) | Near, equal image size |
|---|---|---|---|---|
| Largest stone group to second-largest | 1,873 | 1,438 | 1,849 | 1,849 |
| Second-largest to largest | 1,106 | 870 | 1,048 | 1,048 |
| Largest inside itself | 1,873 | 1,733 | 1,843 | 1,843 |
| Second-largest inside itself | 1,106 | 891 | 1,061 | 1,045 |
| Largest to all other images of 261023 (68 other groups) | 1,873 | 0 | 0 | 0 |
| Second-largest to all other images of 261023 | 1,106 | 0 | 2 | 2 |

Table 1. Near matches of the images of the largest and the second-largest stone group (the two datasource groups with
the most stone positives) to each other, to other images of their own group, and to all other images of 261023. Distance:
the Hamming distance of the 64-bit difference hash (dHash), the smallest of four distances: stored hash to stored hash,
stored to oriented, oriented to stored, and oriented to oriented (oriented: the hash with the EXIF orientation applied); "near" is distance 4 or less, as in the TASK-420 record (epic 10 public kidney match). n = 29,320
images of 261023, all with a fingerprint. Two groups never share a pixel hash (the group rule joins datasources that do),
so there are no exact matches. The largest group's nearest image in another group is at distance 6 or more (7 images at
6, 78 at 7).

What the tables say about their origin: each group is one datasource; the main image size of each group is the same, and
no image of any other group has it (0 images); the 4 image sizes of the largest group are all among the 45 of the
second-largest; both groups were labeled in the same 11 label projects; their file paths have the same depth and the same
single file extension. The dHash is coarse inside these groups: 312 distinct values over 1,873 images in the largest, 322
over 1,106 in the second-largest, 144 values in both.

**Reading.** The two groups look the same to the fingerprint and to the tables, and unlike every other group: they share
an origin (the same device or export format at least). Whether they share images cannot be told from a coarse hash
without the pixels. By rule 7 (origin check) of DEC-201 (epic 10 dataset preparation) they go into one fold; the user agreed, and the joined run is the
one written. The run with the groups apart is kept for comparison only.

## Test folds: joined and apart

| Run | Test units | Deals meeting the floor (of 20,000) | Lowest share | Test stone positives, folds 1 / 2 / 3 | Test renal mass positives | Fold of the largest stone group |
|---|---|---|---|---|---|---|
| Joined (written) | 46 | 41 | 6.5% | 125 / 1,613 / 120 | 34 / 75 / 30 | 2 |
| Apart | 47 | 3,895 | 12.3% | 229 / 665 / 964 | 52 / 56 / 31 | 3 |

Table 2. The chosen deal of the fold search with the two stone groups joined into one test unit (the written table) and
kept apart (for comparison): how many of the 20,000 deals meet the floor of 30 positives of every finding in every test
fold, the lowest share of a finding's positives in a test fold, and the stone and renal mass (`renal_carcinoma`) test
positives. Totals over the test units: stone 1,858, diffuse parenchymal change (`nephritis`) 1,453, hydronephrosis 1,230,
cyst 344, renal mass 139 positives (the kept-crop positives of the TASK-485 record, epic 10 kidney count after DEC-196,
less the copy of Open Kidney). Apart, the second-largest stone group is in fold 2 and the largest in fold 3.

### Joined run (written)

| Fold | Role | Rows | Groups | Stone | Diffuse change (`nephritis`) | Hydronephrosis | Cyst | Renal mass |
|---|---|---|---|---|---|---|---|---|
| 1 | train | 5,446 | 23 | 1,637 / 3,808 / 1 | 740 / 4,300 / 406 | 870 / 4,567 / 9 | 276 / 5,167 / 3 | 95 / 5,341 / 10 |
| 1 | validation | 1,306 | 8 | 96 / 1,209 / 1 | 361 / 941 / 4 | 235 / 1,069 / 2 | 29 / 1,277 / 0 | 10 / 1,295 / 1 |
| 1 | test | 3,297 | 16 | 125 / 3,170 / 2 | 352 / 2,555 / 390 | 125 / 3,166 / 6 | 39 / 3,254 / 4 | 34 / 3,261 / 2 |
| 1 | held out (URI-CAD near) | 2 | 2 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 |
| 2 | train | 3,214 | 12 | 169 / 3,042 / 3 | 673 / 2,202 / 339 | 331 / 2,878 / 5 | 57 / 3,154 / 3 | 42 / 3,170 / 2 |
| 2 | validation | 1,320 | 19 | 76 / 1,244 / 0 | 248 / 1,002 / 70 | 148 / 1,163 / 9 | 25 / 1,293 / 2 | 22 / 1,295 / 3 |
| 2 | test | 5,513 | 16 | 1,613 / 3,899 / 1 | 532 / 4,590 / 391 | 751 / 4,759 / 3 | 262 / 5,249 / 2 | 75 / 5,430 / 8 |
| 2 | held out (URI-CAD near) | 4 | 3 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 |
| 3 | train | 7,319 | 21 | 1,642 / 5,674 / 3 | 635 / 5,917 / 767 | 765 / 6,548 / 6 | 272 / 7,042 / 5 | 78 / 7,231 / 10 |
| 3 | validation | 1,489 | 11 | 96 / 1,393 / 0 | 249 / 1,226 / 14 | 111 / 1,375 / 3 | 29 / 1,459 / 1 | 31 / 1,458 / 0 |
| 3 | test | 1,241 | 15 | 120 / 1,120 / 1 | 569 / 653 / 19 | 354 / 879 / 8 | 43 / 1,197 / 1 | 30 / 1,208 / 3 |
| 3 | held out (URI-CAD near) | 2 | 1 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 | 0 / 2 / 0 |

Table 3. Joined run, the written table: per fold and role, rows, datasource groups and, per finding, positives / closed
negatives / unknown (n = 10,051 rows: all rows except the copy of Open Kidney and the contested rows, Table 5). Every test
fold meets the floor of 30 positives per finding (lowest: renal mass 30 in fold 3); every validation split meets the
floor of 10 (lowest: renal mass 10 in fold 1). Validation share of the 10,515 kept rows: 12.4% (1,306), 12.6% (1,320)
and 14.2% (1,489), in 8, 19 and 11 groups. The fold that tests the joined stone groups (fold 2) trains on 169 stone
positives and validates on 76, of 1,858.

### Apart run (for comparison, not written)

| Fold | Role | Rows | Groups | Stone | Diffuse change (`nephritis`) | Hydronephrosis | Cyst | Renal mass |
|---|---|---|---|---|---|---|---|---|
| 1 | train | 4,848 | 13 | 1,603 / 3,244 / 1 | 484 / 3,982 / 382 | 745 / 4,102 / 1 | 262 / 4,583 / 3 | 76 / 4,765 / 7 |
| 1 | validation | 1,263 | 18 | 26 / 1,237 / 0 | 106 / 1,089 / 68 | 12 / 1,249 / 2 | 15 / 1,248 / 0 | 11 / 1,249 / 3 |
| 1 | test | 3,939 | 16 | 229 / 3,707 / 3 | 863 / 2,726 / 350 | 473 / 3,452 / 14 | 67 / 3,868 / 4 | 52 / 3,884 / 3 |
| 1 | held out (URI-CAD near) | 1 | 1 | 0 / 1 / 0 | 0 / 1 / 0 | 0 / 1 / 0 | 0 / 1 / 0 | 0 / 1 / 0 |
| 2 | train | 5,775 | 15 | 1,087 / 4,685 / 3 | 811 / 4,580 / 384 | 847 / 4,915 / 13 | 167 / 5,603 / 5 | 69 / 5,700 / 6 |
| 2 | validation | 1,264 | 16 | 106 / 1,158 / 0 | 272 / 938 / 54 | 132 / 1,129 / 3 | 59 / 1,204 / 1 | 14 / 1,249 / 1 |
| 2 | test | 3,008 | 16 | 665 / 2,342 / 1 | 370 / 2,276 / 362 | 251 / 2,756 / 1 | 118 / 2,889 / 1 | 56 / 2,946 / 6 |
| 2 | held out (URI-CAD near) | 4 | 3 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 | 0 / 4 / 0 |
| 3 | train | 5,657 | 16 | 778 / 4,875 / 4 | 968 / 4,056 / 633 | 588 / 5,060 / 9 | 142 / 5,512 / 3 | 94 / 5,555 / 8 |
| 3 | validation | 1,287 | 16 | 116 / 1,171 / 0 | 265 / 943 / 79 | 136 / 1,145 / 6 | 43 / 1,242 / 2 | 14 / 1,272 / 1 |
| 3 | test | 3,104 | 15 | 964 / 2,140 / 0 | 220 / 2,796 / 88 | 506 / 2,596 / 2 | 159 / 2,943 / 2 | 31 / 3,069 / 4 |
| 3 | held out (URI-CAD near) | 3 | 2 | 0 / 3 / 0 | 0 / 3 / 0 | 0 / 3 / 0 | 0 / 3 / 0 | 0 / 3 / 0 |

Table 4. Apart run (the largest and the second-largest stone group as separate test units; computed before the review
fixes of the code, not written): per fold and role, rows, datasource groups and, per finding, positives / closed
negatives / unknown (n = 10,051 rows: all rows except the copy of Open Kidney and the contested rows). All floors are met
(lowest: renal mass 31 in test fold 3; hydronephrosis 12 and renal mass 11 in validation fold 1). Validation share of
the 10,515 kept rows: 12.0% (1,263), 12.0% (1,264) and 12.2% (1,287). The two stone groups are tested in different
folds, so each is on the training side of the fold that tests the other.

## The copy of Open Kidney and the contested rows

| Held-out rows | Test fold | Rows | Groups | Stone | Diffuse change (`nephritis`) | Hydronephrosis | Cyst | Renal mass |
|---|---|---|---|---|---|---|---|---|
| Copy of Open Kidney (both runs) | none | 464 | 1 | 18 / 443 / 3 | 36 / 425 / 3 | 28 / 435 / 1 | 8 / 456 / 0 | 4 / 460 / 0 |
| Contested, joined run (written) | 1 | 160 | 1 | 20 / 97 / 43 | 9 / 25 / 126 | 5 / 141 / 14 | 2 / 155 / 3 | 0 / 158 / 2 |
| Contested, joined run (written) | 2 | 118 | 2 | 1 / 101 / 16 | 0 / 12 / 106 | 0 / 116 / 2 | 0 / 118 / 0 | 0 / 118 / 0 |
| Contested, joined run (written) | 3 | 98 | 2 | 5 / 90 / 3 | 4 / 7 / 87 | 5 / 88 / 5 | 0 / 92 / 6 | 1 / 90 / 7 |
| Contested, apart run | 1 | 160 | 2 | 6 / 138 / 16 | 4 / 16 / 140 | 4 / 149 / 7 | 0 / 155 / 5 | 1 / 153 / 6 |
| Contested, apart run | 2 | 160 | 1 | 20 / 97 / 43 | 9 / 25 / 126 | 5 / 141 / 14 | 2 / 155 / 3 | 0 / 158 / 2 |
| Contested, apart run | 3 | 56 | 2 | 0 / 53 / 3 | 0 / 3 / 53 | 1 / 55 / 0 | 0 / 55 / 1 | 0 / 55 / 1 |

Table 5. Rows held out in every fold: the copy of Open Kidney (rule 2 of DEC-201, epic 10 dataset preparation; its
finding test is reported on its own line) and the 376 contested kidney crops (rule 12 of DEC-203, epic 10 metrics), by
the fold that tests their datasource group; positives / closed negatives / unknown per finding (strict_v1 states; a
contested finding is mostly unknown). No contested crop is in the copy of Open Kidney, so every contested row has a test
fold.

## Outlines against states (for the task kind seg_kidney_v1 of TASK-506)

The task kind seg_kidney_v1 of [TASK-506](../../../backlog/tasks/task-506%20-%20Epic-10-task-kind-seg_kidney_v1-five-image-targets-with-a-mask-for-an-unknown-finding-four-finding-outline-channels-and-the-kidney-channel-as-sigmoids-masked-loss-derived-any-finding-synthetic-tests-DEC-200.md) (epic 10 kidney segmentation and diagnosis task kind)
refuses a sample with a positive finding and no outline of that finding, or with an outline of a finding that is not
positive. Counted on the table's rows: an outline is a labeling task's answer that gives the finding in a polygon tag
group, in any labeling project (sample-label index v2); the state is the table's (strict_v1). Diffuse parenchymal change
(`nephritis`) has no outline channel and is not counted.

| Rows | Finding | Positives | Positive, no outline | Outline, state not positive |
|---|---|---|---|---|
| Kept (10,515) | stone | 1,876 | 0 | 0 |
| Kept | hydronephrosis | 1,258 | 0 | 0 |
| Kept | cyst | 352 | 0 | 0 |
| Kept | renal mass | 143 | 0 | 0 |
| Contested (376) | stone | 26 | 0 | 55 (all unknown) |
| Contested | hydronephrosis | 10 | 0 | 16 (all unknown) |
| Contested | cyst | 2 | 0 | 5 (all unknown) |
| Contested | renal mass | 1 | 0 | 6 (all unknown) |

Table 6. Rows of the epic 10 sample table in the two cases the task kind seg_kidney_v1 refuses, per finding with an
outline channel (n = 10,891 rows; the kept rows include the 464 of the copy of Open Kidney, all 0). Every kept row passes.
82 contested finding-row pairs have an outline on a finding whose state is unknown (the contested finding: one labeling
project drew it, another closed it); they are held out of training and of every score but the human-line comparison.
Not checked here: the number of points of an outline (the polygons table is not on this task's list); the outline
geometry record found no finding outline with fewer than 3 points ([kidney_e10_outline_geometry](kidney_e10_outline_geometry.md), Method).

## Left out, and why

- 83 kidney crops with a finding left blank and no clicked answer (rule 4 of DEC-192, absent and contested answers): not
  rows.
- 6 kept kidney crops with all five findings closed negative and no kidney outline (rule 1 of DEC-201, epic 10 dataset
  preparation): not rows.
- 557 crops set aside by strict_v1 for image quality: not kidney crops here (as in the TASK-485 record, epic 10 kidney
  count after DEC-196).

## What the joined folds mean

- The fold that tests the two stone groups (fold 2) has 245 of the 1,858 stone positives on its training side (169
  train, 76 validation); the joined deal meets the test floor in 41 of 20,000 deals, the apart one in 3,895.
- The weakest test counts are renal mass 30 (fold 3, at the floor) and cyst 39 (fold 1); the weakest validation count is
  renal mass 10 (fold 1, at the floor).
- The validation objective departs from rule 5 of DEC-201 (epic 10 dataset preparation), which asks for the same search
  as the test folds; the reason and the tie rule are in Method. The user's decision is pending.

## Limits

- Crops are not independent samples of patients; there is no patient key. The two stone groups may share patients or
  images; the coarse hash cannot tell.
- The URI-CAD near candidates are candidates, not proven copies (the TASK-420 record, epic 10 public kidney match,
  Table 2).
