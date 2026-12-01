---
id: DEC-138
title: Token waste follow-up - about 120 k tokens for idle compaction and the cold-cache stop, RunPod plugin off by default, AWS guidance out of the always-loaded text (amends DEC-136, supersedes DEC-137)
status: accepted
area: [workflow]
created: 2026-12-01
from: [DIS-076]
related: [DEC-136, DEC-137, DEC-026]
superseded_by:
---
# DEC-138: Token waste follow-up - about 120 k tokens for idle compaction and the cold-cache stop, RunPod plugin off by default, AWS guidance out of the always-loaded text (amends DEC-136, supersedes DEC-137)

## Context

A new main session of 2026-12-01 started at 63 k tokens before any work (tool definitions about
16 k, skill listing about 8 k, the three CLAUDE.md files and memory about 7 k, the list of
on-demand tools about 5 k, mostly from the RunPod plugin; estimates from characters), and reached
94 k after one prompt of 17 API calls. A summary cannot remove the fixed start, so a compacted
session lands near 70 k; compacting or stopping at 60 k
([DEC-137](DEC-137-prompt-guard-cold-cache-rule-try-idle-compaction-first.md), try idle compaction
first) saves almost nothing. The installed Claude Code (version 2.1.333, read from the program, not
the docs) also uses the larger of 100 k and `CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`, so 60 k could not
take effect. Saving per idle break of over an hour, Opus 5.5 list prices, estimates: about $0.09 at
100 k, $0.33 at 130 k, $0.89 at 200 k. Each 1 k tokens of start-up text costs about $2.7 per two
weeks of main sessions ([DIS-076](../discussions/DIS-076-token-waste-where-the-spend-goes.md), where
the spend goes).

## Decision

1. **Thresholds.** Idle compaction (`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`) and the prompt guard's
   cold-cache stop ([DEC-136](DEC-136-cut-token-waste-prompt-guard-slimmer-start-merged-reviewer.md)
   point 1a) use about 120 k tokens, not 60 k. The long-context stop (DEC-136 point 1b, about 150 k)
   is unchanged. This supersedes DEC-137 (otherwise the same approach: try idle compaction first, keep
   the hook's cold-cache stop for the cases it misses).
2. **RunPod plugin off by default.** It adds about 7 k tokens to every session (on-demand tool list,
   server instructions, skills) and is needed only for RunPod work (epic 1 training runs). It is
   turned on only in sessions that do RunPod work, by one documented step. This reverses the choice
   in DEC-136 point 2 to keep it.
3. **AWS guidance out of the always-loaded text.** The AWS Guidance section of `CLAUDE.local.md`
   (the user's private file; the user agreed on 2026-12-01) moves to where AWS work reads it (the aws
   agent, [DEC-026](DEC-026-cloud-agent-runs-cloud-services.md), or a path-scoped rule file), with a one-line pointer left behind; the short secret
   rules stay where every session sees them.
4. **Measure** the start size of a fresh session before and after points 2 and 3 and DEC-136 point 2.

## Consequences

- Estimated saving of points 2 and 3 with DEC-136 point 2: about 15 to 25 k tokens per session,
  roughly 10 % of spend (estimate, not measured).
- A RunPod session needs the plugin turned on first; the exp and infra agents' RunPod steps must say
  so.
- The user agreed to all points on 2026-12-01 ("ok").
