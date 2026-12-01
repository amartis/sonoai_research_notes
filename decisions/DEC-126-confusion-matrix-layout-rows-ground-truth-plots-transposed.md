---
id: DEC-126
title: Confusion matrices have rows ground truth and columns prediction everywhere; only plots show rows prediction and columns ground truth
status: accepted
area: [training]
created: 2026-11-30
from: [DIS-048]
related: [DEC-006, DEC-013, DEC-045, DEC-100, DEC-110, DEC-112, DEC-124]
superseded_by:
---
# DEC-126: Confusion matrix layout, rows ground truth, plots transposed

## Context

[DEC-124](DEC-124-confusion-matrix-layout-and-six-kinds.md) (layout and six kinds) showed matrices
with rows prediction (PR) and columns ground truth (GT) in records, docs, reports and figures,
while code and stored records kept rows GT. On 2026-11-30 the user changed this: one layout
everywhere, rows GT and columns PR, and the other one only in plots. This record replaces DEC-124;
rules 3 to 5 below restate its other rules unchanged.

## Decision

Accepted by the user on 2026-11-30.

1. **Rows GT, columns PR** for every confusion matrix: math, code, stored arrays and per-sample
   records, records, docs, report data, and tables written as text or markdown.
2. **Plots only: rows PR, columns GT.** A plot is a drawn figure of a matrix, such as a heatmap or
   a TensorBoard figure: PR on the vertical axis, GT on the horizontal axis, both axes labelled.
   A plot transposes at drawing time; a normalisation over each GT class stays over each GT class.
3. **Six kinds.** What a pixel adds to PR column d: **pixel-count** (1 when d is the argmax) or
   **probability-sum** (its softmax probability of d). Which pixels GT row c takes: **sole-class**
   (label set is c alone), **shared-class** (c and at least one other class) or **member-class**
   (c is in the label set). Formulas:
   [DIS-048](../discussions/DIS-048-epic1-confusion-matrix-for-label-set-targets.md) (confusion
   matrices for Epic 1 and epic 3), section "Update 2026-11-30".
4. **Argmax, not a 0.5 threshold,** decides the pixel-count prediction.
5. **Epic 3 label set** is the target set after the stone rule
   ([DEC-110](DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) rule 3: a
   stone-mass overlap is the stone alone).

## Consequences

- Stored records, `ConfusionMatrix` and the soft confusion matrix of
  [DEC-013](DEC-013-shared-score-formulas-losses.md) (losses reuse the score formulas) already have
  rows GT: no change to them.
- The TensorBoard matrix figure (`matrix_figure`) draws rows GT today and must be changed.
- The class-by-class confusion matrix that
  [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics)
  rule 8 asks the report for follows rule 1.
- Reversal: low; a matrix is transposed when it is shown.
