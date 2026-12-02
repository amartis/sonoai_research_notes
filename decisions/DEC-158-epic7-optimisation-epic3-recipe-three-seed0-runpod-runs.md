---
id: DEC-158
title: Epic 7 optimisation - epic 3's recipe for the three models; first round three seed-0 runs on one RunPod 48 GB card, each approved by the user
status: accepted
area: [training]
created: 2026-12-02
from: [DIS-091]
related: [DEC-144, DEC-149, DEC-155, DEC-157, DEC-115, DEC-134, DEC-109]
superseded_by:
---
# DEC-158: Epic 7 optimisation

## Context

[DIS-091](../discussions/DIS-091-epic7-optimisation-epic3-recipe-three-seed0-runs-on-runpod.md) (epic 7
optimisation). Rule 6 is the user's answer of 2026-12-02; the recipe values follow epic 3
([DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md)).

## Decision

1. **Balancing.** Repeat-factor sampling as DEC-115 rule 2 (t = 0.2), over the classes polyp, stone,
   tumor and cholecystitis, for all three models (so they see the same batches).
2. **Loss.** Spot layer: `leaf_dice_ce`, ce 0.5 and dice 0.5, no class weights (DEC-115 rule 3).
   Cholecystitis layer: binary cross-entropy 0.5 plus soft Dice 0.5 on its outline, masked on samples
   whose state is unknown ([DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md)
   rule 4). Joint: the sum of the two layer losses, weights 1 and 1.
3. **Optimiser and schedule** as DEC-115 rule 4; T = 20 epochs times the steps per epoch of the epic 7
   train split.
4. **Augmentation and normalisation** as DEC-115 rule 5 (`us_bright_v1`, `percentile_v1`).
5. **Precision, batch, length, evaluation** as DEC-115 rule 6 (bf16, batch 32, 20 epochs, evaluation
   every epoch, per-sample records), checkpoint selection by
   [DEC-155](DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) rule 7. No timing
   run: the model is epic 3's; if micro-batch 32 does not fit, nothing else is changed and the question
   goes to the user ([DEC-134](DEC-134-epic3-48gb-runpod-cards.md) rule 3).
6. **First round** (the user, 2026-12-02): three runs, seed 0, strict_v1: spot-only, diffuse-only, joint.
   Resize mode: the winner of epic 3's stretch against fit-scale comparison
   ([DEC-109](DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) rule 4); stretch if it is not
   settled when the runs are ready. One RunPod Secure Cloud 48 GB card (DEC-134), enc1 data only; each
   run starts only after the user's approval. One EXP record per run, then the joint model's verdict
   (DEC-155 rule 6).
7. **Later**: seeds 1 and 2 only for the models the first round supports; loose_v1 training labels by a
   new DEC.

## Consequences

- The three recipes are new configs; the runs wait on the task code, the split and the metrics report.
