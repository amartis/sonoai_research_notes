---
id: DEC-136
title: Cut token waste - a prompt guard against cold-cache resumes and long contexts, a slimmer session start, one combined reviewer run on small tasks
status: accepted
area: [workflow]
created: 2026-11-30
from: [DIS-076]
related: [DEC-128, DEC-032, DEC-028, DEC-057, DEC-104]
superseded_by:
---
# DEC-136: Cut token waste - a prompt guard against cold-cache resumes and long contexts, a slimmer session start, one combined reviewer run on small tasks

## Context

[DIS-076](../discussions/DIS-076-token-waste-where-the-spend-goes.md) (where the spend goes) priced
two weeks of session logs on machine01 at about $541 (API list prices). The largest chunks that
[DEC-128](DEC-128-progressive-disclosure-scope-hints-lookup-tool-read-guard-slim-rules.md)
(progressive disclosure) does not address: main sessions resumed after the 1-hour cache expired
(48 times, about $51), cache reads above 150 k tokens of context (about $54), the start-up text of
every session (about 56 k tokens; each 1 k tokens costs about $2.7 per two weeks), and reviewer
runs that each re-read the same diff (245 runs, $34).

## Decision

1. **Prompt guard (a `UserPromptSubmit` hook, runs on each prompt the user types).** It reads the
   session's transcript for the time and context size of the last reply and stops the prompt once,
   with the estimated cost and the choices (`/compact`, `/clear` with a hand-over, or send the
   prompt again to go on), when:
   a. the last reply is more than about 55 minutes old (the 1-hour cache has expired) and the
      context is over about 60 k tokens; or
   b. the context first passes about 150 k tokens, and again at each further 100 k.
   (Rule a amended on 2026-12-01 by [DEC-137](DEC-137-prompt-guard-cold-cache-rule-try-idle-compaction-first.md): first try Claude Code's own idle compaction at about
   60 k tokens; thresholds changed to about 120 k by [DEC-138](DEC-138-token-waste-follow-up-120k-thresholds-runpod-plugin-off-by-default.md).)
   Sending the same prompt again goes through. Prompts fired by `/loop`, scheduled wake-ups and
   non-interactive runs (`claude -p`) are never stopped. The thresholds are settings in the hook,
   not fixed here. The hook stores only session ids and numbers, and counts each stop for the
   comparison in [TASK-318](../../backlog/tasks/task-318%20-%20Compare-context-use-two-weeks-after-the-progressive-disclosure-changes-audit-counts-against-the-DIS-073-baseline-about-8-past-prompts-re-run-decide-the-Haiku-fallback-DEC-128.md) (comparison two weeks after the DEC-128 changes).
2. **Slimmer session start.** Move the AWS skills out of `~/.claude/skills` into a folder Claude
   Code does not load (reversible; AWS work keeps the AWS MCP server's own skills, as
   `CLAUDE.local.md` says). Deny `EnterWorktree` in the project settings ([DEC-028](DEC-028-worktrees-for-parallel-sessions.md) already forbids
   it). First check whether a `deny` rule removes a tool's definition from the prompt; if it only
   blocks use, record that and do not count it as a saving. The Artifact tool and the RunPod plugin
   stay. (Amended on 2026-12-01 by DEC-138: the RunPod plugin is off by default, and the AWS
   guidance leaves the always-loaded text.)
3. **One combined reviewer run on small tasks.** `/lead` spawns one reviewer with the privacy,
   terms and writing focuses together (and the code focus separately) when a task's diff is small;
   the size limit is set in the lead skill. Larger tasks keep one reviewer per focus ([DEC-057](DEC-057-glossary-for-the-whole-research-project.md) for
   terms).
4. **Measure.** TASK-318 also reports the main-session cost per prompt, cold-resume rewrites,
   reads above 150 k tokens, and the guard's stop count, against DIS-076 Table 1 and 2.

Board tasks: point 1 [TASK-327](../../backlog/tasks/task-327%20-%20Prompt-guard-hook-stop-a-prompt-once-on-a-cold-cache-resume-or-a-long-context-with-the-cost-and-the-choices-DEC-136.md) (prompt guard hook), point 2 [TASK-328](../../backlog/tasks/task-328%20-%20Slimmer-session-start-move-the-user-level-AWS-skills-out-of-the-loaded-folder-deny-EnterWorktree-check-whether-deny-removes-a-tool-definition-DEC-136.md) (slimmer session start),
point 3 [TASK-329](../../backlog/tasks/task-329%20-%20One-combined-reviewer-run-privacy-terms-writing-on-small-tasks-in-lead-code-review-stays-separate-DEC-136.md) (one combined reviewer run), point 4 added to TASK-318 (comparison two weeks after
the DEC-128 changes).

## Consequences

- Estimated saving about 6 to 9 % of spend, about $30 to $50 per two weeks at the DIS-076 baseline
  (estimate, not measured; revised on 2026-11-30 from a first guess of 13 to 20 %, which counted the
  whole cold-resume rewrite as saved: a `/compact` on an expired cache costs about as much as the
  rewrite, so only `/clear` and the smaller context of later calls save).
- The user sometimes has to send a prompt twice; the stop message says why and what it costs.
- Changes to hooks, settings and agents are guard changes: `/lead` asks the user before merging
  them ([DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
- Moving the AWS skills changes the user-level setup of machine01 for all projects; it is undone
  by moving the folder back.
