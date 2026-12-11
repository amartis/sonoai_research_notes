---
id: DEC-200
title: Epic 10 model task definition and disease scope - five scores from image-level heads, four outline channels, the kidney outline as a training target, no new type in stage 2 yet
status: accepted
area: [training, labeling]
created: 2026-12-10
from: [DIS-114]
related: [DEC-170, DEC-195, DEC-196, DEC-197, DEC-194, DEC-201, DEC-171, DEC-149, DEC-112]
superseded_by:
---
# DEC-200: Epic 10 - task definition: image-level heads, outline channels, the kidney outline as a target

**Status: accepted** by the user on 2026-12-11 ("ok", as written). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-10
for [TASK-423](../../backlog/tasks/task-423%20-%20Decide-epic-10-model-task-definition-and-disease-scope-one-score-per-finding-outlines-for-a-tiny-and-a-diffuse-finding-the-kidney-outline-the-area-ratio-which-types-stage-2-adds-DEC-170.md)
(decide the model task definition and disease scope of epic 10, kidney disease ultrasound diagnosis).
The discussion is [DIS-114](../discussions/DIS-114-epic10-task-definition-and-dataset-preparation-topics.md)
(epic 10 task definition and dataset preparation topics); its Table 1 holds the facts cited here as
T1 to T9. Lines marked "Assumption" go beyond the records.

## Context

The mission ([DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission,
accepted 2026-12-04) fixes the outputs: per image, five finding scores that can be positive together,
a derived "any finding" score and finding outlines (rules 2 and 8), from the image alone (rule 7).
[DEC-195](DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (reported meaning of
the five labels) gives `nephritis` a score and no outline;
[DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped task leaves
out that finding only) makes a crop unknown for one finding;
[DEC-197](DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md) (label layers, no
severity grade) keeps hydronephrosis present or absent. Left for this topic was how the
outputs are produced. The other disease epics read the image score from the pixel output, and that
score failed on specificity in epic 3 (spot liver diseases) and on the test split of epic 7
(gallbladder diseases) (facts T6 and T7 of DIS-114).

## Decision

1. **Five image scores from image-level heads.** The model has one head per finding (stone,
   `nephritis`, hydronephrosis, cyst, renal mass), each a sigmoid score for the whole image, trained
   on the positive and the closed negative answers. This is the score that every bar and every
   result of epic 10 reads.
2. **The score read from pixels is computed beside it, from the same model**: the mean of the 50
   highest probabilities of a finding's outline channel (rule 1 of
   [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics) and
   the pooled score of [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics). Both are reported next
   to the head's score in every result table. Which score counts is fixed here, before any run: the
   head's. The comparison is information for epics 3, 7 and 9 (breast ultrasound diagnosis), which
   have no such head (fact T8).
3. **An unknown finding is masked, never filled in.** On a crop where a finding is unknown (DEC-196),
   that finding's head and outline channel give no loss, and the crop is not scored for that finding.
   Epic 7 shows the cost of the opposite: on negatives with an unknown state its model predicted
   tumor on 87.7% of 1,817 crops (fact T7).
4. **"Any finding" is derived, not trained**: the highest of the four head scores of stone,
   hydronephrosis, cyst and renal mass. A second derived score adds `nephritis`. Assumption: the
   maximum is this session's choice; the metrics topic
   ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md),
   decide metrics) may replace the formula.
5. **Four outline channels, one sigmoid each**: stone, hydronephrosis, cyst, renal mass. Outlines may
   overlap; there is no softmax over the findings and no allowed-class set, because 31% of the
   finding crops carry two or more findings (fact T1). On a closed negative the channel's target is
   empty. `nephritis` has no outline channel (rule 3 of DEC-195).
6. **The kidney outline is a fifth outline channel, a training target only.** Its target is the
   labelers' kidney outline of 261023 (the outer polygon where two are nested); where a crop has
   none, the channel is masked. It is never an input (rule 7 of DEC-170), and no kidney model of
   epic 1 (upper-abdomen anatomy) is used in stage 1. The outlines of Open Kidney (the sealed public
   kidney outline set) are never a target
   ([DEC-194](DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), Open Kidney is a sealed
   test set).
7. **The stone is a small finding, not a tiny one.** Its outline has a median longest side of
   101.5 px in the crop and none is under 10 px (n = 1,902; fact T2); the "0.4% of the crop" of the
   mission discussion is the same size against another base. The training model topic
   ([TASK-426](../../backlog/tasks/task-426%20-%20Decide-epic-10-training-model-choice-backbone-and-decoder-one-head-per-finding-the-pretrained-start-DEC-170.md),
   decide the training model) states, for the input size it picks, how many pixels the median and
   the smallest stone span, and may add a crop to the kidney as a comparison run if that is too few.
8. **The area ratio is measured, not output.** It is computed from the model's hydronephrosis and
   kidney outline channels and compared with the labelers' area ratio inside datasource groups. It is
   not called a grade and not cut into bands (rule 3 of DEC-197, label layers and no severity grade,
   accepted the same day).
9. **One model with all heads and channels is the starting form.** Assumption: epic 7's joint model
   was not kept after one seed (fact T7), so the training model topic (TASK-426) decides whether
   single-finding models for stone and hydronephrosis are trained as a comparison.
10. **Disease scope.** Stage 1 is the five findings and "any finding". Stage 2 opens no new type
    now. The three renal mass types (angiomyolipoma, cyst with solid parts, solid mass) stay inside
    `renal_carcinoma`: URI-CAD (the sealed external test set) holds 33, 79 and 11 images of them,
    under the user's threshold of 100 positive images for a bar (2026-12-10), and 143 carcinoma
    crops are too few to train three types. New labels on crops of 261023 stay the user's choice
    (rule 10 of DEC-170); if the user wants them, DIS-114 argues for a hydronephrosis grade on a
    sample before any renal mass type. The three URI-CAD findings with no label in 261023 (pyramid,
    cortex thinning, cortex eschar) are no output.

## Consequences

- The training code needs an image-level head and a loss that is masked per finding and per channel.
  Neither exists yet (Assumption, from open question 4 of the record
  [kidney counts after DEC-196](../datasets/261023/kidney_e10_counts_after_dec196.md)); a `method`
  task follows when this decision is accepted.
- The metrics topic (TASK-425) reads the head's score for the bar and carries the comparison of
  rule 2 in its report layout.
- The model has ten outputs per image: five scores, four finding outlines and the kidney outline.
- TASK-423 goes to Review when the user accepts this decision.

## Options not taken

- **The image score read from pixels as the main score** (epics 3 and 7): specificity of 0.44 to 0.67
  against a bar of 0.90 in epic 3 (fact T6). It is kept as a reported comparison.
- **One softmax with allowed-class sets**: kidney findings occur together and may overlap.
- **The kidney outline from an epic 1 model as a first step**: rule 7 of DEC-170 would need one kidney
  model per fold. It would win if the stone proves too small at the model's input size.
- **A head trained for "any finding"**: a derived score cannot disagree with the five scores.
- **Renal mass types or a hydronephrosis grade in stage 1**: no label exists.
