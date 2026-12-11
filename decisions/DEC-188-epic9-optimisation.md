---
id: DEC-188
title: Epic 9 optimisation - epic 3's recipe with sampling over benign, malignant and abscess and a shorter freeze, no balancing across datasource groups at first, five rounds of RunPod runs (13 runs) from one fold 1 run to the sealed test, gates fixed before round 1
status: accepted
area: [training]
created: 2026-12-09
from: [DIS-107]
related: [DEC-168, DEC-171, DEC-175, DEC-176, DEC-186, DEC-187, DEC-115, DEC-134, DEC-158, DEC-063, DEC-179, DIS-094]
superseded_by:
---
# DEC-188: Epic 9 optimisation

**Status: accepted** by the user on 2026-12-10 (research assistant session). Drafted by a research assistant session (`/assist`, theory mode) on 2026-12-09
for
[TASK-408](../../backlog/tasks/task-408%20-%20Decide-epic-9-optimisation-balancing-across-sources-of-different-size-loss-weights-of-outline-and-malignancy-augmentation-for-small-images-run-length-machine-seeds-number-of-leave-one-source-out-runs-DEC-168.md)
(decide: epic 9 optimisation).

**Changed on 2026-12-10** by [DEC-198](DEC-198-epic9-two-checkpoint-pools-bus-uclm-validation.md) (epic 9, two checkpoint pools; accepted):
rule 2 (sampling) also repeats lesion-free images, and round 1 of rule 6 (rounds) waits until that decision
is built.

## Context

Rule 9 of [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation and
splitting) left the number of folds and seeds to this topic. Facts K3, K11 and K12 of
[DIS-107](../discussions/DIS-107-epic9-metrics-model-optimisation-proposals.md) (epic 9 proposals:
metrics, model, optimisation): fold 1 has 5,599 training images, about half of an epic 3 run; the
epic 3 recipe exists as code; in epic 3 (spot liver diseases) the validation Dice peaked at epochs 6
to 13 and one run of 11,329 samples took about 98 minutes and 1.80 USD on one RunPod L40S card. The
metrics are those of [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics) and the model
that of [DEC-187](DEC-187-epic9-training-model-choice.md) (epic 9 training model choice).

## Decision

1. **Recipe.** That of rules 2 to 6 of
   [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and
   optimisation), unchanged except for rules 2 to 4 below: loss `leaf_dice_ce` with cross-entropy
   0.5 and Dice 0.5 and no class weights; AdamW with the same learning rates, layer decay, weight
   decay, cosine schedule and gradient clipping; batch 32; bf16; augmentation `us_bright_v1` with
   the reader step `percentile_v1`; 20 epochs. One softmax carries the outline and the class, so
   there is no weight between an outline loss and a malignancy loss.
2. **Sampling.** Repeat-factor sampling with t = 0.2 over the label states benign, malignant and
   abscess (the form of DEC-115 rule 2). In fold 1 this repeats only the abscess samples (140 of
   5,599).
3. **Freeze and warm-up.** The encoder is frozen for 500 steps and warmed up for 500 more, half of
   epic 3's, because 20 epochs of fold 1 are about 3,500 steps against about 7,000 in epic 3. Every
   fold keeps 20 epochs and the same 500 and 500 steps (the folds have 5,090 to 7,240 training
   images, so 3,200 to 4,500 steps).
4. **Resize mode:** fit-scale (rule 3 of DEC-187, the epic 9 model choice).
5. **No balancing across datasource groups in rounds 1 to 3.** The training groups differ in size
   (153 to 2,384 images) and in their malignant share (25% to 59%). Balancing across them is the
   first recipe change to try when rule 8 opens recipe work; a published audit found it "mixed or
   null" for outlines (fact in Proposal 3 of DIS-107).
