---
id: DEC-194
title: Epic 10 - Open Kidney is a sealed kidney outline test set and is not used for training; point 5 of DEC-174 changes
status: accepted
area: [datasets, training]
created: 2026-12-10
from: []
related: [DEC-174, DEC-170, DEC-190, DIS-100]
superseded_by:
---
# DEC-194: Epic 10 - Open Kidney is a sealed kidney outline test set and is not used for training

**Status: accepted** by the user on 2026-12-10 ("ok" to the session's recommendation: keep Open
Kidney sealed as a test set and drop it from the training data of epic 10, kidney disease ultrasound
diagnosis, for now; the session writes a short decision that changes point 5 of
[DEC-174](DEC-174-epic10-dhaka-download-open-kidney-registration.md), the Dhaka download and the Open
Kidney registration). The rules below are the session's wording; lines marked "Assumption" go beyond
what was asked.

## Context

Open Kidney (a public set from Vancouver: 514 B-mode kidney images of 514 patients, the kidney
capsule and three kidney compartments outlined by two sonographers, no disease label) was downloaded
on 2026-12-10; its dataset record is `docs/datasets/public/open-kidney.md` in the code repo.

Two accepted decisions gave it uses that exclude each other:

- point 5 of DEC-174: training outlines for stage 2 of epic 10 (rule 10 of
  [DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission: kidney
  compartments as outlines);
- rule 5 of [DEC-190](DEC-190-epic1-value-case-six-claims-reference-lines-three-stages.md) (the
  epic 1 value case; epic 1 is upper-abdomen anatomy): a candidate public test set for the kidney
  outline, never used in any training, selection, threshold or tuning step, with its two human
  readers as a reference line. That rule left the choice of candidates to the user.

A model trained on a set cannot be tested on it. The facts that weighed, all from the dataset record:

| Fact | Value |
|---|---|
| Distinct images, one per patient | 514 (in 534 files) |
| Capsule: Dice between the two sonographers | 0.928 (SD 0.070, n = 347 images, without the 121 images that carry the same polygon in both files) |
| Medulla: Dice between the two sonographers | 0.664 (SD 0.152, n = 284) |
| Cortex: Dice between the two sonographers | 0.561 (SD 0.151, n = 282) |
| Where a run with it may take place | machine01 only (point 4 of DEC-174, the strictest licence reading binds) |

Table 1. Open Kidney facts behind this decision (Dice overlap, 1 = same area; from the dataset
record of Open Kidney, its Tables 3 and 4).

It is the only public kidney set found with outlines by two human readers, so it is the only one
that gives a human line for the kidney outline. As training data it is small, and for the
compartments even the two sonographers agree weakly.

## Decision

1. **Sealed.** Open Kidney is never used for training, model selection, threshold choice or
   calibration in epic 10. This replaces the last sentence of point 5 of DEC-174 ("Its use is stage
   2 of DEC-170 ..., admitted one by one under rule 4 after the match of rule 5"). Points 3, 4 and 6
   of DEC-174 (the user registers, the strictest licence reading binds, privacy) hold unchanged.
2. **Its use is a test of the kidney outline**, with the two sonographers as the human line: each
   distinct image is scored once, and the 121 images with the same polygon in both sonographers'
   files are left out of the human line. For epic 1 this is rule 5 of DEC-190, and this decision
   answers, for Open Kidney, the choice that rule left to the user. When it is scored and with which
   models stays with DEC-190 and with [TASK-462](../../backlog/tasks/task-462%20-%20Epic-1-scores-on-the-sealed-public-test-sets-exact-image-match-first-then-R4-R1-R5-and-R6-scored-once-through-the-public-test-entry-point-experiment-record-DEC-190.md) (epic 1 scores on the sealed public test sets).
   Whether epic 10 reports a number of its own on it is for the benchmark topic of epic 10
   ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md), decide epic 10 benchmark).
3. **Stage 2 of epic 10 loses the kidney compartments.** "The kidney compartments of Open Kidney as
   outlines" leaves stage 2 of rule 10 of DEC-170. Kidney compartments are not a planned output of
   epic 10 until training outlines for them exist from another source. The other routes of stage 2
   (new labels on crops of 261023, scraped Roboflow Universe kidney datasources) are unchanged.
4. **Match first, as before.** Rule 5 of DEC-170 (every public image is matched by fingerprint
   before any split, run or benchmark) still applies: the match of [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md) (the epic 10 fingerprint
   match) must show that Open Kidney shares no image with 261023 or with a set admitted for
   training. A shared image is reported and left out of the score.
5. **A model that saw it is not scored on it.** Assumption: this also binds the pretrained start. The
   training model topic of epic 10 ([TASK-426](../../backlog/tasks/task-426%20-%20Decide-epic-10-training-model-choice-backbone-and-decoder-one-head-per-finding-the-pretrained-start-DEC-170.md), decide training model choice) checks the pretrained
   start against the list in the dataset record (UltraSam, USF-MAE and UniUSNet saw Open Kidney).
6. **How this can change.** A fixed split by patient into a training part and a test part can
   replace this decision through a new DEC, as long as the test part has not been trained on. It
   would win if kidney compartments become a wanted output. The reverse is not possible: once a model
   has trained on an image, that image is no test image for it.

## Consequences

- Open Kidney leaves the list of training candidates of rule 4 of DEC-170 (public sets admitted one
  by one). The candidates left are the Dhaka abdominal organ set, the public kidney stone set and
  the scraped kidney datasources.
- Every scoring run on it takes place on machine01 (point 4 of DEC-174).
- The line "Training or test, not both" of the dataset record and the stage 2 sentence of the epic 10
  status page are brought in line with this decision.
- Epic 10 gets no new diagnosis type from this set, as before: it has no disease label.

## Options not taken

- **Training outlines for stage 2** (point 5 of DEC-174 as it was): 514 images, weak agreement of the
  two sonographers on cortex and medulla, training on machine01 only, and no public kidney outline
  test with a human line left.
- **A fixed split by patient now**: keeps both uses, each on fewer images (one published
  split, that of the benchmark UltraBench 2, has 411 training and 103 test images). Not taken while no kidney compartment output is
  planned; rule 6 keeps it open.
