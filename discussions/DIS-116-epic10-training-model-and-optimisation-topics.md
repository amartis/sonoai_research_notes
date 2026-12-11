---
id: DIS-116
title: Epic 10 - the training model topic and the optimisation topic - the model of epics 3, 7 and 9 with an image-level head, input 512, the pretrained start, the recipe, sampling over findings and datasource groups, rounds and seeds
status: open
created: 2026-12-11
outcomes: [DEC-204, DEC-205]
related: [DIS-097, DIS-114, DIS-115, DIS-094, DIS-067, DIS-107, DEC-170, DEC-194, DEC-200, DEC-201, DEC-203, DEC-115, DEC-157, DEC-187, DEC-188]
---
# DIS-116: Epic 10 - the training model topic and the optimisation topic

## Question

The last two topics of epic 10 (kidney disease ultrasound diagnosis; mission
[DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), accepted 2026-12-04),
taken in a research assistant session (`/assist`, theory mode) of 2026-12-11, from the committed
records and code; no table was read:

- **Training model** ([TASK-426](../../backlog/tasks/task-426%20-%20Decide-epic-10-training-model-choice-backbone-and-decoder-one-head-per-finding-the-pretrained-start-DEC-170.md),
  decide the training model): backbone and decoder; where the image-level head of
  [DEC-200](../decisions/DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md)
  (epic 10 task definition) attaches; the input size against the stone size; the pretrained start;
  whether single-finding models are trained as a comparison.
- **Optimisation** ([TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md),
  decide optimisation): balancing across findings and datasource groups; loss weights; augmentation;
  length; checkpoint choice; seeds; rounds; machine and cost.

Both are drafted as proposed decisions for the user. Lines marked "Assumption" go beyond the records.

## Facts

