---
id: DEC-134
title: Epic 3 training may run on a 48 GB RunPod card
status: accepted
area: [training, infra]
created: 2026-11-30
from: []
related: [DEC-115, DEC-129]
superseded_by:
---
# DEC-134: Epic 3 training may run on a 48 GB RunPod card

## Context

[DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation) was planned on one RunPod A100 80 GB, and [DEC-129](DEC-129-epic3-first-full-run-without-timing-run.md) (first
full run without a timing run) keeps micro-batch 32. A 48 GB card costs less per hour. On 2026-11-30
the user asked to try L40S or RTX 6000 Ada, and asked for an A40 plan as well.

Memory at micro-batch 32 with the encoder trained is estimated, not measured: about 20.4 GiB of
tensors kept for the backward pass (measured on a CPU with synthetic input at batch 1 and 2, bf16
autocast, scaled linearly) plus about 1.4 GiB of weights, gradients and optimiser state. The loss,
temporary memory and the GPU software are not in that figure. GPU memory use may differ from the
CPU measurement.

## Decision

Accepted by the user on 2026-11-30.

1. The epic 3 stretch recipe may run on one RunPod Secure Cloud L40S, RTX 6000 Ada or A40 (each
   48 GB), besides the A100 80 GB. Each card has its own machine profile and plan.
2. No recipe value changes: bf16, micro-batch 32, no accumulation, 20 epochs, seed 0.
3. DEC-129 rule 3 stands: if micro-batch 32 does not fit, nothing else is changed and the question
   goes back to the user.
4. The EXP record names the card of the run.

## Consequences

- Speed on these cards is not measured. At the Secure Cloud prices read on 2026-11-30 ($ per hour:
  A100 SXM 2.19, L40S 1.09, RTX 6000 Ada 1.09, A40 0.59), a card costs less than the A100 SXM for
  the same job while it is less than 2.0 times (L40S, RTX 6000 Ada) or 3.7 times (A40) slower, setup
  time aside.
- A run on another card is not expected to repeat an A100 run bit for bit. Epoch times of different
  cards are not interchangeable.
- Reversal: use the A100 plan; no data or result changes.
