---
id: DEC-163
title: Epic 2 first index run - the other-organs search skips the Portuguese, French, Turkish and Chinese queries; applies DEC-135 point 3
status: accepted
area: [datasets]
created: 2026-12-03
from: []
related: [DEC-135, DEC-146, DEC-162, DEC-096]
superseded_by:
---
# DEC-163: Epic 2 other-organs search in four languages

## Context

[TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run) finished its liver search on 2026-12-02: 60 queries in eight languages, 95 new
datasources. By query language, new datasources were: English 67, Latin 24, Spanish 5,
Indonesian 4, French 1, Portuguese 0, Turkish 0, Chinese 0 (all Chinese queries get HTTP 400 from
Universe search and are skipped). A datasource found in two languages counts in both. Universe
search rate-limits at about 1 request per 10 s or faster, so the run spaces search requests at
least 20 s apart (about 22 s a request measured). [DEC-135](DEC-135-epic2-query-list-staged-ultrasound-check-validation.md)
(epic 2 query list) point 3 says queries that add nothing are dropped after their values are known.

## Decision

The user accepted this on 2026-12-03 (lead session, epic 2), answering "yes" to the lead's question.

1. **Other organs: four languages.** In the first index run, the search chunk for the other organs
   (the last chunk, the user's lowest priority, 412 queries) skips the Portuguese, French, Turkish
   and Chinese queries. English, Latin, Spanish and Indonesian queries run.
2. **Priority topics keep all eight languages.** The liver (done), gallbladder and bile duct,
   kidney and general chunks run in all eight languages.
3. **Applies DEC-135 point 3** on the values of one chunk (liver); the config's query list is not
   changed. The run's scratch chunk config for the other organs carries the cut.

## Consequences

- About 1,400 fewer search requests, about 9 hours at the measured pace (estimate, unverified).
- The skipped queries can run later; the search log resumes without repeating any request.
- Risk: liver is one sample; other organs may behave differently. The run report gives new
  datasources per language for every chunk, so a later decision can restore the languages.
- Alternative not taken: keep all eight languages everywhere.
