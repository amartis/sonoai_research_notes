---
id: DEC-137
title: Prompt guard cold-cache rule - try Claude Code's own idle compaction at about 60 k tokens first (amends DEC-136 point 1a)
status: superseded
area: [workflow]
created: 2026-12-01
from: [DIS-076]
related: [DEC-136]
superseded_by: DEC-138
---
# DEC-137: Prompt guard cold-cache rule - try Claude Code's own idle compaction at about 60 k tokens first (amends DEC-136 point 1a)

## Context

[DEC-136](DEC-136-cut-token-waste-prompt-guard-slimmer-start-merged-reviewer.md) (cut token waste)
point 1a stops a prompt once when the 1-hour cache has expired and the context is over about 60 k
tokens. Reading the installed Claude Code (version 2.1.333; its built-in text, not the public docs)
showed that it already compacts an idle session shortly before the cache expires, while it is still
warm ("idle compaction", setting `idleCompaction`, on: it ran in 4 sessions of this project), but only
from 200 k tokens of context (environment variable `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`). The cold
resumes of [DIS-076](../discussions/DIS-076-token-waste-where-the-spend-goes.md) (where the spend
goes) were mostly around 130 k tokens, below that limit. A compaction on a warm cache costs about
$0.10 to $0.20; a cold resume of 130 k tokens about $1 (Opus 5.5 list prices; estimates).

## Decision

1. [TASK-327](../../backlog/tasks/task-327%20-%20Prompt-guard-hook-stop-a-prompt-once-on-a-cold-cache-resume-or-a-long-context-with-the-cost-and-the-choices-DEC-136.md) (prompt guard hook) first sets `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS` to about 60 k for
   this project and checks that idle compaction then runs on a session of that size.
2. If it works, the hook keeps rule 1a of DEC-136 only for the cases idle compaction misses (for
   example a session closed and resumed later); rule 1b (long context) stays as decided.
3. If the variable has no effect, the hook implements rule 1a as DEC-136 says.

The variable is not in the public docs, so a later Claude Code version may drop or rename it; the
task records the version it was checked on.

## Consequences

- Coming back after a break, the user may find a summary instead of the full history.
- The user agreed on 2026-12-01 ("ok").
