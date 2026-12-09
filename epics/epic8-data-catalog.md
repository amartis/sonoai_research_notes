# Epic 8: data catalog

| Header | |
|---|---|
| State | active; steps 1 to 4 (concepts, data model, storage and access, protocol) decided; code and first-fill tasks on the board |
| Last updated | 2026-12-02, epic 6 consult session: [TASK-382](../../backlog/tasks/task-382%20-%20Epic-8-feed-the-epic-6-public-image-match-table-into-the-data-catalog-as-image-match-relations-and-compare-it-with-the-catalogs-own-exact-and-near-matches-DEC-161-rule-6-DEC-159.md) (catalog feed of the epic 6 public match) added under Serves and uses; 2026-12-02, consult session on the epic 8 protocol ([DIS-092](../discussions/DIS-092-epic8-catalog-protocol.md), epic 8 protocol discussion) |
| Mission DEC | [DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md) (mission of epic 8), accepted 2026-12-02 |
| Terms file | `docs/glossary/epic8-data-catalog.md` (eight epic terms); the six global terms are in the global glossary, section "Data catalog" |
| Board label | `epic8` |

## Goal and bar

One **data catalog** (global term: the project's index of every data asset, with its write rules
and a data access layer) that lists every data asset (dataset versions, datasources, images,
samples, labeling projects, sample files, super-datasets), where each is stored (asset copies), its
given and computed attributes, its status history and its relations to other assets. It is the
reference for dedup, labeling project building, splits, status reports and licence audits.

| # | Outcome | Shown by |
|---|---|---|
| D1 | Concepts, terms and the UML model accepted | DEC-148 (done) |
| D2 | Data model, storage and protocol accepted | DECs; the catalog spec doc |
| D3 | The catalog filled from 261023, the epic 2 index and the epic 4 public sets | a report of counts per kind, privacy zone and status |
| D4 | Dedup and labeling project building read the catalog; the datasource groups view is offered to the training epics (DEC-159 point 5) | the tasks that moved |
| D5 | The data access layer reads an asset by catalog URI on machine01 and on the GPU box | a synthetic test and one logged read on each |

Table: outcomes of epic 8 ([DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md) Table 1).

## Serves and uses

- **Uses [epic 2](epic2-roboflow-universe-scraping.md)** (Roboflow Universe scraping): its index
  tables (datasources, partial image index, fingerprints, ultrasound check) are a first source; its
  dedup step (point 6 of [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md),
  epic 2 mission) is to read the catalog's identity and similarity relations later (DIS-082
  section 10, agreed direction).
- **Uses [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): its public set
  records become registered datasources; serves its stage 2 (dedup against 261023, the super-dataset
  of point 3 of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), epic 4 mission).
- **Uses [epic 6](epic6-hepatic-steatosis.md)** (hepatic steatosis): its fingerprint match of the four
  fatty liver public sets to the 261023 images ([TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md), epic 6 public match) is fed into the catalog
  by TASK-382 (epic 8 catalog feed), after the ingest commands and the first fill
  ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 6, epic 6 mission; asked by
  the user on 2026-12-02).
- **Serves epics [1](epic1-upper-abdomen-anatomy.md), [3](epic3-spot-liver-diseases.md),
  [5](epic5-liver-hepatitis.md), [6](epic6-hepatic-steatosis.md) and [7](epic7-gallbladder-diseases.md)** (the training epics): it
  offers the catalog's datasource groups (also joined by near matches and leak-flagged relations) as
  a view. Each training epic decides its own split; epic 8 only recommends considering these groups
  when a split mixes origins ([DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md) point 5, not
  a rule).

## Points

