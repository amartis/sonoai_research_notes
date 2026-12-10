---
id: DEC-189
title: Images may be read after asking - at most 20 per task, computed results count, the hook asks on every read
status: reverted
area: [data-security, workflow]
created: 2026-12-09
from: []
related: [DEC-052, DEC-018, DEC-024]
superseded_by:
---
# DEC-189: Images may be read after asking - at most 20 per task, computed results count, the hook asks on every read

## Context

[DEC-052](DEC-052-privacy-covers-images-tables-readable-after-asking.md) (patient privacy covers the
images only) says Claude never opens, displays, renders or describes an image, and that images never
reach Anthropic's API. In the epic 10 work (labeler questions 8 and 9 of [TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md)) the user wanted
Claude to check by eye what a figure shows, and asked on 2026-12-09 for a rule that lets Claude read
a limited number of patient images after asking.

## Decision

1. **Ask first.** To look at images Claude tells the user the number and the reason in one message
   and waits for the ok. The default stays "no".
2. **At most 20 images per task** per ok (a figure of 4 crops is 4 images). More needs a new ask.
3. **Any project image, full frames included** (the user chose this on 2026-12-09 over "crop only"
   and "public sets only", which were recommended). Images in enc1 stores are not readable.
4. **Computed results count as images:** a notebook plot of crops or outlines, an executed notebook
   with image outputs, a rendered figure file. Charts of aggregates are not images.
5. **The hook asks on every read** (`.claude/hooks/guard_patient_data.py`, "Allow once"): a Read of
   an image inside a plain-style dataset, of an executed notebook in `notebooks/quick/`, and of an
   image file under `notebooks/`. The hook does not count; Claude keeps and states the count.
   Write, Edit, Grep, Glob and shell commands on images stay denied.
6. **Unchanged:** no image, crop or figure with patient images is copied, saved, committed or sent
   anywhere ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md): plain data never leaves machine01); committed text holds only what the task
   needs, with no identifiers or text read from an image. Agents do not read images unless their
   task says so.
7. **Accepted exposure:** an image Claude reads reaches Anthropic's API as part of the conversation.
   Full frames may carry burned-in patient text (names, dates). It cannot be taken back afterwards.

## Consequences

- Rule text: `CLAUDE.md` (patient-data section). Hook and tests: `guard_patient_data.py`,
  `tests/test_guard_patient_data.py`. DEC-052 stays, with its image rule replaced by this one.
- Not changed, wait for the user (guard files): the line in `.claude/skills/quicknote/SKILL.md` that
  says never to open the executed notebook, and the agent files that repeat the old image rule.
- Cost to reverse: the rule is switched off by reverting this decision and the hook change; images
  already read stay with the API.

## Reverted (2026-12-10)

The user reverted this decision on 2026-12-10. The code repo commit 28ae3c5 undoes the merge
5b9ca33 in all seven files (`CLAUDE.md`, the hook `guard_patient_data.py` and its tests, the data and
exp agent files, the quicknote skill and `docs/command-policy.md`). The image rule of
[DEC-052](DEC-052-privacy-covers-images-tables-readable-after-asking.md) (patient privacy covers the
images only) holds again: Claude never opens, displays, renders or describes an image, and images
never reach Anthropic's API.
