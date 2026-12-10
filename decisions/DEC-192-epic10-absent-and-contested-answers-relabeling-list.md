---
id: DEC-192
title: Epic 10 - only clicked absent answers count as no, crops with disagreeing or skipped kidney tasks are left out, and the left-out crops go on a list for the next relabeling session
status: accepted
area: [labeling, datasets, training]
created: 2026-12-10
from: [DIS-108]
related: [DEC-053, DEC-060, DEC-170, DEC-172, DEC-196]
superseded_by:
---
# DEC-192: Epic 10 - absent and contested answers, and the relabeling list

**Status: accepted** by the user on 2026-12-10 ("ok" to the session's three defaults, with the words of
rule 3 added). On 2026-12-10 the user passed on the labeler's answers to questions 8 and 9 of
[TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md) (questions for the labelers of the five kidney finding projects) and asked for a decision
to keep a list of the skipped crops for the next relabeling session, and for the trained model to
label them too. The rules below are the session's wording of that; lines marked "Assumption" go
beyond what was said. The answers are in
[DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's
answers on the kidney finding labels), section "Answers to questions 8 and 9".

**Changed on 2026-12-10:** rule 3 is replaced by [DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped kidney finding task leaves out
that finding only, not the whole crop; accepted). The other rules and the relabeling list hold.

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
3. **Skipped tasks.** A kidney crop with a kidney finding task skipped and no other answer for that
   finding is skipped whole. The user: "bad image quality" was probably meant for diagnosing a
   kidney disease, while the kidney outline could still be drawn, so skipping the crop for epic 10
   is right; the crop stays usable for anatomy (epic 1). Reading of the session: "skipping" means
   the whole crop, not only the skipped finding.
4. **The relabeling list.** The skipped crops are kept as a list for the next relabeling session, one
   row per crop and finding, in three priorities: (1) contested; (2) a kidney crop with the finding
   left blank and no clicked answer; (3) a kidney crop with the finding's task skipped. The crops of
   priority 2 are left out of epic 10 whole, too. The list is a new table in `derived/` of 261023
   ([DEC-053](DEC-053-table-naming-and-preservation.md), a table once written is not changed), never
   in git; written on 2026-12-10 by `scripts/analysis/epic10_relabel_list.py` of the code repo.
5. **The trained model labels the listed crops**, once an epic 10 model exists, and its output is
   compared with the existing answers of the labeling tasks, then with the new labels. Assumptions: (a) each crop is scored by a model that did not
   train on that crop's datasource group; (b) the output is for comparing and for choosing which
   crops to relabel first, never a label; (c) the labeler answers first without seeing it.

## Consequences

- The list holds 1,643 pairs of crop and finding on 1,265 crops (counted on 2026-12-10):

| Finding | Contested | Left blank | Skipped | All pairs |
|---|---|---|---|---|
| stone | 62 | 82 | <5 | 145 |
| `nephritis` | 319 | 78 | 798 | 1,195 |
| hydronephrosis | 21 | 83 | 10 | 114 |
| cyst | 9 | 83 | <5 | 93 |
| carcinoma | 9 | 83 | <5 | 96 |
| All pairs | 420 | 409 | 814 | 1,643 |
| Distinct crops | 376 | 83 | 806 | 1,265 |

Table 1. The relabeling list of epic 10 on 261023 (sample-label index v2). Of all index samples with a
kidney finding row, 557 were set aside before for image quality by another task and are not on it.

- Positives lost by leaving the crops out whole (`strict_v1` positives, contested, blank and skipped
  crops in turn): stone 26 + 1 + 15 of 1,903; `nephritis` 13 + 5 + 6 of 1,507; hydronephrosis 10 + 0
  + 2 of 1,268; cyst 2 + 0 + 53 of 354; carcinoma 1 + 0 + 0 of 144. **The cyst loss of rule 3 (53 of 354,
  15%) is the one that matters**; skipping only the skipped finding instead would keep them.
- Rule 1 drops the open negatives of `loose_v1` (about 3,120 per finding). The finding-free kidneys
  go from 6,214 to 6,202.
- Proposal C of DIS-108 (closed negatives only, for `nephritis`) is widened to five findings, and
  its proposal D (contested crops unknown) becomes "skipped whole".
- A `nephritis` model learns mostly from the outlining tasks, so its agreement with an outline on a
  contested crop is not independent evidence that the outline is right.

## Not settled by this decision

- The labeler said the skipped crops are not kidney images; the tables show a kidney outline on most.
  The user's reading in rule 3 explains both.
