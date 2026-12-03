---
id: DEC-167
title: The assist session type - a research assistant above /consult and /lead, with a theory and an exec mode
status: accepted
area: [workflow]
created: 2026-12-03
from: []
related: [DEC-032, DEC-052, DEC-123]
superseded_by:
---
# DEC-167: The assist session type, a research assistant above /consult and /lead

## Context

[DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md) (the agent roster and the
`/consult` and `/lead` skills) split the sessions in two: only `/consult` decides with the user and
only `/lead` starts writer agents. On 2026-12-03 the team lead asked for one higher session, a
research assistant: it does research, drafts epic mission statements, decides which tasks to run,
raises the important questions, suggests direction unasked, and delegates its work to agents on
cheaper models. The lead wants to use it for high-level work, on Fable, and does not want Fable
tokens spent on hands-on coding. There was no DIS; the discussion was in that session.

Two facts from that session:

- List prices per million tokens (input / output), from the Claude API reference bundled with
  Claude Code, cached 2026-11-03, not re-checked live: Fable 5.2 $8 / $40, Opus 5.5 $4 / $20,
  Sonnet 5.5 $2 / $10. How the subscription limits weigh the models is not verified.
- The agent files of `method` and `exp` pin no model, so those agents run on the model of the
  session that starts them. A `/lead` pass in a Fable session therefore codes on Fable. The other
  five agents are pinned to Sonnet. Read from the agent files; the inherit rule is the Agent tool's
  description and was not tested with a spawn.

## Decision

The lead accepted this on 2026-12-03, in the session that wrote the skill; points 1 to 6 follow
the lead's answers of that day.

1. **A third session type, `/assist`** ([skill](../../.claude/skills/assist/SKILL.md)), above
   `/consult` and `/lead`. It may do what both do and it does research. It follows their skill
   files and does not copy them. This amends DEC-032: `/assist` also decides with the user and, in
   exec mode, also starts writer agents.
2. **Two modes.** `/assist theory [topic]`: research, analysis, direction, mission statements,
   records and board tasks (the `/consult` flow), read-only research and analysis agents; no writer
   agents and no merges. `/assist exec [epic N | tasks]`: the `/lead` flow with the merge rule of
   `/autodecide` (the autonomous-mode skill). Without a mode word the session chooses and says which.
3. **The session does no hands-on work.** It thinks, decides, writes prompts, records and task
   text, and reads reports. Searching, long reading, code, analysis and debugging go to agents, and
   the session names the model at every spawn: Sonnet for well-specified work, Opus for code or
   analysis that needs judgment (`method`, `exp`). A Fable agent only for an independent second
   opinion on a high-stakes choice or one hard sub-problem, and only after the user's ok.
4. **Deciding alone** follows `/autodecide`: reversible, in-scope choices are decided and logged;
   patient data, guard files, money, anything hard to undo and research choices on data, labels,
   splits or metrics go to the user. A mission DEC stays proposed until the user accepts it.
5. **Tables.** The lead: "I give it right to analyze datasheets (pkl, xlsx files etc) through code
   (which can be written by delegation to save token)". Read here as a standing ok, in `/assist`
   sessions, to **read and analyse** tables through code that a delegated agent writes and runs,
   with no table list first; the session names the tables it read in its message to the user. This
   amends, for `/assist` only, the ask-first rule of
   [DEC-052](DEC-052-privacy-covers-images-tables-readable-after-asking.md) (tables are readable
   after asking). Unchanged: writing or overwriting a table still needs the ask; images are never
   opened; no copies of data outside `derived/`; plain data stays on machine01; committed text holds
   aggregates only. The lead confirmed this reading on 2026-12-03.
6. **Up to 6 agents at once without asking**, readers included, of which at most 4 writers (the
   DEC-032 limit, kept because writers collide in worktrees). It replaces, for `/assist` sessions
   only, the rule of 2026-11-26 to ask before starting more than one agent. A seventh agent is
   asked. The lead: "Let's track how this decision leads to": every agent is logged by
   `.claude/skills/assist/agent_log.py` to `logs/assist/agents.jsonl` (start, end, model, mode,
   tokens, the account's usage readout), and each report ends with the log's totals line.
   **Review on 2026-12-17** from that log: keep 6, lower it or raise it.

Added by the writer, not asked by the lead: the session starts no new agent while the 5-hour usage
readout is above 80%.

## Consequences

- [docs/agents.md](../../docs/agents.md) and `.claude/rules/agents-skills.md` gain the session type;
  CLAUDE.md needs one sentence for point 5, under "Ask before you touch a table". It is a guard file and
  the session's edit of it was blocked, so the lead adds it. Until it is there CLAUDE.md wins and
  `/assist` asks for the table list as every session does (the skill says so).
- The agent files are not changed. `method` and `exp` still run on the session's model when
  `/lead` or `/autodecide` start them from a Fable session; pinning them is a separate choice.
- The skill sets no `model:` field. The Claude Code docs describe it as the model for the turn that
  runs the skill only (read through a summarising fetch on 2026-12-03, not verbatim), and a model
  switch in the middle of a session re-reads the context uncached. The skill tells the user in one
  line when the session is not on Fable.
- Not tested with the skill-creator test loop (about 6 agents); the first real `/assist` session is
  the test.
