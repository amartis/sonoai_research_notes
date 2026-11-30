# Epic 2: Roboflow Universe scraping

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-11-26, consult session on [TASK-305](../../backlog/tasks/task-305%20-%20Epic-status-pages-for-epics-1-2-and-3-in-research_notes-epics-from-their-records-and-the-board-epic-3-from-the-2026-11-26-hand-over-note-brought-up-to-date-DEC-123.md) (epic status pages) |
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

No record states that this epic serves or draws on another epic. Its boundary with epic 4 is under Open issues.

## Points

| Point | State | Record or task |
|---|---|---|
| Plain storage of scraped data in a private S3 bucket | decided | [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) |
| How Roboflow is studied before building | decided | [DEC-090](../decisions/DEC-090-epic2-roboflow-know-how-sub-epic.md) |
| Retrieval routes, terms reading, download limits | decided | [DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md) |
| Partial image index | parked | [TASK-203](../../backlog/tasks/task-203%20-%20Decide-epic-2-partial-image-index-images-per-datasource-all-or-a-shortlist-how-the-shortlist-is-drawn-index-table-names-and-format-DEC-081-points-4-and-6.md) |
| Ultrasound check: model, place, images per datasource | parked | [TASK-204](../../backlog/tasks/task-204%20-%20Decide-epic-2-ultrasound-check-Qwen-model-where-it-runs-GPU-box-through-machine01-an-EC2-GPU-instance-or-CPU-and-images-checked-per-datasource-a-new-DEC-if-it-adds-a-place-for-plain-scraped-images-DEC-081-point-5-DEC-082-rule-2.md) |
| Licences and labelings | parked | [TASK-205](../../backlog/tasks/task-205%20-%20Decide-epic-2-licences-and-labelings-allowed-Universe-licences-how-attribution-is-kept-which-export-format-is-stored-DIS-041-open-questions-4-and-5.md) |
| Threshold on the ultrasound share (D2) | parked until the first index run | [TASK-212](../../backlog/tasks/task-212%20-%20Decide-ultrasound-sample-encounter-rate-threshold-from-the-histogram-of-the-first-index-run-DEC-081-outcome-D2.md) |

