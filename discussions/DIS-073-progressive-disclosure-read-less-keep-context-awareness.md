---
id: DIS-073
title: Progressive disclosure - Claude reads less per task without losing context awareness
status: concluded
created: 2026-11-30
outcomes: [DEC-128]
related: [DIS-016, DEC-040, DEC-104, DEC-032]
---
# DIS-073: Progressive disclosure - Claude reads less per task without losing context awareness

## Question

The user sees Claude run many `find` and `grep` commands at the start of each prompt and asks
how to make it open only the files a task needs ("progressive disclosure"): classify the lookup
scope from the prompt, follow reading guides, open files step by step. The aim is fewer tokens
with no loss in context awareness. [DIS-016](DIS-016-load-only-relevant-context.md) (load only the
context a task needs) already led to [DEC-040](../decisions/DEC-040-context-map-and-decision-areas.md)
(the context map in `docs/README.md` and decisions tagged by area); nothing enforces it.

## What the session logs show

A script read the Claude Code session logs of this project on machine01 (the last 80 main
sessions and the 169 agent runs they started) and counted tool calls and the size of their output
(characters / 4 as an estimate of tokens). Counts only; no content was kept.

| Measure | Main sessions | Agent runs |
| --- | --- | --- |
| Tool output, total | about 2.08 M tokens | about 2.40 M tokens |
| `grep` run through Bash | 45 % (980 calls) | 31 % (693 calls) |
| Whole files printed with `cat`, `sed`, `head` | about 24 % | about 29 % |
| The first 10 tool calls of each run | 43 % | 75 % |
| `docs/command-policy.md` read again | - | 53 reads, about 169 k tokens |
| Context size at the end of a session | median 131 k, 90th percentile 267 k | median 36 k |

*Table 1. Where tool output went, baseline of 2026-11-30. Searches over `research_notes/`, `docs/`
and `src/` cost most; agents spend most of their output on finding their way at the start.*

Docstrings in `src/sonoai/`: 114 of 119 modules have a module docstring; 900 of 1,291 public
functions and classes (70 %) have one.

What the Claude Code documentation says (code.claude.com/docs/en/memory and /hooks, read
2026-11-30): rule files in `.claude/rules/` with a `paths:` front matter load only when Claude
reads, writes or edits a matching file (this answers the open question of DIS-016); a `CLAUDE.md`
should stay under 200 lines; a `UserPromptSubmit` hook can add context to a prompt (up to 10,000
characters, from a summary of the page, not read word for word); a `PreToolUse` hook can deny a
tool call and show Claude the reason. Not verified: whether a `SubagentStart` hook can add context
to an agent (the event exists in Claude Code 2.1.332), and whether a hook can add context again
after the conversation is compacted.

## Options considered

- **A. Classify the scope only** (the user's first plan): a hook adds the area's map row to each
  prompt. Cheap, but the map already exists and Claude still greps: the cost is in the search
  commands, not in a missing area.
- **B. Classify, plus a lookup tool, plus a hook that blocks unbounded reads, plus slimmer
  instructions, measured before and after** (chosen). Attacks the measured costs: grep output,
  whole files, agents re-reading the same docs.
- **C. As B, with an LLM classifier (Claude Haiku 5.5) from the start.** About $0.00025 per call
  at $0.10 / $0.50 per million input / output tokens (model table of Claude Code's API skill,
  2026-11-03; live price not checked), a few seconds per prompt. Kept as a fallback, added only if
  keywords and local text match miss often.
- **D. As B, but advice only (no blocking).** Safer, but Claude tends to ignore advice when grep
  is the easy path.

## Conclusion

The user chose B (2026-11-30), with these answers:

1. Blocking: deny an unbounded search or whole-file read and name the cheaper command, with an
   explicit override for a real need.
2. Classifier: keyword rules first, then a local text match against the context map and DEC
   titles; log every miss. A Haiku step is added only if misses exceed about 15 % of prompts.
3. The user asked whether classification covers only their own prompts. Agents get their area
   and file list in the spawn prompt (and through a `SubagentStart` hook if that can add context);
   a task that drifts to another area gets the area from the block message and from `ctx find`
   output. Classification only adds hints; it never blocks reading outside the area.
4. The user proposed a code-comment view in the lookup tool: adopted as `ctx doc` (file level
   and symbol level, from docstrings, parsed without running the code).

Decision: [DEC-128](../decisions/DEC-128-progressive-disclosure-scope-hints-lookup-tool-read-guard-slim-rules.md).
Board tasks: [TASK-315](../../backlog/tasks/task-315%20-%20Lookup-tool-scripts-ctx.py-find-outline-section-code-doc-and-the-session-log-audit-script-scripts-context_audit.py-DEC-128.md) (lookup tool and audit script), [TASK-316](../../backlog/tasks/task-316%20-%20Hooks-scope-hint-on-each-prompt-keywords-then-local-text-match-and-a-read-guard-that-blocks-unbounded-grep-cat-and-long-doc-Reads-DEC-128.md) (scope-hint and read-guard hooks), [TASK-317](../../backlog/tasks/task-317%20-%20Slimmer-always-loaded-instructions-path-scoped-rule-files-from-CLAUDE.md-a-one-line-per-rule-index-of-the-command-policy-area-and-files-in-spawn-prompts-DEC-128.md) (slimmer instructions) and [TASK-318](../../backlog/tasks/task-318%20-%20Compare-context-use-two-weeks-after-the-progressive-disclosure-changes-audit-counts-against-the-DIS-073-baseline-about-8-past-prompts-re-run-decide-the-Haiku-fallback-DEC-128.md) (comparison after two weeks).

## Open questions

- Whether `SubagentStart` and post-compaction hooks can add context (checked in the hooks task).
- Whether the Haiku fallback is needed (decided from the miss log in the comparison task).
