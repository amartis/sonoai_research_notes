---
id: DEC-125
title: Epic 3 per-sample records also store probability sums per label set, and train is evaluated at every epoch if the measured time is acceptable
status: accepted
area: [training]
created: 2026-11-30
from: [DIS-048]
related: [DEC-045, DEC-080, DEC-112, DEC-115, DEC-126]
superseded_by:
---
# DEC-125: Per-sample confusion records at every train epoch

## Context

The user wants confusion matrices per sample at every epoch, train included, if it does not take
too much time. The epic 3 record holds pixel counts per label set and predicted class, not
probability sums. [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md)
(epic 3 model and training) rule 6.2 evaluates train every 5 epochs. Times and sizes:
[DIS-048](../discussions/DIS-048-epic1-confusion-matrix-for-label-set-targets.md) (confusion
matrices), Table 7.

## Decision

Accepted by the user on 2026-11-30.

1. **Probability sums.** From the first full epic 3 run, each per-sample record also stores, per
   label set and class, the sum of that class's softmax probability. With the pixel counts already
   stored, all six matrices of [DEC-126](DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (layout
   and six kinds) follow without another inference.
2. **Train every epoch, conditional.** First make the scoring faster, then measure one train
   evaluation on RunPod. The user then decides from the measured time whether train is evaluated
   at every epoch; this would amend DEC-115 rule 6.2. No time limit is fixed in advance.
3. Epic 1 runs already trained or in progress are not changed.

## Consequences

- With the scoring as coded, 16 more train evaluations add an estimated 1.8 to 3.0 h to a 20-epoch
  run. The records of a run grow from about 0.23 GB to about 0.98 GB (both estimates).
- The first full run waits for the record change.
- Reversal: low for rule 2 (a recipe value). Rule 1 cannot be added afterwards to a run for epochs
  whose weights were not kept.
