---
id: DIS-094
title: Epic 3 runs R1 to R4 - what the scores show and how to improve
status: open
created: 2026-12-03
outcomes: []
related: [DEC-100, DEC-108, DEC-109, DEC-111, DEC-112, DEC-114, DEC-115, DEC-134, DEC-151, DEC-152, EXP-005, DIS-086]
---
# DIS-094: Epic 3 runs R1 to R4 - what the scores show and how to improve

## Question

On 2026-12-02 the four epic 3 (spot liver diseases) runs of [DEC-151](../decisions/DEC-151-epic3-run-plan-seed-1-both-modes-records-per-run-and-comparison.md) (epic 3 run plan: seeds 0 and 1 of
both resize modes) finished on RunPod. The user asked Claude, in one session and in this order:

1. What do the scores of these runs mean, and how can they be improved?
2. Can single-class training (one model per disease) solve most of the problems?
3. What about trying other models, and sample balancing, so that the rare classes do not learn late?

On 2026-12-03 the user asked three more questions, answered in the sections "Data shortage" and
"Agreement between the four runs" below:

4. Was the degree of the data shortage analysed, and how did it affect the training?
5. Does the gap between the two validation groups with hepatomas mean the model prefers some groups?
6. Is there a common set of samples that all four runs handle badly, and does it point to bad samples?

This record keeps Claude's analysis, views and suggestions as given in that session. It holds no
decision. The user said "I like your suggestions" and asked on 2026-12-03 to save the analysis, the code
and the discussion. A consult session can turn the steps below into proposed decisions and board tasks.

The numbers and their sources are in the analysis note
[2026-12-03-epic3-runs-r1-r4-analysis-claude.md](../journal/2026/2026-12-03-epic3-runs-r1-r4-analysis-claude.md)
(called "the note" below); the scripts are in the code repo, folder
[scripts/analysis/epic3_r1_r4/](../../scripts/analysis/epic3_r1_r4/README.md). The runs are named R1 to R4
there, by start time: R1 stretch resize seed 0, R2 fit-scale resize seed 0, R3 stretch seed 1, R4
fit-scale seed 1. This naming is the note's own, not a project term.

