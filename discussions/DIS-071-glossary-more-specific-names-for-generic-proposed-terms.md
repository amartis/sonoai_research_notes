---
id: DIS-071
title: Glossary - more specific names for generic proposed terms
status: concluded
created: 2026-11-30
outcomes: []
related: [DIS-045, DEC-073, DEC-087, DEC-081, DEC-083, DEC-096, DEC-112, DEC-114]
---
# DIS-071: Glossary - more specific names for generic proposed terms

## Question

The user found some open rows of the glossary proposals file (`docs/glossary/proposals.md`)
too generic and proposed longer names. Which names do the glossary terms take?

## Options considered

The naming rules are those of [DEC-073](../decisions/DEC-073-how-new-terms-are-coined.md) (how new terms are coined). The user listed seven terms,
with a proposed name for six (none for "URL list"). For "called present" the user proposed
"inferred presence score": "call" reads as a software engineering word, inferring is the
natural machine learning word, and "score" matches "image-level class score". The consult
session advised against "score": the thing named is a yes/no output (the score is at or above a
threshold fixed on validation), and the score itself is the image-level class score. It advised
"predicted" because "inferred" already means "deduced, not recorded" in the global glossary's
labeling-task order link.

Table 1. Global terms: the proposal of DEC-073 point 4. All three recur in docs or code
(screen 1a); no glossary term seen for the meaning (1b); the plain phrase is too long to repeat
(1c).

| Name chosen | Phrase it replaces | Other name considered |
|---|---|---|
| presigned URL list | list of signed S3 download links, such as those for one encrypted dataset | RunPod download URL list |
| GPU box run lock | lock that lets only one run use the GPU box's GPU | GPU lock |
| survivor checkpoint | checkpoint not yet removed by another in its selection group | surviving checkpoint |

## Conclusion

The user accepted the session's recommendations on 2026-11-30 ("ok").

Table 2. The seven rows filed. Epic 2 is Roboflow Universe scraping; epic 3 is spot liver
diseases.

| Row | Name proposed in the row | Name filed | Scope |
|---|---|---|---|
| T219-2 | URL list | presigned URL list | global |
| T243-1 | run lock | GPU box run lock | global |
| T288-2 | survivor | survivor checkpoint | global |
| T234-5 | export copy | Roboflow export copy | epic 2 |
| T200-1 | fetch budget | Roboflow fetch budget | epic 2 |
| T286-1 | image-level score | image-level class score | epic 3 |
| T287-1 | called present | predicted presence (predicted present, predicted absent) | epic 3 |

Table 3. Seven related rows renamed but **not filed**: only the name was decided. The rows stay
open, their meaning and scope are not reviewed.

| Row | Old name | New name |
|---|---|---|
| T234-4 | augmented copy | Roboflow augmented copy |
| T287-4 | secondary survivor | secondary survivor checkpoint |
| T288-3 | near-copy | near-copy checkpoint |
| T200-2 | work period | Roboflow fetch work period |
| T200-3 | trouble rule | Roboflow fetch back-off rule |
| T200-4 | volume plan | Roboflow fetch volume estimate |
| T184-2 | Bar | Epic 1 pass levels |

[TASK-309](../../backlog/tasks/task-309%20-%20Use-the-new-glossary-names-in-docs-code-comments-and-report-headings-DIS-071-term-renames.md) (use the new glossary names in docs, code comments and report headings) carries both
tables into the rest of the repo. Code identifiers stay, and records keep their wording. No DEC:
no rule changes.

## Open questions

The other open rows of the proposals file wait for a later consult session, as do the meaning
and scope of the rows in Table 3.
