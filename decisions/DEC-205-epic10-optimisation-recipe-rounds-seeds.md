---
id: DEC-205
title: Epic 10 optimisation - epic 3's recipe with a masked loss per head and per channel, repeat-factor sampling over the five findings, sampling by datasource group as the first paired comparison, the checkpoint by validation AUC, five rounds of 15 runs with the verdict on three seeds
status: accepted
area: [training]
created: 2026-12-11
from: [DIS-116]
related: [DEC-170, DEC-200, DEC-201, DEC-202, DEC-203, DEC-204, DEC-115, DEC-158, DEC-188, DEC-114, DEC-134, DEC-024]
superseded_by:
---
# DEC-205: Epic 10 - optimisation: the recipe, sampling, rounds and seeds

**Status: accepted** by the user on 2026-12-11 ("ok to all three"). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md)
(decide the optimisation of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-116](../discussions/DIS-116-epic10-training-model-and-optimisation-topics.md) (epic 10 training
model and optimisation topics); its Table 1 holds the facts cited here as O1 to O5 and P3. An
independent second opinion was taken the same day and its points are worked in (section "Second
opinion" of DIS-116). Lines marked "Assumption" go beyond the records.

## Context

The model is that of [DEC-204](DEC-204-epic10-training-model-dinov3-convnext-b-unet-image-head.md)
(epic 10 training model, accepted 2026-12-11): five image-level outputs and five pixel channels.
[DEC-201](DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md) (epic 10
dataset preparation, accepted 2026-12-11) fixes three folds, so a configuration is three runs, and
left to this topic how strongly the largest stone group is sampled (its rule 6).
[DEC-203](DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10 metrics,
accepted 2026-12-11) needs the seeds of the verdict planned before the first result (its rule 17) and judges a
comparison run on the validation splits only (its rule 15).

## Decision

1. **Recipe**: that of rules 2 to 6 of
   [DEC-115](DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and
   recipe), as epics 7 and 9 keep it (fact O1 of DIS-116): AdamW, head learning rate 0.001, encoder
   at 0.01 times that with a layer factor of 0.9, weight decay 0.01, cosine schedule, gradient
   clipping 1.0, augmentation `us_bright_v1`, bf16, batch 32, 20 epochs, evaluation every epoch. The
   encoder is frozen for 500 steps and warmed up for 500 more, as rule 3 of
   [DEC-188](DEC-188-epic9-optimisation.md) (epic 9 optimisation): a fold has about 170 to 220 steps
   per epoch (arithmetic of this session).
2. **Loss.** Image-level: a binary cross-entropy per finding head, no loss where the finding is
   unknown, averaged over the five heads. Pixels: per channel a binary cross-entropy times 0.5 plus a
   Dice term times 0.5, no loss where the channel is masked, averaged over the five channels. **The
   Dice term of a channel is computed only over the crops of the batch whose target for that channel
   is not empty**; on the other crops the cross-entropy alone acts. Reason: a Dice term over a batch
   with no positive pixel is nearly constant and pushes a rare channel towards zero, which fits the
   late learning of epic 7's joint model (fact O5). The two parts are added with equal weight. No
   weight per finding. Assumption: the equal weight of the two parts is this session's choice; no
   record gives a value, and it is not tuned before a first result.
3. **Sampling in the baseline**: repeat-factor sampling with t = 0.2 over the five findings (a crop
   is drawn by the highest factor among its positive findings), as rule 2 of DEC-115 does over
   classes. No balancing over datasource groups in the baseline, as rule 5 of DEC-188.
4. **The first paired comparison is sampling by datasource group**: each crop's weight of rule 3 is
   multiplied by a factor that makes the datasource groups drawn in proportion to the square root of
   their number of kept crops. Reason: one datasource group holds about seven in ten of the stone
   positives of a fold that trains on it (fact O3). It replaces the baseline when the mean, over the
   three folds and the three scores with a bar, of the validation AUC (area under the receiver
   operating characteristic curve) is higher by at least 0.02 (rule 15 of DEC-203); otherwise the
   baseline stays. The margin is there because single seeds differ by 0.03 to 0.05 (fact P3).
5. **Checkpoint**: one per run, the epoch with the highest mean validation AUC of the three scores
   with a bar (hydronephrosis, stone, "any finding"), from epoch 3 on. The outline scores are
   reported at that epoch, with the best outline epoch's values beside them. This departs from the
   two checkpoint groups of [DEC-114](DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)
   (checkpoint selection in two groups): epic 10's bar is on the scores. The validation values of
   the chosen epoch are too good by this choice, which rule 8 of DEC-203 takes into account.
6. **The largest stone group is never a validation group.** It is a training group in two folds and
   the test group of one. So every validation result is a result on other datasource groups, which
   is what rule 4 needs. This adds to rule 5 of DEC-201 and is passed to [TASK-505](../../backlog/tasks/task-505%20-%20Epic-10-sample-table-and-three-folds-origin-check-of-the-two-stone-heavy-groups-kept-kidney-crops-with-a-state-per-finding-the-copy-of-Open-Kidney-held-out-seeded-fold-search-dataset-record-DEC-201.md) (epic 10 sample
   table and three folds) before it starts.
7. **Rounds** (Table 1). A round starts only after the validation result of the round before was
   read. A recipe is changed on validation results only (rule 16 of DEC-203).

| Round | Runs | What it answers |
|---|---|---|
| 1 | fold 1, seed 0, baseline: 1 run | whether the new head and the masked loss train |
| 2 | folds 2 and 3, seed 0, baseline: 2 runs | the first result on every datasource group |
| 3 | three folds, seed 0, sampling by datasource group (rule 4): 3 runs | whether sampling by datasource group replaces the baseline |
| 4 | three folds, seed 0, the recipe that won round 3, with the public kidney stone set added to training (rule 9 of DEC-201): 3 runs | whether the public kidney stone set is admitted (rule 15 of DEC-203) |
| Final | the recipe that stands after round 4, three folds, seeds 1 and 2: 6 runs; then URI-CAD and Open Kidney in one scoring event | the verdict over three seeds, and the sealed sets |

   Table 1. The planned runs of epic 10: 15 runs. Each run is one RunPod card of 48 GB. Because
   round 4 builds on the winner of round 3, the final recipe always has its seed 0 runs from rounds
   1 to 4.

8. **Seeds of the verdict**: seeds 0, 1 and 2 of the final recipe on the three folds. Each seed
   gives its own estimate; the verdict is read on the seed with the middle estimate (rule 17 of
   DEC-203). This is fixed now; no seed and no run is added later to change a verdict.
9. **Machine and cost**: one RunPod card of 48 GB per run (L40S, as
   [DEC-134](DEC-134-epic3-48gb-runpod-cards.md), 48 GB RunPod cards), with the enc1 copy of the
   data only ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain data never leaves machine01). A run is estimated at 1.3 to 2 hours and
   1.5 to 2.2 USD from the runs of epics 3 and 7 (fact O4), so the 15 runs come to about 23 to 33
   USD and 20 to 30 card hours. Assumption: an estimate, not a measurement. The user approves each
   round before it starts, with its runs named.
