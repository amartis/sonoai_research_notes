---
id: EXP-014
title: Epic 9 round 3 - fold 1 at seeds 1 and 2, the recipe of EXP-013 unchanged, for the spread between seeds and the three-seed verdict on BUS-BRA
status: planned
created: 2026-12-11
from: [DEC-188]
related: [EXP-013, DEC-186, DEC-198, DEC-199]
---
# EXP-014: Epic 9 round 3 - fold 1 at seeds 1 and 2

Board task: [TASK-519](../../backlog/tasks/task-519%20-%20Epic-9-round-3-fold-1-at-seeds-1-and-2-on-RunPod-results-fetched-and-recorded-DEC-188-rule-6.md) (epic 9 round 3: fold 1 at seeds 1 and 2).

Written before either run started. [EXP-013](EXP-013-epic9-round1-fold1-seed0.md) (epic 9 round 1, the same recipe at seed 0) holds the terms, data, recipe, reading order, reported numbers, reference lines and limitations; all of them apply here unchanged. This record states only what differs.

## Question

1. **How much do the results move between seeds** 0, 1 and 2 (validation and BUS-BRA, the public test set of fold 1)?
2. **Verdict on BUS-BRA:** the median of the three seeds against the levels of rule 4 (seeds of the verdict) of [DEC-186](../decisions/DEC-186-epic9-metrics.md) (epic 9 metrics). The gates of rule 8 of [DEC-188](../decisions/DEC-188-epic9-optimisation.md) (epic 9 optimisation) are read only after rounds 2 and 3.

## Setup

- **Runs:** `261211_e9_breast_dinov3_unet.fold1_s1` and `.fold1_s2`, plans `261211_runpod_l40s_fold1_s1.py` and `_s2.py`. Only the seed differs from EXP-013 (a test compares them). Same RunPod pod, one L40S; the two runs may share the card at the same time.
- **Data:** sample file version 3 of fold 1, SHA-256 `4b6b8f6500bedd9498b640842d926e598f3e8d35fa5b35993ac91d305b4eed48`.
- **Reading order** as in EXP-013: validation of each seed is written and committed first, then its test files are opened. Both checkpoint pools are chosen on validation, per seed.
- **Choice made with knowledge of:** the validation values of seed 0 (malignancy AUC 0.769 and mean Dice 0.861 at epoch 11; lesion-present AUC 0.937 at epoch 9). Of test, this session had seen the epoch 1 loss and per-class scores of seed 0, printed by accident by a progress check. Nothing in the recipe was changed after either.

Table 1. Test looks of this record (rule 14 of DEC-186, test looks), in addition to those of EXP-013.

| Look | Test split | Date | Recipe | What is scored |
|---|---|---|---|---|
| 1 and 2 | BUS-BRA | to be filled | seeds 1 and 2 | every epoch, watched only; the result is the chosen checkpoint of each pool |
| 3 and 4 | BCMID | to be filled | seeds 1 and 2 | once after training, with the chosen checkpoint of each pool ([DEC-199](../decisions/DEC-199-epic9-bcmid-second-test-normal-against-abnormal.md), BCMID as second test) |

## Results

To be filled after the runs, validation first.

## Analysis

To be filled.

## Conclusion and next steps

To be filled.
