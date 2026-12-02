---
id: DEC-162
title: Epic 2 discover adds six English scan-quality queries (image quality, standard plane, view classification); amends DEC-135 point 1
status: accepted
area: [datasets]
created: 2026-12-02
from: []
related: [DEC-135, DEC-146, DEC-096, DEC-081]
superseded_by:
---
# DEC-162: Epic 2 scan-quality queries

## Context

On 2026-12-02 the user set the topic priority for epic 2 (Roboflow Universe scraping): hepatic
steatosis, other liver diseases, datasources with segmentation masks, scan quality classifiers,
gallbladder, kidney diseases. The query list of
[DEC-135](DEC-135-epic2-query-list-staged-ultrasound-check-validation.md) (epic 2 query list,
point 1: general ultrasound queries plus disease names in eight languages) has no query for scan
quality classifiers, so such datasources are found only when another query brings them up. The
lead asked in the epic 2 lead session whether to add scan-quality queries; the user answered "yes".

## Decision

The user accepted this on 2026-12-02 (lead session, epic 2).

1. **Six queries, English only, for now.** discover adds to its general queries:
   `ultrasound image quality`, `ultrasound quality assessment`, `ultrasound standard plane`,
   `ultrasound view classification`, `ultrasound artifact`, `echocardiography view`.
   Each contains an ultrasound word, so their hits pass relevance by the ultrasound word as for the
   other general queries (DEC-135 point 2 and [DEC-146](DEC-146-epic2-relevance-on-search-hit-text-before-metadata.md),
   relevance on the hit's own text, apply unchanged).
2. **Other languages after the values.** As in DEC-135 point 3 (report per query and language;
   queries that add nothing are dropped after the values), the first index run reports hits and
   new datasources per scan-quality query. Translations into the other seven languages of DEC-135
   are added only if the English queries add datasources (a later decision).
3. **Order in the first index run.** In [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
   (first index run) the scan-quality queries run after the liver queries and before the
   gallbladder queries, by the user's priority.
4. **Amends DEC-135 point 1** (the query list).

## Consequences

- A small task adds the six queries to `configs/scraping/roboflow_universe.yaml`; the TASK-211
  discover rerun picks them up (a resumed search pass asks queries the config gained, [TASK-325](../../backlog/tasks/task-325%20-%20Epic-2-discover-keep-search-results-as-it-goes-so-a-stopped-search-phase-resumes-without-repeating-requests.md)).
- Cost: about 6 queries of up to 10 search pages each, so at most about 60 search requests,
  plus the metadata requests of hits that pass the hit-text check (estimate, unverified).
- Alternative not taken: the six queries in all eight languages at once (about 48 queries); it
  would cost about 8 times the search requests before we know whether English finds anything.
