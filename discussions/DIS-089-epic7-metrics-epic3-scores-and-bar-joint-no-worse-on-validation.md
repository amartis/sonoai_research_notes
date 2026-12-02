---
id: DIS-089
title: Epic 7 metrics - epic 3 scores and bar, joint model no worse on validation
status: concluded
created: 2026-12-02
outcomes: [DEC-155]
related: [DEC-144, DEC-149, DEC-153, DEC-112, DEC-114, DEC-076]
---
# DIS-089: Epic 7 metrics

## Question

[TASK-343](../../backlog/tasks/task-343%20-%20Decide-epic-7-metrics-image-score-final-bar-intervals-no-worse-for-the-joint-model-checkpoint-selection-DEC-144.md) (decide epic 7 metrics): image score per class, final bar, intervals, what "no worse" means
for the joint model ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 3,
epic 7 mission), own specificity bars, checkpoint selection per model, per-sample records.

## Facts checked

- Epic 3's metrics ([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md)) and checkpoint selection ([DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)) fit the epic 7 task form
  ([DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md):
  spot softmax with allowed-class sets, cholecystitis sigmoid layer).
- The split ([DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md))
  puts at least 15 tumor, 25 polyp, 25 stone and 50 cholecystitis positives in validation and test;
  intervals over groups will be wide.
- 50 regions are outlined as both polyp and tumor; they are the middle sizes relative to the
  gallbladder ([gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md) Table 8).
- Cross-negatives (strict_v1, all parts): 250 cholecystitis negatives are spot positive; 572
  cholecystitis positives are negative for every known spot label.

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-02) |
|---|---|---|---|
| 1 | Joint model "no worse" | on validation, for any spot class, each spot class and cholecystitis: joint AUC at most 0.02 below and Dice on positives at most 0.05 below the single model (the DEC-114 steps); test reported. Alternatives: the 95% group-bootstrap interval of the paired AUC difference above −0.02; or point estimate not lower | **As recommended** |

Table 1. The question put to the user and the answer.

Decided by the analyst under the user's instruction to lead and ask only important questions
(2026-12-02): image scores, pixel scores, bar, pass rule, intervals and per-sample record as epic 3
([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md)); no own specificity bars, the cross-negatives reported only; tumor reported with and without
the 50 doubly outlined regions and by lesion size relative to the gallbladder; checkpoint weights. The
user may overturn any of them before the first test result.

## Conclusion

[DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md)
(epic 7 metrics), accepted 2026-12-02.
