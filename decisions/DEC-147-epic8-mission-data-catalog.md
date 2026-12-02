---
id: DEC-147
title: Epic 8 mission - one data catalog of data assets, their copies, status and relations
status: accepted
area: [datasets]
created: 2026-12-02
from: [DIS-082]
related: [DEC-044, DEC-053, DEC-074, DEC-081, DEC-117, DEC-131]
superseded_by:
---
# DEC-147: Epic 8 mission, one data catalog

## Context

Data now comes from project dataset 261023 (own datasources), epic 2 (Roboflow Universe scraping,
[DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md)) and epic 4 (public
ultrasound datasets, [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md)). One image can
occur in several of them, and one source can be built from another. Each epic keeps its own tables,
and the only cross-source relation today is the datasource group of
[DEC-044](DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) (datasources joined by a shared
image hash), inside one project dataset. The user asked for one central index and protocol
(2026-12-02, [DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md)).

## Decision

The user accepted this on 2026-12-02 (consult session, DIS-082).

1. **Mission.** Build and keep a **data catalog** (proposed term, DIS-082 question Q1): one index of
   every data asset of the project (datasources, images, samples, dataset versions, labeling
   projects, sample files, super-datasets), with
   - a project-wide identifier per asset (catalog URI);
   - the asset's copies: where it is stored, in which style or format;
   - its given and computed attributes (keywords, URL, licence, fingerprints, Qwen results), with
     the method and version of each computed one;
   - its status, as an append-only history of events linked to board tasks;
   - its relations to other assets (structure, lineage, identity, affinity, labeling);
   - a catalog spec (the protocol: who writes which rows, when) and a data access layer (code that
     reads an asset from the best copy allowed on the machine).
2. **What it serves.** The reference for data engineering: dedup (epic 2, epic 4), building
   labeling projects, splits that keep related sources together (epics 1, 3, 5, 7), the
   super-dataset of DEC-117 point 3 (a training set combined at runtime from several datasets),
   status reports and licence audits.
3. **Steps.** (1) concepts and terms; (2) data model; (3) storage and access; (4) protocol and the
   widened datasource group rule; (5) first fill from the existing tables and records; (6) the data
   tasks read the catalog. Each step ends with a DEC.
4. **Rules kept.** The patient-data rules of CLAUDE.md, [DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md) (plain data never leaves machine01),
   [DEC-052](DEC-052-privacy-covers-images-tables-readable-after-asking.md) (images are patient data), [DEC-053](DEC-053-table-naming-and-preservation.md) (a written table is not changed) and [DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) (where
   scraped Universe data may be stored) all hold. Catalog rows are tables: they stay in their
   privacy zone (proposed term: the places a row may be stored under these rules) and never go into
   git; the spec and the code do.
5. **Flexible and scalable.** A new asset kind, attribute method or relation type is a new row
   value, not a new system. The store must hold at least the images of all indexed sources (order of
   a million image rows; a rough estimate, not counted).

### When the epic is done

| # | Outcome | Shown by |
|---|---|---|
| D1 | Concepts, terms and the UML model accepted | a DEC; glossary rows |
| D2 | Data model, storage and protocol accepted | DECs; the catalog spec doc |
| D3 | The catalog filled from 261023, the epic 2 index and the epic 4 public sets | a report of counts per kind, zone and status |
| D4 | Dedup, split and labeling project building read the catalog | the tasks that moved; one split made from catalog groups |
| D5 | The data access layer reads an asset by URI on machine01 and on the GPU box | a test on synthetic data and one logged read on each |

Table 1. Outcomes of epic 8.

## Consequences

- New global terms wait for the user's answer to DIS-082 question Q1; the widened datasource
  (DIS-082 question Q2) needs its own DEC, as it changes [DEC-074](DEC-074-project-dataset-and-public-image-collection.md) point 1 (a public image
  collection is not a datasource).
- The epic status page `research_notes/epics/epic8-data-catalog.md` and the terms file are made
  with this acceptance (`docs/glossary/epic8-data-catalog.md`); tasks carry the board label `epic8`.
