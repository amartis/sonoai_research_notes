---
id: DIS-111
title: Epic 1 public hold-out - retrain with the AUL datasource group as test
status: concluded
created: 2026-12-10
outcomes: [DEC-193]
related: [DEC-190, DEC-071, DEC-075, DEC-053, DEC-170, DIS-109, EXP-005, EXP-009]
---
# DIS-111: Epic 1 public hold-out - retrain with the AUL datasource group as test

Research assistant session (`/assist`, scope: epic 1) of 2026-12-10, member dev02. Epic 1 is the
upper-abdomen anatomy segmentation epic (liver, kidney, stomach, gallbladder; mission
[DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md)).

## Question

The user asked (2026-12-10) for a plan to train the epic 1 model again with some public sets that
publish outlines (such as AUL, the public liver set with liver and mass outlines), and their
datasources in project dataset 261023, kept out of training as test split. The aim is a benchmark
that does not rest on our own labels alone: where a public outline and our labeler's outline exist
for the same image, say how the model's output agrees with each of them.

Today this is not possible. [DEC-190](../decisions/DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md)
(epic 1 value case, six value claims with reference lines) rules AUL out as a test set, because all
of its images were in the training data of the six recipes of
[EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md) (six epic 1 recipes at seed 0).

## Facts

Collected by one read-only analysis agent on 2026-12-10 from the epic 1 sample file v3, the image
table, the label tables and the data catalog (epic 8 index of data assets) of dataset 261023, and
from the public set records under `docs/datasets/public/`. Counts only.

**F1. Only AUL qualifies.** Six public sets have exact image copies in dataset 261023 (Table 1).
Only AUL publishes organ outlines, and only of the liver. The other five publish image classes or
nothing.

| Public set | Publishes | Images matched in 261023 | Datasources and datasource groups | Samples that would leave train / val | Share of train |
|---|---|---|---|---|---|
| AUL | liver, mass and outline polygons | 735 of 735 | 1 datasource, 1 group; the datasource holds only these images | 567 / 101 | 3.8% |
| BEHSOF | class folders | 1,559 of 1,669 | 1 datasource, 1 group | 1,185 / 236 | 8.0% |
| Kaggle fibrosis set F0 to F4 | class folders | 1,063 of 1,536 | 4 datasources, 4 groups, two of them only partly copies | 600 / 151 | 4.0% |
| Kaggle normal, mild, severe set | class folders | 425 of 564 | 5 datasources (the one of AUL and the 4 above) | 1,167 / 252 | 7.9% |
| NAFLD Bangladesh | class folders, clinical sheet | 87 of 87 | inside the datasource of AUL | as AUL | as AUL |
| Byra fatty liver | class per patient | not in the catalog | not computed | not computed | not computed |

*Table 1. Public sets with exact image copies in project dataset 261023: what each publishes and
what moving its datasource groups to the test split would cost. Epic 1 sample file v3: train
14,836 samples, val 3,007, test 2,168. Source: catalog pixel-hash match, 2026-12-10.*

**F2. The AUL group is clean to move.** It is one datasource and one datasource group, with no
image from elsewhere. Its 668 samples carry these organ states (positive / negative): liver
668 / 0, kidney 53 / 0, stomach 157 / 0, gallbladder 79 / 0. So moving it adds no organ-negative
sample to test and takes none from train.

**F3. Both outlines exist for the liver only.** Our labeler outlined the liver on 729 of the 735
images, the kidney on 80, the stomach on 174 and the gallbladder on 111. AUL's annotators outlined
the liver on 732. Both liver outlines exist on 726 images; our labeler against AUL's annotators
gives a mean liver Dice of 0.904 there (human lines record of [TASK-460](../../backlog/tasks/task-460%20-%20Epic-1-human-reference-lines-for-organ-outlines-the-labelers-repeat-Dice-as-a-kept-record-and-the-labelers-liver-outlines-against-the-public-outlines-of-AUL-on-the-shared-images-DEC-190.md),
[anatomy_e1_human_lines.md](../datasets/261023/anatomy_e1_human_lines.md)).

**F4. Near-duplicates.** 55 images of the AUL group have near-duplicate links (dHash Hamming
distance at most 4) to samples of other groups; 11 of them link to train or val images, the rest to
the present test groups. Near links are unspecific on liver images (epic 6 public image match
record). Exact copies of AUL-group images in other groups were not counted yet.

**F5. Split limits.** With the AUL group the test split has 2,836 of 20,011 samples (14.2%), above
the 13% upper limit of the split specification ([DEC-071](../decisions/DEC-071-epic1-splitting-parameterised-split-method.md),
epic 1 splitting; values in [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md)).
The val split is drawn by image inside the train groups, so today val holds 101 AUL samples from
the same datasource as 567 train samples.

**F6. Public outline sets with no copy in 261023 need no retraining.** URI-CAD (kidney outlines,
1,985 images) is the sealed test set of epic 10 ([DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md),
epic 10 mission, rule 6). Open Kidney (514 kidneys, two sonographers) waits for the user's
registration. No public set in the records publishes gallbladder or stomach outlines.

**F7. Cost of a run.** EXP-005 measured, on one RunPod A100: R4 (DINOv3 ConvNeXt-B encoder, MLP
decoder; primary) 1.65 hours, about $3.6; R1 (TransUNet, the baseline) 1.68 hours, about $3.7; pod
setup not included. The recipe file names the sample file and its SHA-256, so a new sample file
needs new recipe codenames.

**F8. How a sample file v4 can be made.** The split specification has no key that forces a group
into test. A new draw would choose other test groups and break the comparison with EXP-005. Copying
v3 and moving only the AUL group's samples to test keeps the 11 present test groups and every other
sample where it is.

## Options

| Option | What it gives | Cost | Weak point |
|---|---|---|---|
| A. Move the AUL group to test in a sample file v4 made from v3; retrain R4 and R1 | The model against two independent human outlines on about 726 liver images it never trained on; the 11 present test groups stay comparable | One new table, about $7.5 of RunPod time plus pod setup, one day of agent work | Liver only; one datasource; the retrained model is a new model |
| B. Draw a new split with the AUL group forced into test | As A | As A, plus a change to the split method | Other test groups change; no comparison with EXP-005 |
| C. No retraining: score the present model on the 101 AUL val samples | A first number today ([TASK-470](../../backlog/tasks/task-470%20-%20Epic-1-AUL-images-of-the-val-split-liver-the-model-against-our-labeler-and-against-AULs-annotators-beside-our-labeler-against-AULs-annotators.md), AUL val images three-way comparison, running) | None | The val images share a datasource, and maybe patients, with 567 train images, and the checkpoint was selected on val: an upper bound, not a test |
| D. Also hold out the public sets without outlines (BEHSOF and others) | Images a reader can download, but only our own outline on them | 8% to 20% of train | No second human outline, so no gain for this question |

*Table 2. Options for a benchmark on public images with public outlines. Costs from EXP-005 (six
recipes at seed 0).*

## Recommendation

Option A, with option C as the number for the report until the retraining is done. Proposed as
[DEC-193](../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md)
(epic 1 public hold-out).
