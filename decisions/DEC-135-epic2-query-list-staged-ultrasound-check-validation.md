---
id: DEC-135
title: Epic 2 query list in eight languages from the label taxonomy, a 5-then-50 ultrasound check, and how the check is validated; amends DEC-131 point 1 and DEC-132 point 5
status: accepted
area: [datasets]
created: 2026-11-30
from: [DIS-075]
related: [DEC-081, DEC-096, DEC-131, DEC-132, DEC-035, DEC-042]
superseded_by:
---
# DEC-135: Epic 2 query list, 5-then-50 ultrasound check, check validation

## Context

After [DEC-131](DEC-131-epic2-partial-image-index-50-then-all.md) (image index, 50 per
datasource) and [DEC-132](DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md)
(ultrasound check by a pay-per-call Qwen3-VL-8B API), the user widened the search keywords of
epic 2 (Roboflow Universe scraping): echocardiogram, the disease names of the organs and of the
project's labels, in Latin, English and other languages
([DIS-075](../discussions/DIS-075-epic2-image-index-ultrasound-check-licences.md), "Follow-up").
The committed label list `configs/data/label_taxonomy.yaml` holds 53 disease names over 18
organs, so no table is read. Disease-name queries bring many datasources that are not
ultrasound; at 50 images each, 1,000 of them would cost about 50,000 requests (about 2.5 days
under the fetch budget of [DEC-096](DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) point 10).

## Decision

The user accepted this on 2026-11-30 (consult session, DIS-075).

1. **Query list.** Besides the current queries: `echocardiogram`; the disease names of
   `configs/data/label_taxonomy.yaml`; and common ultrasound-diagnosed diseases of the organs
   in that file. Each in English, Latin, Spanish, Portuguese, French, Chinese, Turkish and
   Indonesian (Claude's guess at languages common on Universe, unverified). Claude drafts the
   translations into the scraping config; they are general medical words, not table data.
   **No mammography** (the user: X-ray, excluded).
2. **Relevance.** A hit from a disease query passes the keyword filter as a "maybe" hit when its
   project text matches the disease or its organ (in any of the languages); it then goes through
   the thumbnail check and the ultrasound check like any other "maybe" hit.
3. **Report per query and language.** Discover reports, per query and per language, the hits
   and the new datasources it adds. Languages and queries that add nothing are dropped later by
   the user, after the values.
4. **5-then-50 ultrasound check (amends DEC-131 point 1 and DEC-132 point 5).** The seeded
   shortlist order is kept; the check first looks at its first 5 images. Only a datasource with
   at least 1 of the 5 called ultrasound gets the other 45 checked and its 50 images
   fingerprinted. The rate of a datasource that stops at 5 is reported over its 5 images, marked
   as first-stage only.
5. **Prompt.** The check starts from the Qwen3-VL work already done on the project (the B-mode
   box prompt and reply parsing of `sonoai.labeling.ai_annotator`, [DEC-035](DEC-035-qwen3-vl-second-annotator-on-gpu-box.md)),
   widened to any ultrasound mode (DEC-132 point 6).
6. **Validation, two parts.** (a) A free proxy in the first index run's report: the rate
   histogram of datasources whose own text says ultrasound, beside that of the "maybe" ones.
   (b) Before the threshold decision, the user looks at about 100 scraped images in Label Studio
   on machine01, half called ultrasound and half not; the agreement counts go in the record.
   Scraped images may sit on machine01 under the scraping root
   ([DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) point 2).

## Consequences

- A new method task writes the query list and the relevance rule (points 1 to 3).
- [TASK-206](../../backlog/tasks/task-206%20-%20Epic-2-datasource-index-keyword-and-similar-project-discovery-partial-image-index-with-np_md5_c3-dHash-embedding-and-image-URL-versioned-index-tables-under-the-scraping-root-synthetic-tests-DEC-081.md) (index step) fingerprints the 50 only for datasources that pass the first stage;
  [TASK-207](../../backlog/tasks/task-207%20-%20Epic-2-ultrasound-check-step-Qwen-on-sampled-images-per-datasource-ultrasound-sample-encounter-rate-aggregate-histogram-report-synthetic-tests-with-a-fake-model-DEC-081-point-5.md) (ultrasound check step) runs the two stages; [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) (first index run) reports per
  query and language, the first-stage counts and the proxy of point 6a.
- A new data task prepares the spot-check of point 6b; [TASK-212](../../backlog/tasks/task-212%20-%20Decide-ultrasound-sample-encounter-rate-threshold-from-the-histogram-of-the-first-index-run-DEC-081-outcome-D2.md) (threshold) waits for it.
- Alternatives not taken: 50 images for every datasource (wins if datasources often mix a few
  ultrasound images among many others); English and Latin only (wins if Universe search matches
  English text only; the per-language report shows it); the proxy alone.
