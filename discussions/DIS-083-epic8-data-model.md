---
id: DIS-083
title: Epic 8 step 2 - data model of the data catalog
status: concluded
created: 2026-12-02
outcomes: [DEC-154]
related: [DEC-147, DEC-148, DIS-082, DEC-044, DEC-053, DEC-081, DEC-131]
---
# DIS-083: Epic 8 step 2, data model of the data catalog

Step 2 of epic 8 (the data catalog epic; mission
[DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md), concepts and terms
[DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md)). Step 1's
discussion, [DIS-082](DIS-082-epic8-data-catalog-concepts.md), left these items for step 2: the
tables and keys, the catalog URI form, the image key, when a datasource gets its `datasource_id`,
value lists for status and relation types, and the thresholds that turn image matches into
datasource relations (DIS-082 section 10). Storage form and places are step 3; this record only
names logical tables.

## What exists today (read for this record)

- **Epic 2 index tables** (`sonoai.scraping.roboflow.index`): a datasource table (Universe ref,
  URL, name, type, created, image counts, licence, classes, versions, how found) and an image table
  (datasource, pass, seed, rank, Universe image id, image URL, split, embedding, `np_md5_c3`,
  dHash and dHash after EXIF orientation, image format, size, the file's own MD5, fetch error).
  Versioned parquet under the scraping root, a new file per changed content ([DEC-053](../decisions/DEC-053-table-naming-and-preservation.md), a written
  table is never changed).
- **Epic 2 dedup** (`sonoai.scraping.roboflow.dedup`): exact match on `np_md5_c3`, near match when
  64-bit dHashes differ in at most `max_hamming` = 4 bits (config), LSH banding (hash bands that
  find candidate pairs fast), fork and merge detection between datasources (`pick_originals`).
  The project fingerprint table (a derived table of a project dataset) holds `np_md5_c3` and both
  dHashes of every project image.
- **Image hashes in 261023** ([plain.md](../../docs/datasets/styles/plain.md)): `np_md5_c3` (as
  given by the source pipeline) and `np_md5_c3_current` (`md5_c3` of the image as decoded now); the
  two can differ, and code keys on the current one. `md5_c3` is the MD5 of the decoded pixels as a
  3-channel array, so it depends on the image decoder.
- **Samples**: identified by image hash plus crop box (rule 1 of
  [DEC-044](../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md), cirrhosis sample
  set).
- **Datasource ids**: 4-digit `datasource_id`, folder `images/dsidNNNN/`, given when a source is
  brought into a project dataset (point 3 of [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md),
  what one Roboflow datasource is).
- **Name clash**: epic 2's code calls its list of candidate Universe datasources a "catalog"
  (`catalog.jsonl`, `catalog.py`). Code names stay ([DEC-073](../decisions/DEC-073-how-new-terms-are-coined.md) point 5, code identifiers are not
  terms); prose should say "the epic 2 candidate list" from now on.

## 1. Keys and catalog URIs

Catalog URI form: `sonoai:<kind>/<local id>` (DEC-148 point 1).

Table 1. Proposed local ids per asset kind.

| Kind | Local id | Example (made up) | Why |
|---|---|---|---|
| datasource | `<origin>/<external ref>` | `roboflow/<workspace>/<project>`, `public/busi-whu`, `own/dsid0004` | A natural key from the origin: readable, no number to hand out, known on the day of registration. `datasource_id` stays an attribute, set at import (question Q1). |
| image | the registration hash: `md5_c3` of the image as our code decoded it when first registered, then frozen | `image/<32 hex>` | Content-based, so the same picture from two origins gets one id; frozen, so a later decoder change cannot move it (question Q2). For 261023: `np_md5_c3_current`. |
| sample | image id plus crop box in pixels | `sample/<image id>/<left>,<top>,<right>,<bottom>` | Rule 1 of DEC-044 (cirrhosis sample set). |
| dataset version | the version | `dataset/261023` | Styles are asset copies (DIS-082 section 1). |
| labeling project | `own/<project_id>`, or `<datasource key>/<annotation name>` for an external one | `labeling-project/own/7` | Own ids exist; an external labeling project belongs to its datasource. |
| sample file, super-dataset | name and version | `sample-file/<name>_v2` | As frozen today (`sonoai-data sample-set freeze`). |

Rows that are not assets (asset copies, relations, catalog events, computed attributes) get a row
id inside their table and no catalog URI.

## 2. Tables

All tables are append-only: a change is a new row with a later `recorded_at`; the current state is
the latest row per key, computed as a view. This keeps DEC-053 (a written table is never changed)
without freezing the content.

```mermaid
erDiagram
    DATASOURCE ||--o{ IMAGE_MEMBERSHIP : holds
    IMAGE ||--o{ IMAGE_MEMBERSHIP : "is held by"
    IMAGE ||--o{ SAMPLE : "cropped into"
    DATASET_VERSION ||--o{ DATASET_MEMBER : lists
    DATASOURCE ||--o{ DATASET_MEMBER : "is in"
    DATASOURCE ||--o{ LABELING_PROJECT : "external ones belong to"
    ASSET ||--o{ ASSET_COPY : "stored as"
    ASSET ||--o{ COMPUTED_ATTRIBUTE : "measured by"
    ASSET ||--o{ CATALOG_EVENT : "status history"
    ASSET ||--o{ RELATION : "subject or object"

    DATASOURCE {
        uri key
        origin "roboflow, public, own"
        external_ref
        url
        title
        licence
        attribution
        keywords "list"
        found_by "query or suggestion"
        datasource_id "set at import"
        privacy_zone
        recorded_at
    }
    IMAGE {
        uri key
        registration_hash
        width
        height
        format
        recorded_at
    }
    IMAGE_MEMBERSHIP {
        datasource_uri
        image_uri
        external_image_id
        locator "path or URL"
        source_split
        source_patient_id
        drawn_by "shortlist or full, seed"
        recorded_at
    }
    SAMPLE {
        uri key
        image_uri
        box "left top right bottom"
    }
    ASSET_COPY {
        copy_id key
        asset_uri
        place
        style_or_format
        locator
        bytes
        checksum
    }
    COMPUTED_ATTRIBUTE {
        asset_uri
        attribute
        method
        method_version
        value
        run_or_task
        computed_at
    }
    RELATION {
        relation_id key
        subject_uri
        relation_type
        object_uri
        method
        score
        evidence
        asserted_by
        review_state
    }
    CATALOG_EVENT {
        event_id key
        target "asset uri or copy id"
        new_status
        reason
        by "member, agent or run"
        task_ref
        at
    }
```

Figure 1. Draft logical tables of the data catalog. Each box is one table; `ASSET` stands for any
asset table (the URI column links them). Small kinds (dataset version, labeling project, sample
file, super-dataset) have tables of the same pattern with their own given attributes, not drawn.
Given attributes are columns of the kind's table, plus one `extra` column (a JSON map) for a new
given attribute before it earns a column. Computed attributes are rows of the shared table, one per
asset, attribute, method and version; embeddings, being long vectors, go in one table per
embedding method.

Why per-kind tables plus four shared tables (question Q3): the big kinds (images, memberships) need
typed columns to stay fast at a million rows and more (a rough estimate; not counted), while the
shared tables let a new attribute method, relation type or status need no new table.

## 3. Value lists

Draft, extendable by a new row value (DEC-147 point 5, flexible and scalable).

- **Places** of asset copies: machine01 data root, machine01 scraping root, common box, S3 data
  bucket (enc1 only), scrape bucket, scraper instance, GPU box, RunPod, aws-labelstud, origin site
  (the copy we do not hold, e.g. Roboflow or Mendeley).
- **Status of a datasource**: discovered, indexed, screened, eligible, rejected, kept, dropped,
  stored, imported, labeled.
- **Status of an asset copy**: planned, present, verified, missing, deleted.
- **Relation types**: those of DIS-082 Table 3 (`part_of`, `member_of`, `derived_from`,
  `revision_of`, `republished_from`, `compiled_from`, `same_as`, `near_duplicate_of`,
  `same_patient`, `same_study`, `similar_to`, `annotates`, `tag_maps_to`), each flagged leak or not.
- **Review state of a relation**: asserted (by a method), confirmed, rejected (by a person).

## 4. Matching rules (DIS-082 section 10, dedup as computed identity)

Draft values, reused from epic 2 where they exist:

1. **Exact image match**: equal registration hash, so one image row with two memberships.
2. **Near image match**: dHash (64-bit) within 4 bits (epic 2's `max_hamming`), written as a
   `near_duplicate_of` relation with the distance as score. An embedding rule is added when an
   embedding method is chosen.
3. **Datasource containment** (epic 8 term: the share of A's images also found in B) is computed
   from 1 and 2. "About 100%" in DIS-082 Table 6 means at least 95%. On a 50-image shortlist
   ([DEC-131](../decisions/DEC-131-epic2-partial-image-index-50-then-all.md), epic 2 partial image index) a relation is asserted only when the lower end of the 95%
   CI (Wilson) is at least 80%, which needs at least 46 of the 50 images found in the other datasource (46 of 50 gives a lower end of 81%, 45 of 50 gives 79%; computed here); it is confirmed on the full image index or by a person.
4. **Leak**: one shared image (exact or near) is enough to put two datasources in one datasource
   group, as DEC-044 rule 2 does today for exact hashes.

## 5. Scenario check (DIS-082 Table 4)

Table 2. Four scenarios of DIS-082 Table 4 walked through the draft tables.

| Scenario | How the draft serves it |
|---|---|
| A Roboflow project is discovered (S1) | one datasource row (`roboflow/...`), event "discovered"; 50 membership rows with `drawn_by` shortlist; image rows by registration hash; computed attributes for dHash and the ultrasound check |
| Dedup against 261023 (S2) | exact matches fall out as shared image rows; near matches as relation rows; containment and overlap as views; all rows that name a 261023 image stay in the project zone |
| Import into the next dataset version (S3) | same datasource row, new row with `datasource_id` set, event "imported", a dataset member row; no re-keying |
| Read image X on this machine (S6) | the data access layer picks an asset copy of the image's datasource whose place is allowed here (plain on machine01; enc1 in memory elsewhere) |

## Open questions

For the user in step 2 (all answered on 2026-12-02, see Conclusion):

- **Q1. Datasource key.** Natural key `<origin>/<external ref>`; `datasource_id` stays a 4-digit
  number given at import (DEC-081 point 3 unchanged). Default: yes.
- **Q2. Image key.** The registration hash, frozen; later hashes are computed attributes; for
  261023 the registration hash is `np_md5_c3_current`. Default: yes.
- **Q3. Table layout.** Per-kind tables with typed columns plus four shared tables (asset copies,
  computed attributes, relations, catalog events), all append-only. Default: yes.

Also proposed with the defaults: the value lists of section 3, the matching rules of section 4, and
the prose name "epic 2 candidate list".

For step 3: file form and places per privacy zone, the data access layer interface, how often the
append-only files are merged.

## Conclusion

The user answered "ok" on 2026-12-02 to Q1 to Q3 and to the value lists, matching rules and prose
name proposed with them: [DEC-154](../decisions/DEC-154-epic8-data-model.md) (epic 8 data model,
accepted). Next: step 3 (storage and access) in a new consult session.
