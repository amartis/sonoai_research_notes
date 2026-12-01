---
id: DEC-140
title: Epic status pages may have one status section per topic, each with a task table that the script writes from a topic board label
status: accepted
area: [workflow]
created: 2026-12-01
from: [DIS-077]
related: [DEC-123, DEC-139]
superseded_by:
---
# DEC-140: Epic status page sections per topic

## Context

[DEC-123](DEC-123-epic-status-pages-scope-rule-and-hand-over.md) (epic status pages) point 1 fixes
the sections of an epic page, with one "Points" table and one generated table of all the epic's
tasks. The user (2026-12-01, [DIS-077](../discussions/DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md))
wants epic 5's records and tasks organised in topics, with a status section per topic whose task
table stays current without hand edits.

## Decision

1. **Topics section.** An epic page may replace its "Points" section with a "Topics" section: one
   subsection per topic. Each holds a hand-written part (state, the topic's questions, its DIS and
   DEC records), edited only by `/consult` as DEC-123 point 4 says, and a generated table of the
   topic's tasks.
2. **Topic board label.** A task's topic is a second board label, `topic-<slug>`, next to
   `epic<N>`; at most one topic label per task. The slugs are shared by all epics. First set (epic 5,
   [DEC-139](DEC-139-epic5-mission-liver-hepatitis.md) rule 7): `topic-task` (model task
   definition), `topic-data` (dataset preparation and splitting), `topic-metrics` (metrics),
   `topic-model` (training model choice), `topic-optim` (optimisation). A new slug is chosen in a
   consult session.
3. **Generated topic blocks.** A page marks each topic's table with the lines
   `<!-- epic-status:topic-<slug>:begin -->` and `<!-- epic-status:topic-<slug>:end -->`.
   `scripts/epic_status.py` writes there the tasks with labels `epic<N>` and `topic-<slug>`, in the
   form of the Tasks block. The Tasks block then lists only the epic's tasks with no topic label, or
   with a topic that has no block on the page. Active work is unchanged.
4. **Section order** for a page with topics: Header · Goal and bar · Serves and uses · Topics ·
   Tasks (other tasks) · Active work · Next · Open issues · Scope map. This amends DEC-123 point 1
   for such pages only.
5. **Other pages unchanged.** A page without topic markers keeps the DEC-123 layout, and the script
   leaves it byte for byte as before. Epics 1 to 4 keep their pages.
6. **Records stay hand-listed.** DIS and DEC records get no topic field; `/consult` lists them in the
   topic subsection.

The user accepted this decision on 2026-12-01 ("ok" to the proposal in DIS-077).

## Consequences

- One coord task changes `scripts/epic_status.py`, its tests and the epic pages section of
  `docs/workflow.md`. Until it is done, the topic blocks of the epic 5 page hold a placeholder line,
  and the Tasks block lists every epic 5 task.
- `/consult` gives each new task of a page with topics its topic label.
