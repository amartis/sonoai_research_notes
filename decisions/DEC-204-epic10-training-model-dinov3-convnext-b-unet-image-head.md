---
id: DEC-204
title: Epic 10 training model - the DINOv3 ConvNeXt-B model with the U-Net-style decoder of epics 3, 7 and 9, an image-level head on the pooled last encoder stage, a last decoder activation that cannot go dead, input 512 with the aspect ratio kept, the DINOv3 pretrained start only
status: accepted
area: [training]
created: 2026-12-11
from: [DIS-116]
related: [DEC-170, DEC-194, DEC-200, DEC-201, DEC-203, DEC-205, DEC-157, DEC-187, DEC-115, DEC-077]
superseded_by:
---
# DEC-204: Epic 10 - training model: the model of epics 3, 7 and 9 with an image-level head

**Status: accepted** by the user on 2026-12-11 ("ok to all three"). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-426](../../backlog/tasks/task-426%20-%20Decide-epic-10-training-model-choice-backbone-and-decoder-one-head-per-finding-the-pretrained-start-DEC-170.md)
(decide the training model of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-116](../discussions/DIS-116-epic10-training-model-and-optimisation-topics.md) (epic 10 training
model and optimisation topics); its Table 1 holds the facts cited here as P1 to P6. Lines marked
"Assumption" go beyond the records.

## Context

[DEC-200](DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md) (epic 10 task
definition, accepted 2026-12-11) asks for one model with five image scores from image-level heads,
four finding outline channels and a kidney outline channel, each a sigmoid, and left three things to
this topic: the head, the input size against the stone size (its rule 7), and whether single-finding
models are trained as a comparison (its rule 9). No model in the code has an image-level head (fact
P1 of DIS-116).

## Decision

1. **Backbone and decoder**: the model of epic 3 (spot liver diseases), epic 7 (gallbladder diseases)
   and epic 9 (breast ultrasound diagnosis): DINOv3 ConvNeXt-B with the U-Net-style decoder (rule 1
   of [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model
   and recipe). Reason: the capacity was not the limit in epic 3, and no measurement separates the
   decoders (facts P2 and P3).
2. **Pixel outputs**: five channels with a sigmoid each (stone, hydronephrosis, cyst, renal mass,
   kidney), as rules 5 and 6 of DEC-200.
3. **The last decoder activation cannot go dead**: a leaky ReLU (slope 0.1) in place of the last
   ReLU of the decoder, as an option of the model that only epic 10's recipe turns on. Reason: with a
   plain ReLU the stone output of epic 7 was capped at its bias (fact P4), and every epic 10 channel
   is a sigmoid of its own. This holds for epic 10 whatever is decided for epic 7 in [TASK-493](../../backlog/tasks/task-493%20-%20Epic-7-spot-only-model-the-stone-probability-is-capped-at-the-softmax-of-the-head-bias-0.27-at-epoch-8-0.35-at-epoch-13-the-last-ReLU-of-the-decoder-gives-all-zeros-there-find-the-cause-and-check-the-epic-3-runs.md) (epic 7
   stone probability cap).
4. **The image-level head**: the last encoder stage (1,024 channels) is pooled over the image by its
   average and by its maximum, the two are joined, and one linear layer gives five outputs, one per
   finding. Assumption: joining average and maximum is this session's choice, so that a stone that
   fills one or two cells of the map is not averaged away.
5. **Input**: 512 by 512 with the aspect ratio kept (the fit-scale resize mode, rule 3 of
   [DEC-187](DEC-187-epic9-training-model-choice.md), epic 9 model). At this size the median stone
   spans about 42 px, the 5th percentile about 24 px and the smallest about 7.5 px (fact P5;
   arithmetic, not measured). The report gives the stone result by thirds of the stone's size
   against the kidney (as rule 5 of [DEC-155](DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md), epic 7 metrics, does for the gallbladder).
6. **No larger input and no crop to the kidney in the first rounds.** One of them becomes a paired
   comparison only if the stone sensitivity on the smallest third is more than 0.10 below that on
   the largest third on validation.
7. **Pretrained start**: the public DINOv3 weight of epics 1, 3, 7 and 9 only (fact P6). No
   open-weight ultrasound model as the start in stage 1: three of them saw Open Kidney (the sealed
   public kidney outline set), which point 5 of
   [DEC-194](DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed
   test set) rules out, and for others it is not known. No checkpoint of epic 1, 3 or 7 as the
   start: epic 1 trained on kidney crops of datasource groups that are test groups in epic 10's
   folds. Limit: whether the DINOv3 training images hold an image of URI-CAD (the sealed external
   test set) or of Open Kidney cannot be checked.
8. **One model for all findings in the first rounds.** Single-finding models for stone and
   hydronephrosis (rule 9 of DEC-200) are a later paired comparison, taken up only if a finding's
   score is still rising on validation when the joint model's best epoch is reached, the sign that
   epic 7's joint model showed.
9. **Normalisation** inside the model as in epics 3, 7 and 9 (`percentile_v1`).

## Consequences

- `method` work follows when this decision is accepted: the head and the two-output model, the
  decoder option of rule 3, and a training loop and evaluation that take a model with pixel outputs
  and image outputs. Whether the loop takes two outputs today was not checked; the task starts
  there. The file of the model is also in the scope of TASK-493 (In Progress), so the two are done
  one after the other.
- The model stays comparable with epics 3, 7 and 9: same backbone, decoder, input and start.
- TASK-426 (decide the epic 10 training model) is in Review.

## Options not taken

- **Another backbone or decoder**: no record points to the model as the limit.
- **The head on the outline channels** (a loss on the score read from pixels): it would train the
  score that DEC-200 keeps as the comparison.
- **An input of 768**: about 2.25 times the compute, for a stone that already spans 42 px at 512.
- **An ultrasound-pretrained start**: three candidates saw Open Kidney. It would win if a later
  paired run on the folds shows a clear gain with a start that saw neither sealed set.
