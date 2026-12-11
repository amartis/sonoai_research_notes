---
id: DEC-206
title: Epic 9 - the abscess class is ignored in every score; the lesion-present score and the predicted regions count benign and malignant lesion only, and the abnormal pool chooses its checkpoint again on validation
status: accepted
area: [training]
created: 2026-12-11
from: [EXP-013]
related: [DEC-171, DEC-186, DEC-188, DEC-198, DEC-199, EXP-014]
superseded_by:
---
# DEC-206: Epic 9 - the abscess class is ignored in every score

## Context

The validation part of [EXP-013](../experiments/EXP-013-epic9-round1-fold1-seed0.md) (epic 9 round 1: fold 1, seed 0) shows that the model predicts abscess over most of the image: a median of 73.7% of the pixels of the 927 BUSI_WHU (validation) images. The likely cause, read from the target code and not tested by a run: 5,367 of 5,599 training images have an unknown abscess state, and rule 3 (allowed-class sets) of [DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) then accepts background or abscess outside the outline. The lesion-present score of rule 16 (finding the lesion) of [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics) counts every class but background, so abscess too. Only 140 training images are abscess-positive. The user accepted the proposal below on 2026-12-11: "Let's ignore abscess. I think we have too few samples to train abscess."

## Decision

1. **Lesion-present score:** the mean of the 50 highest values of the sum of the benign and malignant lesion probabilities. This replaces "1 minus the background probability" in rule 16 of DEC-186.
2. **Predicted regions** of rule 16 (detection per lesion, false alarms): the pixels whose most probable class is benign or malignant lesion, as in the predicted lesion of rule 1 (malignancy score) of DEC-186. Abscess pixels count as background.
3. **No abscess result is reported.** The abscess output of these runs is named unusable.
4. **No retraining.** The kept checkpoints of seeds 0, 1 and 2 of fold 1 are scored again on both validation splits, and the abnormal pool (rule 2 of [DEC-198](DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md), two checkpoint pools) chooses again among them. The malignancy pool's choice does not change.
5. **Order.** This is decided, and the choice made again, before any test value of the chosen checkpoints is opened and before BCMID (a public set, the second test) is scored. Seen before: the epoch 1 test loss and per-class scores of seed 0, by accident (EXP-013).

## Consequences

- The abnormal pool chooses among the kept epochs only (for seed 0: 7, 8, 9, 11, 12, 13, 18 and 20), not all 20; the other epochs' weights are gone.
- Whether abscess leaves the training classes before round 2 (the other six folds, [DEC-188](DEC-188-epic9-optimisation.md), epic 9 optimisation) is open.
