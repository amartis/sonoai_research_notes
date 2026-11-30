---
id: DEC-124
title: Confusion matrices are shown with rows prediction and columns ground truth, in six kinds (pixel-count or probability-sum, by sole-class, shared-class or member-class columns)
status: superseded
area: [training]
created: 2026-11-30
from: [DIS-048]
related: [DEC-006, DEC-013, DEC-045, DEC-100, DEC-110, DEC-112]
superseded_by: DEC-126
---
# DEC-124: Confusion matrix layout and six kinds

Superseded by [DEC-126](DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (rows GT everywhere, rows PR only in plots).

## Context

Some pixels have no single true class: their **label set** (the classes the labels allow there)
holds several classes. [DIS-048](../discussions/DIS-048-epic1-confusion-matrix-for-label-set-targets.md)
(confusion matrices for Epic 1 and epic 3), section "Update 2026-11-30", has the definitions, a
worked example and the reasoning. The user set the layout and the two axes on 2026-11-30.

## Decision

Accepted by the user on 2026-11-30, the names included.

1. **Layout.** Every confusion matrix in new records, docs, reports and figures has rows =
   prediction (PR) and columns = ground truth (GT). This is for Epic 1 and epic 3 and for new
   work.
2. **Six kinds.** What a pixel adds to PR row d: **pixel-count** (1 when d is the argmax) or
   **probability-sum** (its softmax probability of d). Which pixels GT column c takes:
   **sole-class** (label set is c alone), **shared-class** (c and at least one other class) or
   **member-class** (c is in the label set). The formulas are those of DIS-048, section
   "Definitions".
3. **Argmax, not a 0.5 threshold,** decides the pixel-count prediction.
4. **Stored layout unchanged.** Code and per-sample records keep their layout (row = truth or
   label set, column = predicted), including the soft confusion matrix of
   [DEC-013](DEC-013-shared-score-formulas-losses.md) (losses reuse the score formulas) and past
   runs. The layout of rule 1 is applied when a matrix is built for a person.
5. **Epic 3 label set** is the target set after the stone rule
   ([DEC-110](DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) rule 3: a
   stone-mass overlap is the stone alone).

## Consequences

- The class-by-class confusion matrix that
  [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics) rule
  8 asks the report for can follow these definitions. The report code does not build it yet.
- Which views a report shows is not fixed here; DIS-048 Table 6 suggests an order.
- Reversal: low. The matrices are computed from stored per-label-set tables.
