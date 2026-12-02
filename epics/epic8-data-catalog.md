# Epic 8: data catalog

| Header | |
|---|---|
| State | active; steps 1 (concepts and terms) and 2 (data model) done, step 3 (storage and access) next |
| Last updated | 2026-12-02, consult session on the epic 8 data model ([DIS-083](../discussions/DIS-083-epic8-data-model.md), epic 8 data model discussion) |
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
| Step 3: storage and access (append-only parquet per privacy zone read through DuckDB recommended; data access layer interface) | open | DIS-082 section 8 |
| Step 4: protocol (who writes which rows, when) and the wider datasource group rule | open | - |
| Step 5: first fill from existing tables and records | open | - |
| Step 6: data tasks read the catalog | open | - |

Table: decision points of epic 8.

## Tasks

<!-- epic-status:tasks:begin -->
No board task carries the label epic8.
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
No task of epic 8 is In Progress, in Review or claimed.
<!-- epic-status:active:end -->

## Next

1. A consult session on step 3 (storage and access): file form and places per privacy zone, the
   data access layer interface, the merge rhythm of the append-only files.
2. Then the board tasks for the catalog code (`sonoai.catalog`) and step 4 (protocol).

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
4. Terms: global glossary section "Data catalog", then `docs/glossary/epic8-data-catalog.md`.
5. Code and configs: none yet.
