---
id: DEC-169
title: Writing rule - the glossary's term where one exists, never a general word alone, and the 7 Cs of letter writing; a bullet in "Writing to the user" of CLAUDE.md
status: accepted
area: [workflow]
created: 2026-12-03
from: [DIS-096]
related: [DEC-021, DEC-073, DEC-095, DEC-106, DEC-168]
superseded_by:
---
# DEC-169: Writing rule - glossary terms, no general word alone, the 7 Cs

**Status: accepted.** The user gave the instruction on 2026-12-03 and said yes to the bullet's text
the same day.

## Context

A research assistant session (`/assist`) reported the proposed mission of epic 9 (breast ultrasound
diagnosis; [DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md), the epic 9 mission) with the
words "source", "set", "group", "test part" and "reader". The user had to ask what each one meant.
The global glossary (`docs/glossary/global-glossary.md`) already had exact terms for four of them:
datasource, public set (a kind of datasource), datasource group and test split. "Reader" collided
with the training reader of the code. The user then said: "be more specific with the terms you use
(use glossary if exists), and avoid general words (as in glossary rule)", "Respect 7C rules of good
letter writing", "You can record this as a rule".

Two existing rules come close and do not cover it. Point 2 (a coined name is descriptive and
specific) of [DEC-073](DEC-073-how-new-terms-are-coined.md) (how new terms are coined) bans a
general word as the whole of a coined name; it says nothing about ordinary prose. The bullet "no
internal words without a meaning given" of [DEC-095](DEC-095-writing-to-the-user-section-in-claude-md.md)
(the "Writing to the user" section of CLAUDE.md) asks for plain words in messages to the user, which
a session can read as "avoid the glossary's terms".

## Decision

1. **The glossary's term where one exists.** In every text (messages to the user, records, docs,
   task text, prompts), a thing that has a term in the global glossary or in the terms file of the
   research epic is called by that term, with a few words of its meaning at first use
   ([DEC-106](DEC-106-references-carry-a-reminder-and-coined-names-pass-a-returning-reader-test.md),
   references carry a reminder).
2. **Never a general word alone.** A general word (set, group, part, source, type, and the list in
   point 2 of DEC-073) does not stand alone for a specific thing: the text says which one
   ("datasource group", "test split", "public set").
3. **The 7 Cs.** Each message is checked against the 7 Cs of letter writing: complete, concise,
   considerate, concrete, clear, courteous, correct. The user gave the name and no list; this list
   is the session's reading (the business-letter list, not verified against a source), and the user
   may replace it.
4. **The plain-words bullet stays for workflow words.** "Agent" and not "writer", "files it
   changes" and not "touches", "3 of 4 checks met" and not "AC 3/4" still hold in messages to the
   user. Point 1 is about the things the research is about (data, labels, splits, models, metrics).
5. **Where it is written.** One bullet in "Writing to the user" of CLAUDE.md, with the text the
   user approved: "Use the glossary's term where one exists, with a few words of its meaning at
   first use. Never use a general word alone (set, group, part, source, type): say which one. Check
   each message against the 7 Cs: complete, concise, considerate, concrete, clear, courteous,
   correct."

## Consequences

- Every session and every agent reads the bullet, since CLAUDE.md is always loaded.
- A session looks its nouns up in the glossary before it writes a report or a record. A field term
  that collides with a glossary term gets a qualifier and a row in the epic's terms file, as "human
  reader" did for epic 9.
- Older records keep their words. DEC-168 (the epic 9 mission) was moved to the glossary's terms at
  its acceptance; [DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md) (the epic 9 mission discussion) and the task titles of epic 9 carry a note
  instead.
- The terms focus of the reviewer agent can flag a general word used alone in changed lines.