| Point | State | Record |
|---|---|---|
| Mission and the six steps | decided | [DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md) |
| Step 1: concepts, six global terms, every origin is a datasource, catalog depth | decided | [DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md) |
| Epic 8 terms (catalog spec, given and computed attribute, catalog event, image membership, external labeling project, datasource containment and overlap) | approved 2026-12-02 | [DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md), terms file |
| Dedup as identity and similarity computed per image by the catalog; the drop-or-group choice per use | matching rules decided; moving epic 2 dedup onto them is step 4 | DIS-082 section 10, [DEC-154](../decisions/DEC-154-epic8-data-model.md) point 8 |
| Step 2: data model (natural datasource keys, frozen registration hash for images, per-kind plus shared append-only tables, value lists, matching rules) | decided | [DEC-154](../decisions/DEC-154-epic8-data-model.md) |
| Step 3: storage and access (append-only parquet part files per privacy zone, DuckDB on machine01, data access layer through plain or enc1 copies, scraped-zone rows count as epic 2 index tables under [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md)) | decided; code in [TASK-370](../../backlog/tasks/task-370%20-%20Epic-8-data-catalog-core-catalog-spec-YAML-and-doc-append-only-part-file-writer-with-spec-and-privacy-zone-checks-current-state-and-history-views-compact-with-lock-check-and-report-commands-synthetic-tests-DEC-156.md) (catalog core), [TASK-371](../../backlog/tasks/task-371%20-%20Epic-8-data-catalog-relation-views-exact-and-near-image-matches-datasource-containment-with-Wilson-interval-overlap-and-datasource-groups-synthetic-tests-DEC-154-point-8.md) (relation views), [TASK-372](../../backlog/tasks/task-372%20-%20Epic-8-data-access-layer-open_image-and-open_bytes-by-catalog-URI-from-the-plain-copy-on-machine01-or-the-enc1-store-in-memory-synthetic-tests-DEC-156-point-8.md) (data access layer) | [DEC-156](../decisions/DEC-156-epic8-storage-and-access.md) |
| Step 4: protocol (writers, write rules, catalog folder exception to the `derived/` rule, epic 2 through an adapter; splitting left to the training epics, a recommendation only) | decided; ingest commands [TASK-375](../../backlog/tasks/task-375%20-%20Epic-8-catalog-ingest-commands-ingest-dataset-ingest-roboflow-adapter-ingest-public-with-a-public-sources-list-ingest-sample-file-relate-and-review-repeatable-writes-synthetic-tests-DEC-159.md), first fill [TASK-376](../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md) | [DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md) |
| Step 5: first fill from existing tables and records | on the board: TASK-376 (first fill on machine01) | [DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md) |
| Datasource groups: near matches join only above a 5% overlap (Wilson lower bound), amending rule 4 of DEC-154 point 8 after the first fill chained 34 of 72 datasources | decided 2026-12-09; code in [TASK-454](../../backlog/tasks/task-454%20-%20Epic-8-datasource-groups-join-near-matched-datasources-only-above-an-overlap-bar-DEC-185.md) (groups overlap bar) | [DEC-185](../decisions/DEC-185-epic8-near-matches-join-groups-above-5-percent-overlap.md) |
| Step 6: data tasks read the catalog | open | - |

