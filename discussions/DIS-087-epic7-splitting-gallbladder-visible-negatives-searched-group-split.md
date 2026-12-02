---
id: DIS-087
title: Epic 7 splitting - gallbladder-visible negatives, searched group split
status: concluded
created: 2026-12-02
outcomes: [DEC-153]
related: [DEC-144, DEC-149, DEC-150, DEC-103, DEC-108, DEC-109, DIS-079]
---
# DIS-087: Epic 7 dataset preparation and splitting

## Question

[TASK-342](../../backlog/tasks/task-342%20-%20Decide-epic-7-dataset-preparation-and-splitting-policies-negatives-split-by-whole-groups-with-enough-tumor-in-test-input-size-DEC-144.md) (decide epic 7 dataset preparation and splitting): label policy, which negatives count, the
split of the three epic 7 models, reuse of epic 3's test groups, input size. Benchmark came first at
the user's wish; [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)
(epic 7 benchmark) puts no constraint on the split.

## Facts checked

From [gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md) (epic 7 count record), strict_v1 on index v2:

- 15,257 samples have a known state for at least one of the four labels, in 55 datasource groups; the
  largest group holds 20%.
- Negatives where the gallbladder is visible (the sample is also gallbladder-organ positive): polyp
  1,736 of 3,074, stone 1,700 of 13,980, tumor 1,964 of 2,829, cholecystitis 991 of 1,012; samples
  negative for every known spot label and gallbladder visible: 1,539.
- A random test part of 15% by whole groups holds a median of 11 tumor positives (fewer than 10 in 43%
  of draws) and can hold almost no cholecystitis negatives (5th percentile 4).
- A check on 2026-12-02 (200,000 random group subsets of 12% to 22% of samples, seed 1): 27,487 (14%)
  hold at least 25 polyp, 25 stone, 15 tumor and 50 cholecystitis positives, 50 cholecystitis
  negatives and 100 spot negatives with the gallbladder visible. A split meeting these minimums exists.
- loose_v1 adds no positives (+0 to +2) and mostly negatives without the gallbladder visible.

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-02) |
|---|---|---|---|
| 1 | Negatives of the bar | specificity measured on negatives with the gallbladder visible; training uses all known negatives; specificity on all negatives reported too. Alternative: all known negatives | **As recommended** |
| 2 | Picking test and validation | a searched split of whole groups, test and validation each 12% to 22% of samples with the minimums above, the one that leaves the most tumor positives for training; independent of epic 3. Alternative: reuse epic 3's test groups | **As recommended** |

Table 1. The questions put to the user and the answers.

Decided by the analyst under the user's instruction to lead and ask only important questions
(2026-12-02): strict_v1 for the split and for validation and test labels, loose_v1 only as a later
training option; input and resize modes as epic 3
([DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md)); contested pairs
unknown as in strict_v1; epic 3's test groups are not kept out of epic 7 training. The user may
overturn any of them.

## Conclusion

[DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)
(epic 7 split), accepted 2026-12-02.

## Open questions

- The minimums may not leave enough tumor for training; the split task reports the tumor positives
  left in training, and the user decides if it is under 80.
