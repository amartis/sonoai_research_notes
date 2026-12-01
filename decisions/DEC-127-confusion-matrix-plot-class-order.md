---
id: DEC-127
title: Confusion matrix plots order classes like x-y axes, PR from the bottom up and GT from left to right; new plots only
status: accepted
area: [training]
created: 2026-11-30
from: [DIS-072]
related: [DEC-126]
superseded_by:
---
# DEC-127: Class order in confusion matrix plots

## Context

[DEC-126](DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (confusion matrix
layout) rule 2: a plot has prediction (PR) on the vertical axis and ground truth (GT) on the
horizontal axis. It does not give the direction of the classes. This record adds to DEC-126 and
replaces none of its rules.

## Decision

Accepted by the user on 2026-11-30.

1. In a confusion matrix plot, classes are ordered like ordinary x-y axes: **PR classes go from
   the bottom up** and **GT classes from left to right**, in the same class order. The first class
   is at the bottom left, and the diagonal runs from bottom left to top right.
2. **New plots only.** Past plots are not redrawn or fixed.

## Consequences

- Rows GT and columns PR everywhere outside plots (DEC-126 rule 1) is unchanged.
- With `imshow` on the transposed matrix, this means `origin="lower"`.
- The change of `matrix_figure` that DEC-126 asks for is on hold: the user set [TASK-314](../../backlog/tasks/task-314%20-%20Confusion-matrix-plots-show-rows-prediction-and-columns-ground-truth-transpose-the-TensorBoard-matrix-figure-DEC-126.md) (transpose
  the TensorBoard matrix figure) to Parked. Until it is done, figures drawn by that function,
  also in later runs, have GT on the vertical axis, from the top down.
- Reversal: low; only drawing code changes.
