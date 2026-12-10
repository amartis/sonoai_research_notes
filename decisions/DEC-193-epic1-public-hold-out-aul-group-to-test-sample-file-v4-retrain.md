---
id: DEC-193
title: Epic 1 public hold-out - the AUL datasource group moves to test in sample file v4, R4 and R1 retrained
status: accepted
area: [training, datasets]
created: 2026-12-10
from: [DIS-111]
related: [DEC-190, DEC-071, DEC-075, DEC-053, DEC-065, EXP-005, EXP-009]
superseded_by:
---
# DEC-193: Epic 1 public hold-out - the AUL datasource group moves to test in sample file v4, R4 and R1 retrained

**Status: accepted** by the user on 2026-12-10 ("Yes I accept", in answer to the question that named the two
actions: write the new sample file v4 with the AUL datasource group moved to the test split, and train R4 and R1
again on RunPod for about $7.5 plus pod setup). Drafted by a research assistant session (`/assist`, scope:
epic 1) on 2026-12-10, on the user's request for a plan to train again with public sets that publish outlines
kept as test split. Rule 9 is met: the result of TASK-470 (AUL val images, three-way comparison) was reported
before the acceptance.

## Context

Epic 1 is the upper-abdomen anatomy segmentation epic (liver, kidney, stomach, gallbladder; mission
[DEC-065](DEC-065-mission-upper-abdomen-anatomy-segmentation.md)). Its value case
([DEC-190](DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md), six value claims
with reference lines) wants a number beside a line that a buyer or partner already trusts. The
strongest such line is a second human: an outline of the same image drawn by people outside the
project.

[DIS-111](../discussions/DIS-111-epic1-public-hold-out-retrain-with-aul-group-as-test.md) (epic 1
public hold-out, facts and options) found that one public set gives this without additional
labeling: AUL (public liver set with liver and mass outlines). All 735 AUL images are exact copies
of images in project dataset 261023, in one datasource and one datasource group, and our labeler
and AUL's annotators both outlined the liver on 726 of them (mean Dice between the two 0.904). But
the group is in training: 567 samples in the train split and 101 in val of the epic 1 sample file
v3. The five other public sets with copies in 261023 publish no outlines.

## Decision (proposed)

1. **The AUL datasource group is held out.** A new epic 1 sample file v4 is made from v3 by moving
   the 668 samples of the AUL group (567 train, 101 val) to the test split. Every other sample
   keeps its split. Train becomes 14,269 samples, val 2,906, test 2,836. The file is new
   ([DEC-053](DEC-053-table-naming-and-preservation.md), a table once written is not changed); v3
   stays.
2. **Two test parts, reported apart.** "Test, 11 groups" is the test split of v3, unchanged, so it
   stays comparable with [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (six epic 1
   recipes at seed 0). "Test, AUL hold-out" is the moved group. No number pools the two.
3. **Recorded departure from the split rules.** The test share becomes 14.2%, above the 13% limit
   of [DEC-075](DEC-075-epic1-split-values-tolerance-and-minimum-counts.md) (epic 1 split values),
   and the file is not a new draw of the split method of
   [DEC-071](DEC-071-epic1-splitting-parameterised-split-method.md) (epic 1 splitting). Both are
   accepted for v4 only. The minimum counts per organ in val are checked again and reported.
4. **Leak check before the file is written.** Exact pixel copies of AUL-group images in any other
   datasource group are counted; an exact copy in train or val is removed from train or val in v4
   (count reported). Near-duplicate links to train or val images (11 AUL images at Hamming distance
   at most 4) change no split: the result is given with and without those images.
5. **Retraining.** R4 (DINOv3 ConvNeXt-B encoder, MLP decoder; the primary recipe) and R1
   (TransUNet, the baseline) are trained again on v4, seed 0, with nothing else changed, under new
   recipe codenames, on one RunPod A100 as in EXP-005 (about 1.7 hours and $3.7 each; about $7.5
   plus pod setup). The checkpoint is selected on val, which then holds no AUL image.
6. **Levels and analysis are written down before the run**, in an experiment record, as for
   [EXP-009](../experiments/EXP-009-epic1-test-split-axis-boundary-detection.md) (test split
   measurements with levels set in advance). On the AUL hold-out, for the liver, three pairs are
   scored on the same images: the model against our labeler, the model against AUL's annotators,
   and our labeler against AUL's annotators. The statement "the model agrees with AUL's annotators
   as well as our labeler does" counts as supported when the 95% confidence interval of the paired
   difference (model against AUL's annotators, minus our labeler against AUL's annotators) lies
   wholly above -0.02 Dice. The 0.02 is our choice, not taken from literature. The AUL hold-out is
   scored once with the selected checkpoint.
7. **Which model the value report describes.** The retrained R4 becomes the model of the value
   report, and its numbers on "test, 11 groups" are shown beside those of EXP-005. If one of its
   organ Dice values on "test, 11 groups" is lower than EXP-005's by more than 0.01, the report says
   so and the user decides which model is kept.
8. **Scope of the hold-out.** Only AUL. The public sets without outlines stay in training
   (holding them out costs 8% to 20% of train and gives no second human outline). Kidney outlines
   by outside readers need no retraining: Open Kidney (no copy in 261023) waits for the user's
   registration (DEC-190 rule 5).
9. **Order.** The paid run starts only after the result of [TASK-470](../../backlog/tasks/task-470%20-%20Epic-1-AUL-images-of-the-val-split-liver-the-model-against-our-labeler-and-against-AULs-annotators-beside-our-labeler-against-AULs-annotators.md) (AUL val images, three-way
   comparison with the present model) is reported. That result is an upper bound: its val images
   share a datasource with 567 train images.

## What it gives, and what it does not

| Statement after the retraining | Possible? | Why |
|---|---|---|
| Liver: the model against two independent human outlines on about 726 public images it never trained on | yes | both outlines exist; the group is out of train and val |
| "The model agrees with outside annotators as well as our labeler does" (liver) | yes, if the level of rule 6 is met | paired on the same images |
| The same for kidney, gallbladder, stomach | no | no public set with copies in 261023 publishes these outlines |
| "Tested on public data anyone can download" | yes, for the liver | the 735 images are AUL's own files |
| A result that holds for many hospitals | no | AUL is one datasource, with many liver-mass patients; AUL's liver outline includes the mass area |

*Table 1. What the AUL hold-out supports. Counts from DIS-111 (epic 1 public hold-out), 2026-12-10.*

## Steps

| # | Step | Who | Needs the user |
|---|---|---|---|
| 1 | Leak check of rule 4 and the val minimum counts of rule 3; dataset record | data agent | no (table reads) |
| 2 | Sample file v4 written under the dataset's `derived/` folder, with its record | data agent | yes: a new table |
| 3 | Recipe codenames for R4 and R1 on v4; experiment record with the levels of rule 6 | experiment agent | no |
| 4 | Two runs on RunPod; per-sample records fetched | experiment agent | yes: money |
| 5 | Scores on both test parts; the three-way liver comparison with the TASK-470 notebook pointed at the new run | data agent | no |
| 6 | Value report updated | research assistant session | no |

*Table 2. Steps of the public hold-out. Each step becomes a board task when this decision is
accepted.*

## Consequences

- The value report of epic 1 has, until then, the val number of TASK-470 marked as an upper bound.
- EXP-005's models stay as they are; their numbers stay valid for "test, 11 groups".
- Cost to reverse: none for the data (v3 stays, v4 can move to `obsolete/`); the RunPod money is
  spent.
