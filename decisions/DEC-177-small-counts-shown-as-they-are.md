---
id: DEC-177
title: Small counts in committed text are shown as they are; the "<5" masking of counts 1 to 4 is dropped
status: accepted
area: [data-security, workflow]
created: 2026-12-04
from: []
related: [DEC-036, DEC-052]
superseded_by:
---
# DEC-177: Small counts in committed text are shown as they are; the "<5" masking of counts 1 to 4 is dropped

## Context

Records, docs and task checks have shown counts from 1 to 4 as "<5". The line comes from
[DEC-036](DEC-036-choice-polygon-relation-table.md) (the choice-polygon relation table: "counts
below 5 shown as <5") and was copied into docs/labels-261023.md, docs/label-guide.md and the
acceptance checks of 13 board tasks. On 2026-12-04 reviewers found that the masked counts of three
dataset records on 261023 (the epic 10 kidney count record of [TASK-416](../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md), the epic 10 outline geometry
record of [TASK-417](../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md) and the epic 9 breast count record of [TASK-400](../../backlog/tasks/task-400%20-%20Epic-9-breast-count-on-261023-index-v2-tumor-abscess-and-no-disease-per-policy-datasource-group-and-image-size-the-source-class-read-from-the-path-against-the-labelers-answers-dataset-record-DEC-168.md)) could be worked back out from
totals, and that keeping them hidden cost two extra review rounds. The counts are aggregates of
crops and samples: no file name, identifier, date, age or centre name stands next to them, and
datasource groups appear only as anonymous ranks.

## Decision

1. **Counts from 1 to 4 may be shown as they are** in committed text (records, docs, task text and
   notes, notebooks without outputs). Committed text still holds aggregates only ([DEC-052](DEC-052-privacy-covers-images-tables-readable-after-asking.md), images
   are patient data; CLAUDE.md, "Patient data: hard rules"): no table rows, file names, folder
   names or identifiers.
2. **Reviewers no longer check that small counts are masked** or that a masked count cannot be
   worked out from totals. An acceptance check that asks for "<5" counts as met without masking.
3. **Existing records stay as they are.** No record is un-masked or re-masked for this decision;
   the epic 9 breast count record is not changed.
4. The line in DEC-036 and the notes in docs/labels-261023.md and docs/label-guide.md describe
   how those tables were written; new versions of them follow this decision.

Decided by the user on 2026-12-04 in an /assist exec session ("I think '<5' is not so important.
Let's get rid of the review rule").

## Consequences

- Fewer review rounds on dataset records; no rounded totals ("about 350") needed to protect a
  masked cell.
- A small count next to a person-level detail (a date, an age, a centre name) would still be
  identifying; such details stay out of committed text under DEC-052, so this decision does not
  open that case.
