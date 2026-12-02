---
id: DEC-149
title: Epic 7 task form - spot classes in one softmax with allowed-class sets, cholecystitis its own sigmoid layer, joint model with both
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-084]
related: [DEC-144, DEC-066, DEC-110]
superseded_by:
---
# DEC-149: Epic 7 task form

## Context

[DIS-084](../discussions/DIS-084-epic7-model-task-definition-spot-softmax-polyp-tumor-overlap.md)
(epic 7 model task definition). Rules 1 and 2 are the user's answers of 2026-12-02; rules 3 to 7 were
decided by the analyst under the user's instruction to lead and ask only important questions.

## Decision

1. **Spot layer.** One softmax over background, `gallbladder_polyp`, `gallbladder_stone` and
   `gallbladder_tumor`, trained with allowed-class sets and the label-set losses, as epic 3
   ([DEC-110](DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) rules 1 and 2,
   [DEC-066](DEC-066-epic1-model-task-label-set-softmax.md) rule 4): inside the outlines of positive
   classes, those classes; elsewhere background plus the unknown classes plus the positive classes
   without an outline; a negative class is never in a set.
2. **Polyp and tumor on one region.** Where a polyp outline and a tumor outline share pixels, the set
   is {polyp, tumor}: either class is right in training. In test, tumor results are reported twice:
   on all tumor positives and without the samples outlined as both polyp and tumor (50 under strict_v1
   on index v2).
3. **Stone takes its overlap** with a polyp or tumor outline: the set is {stone} on those pixels
   (DEC-110 rule 3). The outlines in the data are not changed; the rule is a task parameter recorded
   in the task fingerprint.
4. **Diffuse layer.** One sigmoid for `cholecystitis`, its outline as the pixel target; on a sample
   whose cholecystitis state is unknown, its loss is masked. The image score is read from its pixel
   probabilities (how: metrics topic).
5. **Three models.** Spot-only: rule 1 to 3 layer. Diffuse-only: rule 4 layer. Joint: one backbone
   and decoder with both layers; a pixel may be a spot class and cholecystitis at once. Loss weights:
   optimisation topic.
6. **No side classes.** The gallbladder organ, adenoma and cancer choices, size states and wall signs
   are not trained: the count record finds none of the choices or signs on a positive of the four.
   The organ may come back if the metrics or optimisation topic needs it, by a new DEC.
7. **Positives without an outline** (fewer than 5 per label) give no target in training and are
   scored at image level in validation and test (DEC-110 rule 4).

## Consequences

- The task form is epic 3's, so its target code and tests are the starting point; the diffuse layer and
  the joint model are new code (a method task).
- Rule 2 makes the tumor result depend on 50 doubtful samples; the two reports show by how much.
