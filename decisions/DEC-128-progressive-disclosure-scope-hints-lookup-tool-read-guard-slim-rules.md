---
id: DEC-128
title: Progressive disclosure - scope hints on each prompt, a lookup tool (ctx), a hook that blocks unbounded reads, slimmer always-loaded instructions, measured before and after (extends DEC-040)
status: accepted
area: [workflow]
created: 2026-11-30
from: [DIS-073]
related: [DEC-040, DEC-104, DEC-032, DEC-052]
superseded_by:
---
# DEC-128: Progressive disclosure - scope hints on each prompt, a lookup tool (ctx), a hook that blocks unbounded reads, slimmer always-loaded instructions, measured before and after (extends DEC-040)

## Context

[DIS-073](../discussions/DIS-073-progressive-disclosure-read-less-keep-context-awareness.md)
(read less per task): in the last 80 main sessions, `grep` run through Bash made 45 % of all tool
output and whole-file prints about 24 %; agents spent 75 % of their output in their first 10 calls
and read `docs/command-policy.md` 53 times. The context map of
[DEC-040](DEC-040-context-map-and-decision-areas.md) (map in `docs/README.md`, DECs by area)
exists, but nothing makes Claude use it.

## Decision

1. **Scope hints (classifier).** A `UserPromptSubmit` hook (runs on each prompt the user types)
   picks the context-map area(s) of the prompt: keyword rules first, then a local text match
   against the map rows and the accepted DEC titles. It adds at most about 1,500 characters: the
   area's map row, its accepted DECs (one line each) and the lookup order. No match: it adds
   nothing. It logs each miss (counts and area only, no prompt text) to `logs/<handle>/`. It never
   blocks a prompt. Agents get the same hint from their spawn prompt (point 4), and from a
   `SubagentStart` hook if Claude Code lets that hook add context. An LLM step (Claude Haiku 5.5)
   is added only by a later decision, if misses exceed about 15 % of prompts.
2. **Lookup tool (`scripts/ctx.py`).** Short answers instead of file dumps:
   `find <words>` (one line per record, doc section or board task: ID or file:line, title, area;
   at most 20 lines), `outline <file>` (headings with line ranges), `section <file> <heading>`
   (one section), `code <symbol>` (where it is defined), `doc <file>` and `doc <file>::<symbol>`
   (docstrings, signatures and line ranges, parsed with `ast`, never imported or run).
3. **Read guard (hook).** A `PreToolUse` hook (runs before each tool call) denies, with the
   cheaper `ctx` command in its reason: a recursive `grep` or a `cat` over `research_notes/`,
   `docs/` or `backlog/` whose output is not bounded (by `-l`, `-c` or `| head` of at most 40
   lines), and a Read without offset and limit of a doc over about 400 lines (the reason holds the
   outline). Single code files stay readable in full. An explicit override with a stated reason
   lets a real broad search through. The patient-data guard is unchanged and runs first.
4. **Slimmer instructions.** Sections of `CLAUDE.md` that matter only for some files move to
   `.claude/rules/*.md` with `paths:` front matter (they load when a matching file is opened);
   rules every session needs stay. `docs/command-policy.md` gets an index of one line per rule,
   and agents that check commands themselves ([DEC-104](DEC-104-agents-check-shell-commands-against-the-command-policy-themselves.md))
   read the index, then only the rules they need. `/lead` and `/consult` spawn prompts carry the
   task's area and the files to read first.
5. **Measure.** The log-reading script becomes `scripts/context_audit.py` (counts only). Table 1
   of DIS-073 is the baseline; about two weeks after points 1 to 4 are merged, the same script runs
   again and about 8 past prompts are re-run before and after, and a reviewer compares the answers
   for missed context. A clear loss of quality reverts the point that caused it.

## Consequences

- Expected: about 30 to 40 % less tool output per session (an estimate from Table 1 of DIS-073,
  not measured). Point 5 measures it.
- Point 3 can block a search Claude needs; the override and the reason text keep that cheap.
- Points 1, 3 and 4 change the guards (hooks, settings, `CLAUDE.md`, agent files, command
  policy): their merges wait for the user ([DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
- The context map stays the single routing source (DEC-040); the classifier reads it, so a new
  area is still added by editing the map.
- Patient-data rules unchanged: `ctx` never reads under the data roots, and logs hold counts only.
- Board tasks: [TASK-315](../../backlog/tasks/task-315%20-%20Lookup-tool-scripts-ctx.py-find-outline-section-code-doc-and-the-session-log-audit-script-scripts-context_audit.py-DEC-128.md) (lookup tool and audit script, points 2 and 5), [TASK-316](../../backlog/tasks/task-316%20-%20Hooks-scope-hint-on-each-prompt-keywords-then-local-text-match-and-a-read-guard-that-blocks-unbounded-grep-cat-and-long-doc-Reads-DEC-128.md) (scope-hint and
  read-guard hooks, points 1 and 3; after TASK-315), [TASK-317](../../backlog/tasks/task-317%20-%20Slimmer-always-loaded-instructions-path-scoped-rule-files-from-CLAUDE.md-a-one-line-per-rule-index-of-the-command-policy-area-and-files-in-spawn-prompts-DEC-128.md) (slimmer instructions, point 4; after
  TASK-315), [TASK-318](../../backlog/tasks/task-318%20-%20Compare-context-use-two-weeks-after-the-progressive-disclosure-changes-audit-counts-against-the-DIS-073-baseline-about-8-past-prompts-re-run-decide-the-Haiku-fallback-DEC-128.md) (comparison after two weeks, point 5; Parked until then).
