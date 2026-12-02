---
id: DEC-160
title: Stop the automatic ready label refresh
status: accepted
area: [workflow]
created: 2026-12-02
from: []
related: [DEC-038, DEC-039, DEC-032]
superseded_by:
---
# DEC-160: Stop the automatic ready label refresh

## Context

[DEC-038](DEC-038-ready-label-derived-by-script.md) (derived `ready` label on board tasks) refreshed the
label from four triggers. The refresh rewrote `labels:` lines in task files on every status change
and merge, which gave avoidable merge conflicts between members.

## Decision

- Nothing refreshes the `ready` label automatically: not Backlog.md `onStatusChange`, not the Claude
  Code hook `sync_ready_labels.py`, not `scripts/board_mirror.py` (git post-merge, board start; it
  syncs only with `--sync-labels`), not `/lead`.
- `python scripts/ready_tasks.py` (the list of ready tasks) is the source of truth.
  `python scripts/ready_tasks.py --sync-labels` still works by hand in the main checkout, and
  also redraws the Dependencies pages ([DEC-039](DEC-039-task-dependency-pages.md)).
- The rest of DEC-038 (the label name, never set by hand) stays.
- Done 2026-12-02 by the user's instruction, in the branch `claude/dev02/stop-ready-label-sync`.

## Consequences

- A `ready` label on a card may be stale; trust the script.
- Fewer label-only changes in task files and fewer merge conflicts.
- To undo: restore the `onStatusChange` line in `backlog/config.yml`, the hook entry in
  `.claude/settings.json`, and the sync call in `scripts/board_mirror.py` (commit `caf706d`).