| # | Fact | Where |
|---|---|---|
| P1 | The code has one model family for outlines with a pretrained backbone: DINOv3 ConvNeXt-B with an MLP, a U-Net-style or a UPerNet decoder. It returns one map of pixel outputs. No model has an image-level head. The last encoder stage has 1,024 channels at one thirty-second of the input size. | `src/sonoai/models/dinov3_convnext_seg.py` |
| P2 | Epic 1 (upper-abdomen anatomy) compared six recipes at an input of 224, one seed: the three DINOv3 ConvNeXt-B recipes led (test liver Dice 0.897 to 0.907 against 0.776 to 0.891), and the three decoders differ by less than their 95% confidence intervals. Epics 3, 7 and 9 took the U-Net-style decoder on reasoning, not on a measurement, at an input of 512. | [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md); [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and recipe), [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md) (epic 7 model), [DEC-187](../decisions/DEC-187-epic9-training-model-choice.md) (epic 9 model) |
| P3 | What the four epic 3 runs showed: the model's capacity is not the limit; seeds differ by 0.03 to 0.05 AUC (area under the receiver operating characteristic curve); the runs overfit from about epoch 10 of 20; lesions come from few datasource groups. | [DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (what the four epic 3 runs show) |
| P4 | In epic 7 (gallbladder diseases) the stone probability was capped. The cause found: the last ReLU of the U-Net-style decoder leaves all 16 features at zero on 68% to 90% of the pixels predicted stone. On synthetic data a plain ReLU stayed stuck (3 of 3 seeds) and a leaky ReLU, a GELU or no activation did not. The fix is proposed and not decided. | [TASK-493](../../backlog/tasks/task-493%20-%20Epic-7-spot-only-model-the-stone-probability-is-capped-at-the-softmax-of-the-head-bias-0.27-at-epoch-8-0.35-at-epoch-13-the-last-ReLU-of-the-decoder-gives-all-zeros-there-find-the-cause-and-check-the-epic-3-runs.md) (epic 7 stone probability cap; In Progress), its notes of 2026-12-10 |
| P5 | Stone outline, longest side in the crop: median 101.5 px, 5th percentile 57.2 px, smallest 18.1 px (n = 1,902); 84% of the stone crops are 924 by 1,232 px. At an input of 512 with the aspect ratio kept this is about 42 px, 24 px and 7.5 px; at 768 about 63 px and 11 px for the median and the smallest (arithmetic of this session, not measured). | [kidney outline geometry](../datasets/261023/kidney_e10_outline_geometry.md) (record of [TASK-417](../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md)), Tables 5 and 5b |
| P6 | The pretrained start of epics 1, 3, 7 and 9 is the public timm weight `convnext_base.dinov3_lvd1689m`. Whether its training images hold an ultrasound image cannot be checked. Of the open-weight ultrasound models, UltraSam, USF-MAE and UniUSNet saw Open Kidney (the sealed public kidney outline set); for others it is not known. | [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 model choice) rule 2; `docs/datasets/public/open-kidney.md` |
| O1 | The recipe of epic 3, kept by epics 7 and 9: repeat-factor sampling over the classes (t = 0.2); cross-entropy 0.5 plus Dice 0.5; AdamW, head learning rate 0.001, encoder at 0.01 times that with a layer factor of 0.9, weight decay 0.01, cosine schedule; encoder frozen then warmed up (1,000 and 1,000 steps; 500 and 500 in epic 9); gradient clipping 1.0; augmentation `us_bright_v1`; bf16; batch 32; 20 epochs. | DEC-115 rules 2 to 6; [DEC-188](../decisions/DEC-188-epic9-optimisation.md) (epic 9 optimisation) rules 1 to 3 |
| O2 | The sampler balances over class columns only; sampling balanced over datasource groups is not in the code. Epic 9 does not balance over datasource groups in its first rounds and names it the first recipe change to try. A loss for one masked sigmoid channel exists (binary cross-entropy plus Dice); a masked loss over several channels and a masked image-level loss do not. | `src/sonoai/training/sampling.py`, `src/sonoai/training/losses.py`; DEC-188 rule 5 |
| O3 | Positives per finding on the 10,521 kept kidney crops: stone 1,876, `nephritis` 1,489, hydronephrosis 1,258, cyst 352, carcinoma 143. One datasource group holds 952 of the stone positives, so it holds about seven in ten of the stone positives of a fold that trains on it (arithmetic of this session). | [kidney counts after DEC-196](../datasets/261023/kidney_e10_counts_after_dec196.md) (record of [TASK-485](../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md)), Tables 2 and 5 |
| O4 | Measured cost on one RunPod card of 48 GB (L40S, 1.09 USD per hour): 1.4 to 1.9 hours and about 1.5 to 2.1 USD per run of epic 7 (10,772 training samples); about 98 minutes and 1.80 USD per run of epic 3. The GPU box (12 GB) does not hold a batch of 32 at 512. Dataset version 261023 leaves machine01 as enc1 only. | [EXP-006](../experiments/EXP-006-epic7-spot-only-seed0.md), [EXP-008](../experiments/EXP-008-epic7-joint-seed0-verdict.md); DEC-188 context; [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md) (48 GB RunPod cards) |
| O5 | Epic 7's joint model learned late (spot Dice 0.000 in epochs 1 to 8) and was not kept. Its validation checkpoints were optimistic against the test split. | EXP-008; [EXP-012](../experiments/EXP-012-epic7-spot-only-test-and-uidatagb.md) |

Table 1. Facts for the two topics (P: model and pretrained start, O: optimisation), copied from the
records and code named in the last column by an agent of this session.

## Options considered

### 1. Backbone and decoder

