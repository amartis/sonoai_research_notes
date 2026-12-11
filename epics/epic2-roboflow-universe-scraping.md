# Epic 2: Roboflow Universe scraping

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-12-09, consult session of [DIS-102](../discussions/DIS-102-epic4-storage-rule-and-epic2-boundary.md) (epic 4 storage rule and boundary with epic 2) |
| Mission DEC | [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) (mission of epic 2) |
| Terms file | [epic2-roboflow-universe-scraping.md](../../docs/glossary/epic2-roboflow-universe-scraping.md) |
| Board label | `epic2` |

## Goal and bar

A scraper that indexes ultrasound datasources on Roboflow Universe, checks that they are ultrasound, removes duplicates and stores the kept images and labelings ([DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md)). The epic has outcomes instead of a score bar. Bringing a stored datasource into a project dataset is not part of it.

| Outcome | What shows it |
|---|---|
| D1 | an index of datasources, each with its share of checked images called ultrasound |
| D2 | the user's threshold on that share, in a decision record |
| D3 | a report of what duplicate removal kept and dropped |
| D4 | kept images and labelings stored, with a manifest, licences and attribution |
| D5 | one logged run of the same script on machine01 and on an AWS EC2 server |

Table: the outcomes of [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md). No record shows any of them reached yet.

## Serves and uses

No record states that this epic serves or draws on another epic. **Boundary with [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets), [DEC-180](../decisions/DEC-180-epic4-epic2-boundary-by-download-host.md): epic 2 owns what is downloaded from Roboflow Universe, under DEC-082 (scraped Universe data stored plain in named places); epic 4 owns every other host. For a set on both, epic 4 downloads the original; the Roboflow copy stays an epic 2 datasource, linked as a duplicate in the data catalog (epic 8).

## Points

| Point | State | Record or task |
|---|---|---|
| Plain storage of scraped data in a private S3 bucket | decided | [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) |
| How Roboflow is studied before building | decided | [DEC-090](../decisions/DEC-090-epic2-roboflow-know-how-sub-epic.md) |
| Retrieval routes, terms reading, download limits | decided | [DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) |
| Partial image index: 50 random images per datasource, then all for datasources that pass | decided | [DEC-131](../decisions/DEC-131-epic2-partial-image-index-50-then-all.md) |
| Ultrasound check: Qwen3-VL-8B by a pay-per-call API that gets the public image URL; amends DEC-082 point 2 | decided | [DEC-132](../decisions/DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md) |
| Licences and labels: every licence stored and flagged, labels as R8 JSON | decided | [DEC-133](../decisions/DEC-133-epic2-licences-store-all-flagged-r8-json-labels.md) |
| Query list in eight languages from the label taxonomy (no mammography), 5-then-50 ultrasound check, validation by a proxy and the user's spot-check | decided | [DEC-135](../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md) |
| Qwen check on a GPU-box local server (image bytes from machine01, in memory only); amends DEC-132 point 10 and DEC-082 point 2; OpenRouter stays a config choice | decided | [DEC-145](../decisions/DEC-145-epic2-qwen-check-on-gpu-box-local-server.md) |
| Threshold on the ultrasound share (D2) | parked until the first index run | [TASK-212](../../backlog/tasks/task-212%20-%20Decide-ultrasound-sample-encounter-rate-threshold-from-the-histogram-of-the-first-index-run-DEC-081-outcome-D2.md) |