Table: points of epic 2.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-201 (Private S3 bucket for scraped Universe images by CloudFormation: all Block Public Access settings, server-side encryption, TLS-only policy, access for claude-agent only (DEC-082)) | In Progress | its work |
| TASK-202 (Rule and guard texts for DEC-082: CLAUDE.md plain-data exception for scraped Universe data, command-policy D1, patient-data hook check, services.md, scraping package docstring, m-4 milestone text) | In Progress | its work |
| TASK-200 (Roboflow API check for epic 2: per-image listing with image ids and URLs, per-image embedding vectors, similar-project suggestions; client methods, README findings, synthetic tests (DEC-081)) | Review | the user's review |
| TASK-234.01 (Epic 2 know-how 1: Roboflow REST API from its docs - project, version, image search, image details, exports, similar projects (DEC-090)) | Review | the user's review |
| TASK-234.02 (Epic 2 know-how 2: Roboflow Python SDK source map - the REST call behind each relevant SDK method, hidden parameters, undocumented endpoints (DEC-090)) | Review | the user's review |
| TASK-234.03 (Epic 2 know-how 3: Universe web app map from its public HTML and JavaScript - backend routes behind each view, auth; no browser, no images (DEC-090)) | Review | the user's review |
| TASK-234.04 (Epic 2 know-how 4: live check of per-image metadata on up to 5 public projects - listing, image details, labels, embedding, similar projects; no image bytes (DEC-090)) | Review | the user's review |
| TASK-234.05 (Epic 2 know-how 5: original unaugmented images - spot augmented versions, fetch a project's source images, compare in memory with a version export (DEC-090)) | Review | the user's review |
| TASK-234.06 (Epic 2 know-how 6: Roboflow limits, terms and licences - free-key quotas, terms on automated access and undocumented endpoints, licence field (DEC-090)) | Review | the user's review |
| TASK-234.07 (Epic 2 know-how 7: summary README with the recommended route per need, a scraping row in the context map, open choices for TASK-235 (DEC-090)) | Review | the user's review |
| TASK-247 (Scraping config: max_pages_per_query 30 exceeds the documented 10-page cap of Universe search; align the config and the discover loop (found in TASK-234.06)) | Review | the user's review |
| TASK-252 (Roboflow fingerprint step: dHash also on the EXIF-orientation-applied image, image format from the first bytes (TASK-234.05 finding)) | Review | the user's review |
| TASK-206 (Epic 2 datasource index: keyword and similar-project discovery, partial image index with np_md5_c3, dHash, embedding and image URL, versioned index tables under the scraping root; synthetic tests (DEC-081)) | To Do | dependency TASK-200 is Review; dependency TASK-203 is Parked; dependency TASK-252 is Review |
| TASK-207 (Epic 2 ultrasound check step: Qwen on sampled images per datasource, ultrasound sample encounter rate, aggregate histogram report; synthetic tests with a fake model (DEC-081 point 5)) | To Do | dependency TASK-206 is To Do; dependency TASK-204 is Parked |
| TASK-208 (Epic 2 dedup step: against the project dataset (np_md5_c3 exact, dHash near; project fingerprints on machine01 only) and between Universe datasources, dedup_unit datasource or image, kept and dropped counts; synthetic tests (DEC-081 point 6)) | To Do | dependency TASK-206 is To Do |
| TASK-209 (Epic 2 store step: download the images and labelings of what dedup kept to the scrape bucket or a local folder under the scraping root, with a manifest, resumable; refuses any other destination; synthetic tests with a fake S3 (DEC-081, DEC-082)) | To Do | dependency TASK-208 is To Do; dependency TASK-201 is In Progress; dependency TASK-202 is In Progress; dependency TASK-205 is Parked |
| TASK-210 (Epic 2 scraper EC2 instance: CloudFormation instance and role with access to the scrape bucket only, Roboflow API key in a secret store, start and stop through the aws agent, one test run (DEC-081 point 7, DEC-082)) | To Do | dependency TASK-201 is In Progress; dependency TASK-209 is To Do; touches overlap In Progress TASK-201 |
| TASK-211 (Epic 2 first index run: discover, image index and ultrasound check over Universe; aggregate report with the histogram of the ultrasound sample encounter rate for the user (DEC-081 outcome D1)) | To Do | dependency TASK-206 is To Do; dependency TASK-207 is To Do; touches overlap In Progress TASK-032; touches overlap In Progress TASK-197 |
| TASK-213 (Epic 2 dedup and store run: fingerprint the project dataset images on machine01, dedup the eligible Universe datasources, store what is kept; dataset-style record with counts, licences and attribution (DEC-081 outcomes D3 to D5)) | To Do | dependency TASK-208 is To Do; dependency TASK-209 is To Do; dependency TASK-210 is To Do; dependency TASK-212 is Parked; touches overlap In Progress TASK-032; touches overlap In Progress TASK-197 |
| TASK-234 (Epic 2 know-how sub-epic: how Roboflow Universe serves images, per-image metadata (embedding), labels and the original unaugmented images, in docs/scraping/roboflow/ (parent of TASK-234.01 to TASK-234.07; DEC-090)) | To Do | dependency TASK-234.01 is Review; dependency TASK-234.02 is Review; dependency TASK-234.03 is Review; dependency TASK-234.04 is Review; dependency TASK-234.05 is Review; dependency TASK-234.06 is Review; dependency TASK-234.07 is Review |
| TASK-280 (Roboflow CLI steps: build the client from the scraping config, under its fetch budget and daily request counts) | Triage | triage |
| TASK-203 (Decide: epic 2 partial image index - images per datasource (all or a shortlist), how the shortlist is drawn, index table names and format (DEC-081 points 4 and 6)) | Parked | a decision to unpark it; label needs-decision |
| TASK-204 (Decide: epic 2 ultrasound check - Qwen model, where it runs (GPU box through machine01, an EC2 GPU instance, or CPU) and images checked per datasource; a new DEC if it adds a place for plain scraped images (DEC-081 point 5, DEC-082 rule 2)) | Parked | a decision to unpark it; label needs-decision |
| TASK-205 (Decide: epic 2 licences and labelings - allowed Universe licences, how attribution is kept, which export format is stored (DIS-041 open questions 4 and 5)) | Parked | a decision to unpark it; label needs-decision |
| TASK-212 (Decide: ultrasound sample encounter rate threshold, from the histogram of the first index run (DEC-081 outcome D2)) | Parked | a decision to unpark it; dependency TASK-211 is To Do; label needs-decision |
| TASK-235 (Decide: epic 2 retrieval path - routes for image listing, per-image metadata and embedding, labels, original unaugmented images and similar projects; any undocumented route at all (DEC-090 point 5)) | Done | - |

*Table: the 26 board tasks labelled epic2, 25 open and 1 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-201 (Private S3 bucket for scraped Universe images by CloudFormation: all Block Public Access settings, server-side encryption, TLS-only policy, access for claude-agent only (DEC-082)) | dev02 | none found | - | - | - |
| TASK-202 (Rule and guard texts for DEC-082: CLAUDE.md plain-data exception for scraped Universe data, command-policy D1, patient-data hook check, services.md, scraping package docstring, m-4 milestone text) | @infra | claude/dev01/infra-t202-dec082-rules | 2026-11-26 04:33 | no | no next step in the last note; it begins: [dev01/infra-t202-dec082-rules] Hook checked: no change needed (scraper uploads from Python; Claude calls naming the scr... |
| TASK-200 (Roboflow API check for epic 2: per-image listing with image ids and URLs, per-image embedding vectors, similar-project suggestions; client methods, README findings, synthetic tests (DEC-081)) | @method | none found | - | - | - |
| TASK-234.01 (Epic 2 know-how 1: Roboflow REST API from its docs - project, version, image search, image details, exports, similar projects (DEC-090)) | @method | none found | - | - | - |
| TASK-234.02 (Epic 2 know-how 2: Roboflow Python SDK source map - the REST call behind each relevant SDK method, hidden parameters, undocumented endpoints (DEC-090)) | @method | none found | - | - | - |
| TASK-234.03 (Epic 2 know-how 3: Universe web app map from its public HTML and JavaScript - backend routes behind each view, auth; no browser, no images (DEC-090)) | @method | none found | - | - | - |
| TASK-234.04 (Epic 2 know-how 4: live check of per-image metadata on up to 5 public projects - listing, image details, labels, embedding, similar projects; no image bytes (DEC-090)) | @method | none found | - | - | - |
| TASK-234.05 (Epic 2 know-how 5: original unaugmented images - spot augmented versions, fetch a project's source images, compare in memory with a version export (DEC-090)) | @method | none found | - | - | - |
| TASK-234.06 (Epic 2 know-how 6: Roboflow limits, terms and licences - free-key quotas, terms on automated access and undocumented endpoints, licence field (DEC-090)) | @method | none found | - | - | - |
| TASK-234.07 (Epic 2 know-how 7: summary README with the recommended route per need, a scraping row in the context map, open choices for TASK-235 (DEC-090)) | @method | none found | - | - | - |
| TASK-247 (Scraping config: max_pages_per_query 30 exceeds the documented 10-page cap of Universe search; align the config and the discover loop (found in TASK-234.06)) | @method | none found | - | - | - |
| TASK-252 (Roboflow fingerprint step: dHash also on the EXIF-orientation-applied image, image format from the first bytes (TASK-234.05 finding)) | @method | none found | - | - | - |

*Table: work in progress on epic 2, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. The user's review of the epic 2 tasks listed as Review under Tasks (Roboflow study, API check and two fixes).
2. A consult session on [TASK-203](../../backlog/tasks/task-203%20-%20Decide-epic-2-partial-image-index-images-per-datasource-all-or-a-shortlist-how-the-shortlist-is-drawn-index-table-names-and-format-DEC-081-points-4-and-6.md) (image index), [TASK-204](../../backlog/tasks/task-204%20-%20Decide-epic-2-ultrasound-check-Qwen-model-where-it-runs-GPU-box-through-machine01-an-EC2-GPU-instance-or-CPU-and-images-checked-per-datasource-a-new-DEC-if-it-adds-a-place-for-plain-scraped-images-DEC-081-point-5-DEC-082-rule-2.md) (ultrasound check) and [TASK-205](../../backlog/tasks/task-205%20-%20Decide-epic-2-licences-and-labelings-allowed-Universe-licences-how-attribution-is-kept-which-export-format-is-stored-DIS-041-open-questions-4-and-5.md) (licences).
3. [TASK-201](../../backlog/tasks/task-201%20-%20Private-S3-bucket-for-scraped-Universe-images-by-CloudFormation-all-Block-Public-Access-settings-server-side-encryption-TLS-only-policy-access-for-claude-agent-only-DEC-082.md) (private bucket) and [TASK-202](../../backlog/tasks/task-202%20-%20Rule-and-guard-texts-for-DEC-082-CLAUDE.md-plain-data-exception-for-scraped-Universe-data-command-policy-D1-patient-data-hook-check-services.md-scraping-package-docstring-m-4-milestone-text.md) (rule and guard texts) are In Progress.

## Open issues

- [DIS-041](../discussions/DIS-041-epic2-roboflow-universe-scraping.md) (epic 2 discussion) is still open.
- The boundary with epic 4 (public ultrasound datasets) is not decided: [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4 (open points of the epic 4 mission) says its study left Roboflow-hosted datasets to epic 2.
- Whether epic 2's datasources will serve epic 1 or epic 3 is not stated by any record.

## Scope map

Read in this order.

1. Mission: [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md).
2. Accepted decisions: [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md), [DEC-090](../decisions/DEC-090-epic2-roboflow-know-how-sub-epic.md), [DEC-096](../decisions/DEC-096-epic2-retrieval-path-official-routes-terms-reading-fetch-budget.md).
3. Dataset records: none.
4. Terms: [epic 2 terms](../../docs/glossary/epic2-roboflow-universe-scraping.md).
5. Code, configs and docs: `src/sonoai/scraping/roboflow/` ([README](../../src/sonoai/scraping/roboflow/README.md)), `configs/scraping/roboflow_universe.yaml`, [Roboflow study](../../docs/scraping/roboflow/README.md).
