---
id: DIS-076
title: Token waste in Claude Code sessions - where the spend goes and what to cut
status: concluded
created: 2026-11-30
outcomes: [DEC-136, DEC-137, DEC-138]
related: [DIS-073, DEC-128, DEC-032, DEC-057, DEC-104]
---
# DIS-076: Token waste in Claude Code sessions - where the spend goes and what to cut

## Question

The user asked how much the progressive-disclosure changes of
[DIS-073](DIS-073-progressive-disclosure-read-less-keep-context-awareness.md) (read less per task;
[DEC-128](../decisions/DEC-128-progressive-disclosure-scope-hints-lookup-tool-read-guard-slim-rules.md))
saved, whether working in the main session instead of agents would save more, and then asked to
find the large chunks of token waste and fix them.

## What the session logs show

A read-only script went over the Claude Code session logs of this project on machine01 (one
member's machine) from 2026-11-16 to the [TASK-317](../../backlog/tasks/task-317%20-%20Slimmer-always-loaded-instructions-path-scoped-rule-files-from-CLAUDE.md-a-one-line-per-rule-index-of-the-command-policy-area-and-files-in-spawn-prompts-DEC-128.md) merge (slimmer instructions) on 2026-11-30:
171 main sessions and 414 agent runs. It priced each API call from its `usage` record at list
prices (claude-api skill, model table cached 2026-11-03: Opus 5.5 $4 / $20 per million input /
output tokens, cache reads $0.20; Sonnet 5.5 $2 / $10, cache reads $0.10; cache writes 1.25x input
for the 5-minute cache, 2x for the 1-hour cache). These are API-equivalent dollars, not the bill.
Counts only; no message text was kept.

Total about $541: main sessions $353 (65 %), agents $189 (35 %). Main sessions run on Opus 5.5
(83 % of calls) and use the 1-hour cache; most agents run on Sonnet 5.5 and use the 5-minute cache.

| Main-session cost | Share |
| --- | --- |
| Cache writes, first call of a session (the start-up text, median about 56 k tokens) | 11 % |
| Cache writes later than the first call, over 20 k tokens at once (cache rebuilt) | 17 % |
| Other cache writes (new tool output, replies, prompts) | 21 % |
| Cache reads | 30 % |
| Output (30 % of it thinking) | 21 % |

*Table 1. Where the $353 of main sessions went, 2026-11-16 to 2026-11-30, n = 171 sessions,
4,620 API calls.*

| Chunk | Cost in the two weeks | Cause |
| --- | --- | --- |
| A long main session resumed after more than 1 hour idle | 48 times, about $51 (9 % of all) | The 1-hour cache has expired, so the whole context (about 130 k tokens) is written again at 2x input |
| Cache reads in main sessions above 150 k tokens of context | about $54 (10 %) | Long sessions: each call re-reads the whole context |
| The start-up text of every main session | about $39 to write, plus a re-read on every call | Tool definitions (the Artifact tool alone about 9 k tokens), the skill listing (about 7.5 k tokens; the 24 AWS skills in `~/.claude/skills` about 3 k of it), MCP server instructions, agent listing |
| method agents | $116 (21 %), 40 runs, about 50 tool calls each | 73 % of their tool output was `grep` and whole-file prints (before the DEC-128 read guard) |
| reviewer agents | $34, 245 runs (one per review focus) | Each run reads the same diff again (`git` output 22 % of their tool output) |
| command-reviewer agents | $8, 83 runs | Mostly start-up cost |

*Table 2. The larger chunks. One extra 1 k tokens of start-up text costs about $2.7 per two weeks
in main sessions (one write per session and per cold resume, one read per call).*

**Effect of DEC-128 so far.** Nine hours after the merges (6 main sessions, 19 agent runs) the
share of tool output from `grep` in main sessions fell from 44 % to 16 %, but the cost per prompt
priced at Opus rates did not fall (about $0.43 before, $0.49 after; n = 900 and 32 prompts, within
noise). Tool output is only about 10 to 15 % of spend (estimate), so DEC-128 alone can save about
5 to 10 % at most. The proper comparison is [TASK-318](../../backlog/tasks/task-318%20-%20Compare-context-use-two-weeks-after-the-progressive-disclosure-changes-audit-counts-against-the-DIS-073-baseline-about-8-past-prompts-re-run-decide-the-Haiku-fallback-DEC-128.md) (comparison two weeks after the changes).

**Main session instead of agents.** Estimated to cost more, not less (about +15 to 30 % of spend):
agents mostly run on Sonnet (half the Opus price), write cache at 1.25x instead of 2x, and read a
smaller context (median 67 k tokens per call against 122 k in main sessions). Inline work saves only
an agent's start-up (about 9 % of agent cost) and part of its first steps. Estimate, not measured.

## Options considered

- **A. Change nothing now; wait for TASK-318.** Cheapest, but leaves the two largest chunks (cold
  resumes, long contexts) untouched; DEC-128 does not address them.
- **B. Fix the large chunks** (chosen): a prompt hook against cold resumes and long contexts, a
  slimmer start-up text, one combined reviewer run on small tasks.
- **C. Do the work in the main session instead of agents.** Rejected: estimated to cost more (above).

## Conclusion

The user chose B on 2026-11-30 and accepted the three defaults put to them ("ok"):

1. **How:** record here and in a DEC, then infra tasks that `/lead` runs in worktrees (not direct
   edits in one worktree).
2. **The prompt hook stops the prompt once** (sending it again goes through), rather than only
   warning: a warning comes after the cost is already paid.
3. **Start-up trim:** take the AWS skills out of `~/.claude/skills` (the AWS MCP server keeps its
   own skills, which `CLAUDE.local.md` already tells sessions to load) and deny `EnterWorktree`
   (forbidden by [DEC-028](../decisions/DEC-028-worktrees-for-parallel-sessions.md) anyway); keep the Artifact tool and the RunPod plugin, both in use. The
   alternative, turning the RunPod plugin off until epic 1 training starts on RunPod, was not taken.

Decision: [DEC-136](../decisions/DEC-136-cut-token-waste-prompt-guard-slimmer-start-merged-reviewer.md).
Board tasks: [TASK-327](../../backlog/tasks/task-327%20-%20Prompt-guard-hook-stop-a-prompt-once-on-a-cold-cache-resume-or-a-long-context-with-the-cost-and-the-choices-DEC-136.md) (prompt guard hook), [TASK-328](../../backlog/tasks/task-328%20-%20Slimmer-session-start-move-the-user-level-AWS-skills-out-of-the-loaded-folder-deny-EnterWorktree-check-whether-deny-removes-a-tool-definition-DEC-136.md) (slimmer session start), [TASK-329](../../backlog/tasks/task-329%20-%20One-combined-reviewer-run-privacy-terms-writing-on-small-tasks-in-lead-code-review-stays-separate-DEC-136.md) (one
combined reviewer run on small tasks); TASK-318 (comparison two weeks after the DEC-128 changes)
also reports the DEC-136 measures.

## Open questions

- Whether a `deny` rule in Claude Code settings removes a tool's definition from the prompt or only
  blocks its use (checked first in the start-up trim task).
- Whether lower effort (medium instead of high) holds quality; thinking is 30 % of output tokens.
  Not taken up now.
