# Epic 8: data catalog

| Header | |
|---|---|
| State | active; steps 1 to 3 (concepts, data model, storage and access) decided; code tasks [TASK-370](../../backlog/tasks/task-370%20-%20Epic-8-data-catalog-core-catalog-spec-YAML-and-doc-append-only-part-file-writer-with-spec-and-privacy-zone-checks-current-state-and-history-views-compact-with-lock-check-and-report-commands-synthetic-tests-DEC-156.md) to [TASK-372](../../backlog/tasks/task-372%20-%20Epic-8-data-access-layer-open_image-and-open_bytes-by-catalog-URI-from-the-plain-copy-on-machine01-or-the-enc1-store-in-memory-synthetic-tests-DEC-156-point-8.md) on the board; step 4 (protocol) next |
| Last updated | 2026-12-02, consult session on epic 8 storage and access ([DIS-088](../discussions/DIS-088-epic8-storage-and-access.md), epic 8 storage and access discussion) |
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
| D4 | Dedup, split and labeling project building read the catalog | the tasks that moved; one split made from catalog groups |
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
- **Serves epics [1](epic1-upper-abdomen-anatomy.md), [3](epic3-spot-liver-diseases.md),
  [5](epic5-liver-hepatitis.md) and [7](epic7-gallbladder-diseases.md)** (the training epics):
  splits that keep related sources together (a wider datasource group rule, step 4).

## Points

| Point | State | Record |
|---|---|---|
| Mission and the six steps | decided | [DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md) |
| Step 1: concepts, six global terms, every origin is a datasource, catalog depth | decided | [DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md) |
| Epic 8 terms (catalog spec, given and computed attribute, catalog event, image membership, external labeling project, datasource containment and overlap) | approved 2026-12-02 | [DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md), terms file |
| Dedup as identity and similarity computed per image by the catalog; the drop-or-group choice per use | matching rules decided; moving epic 2 dedup onto them is step 4 | DIS-082 section 10, [DEC-154](../decisions/DEC-154-epic8-data-model.md) point 8 |
| Step 2: data model (natural datasource keys, frozen registration hash for images, per-kind plus shared append-only tables, value lists, matching rules) | decided | [DEC-154](../decisions/DEC-154-epic8-data-model.md) |
| Step 3: storage and access (append-only parquet part files per privacy zone, DuckDB on machine01, data access layer through plain or enc1 copies, scraped-zone rows count as epic 2 index tables under [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md)) | decided; code in TASK-370 (catalog core), [TASK-371](../../backlog/tasks/task-371%20-%20Epic-8-data-catalog-relation-views-exact-and-near-image-matches-datasource-containment-with-Wilson-interval-overlap-and-datasource-groups-synthetic-tests-DEC-154-point-8.md) (relation views), TASK-372 (data access layer) | [DEC-156](../decisions/DEC-156-epic8-storage-and-access.md) |
| Step 4: protocol (who writes which rows, when) and the wider datasource group rule | open | - |
| Step 5: first fill from existing tables and records | open | - |
| Step 6: data tasks read the catalog | open | - |

Table: decision points of epic 8.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-370 (Epic 8 data catalog core: catalog spec YAML and doc, append-only part-file writer with spec and privacy-zone checks, current-state and history views, compact with lock, check and report commands; synthetic tests (DEC-156)) | In Progress | its work |
| TASK-371 (Epic 8 data catalog relation views: exact and near image matches, datasource containment with Wilson interval, overlap and datasource groups; synthetic tests (DEC-154 point 8)) | To Do | dependency TASK-370 is In Progress; touches overlap In Progress TASK-370 |
| TASK-372 (Epic 8 data access layer: open_image and open_bytes by catalog URI from the plain copy on machine01 or the enc1 store in memory; synthetic tests (DEC-156 point 8)) | To Do | dependency TASK-370 is In Progress; touches overlap In Progress TASK-370 |

*Table: the 3 board tasks labelled epic8, 3 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-370 (Epic 8 data catalog core: catalog spec YAML and doc, append-only part-file writer with spec and privacy-zone checks, current-state and history views, compact with lock, check and report commands; synthetic tests (DEC-156)) | dev02 | none found | - | - | - |

*Table: work in progress on epic 8, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. `/lead` can take TASK-370 (epic 8 catalog core); TASK-371 (relation views) and TASK-372 (data
   access layer) follow it.
2. A consult session on step 4 (protocol): which step writes which rows and when, how epic 2's
   dedup and the split code read the catalog, the encrypted extract for training machines
   ([DEC-156](../decisions/DEC-156-epic8-storage-and-access.md) point 9), then the first fill
   (step 5).

## Open issues

- Epic 2's store run ([TASK-213](../../backlog/tasks/task-213%20-%20Epic-2-dedup-and-store-run-fingerprint-the-project-dataset-images-on-machine01-dedup-the-eligible-Universe-datasources-store-what-is-kept-dataset-style-record-with-counts-licences-and-attribution-DEC-081-outcomes-D3-to-D5.md), epic 2 dedup and store run) may come before the catalog exists; it
  keeps the dedup of point 6 of DEC-081 (epic 2 dedup) until step 4 moves it onto the catalog.
- The wider datasource group (DEC-154 point 8 rule 4: near matches and all registered datasources)
  reaches splits only after step 4 decides how splits read the catalog.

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
5. Terms: global glossary section "Data catalog", then `docs/glossary/epic8-data-catalog.md`.
6. Code and configs: none yet; planned `src/sonoai/catalog/`, `configs/catalog/spec.yaml`, `docs/catalog/spec.md` (TASK-370).
