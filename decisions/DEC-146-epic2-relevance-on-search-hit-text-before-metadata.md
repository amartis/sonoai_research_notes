---
id: DEC-146
title: Epic 2 discover judges relevance on the search hit's own text before the project metadata request; failed hits are kept and counted; amends DEC-135 point 2 and DEC-096 point 7
status: accepted
area: [datasets]
created: 2026-12-02
from: [DIS-081]
related: [DEC-135, DEC-096, DEC-081]
superseded_by:
---
# DEC-146: Epic 2 relevance on the search hit's own text, before metadata

## Context

In [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run) on 2026-12-02, Roboflow Universe search matched the liver disease queries
loosely: about 9 pages and about 70 new projects per query
([DIS-081](../discussions/DIS-081-epic2-discover-volume-after-first-liver-chunk.md), discover volume).
discover asks the project metadata (R4, one request per project) of every hit before the
relevance rule of [DEC-135](DEC-135-epic2-query-list-staged-ultrasound-check-validation.md)
point 2 (a disease-query hit is a "maybe" hit when its project text names the disease or its
organ). For the 577 disease queries this would be about 35,000 metadata requests (estimate,
unverified), most of them for projects that then fail relevance.

## Decision

The user accepted this on 2026-12-02 (lead session, epic 2).

1. **Relevance on the hit's own text first.** discover applies the DEC-135 point 2 relevance rule
   to the text the search hit itself carries (its name and the other text fields of the search
   answer) before it asks the project metadata. Only hits that pass get the metadata request.
2. **Failed hits are kept and counted, not dropped.** Hits that fail this first check are written
   to a list under the scraping root (Universe refs and the query that found them; a new
   versioned file, [DEC-053](DEC-053-table-naming-and-preservation.md) (tables are not changed) rules), and counted per query and per
   language in the report. A later run may ask their metadata if the check proves too strict.
3. **Amends DEC-135 point 2** (where relevance is judged) **and [DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 7** (the counts per
   candidate source): the report gives, per source and per query, candidates found, failed on hit
   text, asked metadata, passed the filters, passed the ultrasound check.
4. **Measured, not assumed.** The first run with this rule reports how many hits had too little
   text to judge (for example an empty description), so the user can see whether point 1 cuts
   too much.

## Consequences

- [TASK-355](../../backlog/tasks/task-355%20-%20Epic-2-discover-filter-search-hits-by-relevance-on-the-hits-own-text-before-the-metadata-request-so-loose-disease-query-hits-do-not-cost-one-request-each-TASK-211-volume-finding.md) (relevance on hit text before metadata, method) carries this; it
  runs after [TASK-354](../../backlog/tasks/task-354%20-%20Epic-2-discover-one-search-query-answered-with-HTTP-400-stops-the-whole-discover-run-with-a-traceback-skip-and-count-that-query-instead-seen-on-a-Chinese-disease-query-in-TASK-211.md) (skip a failing search query) and [TASK-325](../../backlog/tasks/task-325%20-%20Epic-2-discover-keep-search-results-as-it-goes-so-a-stopped-search-phase-resumes-without-repeating-requests.md) (keep search hits as discover
  goes), which change the same files.
- TASK-211 reruns discover after the three tasks are merged.
- Alternative not taken: keep asking the metadata of every hit (about 35,000 requests, at least
  2 UTC days at the daily cap and possibly weeks at the measured pace).
