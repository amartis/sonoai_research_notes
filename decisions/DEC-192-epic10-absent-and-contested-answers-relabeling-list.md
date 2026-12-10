---
id: DEC-192
title: Epic 10 - only clicked absent answers count as no, crops where two labeling tasks disagree are skipped, and the skipped crops go on a list for the next relabeling session
status: proposed
area: [labeling, datasets, training]
created: 2026-12-10
from: [DIS-108]
related: [DEC-053, DEC-060, DEC-170, DEC-172]
superseded_by:
---
# DEC-192: Epic 10 - absent and contested answers, and the relabeling list

**Status: proposed.** On 2026-12-10 the user passed on the labeler's answers to questions 8 and 9 of
[TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md) (questions for the labelers of the five kidney finding projects) and asked for a decision
to keep a list of the skipped crops for the next relabeling session, and for the trained model to
label them too. The rules below are the session's wording of that; lines marked "Assumption" go
beyond what was said. The answers are in
[DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's
answers on the kidney finding labels), section "Answers to questions 8 and 9".

## Context

A finding of a crop of dataset version 261023 can be absent by a click (a **closed negative**) or by
a box left blank (an **open negative**). A crop is **contested** for a finding when one labeling
task gives the finding and another does not. The labeler says that the clicked answers are real and
that the blank and contested ones should be skipped.

The presence policy `strict_v1` of [DEC-060](DEC-060-first-presence-policies-of-261023.md) (the first
presence policies, the rules that turn labels into positive, negative or unknown) already counts
only closed negatives and calls a contested pair unknown. So the answers choose `strict_v1`, with one
addition: a contested crop is skipped whole, not only for the contested finding.

## Decision

1. **Negatives.** Epic 10 (kidney disease ultrasound diagnosis) counts closed negatives only, as
   `strict_v1` does. Open negatives are unknown. Assumption: the examples shown were of stone and
   `nephritis`; the rule is applied to all five findings.
2. **Contested crops.** A crop contested for any of the five findings is skipped whole: not trained
   and not scored, and counted apart in every report. This covers the labeler's answer to question
   8 case 3 ("checked" clicked): where the outlining task and the tick-list task disagree on any
   finding, the crop is contested. Assumption: a "checked" crop with no tick-list answer is kept.
3. **Skipped tasks.** A finding whose task was skipped is unknown for that finding only; the other
   findings of the crop keep their labels (see "Open point").
4. **The relabeling list.** The crops skipped by rules 1 and 2 (contested; or a kidney crop with a
   finding left blank and no clicked answer) are kept as a list for the next relabeling session:
   one row per crop and finding, with the reason. It is a new table in `derived/` of 261023
   ([DEC-053](DEC-053-table-naming-and-preservation.md), a table once written is not changed), never
   in git. Writing it needs the user's ok on the tables.
5. **The trained model labels the listed crops**, once an epic 10 model exists, and its output is
   compared with the existing answers. Assumptions: (a) each crop is scored by a model that did not
   train on that crop's datasource group; (b) the output is for comparing and for choosing which
   crops to relabel first, never a label; (c) the labeler answers first without seeing it.

## Consequences

- Little is lost by rule 2. The contested pairs are 62 stone, 319 `nephritis`, 21 hydronephrosis, 9
  cyst and 9 carcinoma (420 pairs; Table 1 of the
  [kidney count record](../datasets/261023/kidney_e10_counts.md)), so at most 420 crops; 328 of them
  have no uncontested finding.
- Rule 1 drops the open negatives of `loose_v1` (about 3,120 per finding). The finding-free kidneys
  go from 6,214 to 6,202.
- Proposal C of DIS-108 (closed negatives only, for `nephritis`) is widened to five findings, and
  its proposal D (contested crops unknown) becomes "skipped whole".
- A `nephritis` model learns mostly from the outlining tasks, so its agreement with an outline on a
  contested crop is not independent evidence that the outline is right.

## Open point

The labeler says the skipped crops are not kidney images. For `nephritis` the tables disagree: in
the five own projects (the same 10,448 tasks each), 819 tasks are skipped for `nephritis` but at most
10 for any other finding, and at least 708 crops whose `nephritis` is unknown without being contested
carry a kidney outline (1,027 unknown less 319 contested; kidney count record, Table 3). Whether
these go on the relabeling list is the user's choice.
