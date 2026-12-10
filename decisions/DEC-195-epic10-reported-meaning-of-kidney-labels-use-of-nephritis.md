---
id: DEC-195
title: Epic 10 - what the five kidney finding labels are called in reports, and how the label nephritis is used
status: accepted
area: [labeling, training]
created: 2026-12-10
from: [DIS-108]
related: [DEC-170, DEC-192, DEC-053]
superseded_by:
---
# DEC-195: Epic 10 - reported meaning of the five kidney finding labels, and the use of `nephritis`

**Status: accepted** by the user on 2026-12-10 ("ok", as written). Earlier that day the user had said
"ok" to having proposals A, B and E of [DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's answers on the five kidney finding labels)
written as a proposed decision. It is part of the reference standard and reader ambiguity topic of epic 10
(kidney disease ultrasound diagnosis; [TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md), decide reference standard and reader ambiguity).

## Context

The labeler lbld01 answered the nine questions of [TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md) (questions for the labelers of the five
kidney finding projects) on 2026-12-09 and 2026-12-10. The answers and the checks against the label
tables of dataset version 261023 are in DIS-108. What matters here:

- The labeler saw no report, no diagnosis word and no name of the image's origin. Every label is a
  reading of the image.
- `nephritis` was marked when any of four signs showed (brighter parenchyma, a lost border between
  cortex and medulla, swelling, a small kidney), and drawn as the whole kidney: its outline is 1.016
  times the kidney outline (median, n = 1,495 crops).
- `renal_carcinoma` holds every renal mass judged from the image: angiomyolipoma (a benign tumour)
  and cysts with solid parts included.
- Stone includes bright foci with no shadow. Hydronephrosis includes a slightly open renal pelvis,
  with no severity in mind. Polycystic kidneys are labeled as cyst.
- `nephritis` is 18.1 times more likely (odds ratio inside datasource groups; 95% confidence interval
  13.9 to 23.6; n = 9,760 kidney crops in 17 datasource groups) on a crop with hydronephrosis, and
  13.6 times (8.6 to 21.4) on a crop with `renal_carcinoma`. The labeler's answer does not explain
  this.

Rule 3 of [DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (the epic 10 mission)
kept the name `nephritis` unread "until the labelers have said what it meant".
[DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (absent and contested
answers and the relabeling list) already decided which answers count as no and which crops are left
out.

## Decision

1. **Reported meaning.** Every report, page and message writes the meaning of Table 1 at the first
   mention of a label. The label names in the tables do not change
   ([DEC-053](DEC-053-table-naming-and-preservation.md), a table once written is not changed).

| Label in the tables | Written in reports | Never written |
|---|---|---|
| `nephritis` | diffuse parenchymal change, as the labeler saw it | nephritis as a disease; chronic kidney disease |
| `renal_carcinoma` | renal mass (solid, or a cyst with solid parts; angiomyolipoma included) | carcinoma, cancer, malignant |
| `renal_calculus` | a bright focus read as a stone, with or without a shadow | a stone confirmed by CT |
| `hydronephrosis` | any dilation of the renal pelvis or calyces, a slight one included | a grade of hydronephrosis |
| `nephrocystosis` | cyst, polycystic kidneys included | simple cyst only |

Table 1. The reported meaning of the five kidney finding labels of 261023 (proposal A of DIS-108),
from the answers of one labeler.

2. **The condition of rule 3 of DEC-170 is met**, on one labeler's word: `nephritis` is an appearance
   of the whole kidney, not a disease, and is reported as in Table 1.
3. **`nephritis` stays a trained output** with one score per image and no bar. It gets no outline
   output and no outline score: its outline is the kidney outline (proposal B of DIS-108).
4. **The `nephritis` score is also reported apart from the findings it comes with**: on the kidney
   crops with no hydronephrosis and no renal mass (635 positives under the presence policy
   `loose_v1`; to be counted again under the rules of DEC-192). The four datasource groups in which
   every kidney crop carries `nephritis` are named in the results as groups with no score of their
   own (proposal E of DIS-108).
5. **When it is dropped.** If the score of rule 4 is near chance, dropping `nephritis` as an output is
   put to the user. What "near chance" is, the metrics topic of epic 10 says ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md), decide
   metrics).
6. **Terms.** "diffuse parenchymal change" and "renal mass" are terms of epic 10, in its terms file
   (rows T429-1 and T429-2 of the glossary proposals, filed on 2026-12-10).

## Limits

- One labeler's account of their own labeling. The tables read hold no annotator, so it is
  not known whether lbld01 labeled all kidney labeling projects or whether others did too.
- The odds ratios above are not explained. A `nephritis` score may partly follow hydronephrosis or a
  mass; rule 4 is the check.

## Not settled by this decision

- The mapping of the findings of URI-CAD (the sealed external test set) to the five labels (proposal
  F of DIS-108): the benchmark topic ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md), decide epic 10 benchmark).
- Whether crops whose only finding is `nephritis` count for "any finding": the metrics topic
  (TASK-425).
- Ordered severity (no grade exists) and the pairs of findings B-mode cannot separate: the rest of
  TASK-429.
- The four follow-up questions for the labeler (DIS-108, its section Open questions).

## Consequences

- No product or report claim says the model finds nephritis or carcinoma. It can say: a diffuse
  parenchymal change, a renal mass.
- `renal_carcinoma` can be compared on URI-CAD with three findings of that set (complicated cyst,
  angiomyolipoma, solid renal mass: 79, 33 and 11 images), once the benchmark topic has checked the
  finding codes.
- The epic 10 status page and the terms file carry this wording from 2026-12-10.
