---
id: DIS-072
title: Class order in confusion matrix plots
status: concluded
created: 2026-11-30
outcomes: [DEC-127]
related: [DIS-048, DEC-126]
---
# DIS-072: Class order in confusion matrix plots

## Question

[DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (confusion matrix layout) puts prediction (PR) on the vertical axis and ground truth (GT)
on the horizontal axis of a plot, but does not say in which direction the classes run.

## Options considered

- **As x-y axes**: PR classes from the bottom up, GT classes from left to right; the diagonal runs
  from bottom left to top right.
- **As a printed matrix** (the default of `imshow`): PR classes from the top down.

## Conclusion

The user chose the x-y order on 2026-11-30 ([DEC-127](../decisions/DEC-127-confusion-matrix-plot-class-order.md)), for new plots only: past plots are not
fixed. [TASK-314](../../backlog/tasks/task-314%20-%20Confusion-matrix-plots-show-rows-prediction-and-columns-ground-truth-transpose-the-TensorBoard-matrix-figure-DEC-126.md) (transpose the TensorBoard matrix figure) is set to Parked.

## Open questions

- `matrix_figure` (TensorBoard figures) draws GT on the vertical axis today. While TASK-314 is
  Parked, the figures that later runs draw with it keep that layout.