Table: decision points of epic 8.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-376 (Epic 8 first fill of the data catalog on machine01: ingest dataset 261023, the epic 2 index and dedup tables and the epic 4 public sets, check, and a counts-only report including datasource groups by both rules (DEC-159)) | Review | the user's review |
| TASK-454 (Epic 8: datasource groups join near-matched datasources only above an overlap bar (DEC-185)) | Review | the user's review |
| TASK-455 (Epic 8: first fill record version 2 - datasource groups under the DEC-185 overlap bar, counts only) | Review | the user's review |
| TASK-382 (Epic 8: feed the epic 6 public image match table into the data catalog as image match relations, and compare it with the catalog's own exact and near matches (DEC-161 rule 6, DEC-159)) | To Do | dependency TASK-380 is Review; dependency TASK-376 is Review |
| TASK-378 (Epic 8 catalog rules: tag-to-tag mapping with versions, privacy level per datasource with allowed, flagged and refused places, and the loosest zone per origin (DEC-156)) | Triage | triage; no touches: line |
| TASK-370 (Epic 8 data catalog core: catalog spec YAML and doc, append-only part-file writer with spec and privacy-zone checks, current-state and history views, compact with lock, check and report commands; synthetic tests (DEC-156)) | Done | - |
| TASK-371 (Epic 8 data catalog relation views: exact and near image matches, datasource containment with Wilson interval, overlap and datasource groups; synthetic tests (DEC-154 point 8)) | Done | - |
| TASK-372 (Epic 8 data access layer: open_image and open_bytes by catalog URI from the plain copy on machine01 or the enc1 store in memory; synthetic tests (DEC-156 point 8)) | Done | - |
| TASK-375 (Epic 8 catalog ingest commands: ingest-dataset, ingest-roboflow adapter, ingest-public with a public sources list, ingest-sample-file, relate and review; repeatable writes; synthetic tests (DEC-159)) | Done | - |

*Table: the 9 board tasks labelled epic8, 5 open and 4 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-376 (Epic 8 first fill of the data catalog on machine01: ingest dataset 261023, the epic 2 index and dedup tables and the epic 4 public sets, check, and a counts-only report including datasource groups by both rules (DEC-159)) | @data | claude/dev01/data-t376-catalog-fill | 2026-12-09 13:02 | yes, not local | no next step in the last note; it begins: [dev01/data-t376-catalog-fill] Correction: the log is in logs/dev01/catalog-first-fill.md (the earlier note names logs/d... |
| TASK-454 (Epic 8: datasource groups join near-matched datasources only above an overlap bar (DEC-185)) | @method | claude/dev01/method-t454-groups-bar | 2026-12-09 13:37 | yes, not local | no next step in the last note; it begins: [dev01/method-t454-groups-bar] Review fixes: glossary proposal row T454-1 (datasource group overlap bar) added; docs/cat... |
| TASK-455 (Epic 8: first fill record version 2 - datasource groups under the DEC-185 overlap bar, counts only) | @data | claude/dev01/data-t455-groups-v2 | 2026-12-09 13:48 | yes | no next step in the last note; it begins: [dev01/data-t455-groups-v2] Step 1-2: done. 261023: 51 groups, largest 8 (v1: exact 70/3, old rule 33/34); all zones 369... |

*Table: work in progress on epic 8, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. `/lead`: TASK-370 (catalog core), then TASK-371 (relation views) and TASK-372 (data access
   layer), then TASK-375 (ingest commands), then TASK-376 (first fill on machine01, data agent).
2. Step 6 after the first fill: epic 2's dedup reads the catalog views; the encrypted extract for
   training machines when a run needs it (DEC-156 point 9).

## Open issues

- Epic 2's store run ([TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md), epic 2 dedup and store run) may come before the catalog exists; it
  keeps the dedup of point 6 of DEC-081 (epic 2 dedup) until step 6.
- Rule D1 of the command policy ("copies data outside its dataset's derived/ folder") does not name
  the catalog folder exception of DEC-159 point 1; the user may add it (only the user changes the
  policy).

## Scope map

Read in this order.

1. Mission: [DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md).
2. Concepts: [DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md),
   then [DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md) (draft UML in Figure 1,
   attributes Table 2, relations Table 3, scenarios Table 4, storage options Table 5).
3. Data model: [DEC-154](../decisions/DEC-154-epic8-data-model.md), then
   [DIS-083](../discussions/DIS-083-epic8-data-model.md) (keys Table 1, tables Figure 1).
4. Storage and access: [DEC-156](../decisions/DEC-156-epic8-storage-and-access.md), then
   [DIS-088](../discussions/DIS-088-epic8-storage-and-access.md) (places Table 2, interfaces section 4).
5. Protocol: [DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md), then
   [DIS-092](../discussions/DIS-092-epic8-catalog-protocol.md) (writers Table 1, write rules section 2).
6. Terms: global glossary section "Data catalog", then `docs/glossary/epic8-data-catalog.md`.
7. Code and configs: none yet; planned `src/sonoai/catalog/`, `configs/catalog/spec.yaml`, `docs/catalog/spec.md` (TASK-370).
