---
id: DIS-084
title: Epic 7 model task definition - spot softmax, polyp and tumor overlap, two layers
status: concluded
created: 2026-12-02
outcomes: [DEC-149]
related: [DEC-144, DEC-066, DEC-110, DIS-079]
---
# DIS-084: Epic 7 model task definition

## Question

[TASK-341](../../backlog/tasks/task-341%20-%20Decide-epic-7-model-task-definition-spot-layer-form-and-the-pixel-two-spot-labels-share-cholecystitis-pixel-target-and-image-score-the-joint-models-two-layers-and-loss-weights-side-classes-targets-of-positives-without-a-polygon-DEC-144.md) (decide the epic 7 model task definition): the form of the spot layer, the pixel two spot
labels share, the cholecystitis target, the joint model's two layers, side classes and positives
without an outline. Rule 7 of [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md)
(epic 7 mission) settles each topic in its own session; the questions are
[DIS-079](DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md) Table 4.

## Facts checked

From the epic 7 count record [gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md)
([TASK-340](../../backlog/tasks/task-340%20-%20Epic-7-gallbladder-count-on-261023-polyp-stone-tumor-and-cholecystitis-positives-and-negatives-per-policy-datasource-group-and-labeling-project-overlaps-of-the-four-negatives-with-the-gallbladder-visible-dataset-record-DEC-144.md), strict_v1 on index v2):

- Positives: polyp 248, stone 299, tumor 133, cholecystitis 860; choice-only positives (no outline)
  fewer than 5 per label.
- Pixel overlap of spot outlines on samples positive for two spot classes (Table 7): polyp and stone,
  18 samples, median share 0.00 (11 share no pixel); polyp and tumor, 50 samples, median share 0.90
  (46 overlap by more than half); stone and tumor, 10 samples, median share 0.64. No pair comes from
  one labeling task.
- No adenoma or cancer choice and no wall sign falls on a positive of the four; size states fall on
  few (Results, "Negatives and side labels").
- Medical reading (sources in the session reply of 2026-12-02): a stone and a polyp are different
  objects (a stone shadows and moves, a polyp does not); a carcinoma can look like a polyp. So the
  polyp and tumor overlap is two labelings naming one lesion differently, not two lesions.

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-02) |
|---|---|---|---|
| 1 | Spot layer | one sigmoid per class (overlaps allowed, unknown classes masked) | **One softmax with allowed-class sets**, "as medically spot areas should not overlap"; the user asked for a check, which gave Table 7 |
| 2 | The 50 regions outlined as both polyp and tumor (38% of tumor positives) | allowed set {polyp, tumor} on the shared pixels; tumor reported with and without these 50 in test. Alternative: tumor takes the shared pixels | **As recommended** |

Table 1. The questions put to the user and the answers.

Decided by the analyst (the user, 2026-12-02: "you lead the tasks, ... autonomous, important
questions only"): stone takes its overlap with tumor (as epic 3,
[DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) rule 3);
cholecystitis as its own sigmoid layer with its outline as target; the joint model's two layers; no
side classes; choice-only positives as in DEC-110 rule 4. The user may overturn any of them.

## Conclusion

[DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md)
(epic 7 task form), accepted 2026-12-02.

## Open questions

- Loss weights of the two layers of the joint model: optimisation topic ([TASK-345](../../backlog/tasks/task-345%20-%20Decide-epic-7-optimisation-balancing-loss-optimiser-augmentation-precision-run-length-machine-seeds-DEC-144.md)).
- How an image score is read from the pixel probabilities, and the scoring of a polyp prediction on a
  polyp-and-tumor region: metrics topic ([TASK-343](../../backlog/tasks/task-343%20-%20Decide-epic-7-metrics-image-score-final-bar-intervals-no-worse-for-the-joint-model-checkpoint-selection-DEC-144.md)).
