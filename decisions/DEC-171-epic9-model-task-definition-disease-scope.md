---
id: DEC-171
title: Epic 9 model task definition and disease scope - one softmax with benign lesion, malignant lesion and abscess, allowed-class sets, a malignancy score pooled over the predicted lesion, a two-stage fallback
status: accepted
area: [training]
created: 2026-12-03
from: [DIS-098]
related: [DEC-168, DEC-172, DEC-173, DEC-066, DEC-110, DEC-112, DEC-149, DIS-094, DIS-096]
superseded_by:
---
# DEC-171: Epic 9 model task definition and disease scope

**Status: accepted** by the user, in two steps. On 2026-12-03: the form of the model (rules 1, 2
and 7) and, with one change, the training target per label state (rule 3: the samples where the
label layers disagree are unknown by the user's decision, [DEC-172](DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md),
epic 9 no questions to the labeler, rule 2). On 2026-12-04: rules 4, 5, 6 and 8, as written.
Drafted by a research assistant session (`/assist`, theory mode) on 2026-12-03
for [TASK-404](../../backlog/tasks/task-404%20-%20Decide-epic-9-model-task-definition-and-disease-scope-outline-and-malignancy-score-in-one-model-or-two-stages-abscess-and-normal-as-side-classes-lesion-types-beyond-benign-and-malignant-DEC-168.md)
(decide: epic 9 model task definition and disease scope).
Lines marked "Assumption" are the session's.

## Context

[DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast ultrasound
diagnosis) asks for a lesion outline and one malignancy score per image (its rule 7), keeps three
label layers apart (its rule 2: the labels of dataset version 261023, the source class, the BI-RADS
category) and opens the disease scope in stages (its rule 9). Options, facts and counts are in
[DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md)
(epic 9 proposals: questions for the labelers, task definition, research questions). The facts that
shape this decision:

- Of the 2,958 breast samples of 261023, 1,134 have a tumor outline and a source class benign or
  malignant, 1,365 a tumor outline and no source class, 147 are normal by the labelers with no
  contradicting source class, 140 have an abscess outline, and 172 are disagreements of two layers,
  skipped tasks or contradicting answers (Table 2 of DIS-098).
- Every public breast set with a class also has lesion masks.
- The code holds the per-pixel softmax with allowed-class sets of epics 3 and 7 and no
  classification head and no crop classifier (fact G6 of DIS-098).
- A score made from the 50 highest pixels failed on specificity in the epic 3 runs
  ([DIS-094](../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md),
  what the four epic 3 runs show).

## Decision

1. **Form: one model, one softmax.** One per-pixel softmax over background, benign lesion,
   malignant lesion and abscess, trained with allowed-class sets and the label-set losses, as epics
   3 and 7 do ([DEC-066](DEC-066-epic1-model-task-label-set-softmax.md), epic 1 task definition,
   rule 4; [DEC-149](DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md),
   epic 7 task form, rule 1). No image-level head and no second model in stage 1.
2. **Three outputs per image.** (a) The lesion outline: the pixels whose most probable class is
   not background. (b) The malignancy score: pooled over the predicted lesion, as the share of
   malignant probability among benign and malignant probability; not the mean of the 50 highest
   pixels of [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3
   metrics, rule 1). The exact formula, and the score of an image with no predicted lesion, are set
   by the metrics topic. (c) A lesion-present score, reported with no bar.
3. **Training target per label state** (counts for 261023 in Table 2 of DIS-098, the epic 9
   proposals record).
   - A tumor outline with a source class benign or malignant, and a lesion mask of a public set with
     a class: inside the outline the set is that class.
   - A tumor outline with no source class: inside the outline the set is {benign lesion, malignant
     lesion}; either class is right in training. The sample is scored for the outline and not for
     malignancy.
   - "No breast disease" with a source class normal or none, and a normal image of a public set:
     every pixel is background; benign lesion, malignant lesion and abscess are closed negatives.
   - An abscess outline: inside the outline the set is {abscess}. The source class of such a sample
     is not used.
   - Outside every outline of a sample with an outline: background, plus the classes that are
     unknown for the sample (DEC-066 rule 3, allowed-class sets).
   - Not trained and not scored, and counted apart in every report: the 142 samples where the source
     class and the labeler disagree and the 2 samples with a tumor outline and "no breast disease".
     They are unknown for both outputs by rule 2 of DEC-172 (epic 9 no questions to the labeler: a
     disagreement is unknown); a later use needs a new DEC.
   - Not trained and not scored until the reference standard and reader ambiguity topic decides by
     its own DEC: the 28 skipped tasks (rule 3 of DEC-172). (Added 2026-12-04: decided by rule 6 of
     [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md), epic 9 reference standard and reader ambiguity: unknown for both outputs.)
4. **The malignancy score is tested on lesions only.** Its test set is the images with a source
   class benign or malignant. Normal images are not negatives of the malignancy score; they test the
   lesion-present score.
5. **Abscess is its own class, with no bar.** It is trained and reported as rule 7 of DEC-168 (the
   epic 9 mission: output and provisional bar) says, always with the count of abscess test positives
   and the warning that 108 of the 140 abscess samples lie in the one datasource group whose images
   are all 128 by 128 pixels.
6. **The scored unit is the image.** One malignancy score per image. In an image with several
   outlines every outline takes the image's class; such images are counted and reported apart.
7. **Fallback, fixed before any run.** If the outline of this form meets the level the metrics topic
   sets and the malignancy score misses the bar on the held-out datasource groups, the next step is a
   second stage: a separate classifier on the lesion crop cut by the outlines of this model. The
   form of rule 1 is not changed in that case, and a model with an added classification head is not
   built. The second stage needs its own DEC.
8. **Disease scope stays at stage 1.** No lesion type (cyst, fibroadenoma, carcinoma types) and no
   BI-RADS category is an output. A later stage is opened by a new DEC when stage 1 has a result on
   held-out datasource groups and a count shows a lesion type with at least 100 lesions in each of at
   least two datasource groups (Assumption: the two numbers are the session's). A BI-RADS category as
   a side target is a question of the reference standard and reader ambiguity topic.

## Consequences

- New method code, small: a target for an outline whose class is unknown (the target builder draws
  outlines only for positive classes today), and the pooled malignancy score. No new trainer.
- The source class of 261023 samples must exist as a table before training (rule 3 of DEC-168, the
  epic 9 mission: a new table in `derived/`, after the user's ok on its table list). That table is a
  task of the dataset preparation topic.
- The starting recommendation of [DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md) (the epic 9 mission discussion, Table 4) for the training
  model, "the same model with an added image-level head", is dropped; the backbone and decoder stay
  the question of the training model topic.
- Open for the metrics topic: the formula of the pooled score, the level of the outline in rule 7,
  and whether the malignancy AUC is also reported without cysts where the lesion type is known.
- Follow-on board tasks: the method task for the task kind with the open-class outline target, and
  the count of lesion types per datasource inside the public set BUS-CoT (rule 8), created with the
  acceptance. The task for the pooled malignancy score is created by the metrics topic, which sets
  its formula.
