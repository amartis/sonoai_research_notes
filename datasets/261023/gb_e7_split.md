# Epic 7 split on 261023: frozen sample file by whole datasource groups (TASK-367)

[TASK-367 (epic 7 split run)](../../../backlog/tasks/task-367%20-%20Epic-7-split-on-261023-build-the-candidate-table-run-the-searched-whole-group-split-freeze-the-sample-file-and-its-enc1-copy-dataset-record-per-part-and-class-DEC-153.md), [DEC-153 (epic 7 split: searched whole-group split, gallbladder-visible negatives)](../../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md), [TASK-366 (epic 7 split code)](../../../backlog/tasks/task-366%20-%20Epic-7-split-code-candidate-table-of-the-four-gallbladder-labels-and-a-whole-group-split-search-with-minimum-counts-that-keeps-the-most-tumor-in-training-synthetic-tests-DEC-153.md). Model: [spot_e3_split.md](spot_e3_split.md) (epic 3 split record). Aggregates only: no images, file names, folder names, datasource ids or table rows. Small counts are shown as they are ([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), no masking of small counts).

**Status: written on 2026-12-09 on `261023_plain` ([DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research). Not reviewed.** The write run needs the data passphrase for the enc1 copy, so the user ran it; this record was made afterwards by reading the two new tables.

**Terms used.** *Datasource group* = datasources joined because an image occurs under both; the unit of test and validation. *Sample* = one crop of sample-label index v2. *Positive, negative, unknown* = the state of a class under strict_v1 (presence policy counting only certain labels). *Negatives with the gallbladder visible* = known negatives of the class whose sample is positive for the organ label `gallbladder` ([DEC-153](../../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md) rule 3). *Share of positives in the largest group* = positives of the group with most positives over the positives of the part (column "Largest group's share, %" in Table 1). *Any spot* (epic 7) = the sample is positive for at least one of the three epic 7 spot classes (polyp, stone, tumor); cholecystitis is not included. Unlike the proposed term T286-2 (any spot class, epic 3), which covers epic 3's four spot classes.

## Summary

1. **The split meets every minimum of DEC-153 (epic 7 split decision) rule 4** (the splitting rule: whole-group test and validation of 12% to 22% each, minimum positives and negatives). 15,257 samples in 55 datasource groups: train 10,772 (70.60%) in 37 groups, validation 2,249 (14.74%) in 14 groups, test 2,236 (14.66%) in 4 groups. No group is in two parts (checked on the sample file).
2. **Tumor positives left in training: 103** (at least 80, so the Consequences section of DEC-153 (epic 7 split decision), which stops the task below 80, needs no stop). Validation has 15 and test 15, the minimum.
3. **Test holds only 4 datasource groups, and all 15 test tumor positives come from 1 group.** The tumor and stone results on test depend on one or two groups (Table 1).
4. The counts equal those of the report-only run (the run that writes nothing) made before the write.

## Method

**Tables** (plain style through `sonoai.paths.dataset_dir`, [DEC-052](../../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md), approved for this task on 2026-12-02): read `images/taskcrops_df.pkl`, `derived/sample_label_index_v2_df.pkl`, `derived/sample_label_presence_strictv1_indexv2_df.pkl`, `derived/sample_label_presence_loosev1_indexv2_df.pkl`, `labels/polygons_df.pkl`, and the sample file for the numbers below. Written, all new ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md)): `derived/gb_e7_candidates_v1_261023_plain_df.pkl` (candidate table) and `derived/gb_e7_samples_v1_261023_plain_df.pkl` (sample file, 24 columns, 15,257 rows, `split` column), and the sample file's enc1 copy at the same path in the `261023_enc1` store. The enc1 copy was written by the user's run; I had no passphrase and could not open the store, so I did not check it.

```bash
sonoai-data gb-e7-split 261023_plain --version 1 --report-only   # writes nothing
sonoai-data gb-e7-split 261023_plain --version 1                  # the user ran this: writes both tables and the enc1 copy
```

