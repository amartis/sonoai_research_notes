# Epic 5 hepatitis fold sample file on 261023: five folds of whole datasource groups (TASK-445)

[TASK-445](../../../backlog/tasks) (epic 5 fold file on 261023), [DEC-183](../../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md)
(epic 5 dataset preparation and split: five folds of whole datasource groups; its rule 11 freezes them in one sample file). A fold (proposed term T444-1) is one of five parts made of whole datasource groups; a fold rotation (proposed term T444-2) is one arrangement with one test fold, one validation fold and three training folds,
[hepatitis_e5_counts.md](hepatitis_e5_counts.md) (epic 5 hepatitis count, [TASK-331](../../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md)). Aggregates only: no images,
file names, folder names, datasource group ids or other identifiers. Small counts are shown as they are
([DEC-177](../../decisions/DEC-177-small-counts-shown-as-they-are.md), small counts shown as they are).

Written on 2026-12-09 by the user's own run of `sonoai-data hepatitis-e5-folds 261023_plain --version 1` in their terminal,
because the enc1 store needs the data passphrase and the agent has none. The agent ran `--report-only` first and read the
written file back (plain style, [DEC-018](../../decisions/DEC-018-plain-style-for-local-research.md), plain style for local research).
Descriptive counts: no model, no threshold, so no confidence intervals (every number is a count over the whole table).

## Summary

1. **The fold sample file** is `derived/hepatitis_e5_folds_v1_261023_plain_df.pkl`: 15,532 samples (sample-label index v2, the table of labels per sample; presence policy strict_v1), 351 positives, 15,181 negatives, 55 datasource groups, 24 with a positive. Totals equal the count record of TASK-331 (epic 5 hepatitis count).
2. **Every datasource group is in exactly one fold** (0 of 55 groups in more than one fold).
3. **For each of the five fold rotations no datasource group is in two splits** (test split fold i, validation split fold i+1, training split the other three; 0 shared groups in all 3 pairs of splits, 5 rotations).
4. **Folds 2 and 5 hold only 3 and 2 datasource groups with a positive.** Results per fold rotation will vary more than the pooled result.
5. **The enc1 copy is not verified.** The agent has no passphrase and cannot open the store, so it could not check that the copy exists or equals the plain file. The command writes both the plain file and the enc1 copy, and the user ran it; the agent did not see the enc1 copy; check with `sonoai-data hepatitis-e5-folds 261023_plain --version 1 --enc-copy-only` only by someone with the passphrase (it refuses an existing different copy and never overwrites).

## Method

Search settings (read from the file's `attrs`): sample-label index v2 (the table of labels per sample), presence policy strict_v1, 5 folds, seed 0, 20,000 random orders tried,
at least 60 positives and 2,000 negatives per fold. The search assigns whole datasource groups to folds to equalise positives,
then negatives ([DEC-183](../../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) rule 5, whole datasource groups assigned to five folds with the most equal positives, then negatives).
The result: spread (the largest minus the smallest count per fold) of positives 1 (70 to 71), of negatives 1,133. The same assignment as the dry run (`--report-only`) before the write.
Tables read: the four on the task's list (via the command); one new file written, no existing table changed ([DEC-053](../../decisions/DEC-053-table-naming-and-preservation.md), tables are not changed once written).

## Results

**Table 1. Counts per fold** (n = samples; negatives split in the four parts of [DEC-103](../../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives and contested labels) rule 2: cirrhosis, other diffuse disease, none, not known; "positives with polygon" = positives of the fold that have a hepatitis outline polygon; "largest share" = largest datasource group's share of the fold's positives).

| fold | samples | positives | negatives | cirrhosis | other diffuse | none | not known | groups | groups with a positive | largest share | positives with polygon |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2,785 | 70 | 2,715 | 184 | 1,309 | 1,028 | 194 | 13 | 9 | 32.9% | 69 |
| 2 | 2,634 | 71 | 2,563 | 624 | 1,818 | 94 | 27 | 5 | 3 | 66.2% | 71 |
| 3 | 2,630 | 70 | 2,560 | 252 | 1,340 | 851 | 117 | 18 | 4 | 77.1% | 68 |
| 4 | 3,720 | 70 | 3,650 | 250 | 1,674 | 1,623 | 103 | 15 | 6 | 48.6% | 70 |
| 5 | 3,763 | 70 | 3,693 | 31 | 2,643 | 1,009 | 10 | 4 | 2 | 62.9% | 70 |
| total | 15,532 | 351 | 15,181 | 1,341 | 8,784 | 4,605 | 451 | 55 | 24 | | 348 |

**Table 2. Sizes per fold rotation** (n = samples; test split is fold i, validation split fold i+1, training split the other three; fold 5 is followed by fold 1).

| rotation (test fold) | train samples | train pos | train neg | validation samples | validation pos | validation neg | test samples | test pos | test neg |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 10,113 | 210 | 9,903 | 2,634 | 71 | 2,563 | 2,785 | 70 | 2,715 |
| 2 | 10,268 | 210 | 10,058 | 2,630 | 70 | 2,560 | 2,634 | 71 | 2,563 |
| 3 | 9,182 | 211 | 8,971 | 3,720 | 70 | 3,650 | 2,630 | 70 | 2,560 |
| 4 | 8,049 | 211 | 7,838 | 3,763 | 70 | 3,693 | 3,720 | 70 | 3,650 |
| 5 | 8,984 | 211 | 8,773 | 2,785 | 70 | 2,715 | 3,763 | 70 | 3,693 |

## Limits

- Fold 3 has 77.1% of its positives from one datasource group; folds 2 and 5 rest on 3 and 2 groups with a positive.
- Differs from the feasibility count in Table 2 of [DIS-104](../../discussions/DIS-104-epic5-task-form-and-cross-validation-split.md) (DIS-104, epic 5 model task definition and dataset preparation and splitting), made on 2026-12-09 (negatives 2,848 to 3,641, largest share 37% to 77%): the file has 2,560 to 3,693 negatives and 32.9% to 77.1%. All folds meet the minimums.
- The enc1 copy is not verified (Summary 5).

## Next step

Epic 5 runs read this file and its rotations ([DEC-183](../../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md) rule 6, the five fold rotations).
