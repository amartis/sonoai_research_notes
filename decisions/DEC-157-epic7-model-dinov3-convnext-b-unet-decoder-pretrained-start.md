---
id: DEC-157
title: Epic 7 model - epic 3's DINOv3 ConvNeXt-B with the U-Net-style decoder for all three models, from the pretrained backbone
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-090]
related: [DEC-144, DEC-149, DEC-115, DEC-077]
superseded_by:
---
# DEC-157: Epic 7 model

## Context

[DIS-090](../discussions/DIS-090-epic7-training-model-choice-epic3-model-from-pretrained-backbone.md)
(epic 7 training model choice). Decided by the analyst under the user's instruction to lead and ask
only important questions (2026-12-02).

## Decision

1. **Model.** `dinov3_convnext_seg` with `decoder: unet` and DINOv3 ConvNeXt-B encoder weights, as epic 3
   ([DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) rule 1), input mean and
   std inside the model.
2. **The same for the three models** ([DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md) rule 3):
   spot-only has the spot layer of [DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md)
   rules 1 to 3 (4 channels); diffuse-only the cholecystitis layer of rule 4 (1 channel); joint both, on
   one encoder and one decoder.
3. **Start** from the pretrained backbone; no epic 1 or epic 3 checkpoint, because their training
   groups may hold images of epic 7's test groups.

## Consequences

- A start from an epic 3 checkpoint needs a new DEC and a check that its training groups are outside
  epic 7's validation and test groups.
