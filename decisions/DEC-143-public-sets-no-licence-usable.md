---
id: DEC-143
title: Public sets with no licence stated count as published and usable
status: accepted
area: [datasets]
created: 2026-12-01
from: [DIS-078]
related: [DEC-141, DEC-142, DEC-117, DEC-063]
superseded_by:
---
# DEC-143: Public sets with no licence stated count as published and usable

## Context

[DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md) point 5 (licence and trust) and
[DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md) point 4 (trust and licence) record
the licence of BEHSOF and of the Kaggle uploads as "not checked", and the licence of TN3K and the
Chinese report sets as "none stated". The open question of
[DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4 (commercial or
non-commercial use) is not settled. On 2026-12-01 the user said about BEHSOF: "it's public paper.
so okay to use. regard all datasets with no licence citation as public paper and okay to use."
The lead session noted that, legally, a set published with no licence gives no explicit permission
(the default is all rights reserved), so the rule rests on the user's reading.

## Decision

1. A public ultrasound set that is published (with a paper or on a public host) and states no
   licence, or whose licence could not be checked, is treated as usable by the project, by the
   user's reading. Its record says "no licence stated; usable under DEC-143" (or "licence not
   checked; usable under DEC-143").
2. A set that does state a licence keeps that licence's terms (for example non-commercial, or
   share-alike for adapted copies).
3. This settles the use question only. It does not change the trust notes of DEC-141 point 5 and
   DEC-142 point 4 (label quality and origin), the storage rules of DEC-141 point 2, or the open
   commercial-use question of DEC-117 point 4.
4. The Bangladesh NAFLD set stays in the common box public folder (user, 2026-12-01: "Okay"),
   marked low trust as before.

## Consequences

- BEHSOF and the Kaggle uploads are usable; the [TASK-339](../../backlog/tasks/task-339%20-%20Download-the-epic-4-disease-label-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-142.md) records (disease-label sets) apply point 1.
- The [TASK-338](../../backlog/tasks/task-338%20-%20Download-the-four-epic-4-fatty-liver-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-141.md) records (fatty liver sets) keep "not checked"; a later edit may add "usable under
  DEC-143".