6. **Rounds.** Each run on one RunPod card of 48 GB (L40S, as
   [DEC-134](DEC-134-epic3-48gb-runpod-cards.md), epic 3 48 GB RunPod cards), each run approved by
   the user before it starts.

   | Round | Runs | What it answers |
   |---|---|---|
   | 1 | fold 1 (test BUS-BRA, validation BUSI_WHU), seed 0: 1 run | whether the recipe trains; the first held-out result |
   | 2 | the other six folds, seed 0: 6 runs; the run that holds out group D also leaves out group G (DEC-186 rule 8) | the bar on every held-out datasource group |
   | 3 | fold 1, seeds 1 and 2: 2 runs | the verdict on BUS-BRA over three seeds (DEC-186 rule 4) and the spread between seeds |
   | 4 | fold 1 with the web and paper-figure datasources of BUS-CoT added to training: 1 run | the paired run that DEC-175 (epic 9 dataset preparation) asks for |
   | Final | the final models of DEC-186 rule 15, seeds 0, 1 and 2: 3 runs, then BrEaST scored in one event | the sealed test |

   Table: the rounds of epic 9 runs. Estimated cost of all 13 runs: about 14 USD and 12 hours of
   card time (this session's estimate, scaled by training samples from the one measured epic 3 run).
   The fold that tests BUSI_WHU trains on the same images as fold 1; it may be served by scoring the
   checkpoints of round 1 again with BUS-BRA as the validation group, which saves one run.
7. **Order.** Round 2 starts only after round 1's validation result was read. Round 3 runs before
   the gates of rule 8 are read. Round 4 may run at any time after round 1. The final round starts
   only when the recipe is frozen.
8. **Gates, fixed before round 1,** read on BUS-BRA (group H) after rounds 2 and 3, with the
   verdicts of rules 2, 6 and 11 of DEC-186 (epic 9 metrics):
   - the outline is below its level: recipe work on validation, first balancing across datasource
     groups, then augmentation; each change is one paired run on fold 1;
   - the outline reaches its level and the score verdict is "missed": the fallback of rule 7 of
     [DEC-171](DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) opens,
     with its own decision;
   - the score verdict is "not settled": the numbers go to the user, who decides between the
     fallback and the final round; no run is added to settle it;
   - the operating-point condition is missed: threshold and calibration work on validation, with no
     new training run; it does not hold the final round back;
   - the outline reaches its level and the score verdict is "met": the recipe is frozen and the
     final round runs.
9. **Evaluation during a run:** every epoch on the validation split and on the test split of the fold
   (the test split added at the user's request on 2026-12-10, as in epics 1 and 3); the train split,
   unaugmented, every 5 epochs. The checkpoint is chosen by rule 13 of DEC-186 (epic 9 metrics), on
   the validation split only. No test value of any epoch chooses a checkpoint, a threshold, the
   recipe or the number of epochs, and the best test epoch is not reported as the result. The
   report names the per-epoch scorings of the test split as one line of its list of test looks
   (rule 14 of DEC-186). The sealed set BrEaST is not part of this: it is scored once (rule 15 of
   DEC-186).

## Consequences

- The step counts of rule 3 are computed from the fold counts of the fold record; the recipe task
  checks them against the sample file.
- Before round 1 the public images must be on the pod next to the encrypted project images; no
  command does that yet (open question 1 of DIS-107, the epic 9 proposals on metrics, model and
  optimisation).
- Fold 1 is the second smallest fold: when another group is tested, BUS-BRA trains, so those folds
  have up to 7,240 training images and run longer.
- Rule 2 repeats each abscess sample about 2.8 times, and 108 of the 140 abscess samples are the
  128 by 128 pixel images of one datasource group, so these scaled-up images are drawn more often
  than any other. The abscess line of DEC-186 rule 12 shows whether the model learns that group
  instead of the disease.
- Seeds 1 and 2 are run on fold 1 and for the final models only; the spread on the other folds is
  assumed to be similar and is not measured in these rounds.
