---
id: DEC-166
title: Epic 2 first index run - at most 400 Universe search requests per UTC day, and the other-organs search in English and Latin only; Chinese queries to be investigated, not dropped; amends DEC-163
status: accepted
area: [datasets]
created: 2026-12-03
from: []
related: [DEC-096, DEC-135, DEC-146, DEC-163, DEC-164]
superseded_by:
---
# DEC-166: Epic 2 search daily cap and other-organs languages

## Context

In [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run), Roboflow Universe search answered HTTP 429 (rate limit) with Retry-After over
one hour three times: 1.2 h after 151 searches at 10 s spacing (2026-12-02), 2.2 h after about 500
at 20 s, and 6.4 h after 547 at 30 s (2026-12-03). The waits grow each time. Project-metadata and
image-listing requests were never limited. About 1,950 search requests remained. In the
gallbladder and bile duct search, only English (16) and Latin (2) queries found new datasources;
in the liver search Spanish found 5 and Indonesian 4.

Every Chinese query so far (20 of 20) got HTTP 400 from Universe search and was skipped
([TASK-354](../../backlog/tasks/task-354%20-%20Epic-2-discover-one-search-query-answered-with-HTTP-400-stops-the-whole-discover-run-with-a-traceback-skip-and-count-that-query-instead-seen-on-a-Chinese-disease-query-in-TASK-211.md),
skip and count a failing query). The client encodes the query as UTF-8 (`urllib.parse.urlencode`),
and accented Spanish, Portuguese, French and Turkish queries work, so the cause is not known. The
Chinese count of 0 new datasources is therefore not evidence that Chinese adds nothing.

## Decision

The user accepted points 1 and 2 on 2026-12-03 (lead session, epic 2), answering "ok" to the
lead's two defaults. On Chinese the user said skipping it is not a good idea without strong
support; point 3 records the lead's answer.

1. **Daily cap on search.** At most 400 Universe search requests per UTC day, at least 30 s apart.
   A Retry-After over one hour is waited out (plus 10 min) and the search resumes; at a second
   such wait in one UTC day the search pauses until the next UTC day. The rest of the
   [DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 10
   fetch budget is unchanged.
2. **Other organs in English and Latin only.** The other-organs search runs its English and Latin
   queries; Spanish and Indonesian are dropped too. Amends [DEC-163](DEC-163-epic2-other-organs-four-languages.md)
   point 1 (four languages). Priority topics keep all languages.
3. **Chinese is not dropped by choice.** Universe search refuses the Chinese queries (HTTP 400). The
   run looks for the cause with a few probe requests within the daily cap (the 400 answer's body,
   a Chinese term next to an English word, a single short term). If a form works, the Chinese
   queries of all chunks, other organs included, run in that form by a later decision.

## Consequences

- The rest of the search takes about 3 days (estimate, unverified), against about 5 days with the
  cap alone.
- The search pauses each UTC day after 400 requests; metadata, thumbnail and listing steps can use
  the rest of the day.
- Alternative not taken for point 1: no cap, waiting out each long wait (the waits grew each time).
