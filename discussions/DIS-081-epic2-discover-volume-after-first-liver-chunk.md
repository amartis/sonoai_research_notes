---
id: DIS-081
title: Epic 2 discover volume after the first liver chunk of the first index run
status: concluded
created: 2026-12-02
outcomes: [DEC-146]
related: [DEC-135, DEC-096, DEC-081, DEC-145]
---
# DIS-081: Epic 2 discover volume after the first liver chunk

## Question

The first index run, [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md), started discover on machine01 on 2026-12-02, liver queries first
(the user's priority order). It stopped after 7 of the 60 liver queries. Should discover go on as
planned?

## What the run showed (aggregates, from the run agent's log and fetch ledger)

- 7 queries used 62 search requests, about 8.9 pages per query; the stale-page stop almost never
  triggered.
- Distinct projects grew from 104 (the general liver query) to 466 after 5 disease queries: about
  70 new projects per query.
- The 7th query, a Chinese disease name, got HTTP 400 from Universe search. The code did not catch
  it, so discover stopped with a traceback, and the hits of the 6 queries before it were lost
  (search hits are written only after the last query).
- Pace: about 34 s per search request on average, about 11.5 s per R7 listing request (cause of
  the slow search unverified).
- Extrapolated discover volume: about 5,300 search and about 35,000 metadata requests, against
  25,900 in total in the high column of the volume plan (unverified estimate).
- The image listing of the 216 datasources already in the catalog went on and stayed within the
  plan's request range give or take 40% more pages.

## Options considered

- **Wait for fixes, then rerun discover (chosen).** [TASK-354](../../backlog/tasks/task-354%20-%20Epic-2-discover-one-search-query-answered-with-HTTP-400-stops-the-whole-discover-run-with-a-traceback-skip-and-count-that-query-instead-seen-on-a-Chinese-disease-query-in-TASK-211.md) (skip and count a query that gets an
  HTTP 4xx), [TASK-325](../../backlog/tasks/task-325%20-%20Epic-2-discover-keep-search-results-as-it-goes-so-a-stopped-search-phase-resumes-without-repeating-requests.md) (keep search hits as discover goes) and [TASK-355](../../backlog/tasks/task-355%20-%20Epic-2-discover-filter-search-hits-by-relevance-on-the-hits-own-text-before-the-metadata-request-so-loose-disease-query-hits-do-not-cost-one-request-each-TASK-211-volume-finding.md) (relevance on the hit's own
  text before metadata, [DEC-146](../decisions/DEC-146-epic2-relevance-on-search-hit-text-before-metadata.md)).
- **Run now on English and Latin only.** About 170 queries; still stops on any HTTP 400; departs
  from the [DEC-135](../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md) query list.

## Conclusion

The user accepted the lead's recommendation on 2026-12-02: DEC-146 (relevance on the hit's own
text, failed hits kept and counted), and the three fixes run in the order TASK-354, TASK-325,
TASK-355 (they change the same files). TASK-211 reruns discover after they are merged.

## Open questions

- Why Universe search answers about 34 s per request; TASK-355 adds a pace line to the log.
- Whether every Chinese query gets HTTP 400 (only one was tried).
