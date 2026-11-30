---
id: DEC-131
title: Epic 2 partial image index - 50 random images per datasource first, all images later only for datasources that pass the ultrasound threshold when dedup works per image
status: accepted
area: [datasets]
created: 2026-11-30
from: [DIS-075]
related: [DEC-081, DEC-096, DEC-053, DIS-041]
superseded_by:
---
# DEC-131: Epic 2 partial image index, 50 per datasource then all

## Context

[DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) points 4 and 6 (the
image index and dedup of epic 2, Roboflow Universe scraping) left the index size to [TASK-203](../../backlog/tasks/task-203%20-%20Decide-epic-2-partial-image-index-images-per-datasource-all-or-a-shortlist-how-the-shortlist-is-drawn-index-table-names-and-format-DEC-081-points-4-and-6.md).
Each indexed image costs one request under the fetch budget of
[DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 10
(about 20,000 requests a day). The 2026-10-23 discover run left 216 candidate datasources.

## Decision

The user accepted this on 2026-11-30 (consult session, [DIS-075](../discussions/DIS-075-epic2-image-index-ultrasound-check-licences.md)).

1. **First pass: a shortlist of 50 images per datasource**, drawn at random with a fixed seed
   (a config value) from the whole R7 listing, all splits together. A datasource with 50 images
   or fewer gives all of them. The shortlist feeds the ultrasound check ([DEC-132](DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md)) and dedup by
   datasource. About 216 x 50 = 10,800 image requests, about half a day under the budget.
2. **Second pass: all images**, only for datasources that pass the ultrasound threshold
   ([TASK-212](../../backlog/tasks/task-212%20-%20Decide-ultrasound-sample-encounter-rate-threshold-from-the-histogram-of-the-first-index-run-DEC-081-outcome-D2.md), DEC-081 outcome D2), and only when dedup works per image (`dedup_unit` image).
   With `dedup_unit` datasource the shortlist is enough.
3. **Each index row records how it was drawn**: the pass (shortlist or full) and the seed.
4. **No image bytes are kept by the index step.** It decodes in memory for the fingerprints
   (DEC-096 point 4); the store step fetches the kept images again. (Claude's choice, a detail
   inside the task; reversible.)
5. **Index tables**: parquet under the scraping root, a new file for changed content, never
   edited in place ([DEC-053](DEC-053-table-naming-and-preservation.md)); names
   in the convention's order, for example a datasource table and an image-index table with a
   date version. Columns: the fields of DEC-081 Table 2 as amended by DEC-096 point 4, plus
   point 3 above.

## Consequences

- [TASK-206](../../backlog/tasks/task-206%20-%20Epic-2-datasource-index-keyword-and-similar-project-discovery-partial-image-index-with-np_md5_c3-dHash-embedding-and-image-URL-versioned-index-tables-under-the-scraping-root-synthetic-tests-DEC-081.md) (index step) gets points 1 to 5; TASK-203 goes to Review.
- [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) (first index run) runs the first pass only; the second pass belongs to [TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md)
  (dedup and store run), after TASK-212 (threshold).
- Alternatives not taken: all images at once (most requests spent on datasources the check
  drops); 20 images first (rate per datasource in steps of 5%).
