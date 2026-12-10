---
id: DEC-187
title: Epic 9 training model choice - epic 3's DINOv3 ConvNeXt-B with the U-Net-style decoder from the pretrained backbone, input 512 by 512 with the aspect ratio kept, no ultrasound-pretrained start and no checkpoint of another epic in stage 1
status: accepted
area: [training]
created: 2026-12-09
from: [DIS-107]
related: [DEC-168, DEC-171, DEC-175, DEC-176, DEC-115, DEC-157, DEC-109, DEC-151]
superseded_by:
---
# DEC-187: Epic 9 training model choice

**Status: accepted** by the user on 2026-12-10 (research assistant session). Drafted by a research assistant session (`/assist`, theory mode) on 2026-12-09
for
[TASK-407](../../backlog/tasks/task-407%20-%20Decide-epic-9-training-model-choice-backbone-and-decoder-a-classification-head-on-the-lesion-start-from-the-pretrained-backbone-or-an-ultrasound-model-that-has-seen-the-public-sets-DEC-168.md)
(decide: epic 9 model).

## Context

[DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) fixed one
per-pixel softmax over background, benign lesion, malignant lesion and abscess with no image-level
head, and rule 15 of [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset
preparation and splitting) left the one input size to this topic. Facts K10, K11 and K13 of
[DIS-107](../discussions/DIS-107-epic9-metrics-model-optimisation-proposals.md) (epic 9 proposals:
metrics, model, optimisation): epics 3 and 7 share one model whose code and recipes exist; every
open-weight ultrasound model has seen at least one test set of epic 9; lesion shape and orientation
are among the descriptors that carry the diagnosis.

## Decision

1. **Backbone and decoder.** The model of epic 3 (spot liver diseases) and epic 7 (gallbladder
   diseases): `dinov3_convnext_seg` with the U-Net-style decoder, backbone DINOv3 ConvNeXt-B,
   started from its pretrained weights (rule 1 of
   [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model and
   optimisation; [DEC-157](DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md),
   epic 7 model).
2. **Output.** The four classes of the task kind `seg_breast_v1`. No image-level head and no
   classification head on the lesion (rule 1 of DEC-171, the epic 9 task definition). The model of
   the fallback second stage (DEC-171 rule 7) is not chosen here; it gets its own decision if the
   fallback opens.
3. **Input.** 512 by 512, with the aspect ratio kept: the fit-scale resize mode of
   [DEC-109](DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) (epic 3 input and resize
   modes), which scales the longer side to 512 and pads. Small images are scaled up (DEC-175 rule
   15). Reason: stretching changes lesion shape and orientation (fact K13 of DIS-107). The
   comparison of stretch against fit-scale that epic 3 runs
   ([DEC-151](DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md), epic 3
   run plan) does not decide this for the breast.
4. **No ultrasound-pretrained start in stage 1.** Every open-weight ultrasound model has seen BUSI,
   most have seen BUS-BRA or UDIAT, and one has seen BrEaST (fact K10 of DIS-107), so a start from
   one makes a test split unclean; most carry a non-commercial licence. Such models appear only as
   the outline comparator of rule 4 of [DEC-176](DEC-176-epic9-benchmark.md) (epic 9 benchmark).
5. **No checkpoint of epic 1, 3 or 7 as the start in stage 1.** One later paired run on fold 1 may
   test a start from an epic 1 (upper abdomen anatomy) checkpoint; it needs no new decision, only a
   run task.

## Consequences

- Recipes, machine profiles and run plans of epics 3 and 7 can be copied; results stay comparable
  across epics.
- In fit-scale, an image of aspect 1.33 uses about 384 pixels on its shorter axis (DEC-109, epic 3
  input and resize modes), so a lesion is drawn with fewer pixels than under stretch.
- The 128 by 128 pixel images of one 261023 datasource group are scaled up four times; that group
  holds most abscess samples and no source class, so the effect falls on the abscess line and the
  outline, not on the malignancy score.
- No published study compares an ultrasound-pretrained backbone with a general one on a breast set
  not seen in training (fact K10), so rule 4 rests on test cleanliness, not on a measured loss.