The analysis is exploratory. Test was read only at the checkpoint pair of each run (the test rule of
[DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model and optimisation, rule 6.2); statements about training used validation and train.
Lines marked "diagnostic" fitted a threshold on test to explain a result and are not a valid result.

## What the runs show

| Bar item ([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics, rules 4 and 5), on test | Bar | R1 | R2 | R3 | R4 |
|---|---|---|---|---|---|
| any spot class: sensitivity (n = 440 positives, 11 groups) | at least 0.80 | 0.895 | 0.893 | 0.889 | 0.905 |
| any spot class: specificity (n = 1,765 negatives) | at least 0.90 | 0.598 | 0.671 | 0.440 | 0.630 |
| any spot class: specificity, validation minus test | at most 0.10 | +0.116 | +0.183 | +0.309 | +0.176 |
| any spot class: specificity on cirrhosis negatives (n = 105) | at least 0.80 | 0.629 | 0.610 | 0.324 | 0.667 |
| hepatoma: sensitivity (n = 257 positives, 7 groups) | at least 0.80 | 0.922 | 0.918 | 0.860 | 0.930 |
| hepatoma: specificity (n = 2,005 negatives) | at least 0.90 | 0.750 | 0.783 | 0.718 | 0.668 |
| hepatoma: specificity, validation minus test | at most 0.10 | +0.060 | +0.100 | +0.095 | +0.216 |
| hepatoma: specificity on cirrhosis negatives (n = 105) | at least 0.80 | 0.695 | 0.752 | 0.638 | 0.638 |

Table 1. Bar items at the assessor checkpoint of each run (the checkpoint of [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md), checkpoint
selection in two groups, that is chosen by validation image-level AUC); threshold fixed on validation.
No run met the bar. The 95% intervals over datasource groups are in Table 1 of the note; for example
hepatoma specificity of R4 was 0.668 (0.583 to 0.818).

Seven findings, each with its section of the note:

1. **No run met the bar.** Sensitivity was met everywhere; specificity was 0.44 to 0.67 for any spot
   class and 0.67 to 0.78 for hepatoma, against 0.90 (note, section 1).
2. **Lesions come from very few datasource groups, and the model depends on the group.** Train had 967
   hepatoma positives in 9 groups, 52% of them in one group; validation had 193 in 2 groups. In the
   lesion-rich validation group every run flagged nearly everything (hepatoma sensitivity 0.95 to 0.99,
   specificity 0.13 to 0.21 on its 61 negatives); in the other one every run missed most lesions
   (sensitivity 0.39 to 0.49), although its lesions were not smaller (note, section 4.1).
3. **The validation threshold is far too low for test.** To reach 0.80 sensitivity on validation the
   threshold had to catch part of the hard validation group, so it landed at 0.002 to 0.113. Diagnostic:
   a threshold with 0.80 sensitivity on test would give hepatoma specificity 0.886, 0.919, 0.797 and 0.906
   (note, section 4.2).
4. **The false alarms are tiny or faint blobs that the loss hardly penalises.** Of the any-spot false
   alarms on test, 30 to 43% had no pixel predicted as a spot class (85% in R3) and 88 to 93% had under
   1% of the image predicted. On synthetic tensors a 16 x 16 pixel false blob with hepatoma probability
   0.3 on a lesion-free image got about 5,000 times less Dice gradient than a missed true lesion of that
   size (1.0e-5 against 5.4e-2). The image-level score (mean of the 50 highest probabilities, DEC-112
   rule 1) reacts to exactly such a blob (note, section 4.3).
5. **Training added little to image-level detection and then overfitted.** Validation hepatoma AUC was
   0.83 to 0.88 after epoch 1, with the encoder still frozen, and 0.91 at best. Validation hepatoma Dice
   peaked at epochs 6 to 13 and fell after, while train Dice rose to 0.90 to 0.92 (note, section 4.4).
6. **The checkpoint choice is partly luck.** Validation specificity at sensitivity 0.80 moved between
   0.70 and 0.86 over epochs 8 to 20 of R1 (note, section 4.4).
7. **Fit-scale looks better than stretch on test, but on validation the gap is about the seed gap.**
   Any-spot test AUC 0.888 and 0.881 against 0.852 and 0.821 (note, section 3). The comparison record
   of [TASK-363](../../backlog/tasks/task-363%20-%20Epic-3-comparison-record-stretch-against-fit-scale-resize-over-seeds-0-and-1-four-runs-seed-spread-and-the-gap-between-modes.md) (epic 3 stretch against fit-scale over seeds 0 and 1) decides this, not this record.

## Options considered

### Single-class training (one model per disease)

Claude's view: no, it would not solve most of the problems.

- Upper bound for hepatoma: if no hepatoma false alarm came from a sample that is positive for another
  spot class, test specificity would rise from 0.750, 0.783, 0.718, 0.668 to 0.791, 0.828, 0.754, 0.720.
  The bar is 0.90.
- Most hepatoma false alarms were on images with no lesion at all: specificity on samples negative for
  all four spot classes was 0.787, 0.824, 0.737, 0.705.
- Missed hemangioma pixels went to background (0.56 to 0.86), not mainly to hepatoma (0.08 to 0.32).
- The Dice part of the loss is already computed per class; only the cross-entropy part couples classes.
- A cyst-only model would train on 64 outlines from 8 groups and lose what it shares with hepatoma.

[TASK-283](../../backlog/tasks/task-283%20-%20Epic-3-sigmoid-comparison-run-after-the-first-softmax-results-one-sigmoid-per-class-with-an-unknown-class-masked-on-the-sample-on-the-chosen-recipe-DEC-110-rule-7.md) (planned comparison run with one sigmoid per class) is a related but different question. The
upper bound above suggests its gain on the bar is small; that is Claude's reading and is not tested.

### Sample balancing against the late start of the rare classes

Claude's view: more balancing over classes is not the cure; fix the late start in the loss. One kind of
balancing is worth a run: balancing over datasource groups.

- The sampler of DEC-115 rule 2 (repeat-factor sampling, t = 0.2) already repeats the rare classes: a
  batch of 32 held on average 1.2 hemangioma, 0.9 cyst and 1.6 stone images, and one cyst image was drawn
  about 5 times per epoch, about 101 times in 20 epochs.
- Still, at train epoch 5 no pixel was predicted as a rare class. Hemangioma pixels were predicted as
  hepatoma (0.45 to 0.64) or background; cyst and stone pixels mostly as background. The model first
  called every mass hepatoma, and the rare classes split off between epochs 5 and 10. The cause is the
  competition between classes in one softmax, not too few draws.
- In R3 the split went wrong: cyst pixels were predicted as hemangioma (0.93 at epoch 20).
- More repeats would deepen memorising: hemangioma train Dice was 0.87 to 0.91, test Dice 0.11 to 0.33.
- The late start concerns the outline only (Dice, which has no bar in epic 3). The image-level score of
  the rare classes was not late: validation AUC at epoch 5 was 0.90 to 0.93 for hemangioma.
- So the fix Claude proposed is weights for the rare classes in the cross-entropy part of the loss.
- Balancing over datasource groups addresses finding 2 (the model depends on the group), which no class
  balancing touches.

### Other models

Claude's view: do not swap the model yet.

- Capacity is not the limit: train Dice reached 0.90 to 0.92 while validation fell.
- [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (epic 1, six recipes at seed 0): liver Dice on test was 0.897 to 0.907 for the three DINOv3
  ConvNeXt-B decoders, 0.891 for the pretrained TransUNet, 0.776 and 0.836 for the two models from
  scratch. Pretraining mattered; the architecture mattered little.
- Seed noise here is 0.03 to 0.05 in AUC and up to 0.16 in specificity, so each candidate model needs at
  least 2 seeds: about $3.60 at about $1.80 per run on one L40S.
- Three model changes Claude rated worth a later try, all untested: an image-level output per class (try
  the loss term of suggestion 1 first); input 768 instead of 512 for the stones, which are tiny (79 to 82
  of the 83 test stones cover under 0.5% of the image); an encoder pretrained on ultrasound.
- Claude would not spend runs on Swin-UNet, TransUNet or a larger DINOv3 model now.

## Suggestions and order of work

| Rank | Suggestion | Finding it answers | Recorded decision it would change |
|---|---|---|---|
| 1 | A loss term on the image-level score: the mean of the 50 highest probabilities per class against the image label | 4 (false blobs are not penalised) | DEC-115 rule 3 (loss) |
| 2 | Cross-validation over datasource groups of train plus validation for thresholds and checkpoints; test untouched | 3 and 6 (threshold too low, checkpoint by luck) | [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) (epic 3 split by whole groups); DEC-112 rule 4 (threshold on validation); DEC-114 |
| 3 | Stronger augmentation, sampling balanced over datasource groups, and new groups with lesions | 2 (few groups) | DEC-115 rules 2 (sampler) and 5 (augmentation); new data: [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md) (epic 3 more data: 261023 only) |
| 4 | Shorter or softer fine-tuning (10 to 12 epochs, or a lower encoder learning rate) with weight averaging | 5 (overfitting) | DEC-115 rules 4 and 6; DEC-151 (20 epochs for every run) |
| 5 | Weights for the rare classes in the cross-entropy part of the loss | late start of the rare-class outlines | DEC-115 rule 3 (no class weights) |
| 6 | Average the scores of two seeds | 6 (noise) | DEC-114 (one checkpoint pair per run) |

Table 2. Claude's six suggestions, ranked by expected effect on the bar (a judgement, not a
measurement), with the finding each answers and the decision it would change. On validation only,
averaging two seeds moved hepatoma specificity at sensitivity 0.80 from 0.883 and 0.884 to 0.898, and
averaging epochs 9 to 13 of one run gave about the level of its best single epoch.

Order of work Claude proposed after the user's third question:

1. **Loss.** The image-level term and the rare-class weights (rows 1 and 5 of Table 2) as one piece of
   loss work: a method task tested on synthetic data, then runs.
2. **Validation.** Cross-validation over groups (row 2 of Table 2), test untouched.
3. **Groups.** Group-balanced sampling and stronger augmentation (row 3 of Table 2).
4. **Model variants.** Only then an image-level output and input 768, 2 seeds each.

Withdrawn: Claude's first reply suggested a longer schedule (for example 40 epochs). The curves show
overfitting from about epoch 10, so this was withdrawn in the second reply.

## Data shortage: grade, effect, and how to measure the amount needed

Numbers: sections 4.8 and 4.9 of the note. The grades are Claude's own scale (none, mild, moderate,
severe), not a project term: severe means the positives are spread like about 3 datasource groups or
fewer, or there are fewer than about 100 of them.

| What | Amount | Grade |
|---|---|---|
| Images without a spot lesion (negatives) | 9,821 in train | none |
| Hepatoma: images | 967 in train | mild |
| Hepatoma: datasource groups | 9 in train, spread like 3.1; validation 2; test 7 | severe |
| Hepatic stone | 184 in train, 20 groups, spread like 6.8 | moderate; the labels may be incomplete (see below) |
| Hemangioma | 103 in train, spread like 3.1 groups; validation 22; test in 2 groups | severe |
| Hepatic cyst | 64 in train, spread like 3.0 groups; validation 19; test in 2 groups | severe (the worst) |
| Validation set, as a measuring tool | hepatoma positives in 2 groups | severe |

Table 3. Grade of the data shortage per item. "Spread like N groups" is the effective number of groups:
1 divided by the sum of the squared group shares.

What the shortage does to the training, in simple words:

1. **The model learns the sources, not only the lesions.** Most hepatomas come from a few sources in
   which most images show one. The score then sits high for every image that looks like such a source
   and low elsewhere: on validation a lesion-free image of the lesion-rich group scored above a true
   hepatoma of the largest group (medians 0.27 to 0.65 against 0.002 to 0.042). Inside one group the
   model ranks about equally well (AUC 0.72 to 0.80). So one threshold cannot fit all groups.
2. **It memorises the few rare examples.** Hemangioma train Dice was 0.87 to 0.91, test Dice 0.11 to 0.33.
3. **Runs differ by chance.** With 64 cyst outlines, one seed (R3) learned cysts under the hemangioma
   output; seed gaps were 0.03 to 0.05 in AUC.
4. **We cannot measure well.** With validation hepatomas in 2 groups, the threshold landed far too low
   for test and the checkpoint choice moved specificity between 0.70 and 0.86.
5. **Not caused by the shortage:** the tiny false blobs that the loss hardly penalises (finding 4), and
   possibly incomplete stone labels (next section). More data alone would not fix these.

How sure: the amounts are measured. The effects are read from symptoms; no run tested them, and "too few
images" cannot be separated from "too few groups" with the four runs.

**How to measure the amount needed.** The user proposed to train with different dataset sizes (on the
GPU box, since it is not urgent), measure each, and extrapolate. Claude agrees with the method (a
learning curve) and recommends these design points:

1. **Vary the sources, not only the image count.** Two series: (a) fewer images from every group (25%,
   50%, 100%); (b) fewer lesion-holding groups (for example 3, 6 and all 9 hepatoma groups, two random
   picks for each smaller size). If series (a) is flat and series (b) still rises, more sources are
   needed and more images from the present sources will not help. This is the most useful result, and
   it does not depend on the extrapolation.
2. **Validation and test stay as they are; test is not read.** In series (b) the train groups left out
   of a run are unseen by that run, so they can serve as extra evaluation groups. That eases the "2
   validation groups" problem at no cost.
3. **The same number of optimiser steps for every size**, so a small set does not also train less. The
   steps of 12 full epochs are enough: three of the four runs chose their assessor checkpoint at epoch
   10 or 11.
4. **At least 2 seeds per point**, because the seed gap (0.03 to 0.05 in AUC) is about as large as the
   steps of the curve may be.
5. **Read ranking and outline scores, not the bar verdict:** AUC inside a group and pooled, specificity
   at sensitivity 0.80, Dice on positives. The bar verdict also depends on the threshold problem.
6. **Extrapolate on the effective number of groups, with a range.** Fit a curve in which the error falls
   as a power of the amount (a common choice for learning curves; no reference checked), and give the
   range from refitting with each point left out. Expect an order of magnitude ("about twice" or "about
   ten times" the groups), not a number: there are 3 sizes, the points are noisy, and the answer lies far
   outside the measured range.
7. **Choose the subset by a seed in the recipe, not by new tables.** A recipe option such as "keep k
   lesion-holding groups, pick seed s" needs no new sample file, no enc1 copy for the GPU box, and puts
   no group number into committed text. It is new code (a method task with synthetic tests).
8. **The loss.** The curve measures the recipe it is run with. It can start with the present recipe, as
   the GPU box is free; the full-size point should be repeated after the loss change of Table 2 row 1.

What is not known yet: the GPU box has one 12 GB card, and the epic 3 recipe was planned for 48 GB cards
with micro-batch 32 ([DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md), epic 3 training on a 48 GB RunPod card). There is no GPU box plan for this
recipe. A plan with a smaller micro-batch and accumulation, and a one-epoch timing run, come first;
whether a smaller micro-batch changes the result (normalisation layers of the decoder) is not checked.
Claude's guess, not measured: 6 to 10 hours per run, so about 14 runs (series a: 4, series b: 8, the
full-size point on the GPU box: 2) take 4 to 6 days of GPU box time; series (b) alone with one pick is 6
runs. On RunPod the same 14 runs would cost about $15 to $25 at about $1.80 per 20-epoch run.

The design changes what a run trains on, so it needs a proposed decision that the user accepts, then
tasks (recipe option, GPU box plan and timing run, the runs, the record).

## Agreement between the four runs, and the reader review

Numbers: section 4.10 of the note.

- **There is a common core of errors.** All four runs flag the same 232 of 2,005 hepatoma negatives on
  test (11.6%; 0.5% if the runs erred independently) and miss the same 8 of 257 hepatomas (3.1%). Of one
  run's false alarms, 34% to 43% are shared by all four.
- **Mostly it does not point to bad samples.** The missed validation hepatomas sit in one group (40 of
  47), and the common false alarms are mostly hard negatives (cirrhosis negatives, samples positive for
  another spot class). The runs share data, model and recipe, so they share biases.
- **One set does look like a label question.** 190 train images that are negative for all four spot
  classes keep an any-spot score of 0.5 or more in all four runs at epoch 20, although every labelled
  train lesion is fitted by then. 152 of them are flagged as hepatic stone; train has 184 labelled
  stones. They are unlabelled stones or look-alikes.

Action taken on 2026-12-03, with the user's yes:

- A review list was written as a new table of dataset 261023 (dataset record
  [spot_e3_flagged_negatives.md](../datasets/261023/spot_e3_flagged_negatives.md)): the 190 flagged train
  negatives, 30 control negatives that no run flags and 30 labelled stones, in shuffled order. Train
  only: picking validation or test samples for review by model error would bias those sets.
- A new Label Studio project kind (`spot_review`) and the project definition were added to the code
  repo. A task shows the frame with the crop box and says nothing about why the sample is listed, so the
  reader cannot tell flagged samples from controls.
- [TASK-396](../../backlog/tasks/task-396%20-%20Epic-3-reader-review-of-the-train-negatives-that-all-four-runs-flag-Label-Studio-project-of-kind-spot_review-on-machine01-host-pull-the-result-dataset-record.md) (reader review of the train negatives that all four runs flag) carries the rest: create the
  project on the Label Studio of machine01-host, the reading, the result table and its record. The
  project itself is not created yet: Label Studio runs on machine01-host only, and this session ran on
  machine01-senior.

## Conclusion

No decision yet; the record stays open. The user liked the suggestions and has not chosen among them.
Nothing was changed in the recipe, the split, the metrics or the labels. Each step of Table 2 and the
learning curve change a recorded decision or what a run trains on, so each needs a proposed decision that
the user accepts before a task is made. The one action taken is the review list and TASK-396 (reader
review of the flagged train negatives), which changes no label by itself.

## Open questions

- Start a consult session on steps 1 to 3 now, or wait for the comparison record of TASK-363 (stretch
  against fit-scale) and plan every step on the chosen resize mode? Claude recommended starting now,
  since the steps do not depend on the resize mode.
- The learning curve: which series (images, groups or both), how many sizes and seeds, GPU box or RunPod,
  present recipe or after the loss change. Claude recommends series (b), groups, first, on the GPU box,
  after a timing run.
- The reader review of TASK-396: who reads, and on which server (the Label Studio of machine01-host, as
  the project definition says, or aws-labelstud, the Label Studio on EC2). If the unaided review finds
  too little, the model's location of each spot can be added as a proposal box (it needs a prediction
  run with a checkpoint).
- If the reader finds unlabelled stones: a new version of the sample file, and whether the validation
  and test labels then need the same check by a rule that does not use model errors.
- New recipe choices must be made on validation, and validation has hepatoma positives in only 2 groups
  (22 hemangioma and 19 cyst positives). Without step 2, a gain on the rare classes below roughly 0.1
  Dice cannot be told from noise (Claude's estimate, not computed).
- New groups with lesions would need a change of DEC-111 (epic 3 more data: 261023 only); epic 4 (public
  ultrasound datasets) is where such data would come from.
- Claims not verified, to be checked before a record relies on them: a correction of the logits by the
  class prior as a known method for the late start (no reference checked); an encoder pretrained on
  ultrasound (no candidate checked); about 2.25 times the compute for input 768 (Claude's estimate from
  the pixel count); the power-law form of the learning curve (no reference checked); the run time on the
  GPU box (a guess); the numbering R1 to R4 by start time.
- Whether the model uses the look of a datasource group (device, burnt-in marks) is not proven; images
  were not opened.
