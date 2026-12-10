---
id: DIS-110
title: Epic 7 test estimate - keep the split and test over three parts of whole datasource groups
status: open
created: 2026-12-10
outcomes: [DEC-191]
related: [DEC-153, DEC-155, DEC-144, DEC-183]
---
# DIS-110: Epic 7 test estimate over three parts

## Question

The epic 7 (gallbladder diseases) split of [DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md) (searched split by whole datasource groups) meets its
minimum counts, but all 15 tumor positives of the test split come from one datasource group and 97% of its
stone positives from another. The epic's claim ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md), epic 7 mission) is agreement on datasource groups
not seen in training. How can the test estimate rest on more groups? Asked by [TASK-453](../../backlog/tasks/task-453%20-%20Decide-epic-7-test-estimate-beyond-one-datasource-group-for-tumor-and-stone-a-second-split-version-with-at-least-2-test-groups-per-spot-class-or-grouped-cross-validation-as-epic-5-DEC-153.md) (epic 7 test estimate
beyond one datasource group), while [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (epic 7 first round of three runs) is starting.

## What was counted

On 2026-12-10 an agent counted on machine01 from two tables of `261023_plain`, the epic 7 candidate table and
the epic 7 sample file (both version 1). Nothing was written. Example splits below are feasible ones found by
search, not proven best.

Table 1. Positives per class over the 55 datasource groups (15,257 samples, strict_v1).

| Class | Positives | Groups with a positive | Largest group's share |
|---|---|---|---|
| polyp | 248 | 29 | 33% |
| stone | 299 | 15 | 33% |
| tumor | 133 | 16 | 59% (79 positives) |
| cholecystitis | 860 | 34 | 25% |

The group with 79 tumor positives must be in training to keep at least 80 there, so no option that keeps that
minimum tests on it.

## Options considered

Table 2. Tested positives per option (datasource groups in brackets), tumor positives left in training, and
extra training runs (three models).

| | Current split | New split, at least 2 test groups per spot class | Three parts, pooled | Five folds, pooled |
|---|---|---|---|---|
| polyp | 34 (4) | 78 (6) | 149 (20) | 248 (29) |
| stone | 102 (2) | 26 (5) | 221 (14) | 299 (15) |
| tumor | 15 (1) | 15 (5) | 46 (13) | 133 (16) |
| cholecystitis | 79 (3) | 124 (6) | 510 (21) | 860 (34) |
| tumor in training, worst run | 103 | 103 | 102 | 40 |
| extra runs | 0 | 3 | 3 | 15 |

- **Keep the current split only.** No cost. Tumor and stone test results speak for one or two groups.
- **A new split with at least 2 test groups per spot class.** One simple test split, but stone falls to 26
  positives, tumor stays at 15, and the first round is no longer comparable.
- **Three parts, pooled** (recommended): keeps the first round and triples the tested tumor positives for
  three more runs.
- **Five folds** (as [DEC-183](../decisions/DEC-183-epic5-dataset-preparation-five-folds-whole-datasource-groups.md), epic 5 split): tests everything, but 15 runs, and two rotations would train on
  fewer than 54 tumor positives.

## Conclusion

Proposed as [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate over three parts). The user asked for the write-up on 2026-12-10 and
has not accepted it yet.

## Open questions

- Near-duplicate images across datasource groups were not checked (exact duplicates: none).
