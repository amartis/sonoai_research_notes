---
id: DEC-164
title: Epic 2 adds the scan-quality query "ultrasound view classification" in Spanish and Indonesian; applies DEC-162 point 2
status: accepted
area: [datasets]
created: 2026-12-03
from: []
related: [DEC-162, DEC-163, DEC-135, DEC-146]
superseded_by:
---
# DEC-164: Epic 2 view-classification query in Spanish and Indonesian

## Context

[DEC-162](DEC-162-epic2-scan-quality-queries.md) (epic 2 scan-quality queries, English only)
point 2 adds translations only if the English queries add datasources. In
[TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md)
(first index run) on 2026-12-02 the six queries found 18 new datasources: 17 from
`ultrasound view classification`, 1 from `echocardiography view`, 0 from the other four. In the
liver search the only modern languages besides English that added datasources were Spanish (5)
and Indonesian (4) ([DEC-163](DEC-163-epic2-other-organs-four-languages.md), other organs in four
languages).

## Decision

The user accepted this on 2026-12-03 (lead session, epic 2), answering "ok" to the lead's
recommendation.

1. **Two translated queries.** discover adds `clasificación de vistas de ultrasonido` (Spanish)
   and `klasifikasi tampilan USG` (Indonesian) to the scan-quality queries. The other five
   scan-quality queries stay English only.
2. **Run once in the first index run**, as a small extra search chunk after the gallbladder and
   bile duct chunk; then added to `configs/scraping/roboflow_universe.yaml` by a small task.
3. **Applies DEC-162 point 2.**

## Consequences

- About 20 search requests, about 8 minutes at the measured pace (estimate, unverified).
- Relevance for these queries is by the ultrasound word (DEC-162 point 1). The relevance include
  list holds `usg\b` but no Spanish ultrasound word (`ultrasonido`, `ecografía`), so Spanish hits
  pass the hit-text check ([DEC-146](DEC-146-epic2-relevance-on-search-hit-text-before-metadata.md))
  only if their text also has a word the list knows. The run reports how many fail; [TASK-394](../../backlog/tasks/task-394%20-%20Epic-2-relevance-the-ultrasound-include-list-has-no-non-English-ultrasound-words-ecograf%C3%ADa-ultrasonido-%C3%A9chographie-ultrassom-...-so-translated-general-queries-may-fail-the-hit-text-check.md) (non-English ultrasound words in the relevance list, Triage)
  asks whether the include list needs non-English ultrasound words.
- Alternative not taken: no translations.