| Item | Value |
|---|---|
| Settings | version 1, index v2, policy strict_v1, seed 0, 20,000 tries |
| Search | seeded random orders of whole groups (DEC-153 (epic 7 split decision) rule 4, DEC-108 (epic 3 split) rule 4, the search), test first, then validation from the other groups |
| Choice among splits that fit | most tumor positives left in training; then closest to 15% each |
| "Closest to 15% each", scored as | the sum of the test and validation distances from 15%, then the larger of the two (the code's own reading; DEC-153 names no measure) |
| Candidate table, sha256 | `4d49066ea050f5dd1a262d3d161d7d3923f49dfa421902ecb14a939d8ca9571c` |
| Sample file, sha256 | `d32850bd307d3b8115b82378d931dc9d1c2cf05cc80a4db20ded4b32fdcca107` |
| Distance of test and validation shares to 15% | 0.60 points (sum) |

## Results

Table 1. Samples, states, negatives with the gallbladder visible, and group concentration per part and class (DEC-153 (epic 7 split decision) rule 6, what the record reports). n = 15,257 samples in 55 groups. "Groups with a positive" = datasource groups holding at least one positive of the class in that part. The positive rate and its 95% confidence interval (Wilson, on samples; too narrow, because samples of one group are not independent) are in the second block.

| Class | Part | Samples | Positives | Negatives | Unknown | Negatives, gallbladder visible | Groups with a positive | Largest group's share, % |
|---|---|---|---|---|---|---|---|---|
| polyp | train | 10,772 | 185 | 2,380 | 8,207 | 1,127 | 16 | 44.3 |
| polyp | val | 2,249 | 29 | 457 | 1,763 | 400 | 9 | 34.5 |
| polyp | test | 2,236 | 34 | 237 | 1,965 | 209 | 4 | 73.5 |
| stone | train | 10,772 | 109 | 10,579 | 84 | 1,216 | 8 | 71.6 |
| stone | val | 2,249 | 88 | 2,110 | 51 | 343 | 5 | 58.0 |
| stone | test | 2,236 | 102 | 1,291 | 843 | 141 | 2 | 97.1 |
| tumor | train | 10,772 | 103 | 1,269 | 9,400 | 1,260 | 10 | 76.7 |
| tumor | val | 2,249 | 15 | 481 | 1,753 | 443 | 5 | 40.0 |
| tumor | test | 2,236 | 15 | 1,079 | 1,142 | 261 | 1 | 100.0 |
| cholecystitis | train | 10,772 | 532 | 748 | 9,492 | 745 | 22 | 40.4 |
| cholecystitis | val | 2,249 | 249 | 132 | 1,868 | 125 | 9 | 44.6 |
| cholecystitis | test | 2,236 | 79 | 132 | 2,025 | 121 | 3 | 72.2 |
| any spot | train | 10,772 | 333 | 10,439 | 0 | 1,051 | 19 | 55.3 |
| any spot | val | 2,249 | 126 | 2,121 | 2 | 348 | 10 | 44.4 |
| any spot | test | 2,236 | 149 | 2,086 | 1 | 140 | 4 | 93.3 |

Table 2. Positive rate per part and class, % of all samples of the part (unknown included), 95% confidence interval (Wilson, on samples). From the report-only run (the run that writes nothing). n = 15,257 samples in 55 groups, as Table 1; the four classes of DEC-153 rule 4 only, so there is no "any spot" row (the any spot class has minimum counts, not a rate target, in the rule).

| Class | Train | Validation | Test |
|---|---|---|---|
| polyp | 1.72 (1.49-1.98) | 1.29 (0.90-1.85) | 1.52 (1.09-2.12) |
| stone | 1.01 (0.84-1.22) | 3.91 (3.19-4.80) | 4.56 (3.77-5.51) |
| tumor | 0.96 (0.79-1.16) | 0.67 (0.40-1.10) | 0.67 (0.41-1.10) |
| cholecystitis | 4.94 (4.55-5.36) | 11.07 (9.84-12.44) | 3.53 (2.84-4.38) |

Table 3. Minimum counts of DEC-153 (epic 7 split decision) rule 4 (negatives with the gallbladder visible) and the samples outlined as both polyp and tumor, per part. All minimums are met.

| Count | Train | Validation (minimum 50 / 100) | Test (minimum 50 / 100) |
|---|---|---|---|
| Cholecystitis negatives, gallbladder visible | 745 | 125 | 121 |
| Negative for every known spot label, gallbladder visible | 1,051 | 348 | 140 |
| Samples outlined as both polyp and tumor (50 in all) | 46 | 4 | 0 |

Minimum positives of rule 4 (25 polyp, 25 stone, 15 tumor, 50 cholecystitis in each of validation and test) are met in both parts.

## Limits

Test holds only 4 datasource groups and tumor sits at the minimum of 15 positives in both validation and test (all 15 test tumor positives from 1 group; stone test positives 97.1% from 1 group). A 95% confidence interval from a bootstrap over groups (DEC-153 (epic 7 split decision) rule 6, what the record reports) will therefore be wide, and the tumor results fragile; the Wilson intervals above ignore the grouping and are too narrow. Cholecystitis has few negatives in validation and test (132 each), so its specificity is measured on few samples. The split is independent of the epic 3 split ([DEC-108](../../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md)).
