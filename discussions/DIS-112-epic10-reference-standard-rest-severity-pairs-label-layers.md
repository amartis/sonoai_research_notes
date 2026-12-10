---
id: DIS-112
title: Epic 10 - the rest of the reference standard and reader ambiguity topic - label layers, ordered severity, several findings on one crop, pairs B-mode cannot separate, an uncertain output
status: open
created: 2026-12-10
outcomes: [DEC-197]
related: [DIS-108, DIS-097, DEC-170, DEC-192, DEC-195, DEC-196, DEC-173]
---
# DIS-112: Epic 10 - the rest of the reference standard and reader ambiguity topic

## Question

[TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md) (decide reference standard and reader ambiguity of epic 10, kidney disease ultrasound
diagnosis) lists seven questions. Four are settled:

- what the label `nephritis` is used as, and what the five labels are called in reports:
  [DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md)
  (reported meaning of the five kidney finding labels, accepted 2026-12-10);
- contested crops and absent answers:
  [DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (absent and
  contested answers and the relabeling list, accepted 2026-12-10);
- skipped tasks:
  [DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a
  skipped task leaves out that finding only, accepted 2026-12-10).

This record takes the rest, on the user's "ok" of 2026-12-10 to have it drafted:

1. What is each label layer worth, and how is that shown in a result?
2. Ordered severity: can hydronephrosis be more than present or absent?
3. Several findings on one crop: how are they trained and reported?
4. Pairs that B-mode cannot separate: does a target need a set of candidate names?
5. Does the model get an "uncertain" output?

How the findings of URI-CAD (the sealed external test set) map to the five labels stays with the
benchmark topic ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md), decide epic 10 benchmark), because its finding codes must be checked first.

## Facts

All numbers are from records already written; nothing was counted for this record.

