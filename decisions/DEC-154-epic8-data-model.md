---
id: DEC-154
title: Epic 8 data model - natural datasource keys, frozen registration hash for images, per-kind plus shared append-only tables, value lists, matching rules
status: accepted
area: [datasets]
created: 2026-12-02
from: [DIS-083]
related: [DEC-147, DEC-148, DIS-082, DEC-044, DEC-053, DEC-081, DEC-131]
superseded_by:
---
# DEC-154: Epic 8 data model

## Context

Step 2 (data model) of epic 8, the data catalog epic
([DEC-147](DEC-147-epic8-mission-data-catalog.md), mission;
[DEC-148](DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md), concepts and terms). The
draft, its reading of the epic 2 index and dedup code, and the scenario check are in
[DIS-083](../discussions/DIS-083-epic8-data-model.md) (epic 8 data model discussion).

## Decision

The user accepted this on 2026-12-02 (consult session, DIS-083: "ok" to questions Q1 to Q3 and to
the value lists and matching rules).

1. **Catalog URI.** `sonoai:<kind>/<local id>`, local ids as DIS-083 Table 1. Rows that are not
   assets (asset copies, relations, catalog events, computed attributes) get a row id in their
   table and no catalog URI.
2. **Datasource key.** A natural key `<origin>/<external ref>` (`roboflow/<workspace>/<project>`,
   `public/<short name>`, `own/dsidNNNN`), known at registration and never changed. The 4-digit
   `datasource_id` stays an attribute given at import into a project dataset; point 3 of
   [DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md) (what one Roboflow
   datasource is) is unchanged.
3. **Image key.** The registration hash: `md5_c3` of the image as our code decoded it when the image
   was first registered, then frozen. For dataset version 261023 it is `np_md5_c3_current`. Other
   hashes (the source's `np_md5_c3`, the file MD5, dHashes, a later decoder's `md5_c3`) are computed
   attributes. Equal registration hash means one image row with several image memberships.
4. **Sample key.** Image key plus crop box in pixels (rule 1 of
   [DEC-044](DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), cirrhosis sample set).
5. **Tables.** One table per asset kind with typed columns for its given attributes and one `extra`
   column (a JSON map) for new ones; an image membership table; four shared tables: asset copies,
   computed attributes, relations, catalog events; one table per embedding method. Layout as
   DIS-083 Figure 1.
6. **Append-only.** Every table only gets new rows, each with `recorded_at`; the current state is
   the latest row per key, computed as a view. This keeps
   [DEC-053](DEC-053-table-naming-and-preservation.md) (a written table is never changed).
7. **Value lists.** Places, datasource statuses, asset copy statuses, relation types (with their
   leak flag) and relation review states as DIS-083 section 3. A new value is added to the catalog
   spec, not a new table.
8. **Matching rules** (the computation side of dedup, [DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md) section 10):
   1. exact image match: equal registration hash;
   2. near image match: 64-bit dHash within 4 bits (epic 2's `max_hamming`), a `near_duplicate_of`
      relation with the distance as score;
   3. "about 100%" datasource containment means at least 95%; from a 50-image shortlist
      ([DEC-131](DEC-131-epic2-partial-image-index-50-then-all.md), epic 2 partial image index) a
      relation is asserted only when the Wilson 95% CI lower end is at least 80% (at least 46 of 50
      images found), and confirmed on the full image index or by a person;
   4. leak: one shared image (exact or near) puts two datasources in one datasource group.
9. **Prose name.** The list of candidate Universe datasources in epic 2's code (`catalog.jsonl`)
   is called "the epic 2 candidate list" in text; code names stay.

## Consequences

- Rule 4 of point 8 widens the datasource group of DEC-044 rule 2 (exact hash only, inside one
  project dataset) to near matches and to every registered datasource. It applies to splits made
  from the catalog only after step 4 (protocol) decides how splits read it; existing sample files
  and splits are not changed.
- Epic 2's dedup (point 6 of DEC-081, dedup with `dedup_unit`) holds until step 4 moves it onto the
  catalog's relations.
- Step 3 (storage and access) decides the file form, the places per privacy zone, the data access
  layer interface and the merge rhythm of the append-only files.
