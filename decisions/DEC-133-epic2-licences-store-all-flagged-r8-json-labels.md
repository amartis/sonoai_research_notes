---
id: DEC-133
title: Epic 2 licences and labels - the store step keeps every licence, including an empty one, and flags it; attribution in the manifest; labels as R8's own JSON
status: accepted
area: [datasets]
created: 2026-11-30
from: [DIS-075]
related: [DEC-081, DEC-082, DEC-096, DIS-041]
superseded_by:
---
# DEC-133: Epic 2 licences stored and flagged, labels as R8 JSON

## Context

[TASK-205](../../backlog/tasks/task-205%20-%20Decide-epic-2-licences-and-labelings-allowed-Universe-licences-how-attribution-is-kept-which-export-format-is-stored-DIS-041-open-questions-4-and-5.md) (epic 2, Roboflow Universe scraping) left open which Universe licences the store step
accepts, how attribution is kept, and which label form is stored
([DIS-041](../discussions/DIS-041-epic2-roboflow-universe-scraping.md) open questions 4 and 5;
terms Q6 and Q7 of `docs/scraping/roboflow/limits-and-terms.md` section 6).
[DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 5
takes labels from R8 per kept image.

## Decision

The user accepted this on 2026-11-30 (consult session,
[DIS-075](../discussions/DIS-075-epic2-image-index-ultrasound-check-licences.md)): "Everything,
flag it".

1. **Every licence is stored**, including an empty or null one and `BY-NC-SA 4.0`.
   `allowed_licenses` in the scraping config stays empty.
2. **A licence flag per datasource** in the index and the manifest: open (`CC BY 4.0`, `MIT`,
   `Public Domain`, `ODbL v1.0`), non-commercial (`BY-NC-SA 4.0`), missing (empty or null), or
   other (any other string).
3. **Attribution** sits in the manifest, in the scrape bucket or the scraping root only: Universe
   project ref, workspace, licence string, project URL and retrieval date. Committed text gives
   counts per licence flag only ([DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) rule 9.2).
4. **Labels: R8's own JSON**, as returned with `include=annotation`, lossless. COCO or other forms
   are made later from it, when needed.
5. **Terms Q6 and Q7 are not answered here.** Whether flagged data may be used is decided when a
   datasource is brought into a project dataset (DIS-041 open question 6, outside this epic).

## Consequences

- [TASK-209](../../backlog/tasks/task-209%20-%20Epic-2-store-step-download-the-images-and-labelings-of-what-dedup-kept-to-the-scrape-bucket-or-a-local-folder-under-the-scraping-root-with-a-manifest-resumable-refuses-any-other-destination-synthetic-tests-with-a-fake-S3-DEC-081-DEC-082.md) (store step) records the flag and stores R8 JSON; it no longer skips datasources by
  licence. [TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md) (dedup and store run) reports counts per flag. TASK-205 goes to Review.
- Alternatives not taken: store any named licence and skip an empty one (Claude's
  recommendation: Roboflow's docs read an empty licence as "all rights reserved"); open licences
  only (would win if the data may later be used commercially).
