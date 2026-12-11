---
id: DEC-197
title: Epic 10 - a reference type tag on every result, hydronephrosis without a severity grade, every finding also scored alone, no candidate sets and no uncertain output in stage 1
status: accepted
area: [labeling, training]
created: 2026-12-10
from: [DIS-112]
related: [DEC-170, DEC-192, DEC-195, DEC-196, DEC-173]
superseded_by:
---
# DEC-197: Epic 10 - label layers, no severity grade and no candidate sets in stage 1

**Status: accepted** by the user on 2026-12-11 ("ok", as written). Drafted on the user's "ok" of 2026-12-10 to have the rest of the reference
standard and reader ambiguity topic of epic 10 (kidney disease ultrasound diagnosis; [TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md), decide
reference standard and reader ambiguity) written as a proposed decision. The discussion is
[DIS-112](../discussions/DIS-112-epic10-reference-standard-rest-severity-pairs-label-layers.md) (the
rest of the reference standard topic). Lines marked "Assumption" go beyond what was asked.

## Context

Three decisions of 2026-12-10 settled the labels themselves:
[DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (absent and contested
answers), [DEC-195](DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (reported
meaning of the five kidney finding labels) and
[DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped task leaves
out that finding only). Left were five questions of TASK-429: what each label layer is worth, ordered
severity, several findings on one crop, pairs that B-mode cannot separate, and an "uncertain" output.
The facts are in Table 1 of DIS-112. In short: 261023 has no grade; the finding-to-kidney area
ratio of hydronephrosis (area of the hydronephrosis outline over the area of the kidney outline; the
new name of the epic 10 term "area ratio", proposed in row T429-3 of
[docs/glossary/proposals.md](../../docs/glossary/proposals.md)) has 52.2% of its variance
between datasource groups; 31% of the finding crops carry two or more findings; and for three of the
four pairs that B-mode cannot separate, the label of 261023 already is the parent class.

## Decision

1. **Every result line carries a reference type tag**, as rule 4 of
   [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard) does
   for breast. The tags of Table 1 are used; a datasource with another reference gets a new tag, not
   the nearest one.

| Tag | What the reference is | Where |
|---|---|---|
| labeler reading | An outline or a clicked absent answer of this project's labeler, from the image alone, with no report | 261023 |
| readers in consensus | A finding agreed by two nephrologists | URI-CAD (the sealed external test set) |
| reference not stated | The set gives a class and does not say who set it | the public kidney stone set |

Table 1. Reference type tags of epic 10. None is a CT, biopsy or laboratory reference (rule 1 of
[DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission).

2. **No layer is rewritten from another**, as rule 3 of DEC-170 says. A model score is never a label
   (rule 5 of DEC-192).
3. **Hydronephrosis is present or absent in stage 1.** No grade is trained and none is output. The
   finding-to-kidney area ratio is a measured quantity: it is never called a grade and never cut into bands over all
   crops.
4. **The hydronephrosis result is also cut by the finding-to-kidney area ratio inside each
   datasource group**: sensitivity on the positives below and above the median ratio of their
   datasource group. This
   shows whether the slight dilations, which the labeler included, are found.
5. **A grade by the labeler on a sample is not part of this decision.** It is the user's later choice
   (rule 10 of DEC-170: the finding-to-kidney area ratio becomes an output only after a check
   against grades). If taken, the sample is drawn over the datasource groups and across the range
   of that ratio.
6. **Several findings: one score per finding, with no rule that excludes one finding when another is
   present** (rule 2 of DEC-170). Every finding's score is also reported on the crops where it is the
   only positive among the five findings, beside the result on all crops. Rule 4 of DEC-195 (the
   `nephritis` score apart from hydronephrosis and renal mass) is the same idea and stays.
7. **No candidate-set target in stage 1.** For three pairs the label already is the parent class
   (renal mass; a bright focus read as a stone; diffuse parenchymal change), as DEC-195 reports them.
   For mild hydronephrosis against a cyst beside the renal pelvis no crop is marked "one or the
   other", so nothing can be trained.
8. **A table of cross-finding alarms in every report**: for the crops positive for one finding only,
   how often each other finding's score is above its threshold. It shows the confusions of rule 7
   (above all cyst against hydronephrosis) without a new label.
9. **No "uncertain" output of the model in stage 1.** Assumption: whether reports read a score in
   three zones, as rule 9 of DEC-173 does for epic 9, is for the metrics topic ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md), decide
   metrics).
10. **The mapping of the URI-CAD findings to the five labels** is decided in the benchmark topic
    ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md), decide epic 10 benchmark), after its finding codes are checked.

## Consequences

- The metrics topic (TASK-425) takes rules 1, 4, 6 and 8 into its report layout; they add cuts of
  results and no new training target.
- The task definition topic ([TASK-423](../../backlog/tasks/task-423%20-%20Decide-epic-10-model-task-definition-and-disease-scope-one-score-per-finding-outlines-for-a-tiny-and-a-diffuse-finding-the-kidney-outline-the-area-ratio-which-types-stage-2-adds-DEC-170.md), decide model task definition and disease scope) keeps five
  outputs that can be positive together, and no severity output in stage 1.
- A user of the model gets no severity of hydronephrosis in stage 1. The route to one is a grade on a
  sample (rule 5).
- With this decision the questions of TASK-429 are answered, except the mapping of rule 10.

## Options not taken

- **An ordered target from bands of the finding-to-kidney area ratio over all crops**: 52.2% (95% confidence interval 48.0 to
  57.0%; 10 datasource groups, n = 1,235 pairs) of the variance of the ratio lies between datasource
  groups, so the bands would mostly sort by group.
- **Candidate-set targets**: the labels hold no crop marked with two candidate names.
- **An "uncertain" output**: it needs its own target and bar; a middle zone of the score in a report
  says the same.