No record gives a reason to leave the model of epics 3, 7 and 9: the capacity is not the limit (P3),
and the decoders do not differ measurably (P2). Keeping it also keeps the comparison of rule 2 of
DEC-200 (the head's score against the scores read from pixels) inside one known model. One change is
forced: a decoder whose last activation can go dead caps a sigmoid channel at its bias (P4), and
epic 10 has five such channels. Taken: the same model, with a last decoder activation that cannot go
dead.

### 2. Where the image-level head attaches

- **On the pooled last encoder stage** (1,024 channels): the usual classification head. An average
  alone would thin out a stone that fills one or two cells of the 16 by 16 map at an input of 512;
  the average and the maximum together keep it.
- **On the outline channels, as a loss on the score read from pixels** (the first proposal of
  DIS-094): this trains the score that DEC-200 keeps as the comparison, so the two scores would no
  longer be two methods.

Taken: the pooled last encoder stage, average and maximum joined, one linear layer with five outputs.

### 3. Input size

At 512 with the aspect ratio kept, the median stone spans about 42 px and the 5th percentile about
24 px (P5). That is larger than the lesions of epic 3 at the same input (median stone 19 px there, by
the arithmetic of [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md), epic 3 input size). An input of 768 costs about 2.25 times the compute.
Taken: 512, aspect ratio kept; 768 or a crop to the kidney only as a later comparison if the stone
result on the smallest third of the stones is clearly worse than on the rest.

### 4. The pretrained start

A start that saw Open Kidney cannot be scored on it
([DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), Open Kidney is a
sealed test set, point 5). An epic 1 checkpoint trained on kidney crops of datasource groups that are
test groups in epic 10's folds (rule 7 of DEC-170). Taken: the DINOv3 weight only (P6), with its
limit stated.

### 5. Balancing

- **Over findings**: repeat-factor sampling with t = 0.2 over the five findings, with the existing
  code. With the counts of O3 a carcinoma crop is drawn about 3.8 times as often as a finding-free
  one, a cyst crop about 2.5 times, the other three 1.05 to 1.3 times (arithmetic of this session).
- **Over datasource groups**: the mission's main risk is that a score measures the datasource (rule 7
  of DEC-170), and one group holds about seven in ten of the stone positives a model trains on (O3).
  Epic 9 found the published evidence "mixed or null" and tries it only after a baseline (O2). A
  paired comparison answers it for epic 10 at the cost of three runs.

Taken: findings in the baseline; datasource groups as the first paired comparison, drawn in
proportion to the square root of their size.

### 6. Rounds and seeds

Seeds differ by 0.03 to 0.05 AUC (P3), which is the width of a verdict. So the verdict is planned on
three seeds, and the seeds are fixed before the first result (rule 17 of
[DEC-203](../decisions/DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md), epic 10
metrics, proposed). Rounds as in epic 9 (DEC-188 rule 6): one run first, to see that the new head and
loss train at all.

## Second opinion

The second opinion of 2026-12-11 (one fresh Opus agent; section "Second opinion" of
[DIS-115](DIS-115-epic10-benchmark-and-metrics-topics.md), epic 10 benchmark and metrics topics)
found no fault in the training model decision. For the optimisation decision it gave four points,
all worked in: the choice between recipes is made on validation splits with a margin of 0.02 (rule
4 of DEC-205); round 4 builds on the winner of round 3, so that the final recipe has its seed 0 runs;
the Dice term is computed on crops with a target only (rule 2); and no scores are averaged over
seeds (rule 8). One rule was added by this session after it: the largest stone group is never a
validation group (rule 6).

## Conclusion

Open. Two proposed decisions carry the options taken:
[DEC-204](../decisions/DEC-204-epic10-training-model-dinov3-convnext-b-unet-image-head.md) (epic 10
training model) and
[DEC-205](../decisions/DEC-205-epic10-optimisation-recipe-rounds-seeds.md) (epic 10 optimisation).
Both wait for the user.

## Open questions

1. For the user: accept or change DEC-204 and DEC-205.
2. For the user, outside the scope of epic 10: the fix of TASK-493 (epic 7 stone probability cap) is
   not decided. DEC-204 takes a leaky last activation for epic 10's own recipe whatever is decided
   for epic 7.
3. Whether the training loop and the evaluation code accept a model with two outputs was not checked
   (P1); the `method` task that follows DEC-204 starts with that.