10. **Not in the first rounds**: weight averaging, class weights in the loss, a focal loss, a larger
    input, single-finding models, a loss on the score read from pixels. Each can become a paired
    comparison after round 4, one at a time, judged as rule 4 is.

## Consequences

- `method` work follows when this decision is accepted, with that of DEC-204: the masked loss of
  rule 2, and a sampling weight per datasource group (rule 4), which the sampler does not have today
  (fact O2).
- `exp` tasks follow for the rounds, each waiting for the code, the sample table of TASK-505 and its
  encrypted copy.
- The seed 0 runs of the final recipe were also used to choose it, on validation results only. Their
  test results are scored and listed like every other (rule 16 of DEC-203).
- TASK-427 (decide the epic 10 optimisation) is in Review.

## Options not taken

- **Sampling by datasource group in the baseline**: epic 9 found the published evidence mixed, and
  a paired comparison shows what it does here.
- **One seed for the verdict**: seeds differ by 0.03 to 0.05 AUC in epic 3 (fact P3).
- **A choice between recipes on the score inside datasource groups**: a validation split holds too
  few datasource groups with enough stone positives (10 groups in all of 261023 hold at least 10).
- **Fewer epochs**: epic 3 overfitted from about epoch 10, but the checkpoint is chosen per epoch, so
  a longer run costs time only.
- **The GPU box**: its 12 GB do not hold a batch of 32 at 512 (fact O4).