Table: points of epic 2.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-211 (Epic 2 first index run: discover, image index and ultrasound check over Universe; aggregate report with the histogram of the ultrasound sample encounter rate for the user (DEC-081 outcome D1)) | In Progress | its work |
| TASK-525 (Epic 2 Qwen check: shrink very large images before the local server) | In Progress | its work |
| TASK-213 (Epic 2 dedup and store run: fingerprint the project dataset images on machine01, dedup the eligible Universe datasources, store what is kept; dataset-style record with counts, licences and attribution (DEC-081 outcomes D3 to D5)) | To Do | dependency TASK-212 is Parked; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-359; touches overlap In Progress TASK-362; touches overlap In Progress TASK-483; touches overlap In Progress TASK-491; touches overlap In Progress TASK-523 |
| TASK-324 (Epic 2 spot-check of the ultrasound check: about 100 scraped images (half called ultrasound, half not) in a Label Studio project on machine01 for the user, agreement counts in a record (DEC-135 point 6b)) | To Do | dependency TASK-211 is In Progress; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-359; touches overlap In Progress TASK-362; touches overlap In Progress TASK-483; touches overlap In Progress TASK-491; touches overlap In Progress TASK-523 |
| TASK-394 (Epic 2 relevance: the ultrasound include list has no non-English ultrasound words (ecografía, ultrasonido, échographie, ultrassom, ...), so translated general queries may fail the hit-text check) | Triage | triage; touches overlap In Progress TASK-525 |
| TASK-395 (Epic 2 discover: general queries are all tagged English, so the Spanish and Indonesian view-classification queries of DEC-164 are reported as English) | Triage | triage; touches overlap In Progress TASK-525 |
| TASK-411 (Epic 2 index run: run the breast queries of the query list (discover and partial image index) and report the breast datasources by class names, annotation type, licence and image count, for the epic 9 data decision (DEC-081, DEC-168)) | Triage | triage; no touches: line |
| TASK-212 (Decide: ultrasound sample encounter rate threshold, from the histogram of the first index run (DEC-081 outcome D2)) | Parked | a decision to unpark it; dependency TASK-211 is In Progress; dependency TASK-324 is To Do; label needs-decision |
| TASK-200 (Roboflow API check for epic 2: per-image listing with image ids and URLs, per-image embedding vectors, similar-project suggestions; client methods, README findings, synthetic tests (DEC-081)) | Done | - |
| TASK-201 (Private S3 bucket for scraped Universe images by CloudFormation: all Block Public Access settings, server-side encryption, TLS-only policy, access for claude-agent only (DEC-082)) | Done | - |
| TASK-202 (Rule and guard texts for DEC-082: CLAUDE.md plain-data exception for scraped Universe data, command-policy D1, patient-data hook check, services.md, scraping package docstring, m-4 milestone text) | Done | - |
| TASK-203 (Decide: epic 2 partial image index - images per datasource (all or a shortlist), how the shortlist is drawn, index table names and format (DEC-081 points 4 and 6)) | Done | - |
| TASK-204 (Decide: epic 2 ultrasound check - Qwen model, where it runs (GPU box through machine01, an EC2 GPU instance, or CPU) and images checked per datasource; a new DEC if it adds a place for plain scraped images (DEC-081 point 5, DEC-082 rule 2)) | Done | - |
| TASK-205 (Decide: epic 2 licences and labelings - allowed Universe licences, how attribution is kept, which export format is stored (DIS-041 open questions 4 and 5)) | Done | - |
| TASK-206 (Epic 2 datasource index: keyword and similar-project discovery, partial image index with np_md5_c3, dHash, embedding and image URL, versioned index tables under the scraping root; synthetic tests (DEC-081)) | Done | - |
| TASK-207 (Epic 2 ultrasound check step: Qwen on sampled images per datasource, ultrasound sample encounter rate, aggregate histogram report; synthetic tests with a fake model (DEC-081 point 5)) | Done | - |
| TASK-208 (Epic 2 dedup step: against the project dataset (np_md5_c3 exact, dHash near; project fingerprints on machine01 only) and between Universe datasources, dedup_unit datasource or image, kept and dropped counts; synthetic tests (DEC-081 point 6)) | Done | - |
| TASK-209 (Epic 2 store step: download the images and labelings of what dedup kept to the scrape bucket or a local folder under the scraping root, with a manifest, resumable; refuses any other destination; synthetic tests with a fake S3 (DEC-081, DEC-082)) | Done | - |
| TASK-210 (Epic 2 scraper EC2 instance: CloudFormation instance and role with access to the scrape bucket only, Roboflow API key in a secret store, start and stop through the aws agent, one test run (DEC-081 point 7, DEC-082)) | Done | - |
| TASK-234 (Epic 2 know-how sub-epic: how Roboflow Universe serves images, per-image metadata (embedding), labels and the original unaugmented images, in docs/scraping/roboflow/ (parent of TASK-234.01 to TASK-234.07; DEC-090)) | Done | - |
| TASK-234.01 (Epic 2 know-how 1: Roboflow REST API from its docs - project, version, image search, image details, exports, similar projects (DEC-090)) | Done | - |
| TASK-234.02 (Epic 2 know-how 2: Roboflow Python SDK source map - the REST call behind each relevant SDK method, hidden parameters, undocumented endpoints (DEC-090)) | Done | - |
| TASK-234.03 (Epic 2 know-how 3: Universe web app map from its public HTML and JavaScript - backend routes behind each view, auth; no browser, no images (DEC-090)) | Done | - |
| TASK-234.04 (Epic 2 know-how 4: live check of per-image metadata on up to 5 public projects - listing, image details, labels, embedding, similar projects; no image bytes (DEC-090)) | Done | - |
| TASK-234.05 (Epic 2 know-how 5: original unaugmented images - spot augmented versions, fetch a project's source images, compare in memory with a version export (DEC-090)) | Done | - |
| TASK-234.06 (Epic 2 know-how 6: Roboflow limits, terms and licences - free-key quotas, terms on automated access and undocumented endpoints, licence field (DEC-090)) | Done | - |
| TASK-234.07 (Epic 2 know-how 7: summary README with the recommended route per need, a scraping row in the context map, open choices for TASK-235 (DEC-090)) | Done | - |
| TASK-235 (Decide: epic 2 retrieval path - routes for image listing, per-image metadata and embedding, labels, original unaugmented images and similar projects; any undocumented route at all (DEC-090 point 5)) | Done | - |
| TASK-247 (Scraping config: max_pages_per_query 30 exceeds the documented 10-page cap of Universe search; align the config and the discover loop (found in TASK-234.06)) | Done | - |
| TASK-252 (Roboflow fingerprint step: dHash also on the EXIF-orientation-applied image, image format from the first bytes (TASK-234.05 finding)) | Done | - |
| TASK-280 (Roboflow CLI steps: build the client from the scraping config, under its fetch budget and daily request counts) | Done | - |
| TASK-320 (Rule and guard texts for DEC-132: the epic 2 model API as a place that sees scraped Universe images (CLAUDE.md DEC-082 paragraph, command-policy D1, services.md, scraping README)) | Done | - |
| TASK-323 (Epic 2 query list: echocardiogram and disease names of the label taxonomy in eight languages, relevance rule for disease-query hits, hits per query and language (DEC-135)) | Done | - |
| TASK-325 (Epic 2 discover: keep search results as it goes, so a stopped search phase resumes without repeating requests) | Done | - |
| TASK-326 (Add pyarrow to the main dependencies (requirements.txt and pyproject.toml): the epic 2 image index writes parquet tables (also covers TASK-348)) | Done | - |
| TASK-330 (Roboflow discover with --refresh --suggest --skip-keywords saves an empty catalog over the old one) | Done | - |
| TASK-350 (Decide: accept, change or drop DEC-145 (epic 2 Qwen check on a GPU-box local server instead of OpenRouter)) | Done | - |
| TASK-351 (Epic 2 GPU-box Qwen server: Qwen3-VL-8B quantised behind an OpenAI-compatible server on the GPU box localhost, SSH tunnel script on machine01, VRAM and seconds per image on synthetic images (DEC-145)) | Done | - |
| TASK-352 (Epic 2 Qwen check: a local backend (api_base on localhost, always image bytes, no OpenRouter privacy block), backend recorded in the run record; synthetic tests with a fake server (DEC-145)) | Done | - |
| TASK-353 (Rule and guard texts for DEC-145: the GPU box as an inference-only place for scraped Universe images (CLAUDE.md DEC-082 paragraph, command-policy D1, services.md)) | Done | - |
| TASK-354 (Epic 2 discover: one search query answered with HTTP 400 stops the whole discover run with a traceback; skip and count that query instead (seen on a Chinese disease query in TASK-211)) | Done | - |
| TASK-355 (Epic 2 discover: filter search hits by relevance on the hit's own text before the metadata request, so loose disease-query hits do not cost one request each (TASK-211 volume finding)) | Done | - |
| TASK-360 (Epic 2: count the datasources that pass the ultrasound check per candidate source and per discover query (last count of DEC-146 point 3)) | Done | - |
| TASK-361 (Epic 2 discover: workspace suggestions already carry the project metadata keys, so their metadata request may be skipped) | Done | - |
| TASK-368 (Epic 2 thumbnail check never measures workspace-listing suggestions, so their maybe-tier datasources stay pending and never pass the filters) | Done | - |
| TASK-390 (Epic 2 discover: add the six English scan-quality queries of DEC-162 to the scraping config) | Done | - |
| TASK-393 (Epic 2 discover: add the Spanish and Indonesian view-classification queries of DEC-164 to the scraping config) | Done | - |

*Table: the 47 board tasks labelled epic2, 8 open and 39 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-211 (Epic 2 first index run: discover, image index and ultrasound check over Universe; aggregate report with the histogram of the ultrasound sample encounter rate for the user (DEC-081 outcome D1)) | dev01 | claude/dev01/exp-t211-index-run | 2026-12-10 07:30 | yes | no next step in the last note; it begins: [dev01/exp-t211-index-run] Step 7 (Qwen check, batch 1): done, started early by a bug of mine. The chain's own 'waiting ... |
| TASK-525 (Epic 2 Qwen check: shrink very large images before the local server) | dev01 | none found | - | - | - |

*Table: work in progress on epic 2, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. The build tasks of the scraper steps: [TASK-206](../../backlog/tasks/task-206%20-%20Epic-2-datasource-index-keyword-and-similar-project-discovery-partial-image-index-with-np_md5_c3-dHash-embedding-and-image-URL-versioned-index-tables-under-the-scraping-root-synthetic-tests-DEC-081.md) (index step), then [TASK-207](../../backlog/tasks/task-207%20-%20Epic-2-ultrasound-check-step-Qwen-on-sampled-images-per-datasource-ultrasound-sample-encounter-rate-aggregate-histogram-report-synthetic-tests-with-a-fake-model-DEC-081-point-5.md) (ultrasound check step, by the model API of DEC-132), [TASK-208](../../backlog/tasks/task-208%20-%20Epic-2-dedup-step-against-the-project-dataset-np_md5_c3-exact-dHash-near-project-fingerprints-on-machine01-only-and-between-Universe-datasources-dedup_unit-datasource-or-image-kept-and-dropped-counts-synthetic-tests-DEC-081-point-6.md) (dedup step) and [TASK-209](../../backlog/tasks/task-209%20-%20Epic-2-store-step-download-the-images-and-labelings-of-what-dedup-kept-to-the-scrape-bucket-or-a-local-folder-under-the-scraping-root-with-a-manifest-resumable-refuses-any-other-destination-synthetic-tests-with-a-fake-S3-DEC-081-DEC-082.md) (store step); [TASK-280](../../backlog/tasks/task-280%20-%20Roboflow-CLI-steps-build-the-client-from-the-scraping-config-under-its-fetch-budget-and-daily-request-counts.md) (client built from the scraping config) and [TASK-201](../../backlog/tasks/task-201%20-%20Private-S3-bucket-for-scraped-Universe-images-by-CloudFormation-all-Block-Public-Access-settings-server-side-encryption-TLS-only-policy-access-for-claude-agent-only-DEC-082.md) (private bucket) can start now.
2. [TASK-320](../../backlog/tasks/task-320%20-%20Rule-and-guard-texts-for-DEC-132-the-epic-2-model-API-as-a-place-that-sees-scraped-Universe-images-CLAUDE.md-DEC-082-paragraph-command-policy-D1-services.md-scraping-README.md) (rule and guard texts for DEC-132: the model API as a place that sees scraped images), which the user merges; the user makes the model API account and key.
3. [TASK-211](../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) (first index run: 50 images per datasource, ultrasound check, histogram), then TASK-212 (threshold decision).

## Open issues

- [DIS-041](../discussions/DIS-041-epic2-roboflow-universe-scraping.md) (epic 2 discussion) is still open.
- Terms Q6 (missing licence) and Q7 (non-commercial use) are not answered: DEC-133 (licences) stores and flags instead, until a datasource is brought into a project dataset.
- Whether the model API provider can fetch Roboflow image URLs is checked only if a run uses the OpenRouter backend (DEC-132); the GPU-box backend always sends bytes (DEC-145).
- Whether epic 2's datasources will serve epic 1 or epic 3 is not stated by any record.

## Scope map

Read in this order.

1. Mission: [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md).
2. Accepted decisions: [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md), [DEC-090](../decisions/DEC-090-epic2-roboflow-know-how-sub-epic.md), [DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md), [DEC-131](../decisions/DEC-131-epic2-partial-image-index-50-then-all.md), [DEC-132](../decisions/DEC-132-epic2-ultrasound-check-qwen3-vl-8b-pay-per-call-api-url-only.md), [DEC-133](../decisions/DEC-133-epic2-licences-store-all-flagged-r8-json-labels.md), [DEC-135](../decisions/DEC-135-epic2-query-list-staged-ultrasound-check-validation.md).
3. Dataset records: none.
4. Terms: [epic 2 terms](../../docs/glossary/epic2-roboflow-universe-scraping.md).
5. Code, configs and docs: `src/sonoai/scraping/roboflow/` ([README](../../src/sonoai/scraping/roboflow/README.md)), `configs/scraping/roboflow_universe.yaml`, [Roboflow study](../../docs/scraping/roboflow/README.md).