| No. | Fact | Where it comes from |
|---|---|---|
| F1 | No table of 261023 holds a grade, a side, a view, a patient key or an examination key. | Fact F1 of [DIS-097](DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md) (the epic 10 mission discussion) |
| F2 | The labeler outlined only the dilated area for hydronephrosis, calyces and a slightly open renal pelvis included, with no severity in mind. | Answer 4 in [DIS-108](DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's answers on the five kidney finding labels) |
| F3 | Hydronephrosis area ratio (area of the hydronephrosis outline over the area of the kidney outline): median 0.154, 5th to 95th percentile 0.046 to 0.461, n = 1,268 pairs. | Table 4 of the [outline geometry record](../datasets/261023/kidney_e10_outline_geometry.md) |
| F4 | 52.2% (95% confidence interval 48.0 to 57.0%) of the variance of that ratio (log scale) lies between the 10 datasource groups with at least 10 pairs (n = 1,235 pairs); the group medians run from 0.058 to 0.405. | Same record |
| F5 | Published readers agree weakly on hydronephrosis grades: Fleiss kappa 0.344 for the Society for Fetal Urology grade between 7 readers on 243 studies; the middle grades are the weakest in three studies. | Table 3 of the [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md), section C.1 |
| F6 | A published index of the same kind as the area ratio orders the grades with large steps only between the severe ones (mean 89.3, 83.9, 73.0, 54.6 for grades I to IV; 1,207 kidneys). | Same study, section B.3 |
| F7 | 1,112 of 3,606 finding crops (31%) carry two or more findings. Largest pairs: hydronephrosis with `nephritis` 741, hydronephrosis with stone 480, `nephritis` with stone 430, cyst with stone 145. | Same study, Table 7; the [kidney count record](../datasets/261023/kidney_e10_counts.md) |
| F8 | Of the 299 cyst positives that are complete for all findings, 179 (60%) also carry a stone, hydronephrosis or a renal mass. | DIS-108, Table 6 |
| F9 | Pairs that the literature says B-mode does not reliably separate: mild hydronephrosis and a cyst beside the renal pelvis; a fat-poor angiomyolipoma and a small carcinoma; a stone and another bright focus; the diseases behind a diffuse parenchymal change. | Clinical study, Table 6 (section C.2) |
| F10 | The labeler put cysts with solid parts and angiomyolipoma under `renal_carcinoma`, outlined bright foci with no shadow as stone, and found no cyst beside the renal pelvis. | Answers 5 to 7 in DIS-108 |
| F11 | Epic 9 (breast ultrasound diagnosis) gives no "uncertain" output and reads its score in three zones in reports; it tags every result line with the type of its reference. | Rules 4 and 9 of [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard and reader ambiguity) |

Table 1. Facts used in this record.

## Options considered

### 1. Label layers

Rule 3 of [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (the
epic 10 mission) keeps three layers apart: the labelers' reading on 261023, the findings a public set
states, and grades (none). What is missing is how a reader of a result sees which layer a number
rests on. Option taken from epic 9 (F11): a reference type tag on every result line. No other option
was found worth writing down; without a tag, an AUC against a labeler's reading and an AUC against two
nephrologists in consensus look the same.

### 2. Ordered severity of hydronephrosis

| Option | For | Against |
|---|---|---|
| A. Present or absent only; the area ratio is measured and used to cut the result (small against large dilation inside a datasource group) | Needs no new label. Shows whether the model misses the slight dilations that the labeler included (F2). Avoids F4, because the cut is made inside each datasource group. | No severity output for the user of the model. |
| B. Train an ordered target from the area ratio (for example three bands over all crops) | A severity output without new labels. | F4: bands set over all crops would mostly sort by datasource group, so the model could learn the group. Nobody has checked the ratio against a grade (F1). |
| C. A grade by the labeler on a sample of a few hundred crops, then test the ratio against it | The only way to test the ratio as a severity (rule 10 of DEC-170). | A labeler is not a human reader, and even human readers agree weakly on the middle grades (F5). Cost in labeler time is not known. |

Table 2. Options for the severity of hydronephrosis.

### 3. Several findings on one crop

Rule 2 of DEC-170 already gives one score per finding, so a crop can be positive for several. Open
was only the reporting. F7 and F8 show the risk: a score for one finding can ride on another finding
that usually comes with it. DEC-195 answers this for `nephritis` alone (its score is also reported on
crops without hydronephrosis and without a renal mass). Option: the same cut for every finding.

### 4. Pairs B-mode cannot separate

| Pair (F9) | What the labels of 261023 already do (F10, DEC-195) | Candidate-set target needed? |
|---|---|---|
| Cyst with solid parts, angiomyolipoma, carcinoma | All three are one label, reported as "renal mass": the parent class. | No. |
| Stone, other bright focus | One label, reported as "a bright focus read as a stone". | No. |
| The diseases behind a diffuse parenchymal change | One label, reported as "diffuse parenchymal change". | No. |
| Mild hydronephrosis, cyst beside the renal pelvis | Two labels. The labeler found no such cyst; 31 crops carry both labels. | Not from the labels: no crop is marked "one or the other". A check of how often one score fires on the other finding is possible. |

Table 3. The pairs of F9 against the labels. In three of four the label already is the parent class.

### 5. An "uncertain" output

Epic 9 decided against it (F11): an abstain output needs its own target and bar, and a middle zone of
the score read in reports gives the same information. No kidney source for abstention was found
(clinical study, Table 7).

## Conclusion

Open. The proposals are written as
[DEC-197](../decisions/DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md) (label
layers, no severity grade and no candidate sets in stage 1; proposed), for the user to accept or
change: a reference type tag on every result line; hydronephrosis stays present or absent, with the
area ratio as a cut of the result inside datasource groups (option A), and a grade by the labeler
left as the user's later choice (option C); every finding's score also reported where it is the only
finding; no candidate-set target and a table of cross-finding alarms instead; no "uncertain" output.

## Open questions

- Whether the labeler grades a sample of hydronephrosis crops (option C; follow-up question 4 of
  DIS-108), and at what cost.
- The mapping of the URI-CAD findings to the five labels: with TASK-428.
- How the three zones of a score are set, if the metrics topic ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md), decide metrics) wants them.
