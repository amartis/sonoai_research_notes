---
id: DEC-178
title: Epic 2 Chinese queries off the Universe API search route (it strips CJK characters); other routes to try; amends DEC-166 point 3
status: accepted
area: [datasets]
created: 2026-12-09
from: []
related: [DEC-166, DEC-163, DEC-135, DEC-096, DEC-146]
superseded_by:
---
# DEC-178: Epic 2 Chinese queries off the API search route

## Context

[DEC-166](DEC-166-epic2-search-daily-cap-other-organs-en-la.md) (epic 2 search daily cap and
other-organs languages) point 3 kept the Chinese queries of
[DEC-135](DEC-135-epic2-query-list-staged-ultrasound-check-validation.md) (epic 2 query list) in
play: every Chinese query had got HTTP 400 from Universe search, the cause was not known, and the
run was to probe it. In
[TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run) on 2026-12-04, 4 probe requests to the API search route (page 1) gave:

| Probe | Answer |
|---|---|
| A multi-character Chinese disease name | HTTP 400, "Query contained no valid search terms after sanitization."; hint: only alphanumeric characters, spaces and search operators are supported |
| The same name plus " ultrasound" | HTTP 200, 11 hits, the same 11 as the plain query "ultrasound" |
| The plain query "ultrasound" (reference) | HTTP 200, 11 hits |
| One Chinese character (liver) | HTTP 400, the same text as the first probe |

*Table 1: the four Chinese probes of TASK-211 on the Universe API search route, 2026-12-04. Every
request carried correct UTF-8 percent-encoding.*

The API search route removes Chinese characters before it searches, so a Chinese query either fails
or searches only its Latin words. The Universe website search accepts the same character (the user
checked it by hand on 2026-12-03), but the website is not an official API route
([DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md), epic 2
retrieval path, official routes only).

## Decision

The user accepted this on 2026-12-09 (lead session, epic 2), answering "yes, but I recommend
trying other routes" to the lead's question.

1. **No Chinese queries on the API search route.** discover does not send queries in Chinese
   characters to Universe search; their 0 new datasources in the run report are marked "not
   searchable", not "nothing found".
2. **Other routes are tried**, each first as a small probe within the daily search cap of DEC-166
   point 1, and reported with the new datasources it adds:
   a. **Pinyin** (Chinese written in Latin letters) forms of the priority disease names (fatty
      liver, other liver diseases, gallbladder, kidney), on the API search route.
   b. **Search operators with Chinese values** (`class:`, `tag:`), on the API search route; likely
      stripped too, so 2 to 4 probe requests only.
   c. **Similar-project suggestions** (`like:`, the suggestion round) seeded from catalog
      datasources whose name, classes or description hold Chinese characters.
   d. **Routes outside DEC-096** (the website search, a web search engine with a site filter): not
      used until the lead reads the terms of the route and the user accepts a separate decision.
3. **Amends DEC-166 point 3** (Chinese is not dropped by choice). The Chinese queries stay in the
   config, so a route that works can run them later.

## Consequences

- Routes a to c cost a few search requests each (estimate, unverified); the TASK-211 run reports
  their values.
- Risk: Chinese-only datasources stay unfound if no route works; the report says so.
- Alternative not taken: drop Chinese with no further routes.
