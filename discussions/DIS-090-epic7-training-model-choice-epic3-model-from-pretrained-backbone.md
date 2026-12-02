---
id: DIS-090
title: Epic 7 training model choice - epic 3 model from the pretrained backbone
status: concluded
created: 2026-12-02
outcomes: [DEC-157]
related: [DEC-144, DEC-149, DEC-077, DEC-115]
---
# DIS-090: Epic 7 training model choice

## Question

[TASK-344](../../backlog/tasks/task-344%20-%20Decide-epic-7-training-model-choice-backbone-and-decoder-the-same-for-the-three-models-or-not-start-from-an-epic-1-or-epic-3-checkpoint-or-from-the-pretrained-backbone-DEC-144.md) (decide epic 7 training model choice): backbone and decoder, the same for the three models or
not, and the starting weights.

## Facts checked

- Epic 3's model ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) rule 1): `dinov3_convnext_seg` with the U-Net-style decoder, DINOv3
  ConvNeXt-B encoder weights; its code and recipe run on RunPod 48 GB cards ([DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md)).
- Epic 3 did not start from an epic 1 checkpoint because epic 1 trained on groups that may be in its
  test groups. The epic 7 split ([DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)) is independent of epics 1 and 3, so an epic 1 or epic 3
  checkpoint may have trained on images of epic 7's test groups.

## Options considered

| # | Question | Analyst's decision (no question put) |
|---|---|---|
| 1 | Backbone and decoder | epic 3's, the same for the three models, so the joint model differs only by its second layer |
| 2 | Start | the pretrained DINOv3 backbone, no epic 1 or epic 3 checkpoint (their training images may be in epic 7 test) |

Table 1. Decided by the analyst under the user's instruction to lead and ask only important questions
(2026-12-02); stated to the user in the optimisation question the same day, which the user answered
without objection. The user may overturn it.

## Conclusion

[DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), accepted
2026-12-02.
