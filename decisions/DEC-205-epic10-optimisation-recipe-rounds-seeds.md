---
id: DEC-205
title: Epic 10 optimisation - epic 3's recipe with a masked loss per head and per channel, repeat-factor sampling over the five findings, sampling by datasource group as the first paired comparison, the checkpoint by validation AUC, five rounds of 15 runs with the verdict on three seeds
status: proposed
area: [training]
created: 2026-12-11
from: [DIS-116]
related: [DEC-170, DEC-200, DEC-201, DEC-202, DEC-203, DEC-204, DEC-115, DEC-158, DEC-188, DEC-114, DEC-134, DEC-024]
superseded_by:
---
# DEC-205: Epic 10 - optimisation: the recipe, sampling, rounds and seeds

**Status: proposed.** Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md)
(decide the optimisation of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-116](../discussions/DIS-116-epic10-training-model-and-optimisation-topics.md) (epic 10 training
model and optimisation topics); its Table 1 holds the facts cited here as O1 to O5 and P3. Lines
marked "Assumption" go beyond the records.

## Context

The model is that of [DEC-204](DEC-204-epic10-training-model-dinov3-convnext-b-unet-image-head.md)
(epic 10 training model, proposed): five image-level outputs and five pixel channels.
[DEC-201](DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md) (epic 10
dataset preparation, accepted 2026-12-11) fixes three folds, so a configuration is three runs, and
left to this topic how strongly the largest stone group is sampled (its rule 6).
[DEC-203](DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10 metrics,
proposed) needs the seeds of the verdict planned before the first result (its rule 15).

## Decision (proposed)

1. **Recipe**: that of rules 2 to 6 of
   [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and
   recipe), as epics 7 and 9 keep it (fact O1 of DIS-116): AdamW, head learning rate 0.001, encoder
   at 0.01 times that with a layer factor of 0.9, weight decay 0.01, cosine schedule, gradient
   clipping 1.0, augmentation `us_bright_v1`, bf16, batch 32, 20 epochs, evaluation every epoch. The
   encoder is frozen for 500 steps and warmed up for 500 more, as rule 3 of
   [DEC-188](DEC-188-epic9-optimisation.md) (epic 9 optimisation): a fold has about 170 to 220 steps per
   epoch (arithmetic of this session).
2. **Loss.** Image-level: a binary cross-entropy per finding head, no loss where the finding is
   unknown, averaged over the five heads. Pixels: per channel a binary cross-entropy times 0.5 plus a
   Dice term times 0.5, no loss where the channel is masked, averaged over the five channels. The
   two parts are added with equal weight. No weight per finding. Assumption: the equal weight of the
   two parts is this session's choice; no record gives a value, and it is not tuned before a first
   result.
3. **Sampling in the baseline**: repeat-factor sampling with t = 0.2 over the five findings (a crop
   is drawn by the highest factor among its positive findings), as rule 2 of DEC-115 does over
   classes. No balancing over datasource groups in the baseline, as rule 5 of DEC-188.
4. **The first paired comparison is sampling by datasource group**: each crop's weight of rule 3 is
   multiplied by a factor that makes the datasource groups drawn in proportion to the square root of
   their number of kept crops. Reason: one datasource group holds about seven in ten of the stone
   positives of a fold that trains on it (fact O3). It replaces the baseline when, on the validation
   splits of the three folds, the mean AUC (area under the receiver operating characteristic curve)
   of the three scores with a bar is not lower and the stone AUC inside datasource groups is higher.
5. **Checkpoint**: one per run, the epoch with the highest mean validation AUC of the three scores
   with a bar (hydronephrosis, stone, "any finding"), from epoch 3 on. The outline scores are
   reported at that epoch, with the best outline epoch's values beside them. This departs from the
   two checkpoint groups of [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)
   (checkpoint selection in two groups): epic 10's bar is on the scores.
6. **Rounds** (Table 1). Round 2 starts only after round 1's validation result was read. A recipe
   is changed on validation results only (rule 14 of DEC-203).

| Round | Runs | What it answers |
|---|---|---|
| 1 | fold 1, seed 0, baseline: 1 run | whether the new head and the masked loss train |
| 2 | folds 2 and 3, seed 0, baseline: 2 runs | the first result on every datasource group |
| 3 | three folds, seed 0, sampling by datasource group (rule 4): 3 runs | whether sampling by datasource group replaces the baseline |
| 4 | three folds, seed 0, the public kidney stone set added to training (rule 9 of DEC-201): 3 runs | whether the public kidney stone set is admitted |
| Final | the recipe chosen after rounds 3 and 4, three folds, seeds 1 and 2: 6 runs; then URI-CAD and Open Kidney in one scoring event | the verdict over three seeds, and the sealed sets |

   Table 1. The planned runs of epic 10: 15 runs. Each run is one RunPod card of 48 GB.

7. **Seeds of the verdict**: seeds 0, 1 and 2 of the final recipe on the three folds, scores averaged
   per crop (rule 15 of DEC-203). This is fixed now; no seed is added later.
8. **Machine and cost**: one RunPod card of 48 GB per run (L40S, as
   [DEC-134](DEC-134-epic3-48gb-runpod-cards.md), 48 GB RunPod cards), with the enc1 copy of the
   data only ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain data never leaves machine01). A run is estimated at 1.3 to 2 hours and
   1.5 to 2.2 USD from the runs of epics 3 and 7 (fact O4), so the 15 runs come to about 23 to 33
   USD and 20 to 30 card hours. Assumption: an estimate, not a measurement. The user approves each
   round before it starts, with its runs named.
9. **Not in the first rounds**: weight averaging, class weights in the loss, a focal loss, a larger
   input, single-finding models, a loss on the score read from pixels. Each can become a paired
   comparison after round 3, one at a time.

## Consequences

- `method` work follows when this decision is accepted, with that of DEC-204: the masked loss of
  rule 2, and a sampling weight per datasource group (rule 4), which the sampler does not have today
  (fact O2).
- `exp` tasks follow for the rounds, each waiting for the code, the sample table of [TASK-505](../../backlog/tasks/task-505%20-%20Epic-10-sample-table-and-three-folds-origin-check-of-the-two-stone-heavy-groups-kept-kidney-crops-with-a-state-per-finding-the-copy-of-Open-Kidney-held-out-seeded-fold-search-dataset-record-DEC-201.md) (epic 10
  sample table and three folds) and its encrypted copy.
- TASK-427 goes to Review when the user accepts this decision.

## Options not taken

- **Sampling by datasource group in the baseline**: epic 9 found the published evidence mixed, and
  a paired comparison shows what it does here.
- **One seed for the verdict**: seeds differ by 0.03 to 0.05 AUC in epic 3 (fact P3).
- **Fewer epochs**: epic 3 overfitted from about epoch 10, but the checkpoint is chosen per epoch, so
  a longer run costs time only.
- **The GPU box**: its 12 GB do not hold a batch of 32 at 512 (fact O4).
