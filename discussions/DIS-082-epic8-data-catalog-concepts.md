---
id: DIS-082
title: Epic 8 data catalog - concepts, terms, relations, status, storage
status: concluded
created: 2026-12-02
outcomes: [DEC-147, DEC-148]
related: [DEC-002, DEC-044, DEC-053, DEC-074, DEC-081, DEC-082, DEC-117, DEC-131, DEC-141, DEC-142, DEC-073]
---
# DIS-082: Epic 8 data catalog - concepts, terms, relations, status, storage

Step 1 of epic 8 (the data catalog epic; mission proposed in
[DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md)): define the concepts before the data
model. Everything below is a **proposal** for the user to correct. Terms marked "proposed" are not
in the glossary yet; they are filed only after the user chooses them ([DEC-073](../decisions/DEC-073-how-new-terms-are-coined.md), how new terms are
coined, point 4: global terms are chosen with the user).

## Question

The project now gets data from several origins: project dataset 261023 (own datasources), epic 2
(Roboflow Universe scraping, [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md)),
epic 4 (public ultrasound datasets, [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md)).
The same image can sit in several of them (a Roboflow project may re-host a public set, which may
re-use images of an older set). Today each epic keeps its own tables and records, and the only
cross-source relation is the datasource group of [DEC-044](../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md)
(datasources joined because an image hash occurs under both), computed inside one project dataset.

The user asked for one central index and protocol that:

1. lists every data piece (datasource, image, sample, labelings, datasets) in every style and place
   (cloud, machine01, the S3 backup), with a project-wide identifier;
2. keeps the attributes of each (fingerprints, keywords, URL, partial image index, Qwen results);
3. records the relations between them (parent-child, similarity and others);
4. keeps the status of each piece, so data work can be organised;
5. is the reference for data engineering tasks (dedup, labeling project building, splits);
6. can grow with new needs and scales.

Step 1 settles: the concepts and their names, the attributes of each, the relation types, how status
is kept, the scenarios the design must serve, and a first answer to where the index lives and how it
is read.

## 1. The user's words and the existing terms

Table 1. Each concept the user named, the term that already exists for it (global glossary,
[docs/glossary/global-glossary.md](../../docs/glossary/global-glossary.md)), and the proposal.

| User's word | Existing term and meaning | Proposal |
|---|---|---|
| Data item | none | **Data asset** (proposed global term): anything the catalog indexes and gives an identifier. "Item" alone breaks point 2 of DEC-073 (a generic word is never the whole name); "data asset" is the usual word in data catalog tools for the same idea. |
| Image | **Image**: one source image, not cropped, identified by its hash `np_md5_c3` | Keep. An image is one content (one hash); the same image found in several datasources is one image with several memberships (Section 3). |
| Sample | **Sample**: one crop of one image, the unit labeling tasks are done on | Keep. Identified by image hash plus crop box (DEC-044 rule 1). |
| Data source | **Datasource**: one origin of images (a site, device or external dataset) | Keep, and widen: every origin is a datasource from the day it is registered, also a Roboflow project or a public set not yet imported. Today a public set of epic 4 is a "public image collection", which [DEC-074](../decisions/DEC-074-project-dataset-and-public-image-collection.md) says "is not a datasource" (question Q2 below). |
| Dataset | **Project dataset** (DEC-074): one content version (e.g. 261023) in one style (plain, enc1, submit1) | In the catalog the asset is the **dataset version** (261023); each style is a copy of it (Section 2). Public and scraped sets are datasources, not datasets. |
| Super-dataset | **Super-dataset**, named in point 3 of DEC-117 (epic 4 mission): a training set that code combines at runtime from several chosen, versioned datasets | Keep DEC-117's meaning. In the catalog: an asset that lists its members (datasets, datasources, filters) and holds no copies of its own. |
| Labeling | **Labeling**: the answer of one labeling task for one tag (`cnt`); 5.6 million rows in 261023 | Keep the meaning. The catalog does not copy single labelings (question Q3). |
| Labeling set | **Labeling project**: one project of the labeling tool, a set of tag groups answered on each sample | No new term. Widen labeling project to external annotations: the annotations of a public or Roboflow set form an **external labeling project** (its classes are its tags). "All labeling for hepatitis" is then a query: the labeling projects whose tags map to the hepatitis labels. |
| DAI (data access interface) | none | **Data access layer** (proposed global term; the standard software name): code that takes an asset identifier and returns its metadata or bytes from the best copy allowed on this machine. |
| sonai.URI | none (the package is `sonoai`) | **Catalog URI** (proposed global term): `sonoai:<kind>/<local id>`, one per data asset, never reused (Section 6). |
| The whole system | none | **Data catalog** (proposed global term): the catalog tables, the catalog spec (the protocol: kinds, attributes, relations, write rules) and the data access layer. Other name considered: data registry. |

Two more concepts the request needs:

- **Asset copy** (proposed global term): one stored instance of a data asset in one place and one
  style or format, e.g. 261023 as `plain` on machine01 and as `enc1` in the S3 data bucket; a public
  set as its zip on the common box and as the files at its source URL. "Copy" is the glossary's
  word for the same image under another path. An asset has zero or more copies; a copy can be lost
  without the asset being lost. (W3C DCAT, a catalog vocabulary, calls this a "distribution";
  unverified from memory.)
- **Privacy zone** (proposed global term): the set of places where a catalog row may be stored
  under the data rules. Three zones follow from rules already accepted:
  - **project zone**: project dataset content and its tables, machine01 only ([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), [DEC-052](../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md));
  - **scraped zone**: Roboflow Universe data and the epic 2 index tables; also the scrape bucket and
    the scraper instance ([DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md));
  - **public zone**: epic 4 public sets; the common box public folder ([DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md), [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), epic 4
    fatty-liver and disease-label sets go to the common box).

  A row that links two zones (a Universe image that duplicates a project image) holds a project
  identifier, so it lives in the project zone, as dedup against the project dataset already does
  (DEC-081 point 7, Table 3).

## 2. Concept model (draft UML)

```mermaid
classDiagram
    direction TB

    class DataAsset {
        <<abstract>>
        catalog_uri
        kind
        privacy_zone
        status
        given attributes
    }
    class DatasetVersion {
        version
    }
    class SuperDataset {
        member list and filters
    }
    class Datasource {
        datasource_id
        origin URL, keywords
        licence, attribution
    }
    class Image {
        np_md5_c3
    }
    class Sample {
        crop box
    }
    class LabelingProject {
        project_id or external ref
        tag list
    }
    class SampleFile {
        version
    }
    class AssetCopy {
        place
        style or format
        path or URL
        checksum, status
    }
    class ComputedAttribute {
        method, method version
        value
        run or task
    }
    class AssetRelation {
        relation type
        evidence, score
        asserted by
    }
    class CatalogEvent {
        status change
        when, by whom
    }

    DataAsset <|-- DatasetVersion
    DataAsset <|-- SuperDataset
    DataAsset <|-- Datasource
    DataAsset <|-- Image
    DataAsset <|-- Sample
    DataAsset <|-- LabelingProject
    DataAsset <|-- SampleFile

    DataAsset "1" *-- "0..*" AssetCopy : stored as
    DataAsset "1" *-- "0..*" ComputedAttribute : measured by methods
    DataAsset "1" *-- "0..*" CatalogEvent : history
    AssetRelation "*" --> "1" DataAsset : subject
    AssetRelation "*" --> "1" DataAsset : object

    DatasetVersion "*" o-- "1..*" Datasource : assembled from
    Datasource "*" o-- "*" Image : membership
    Image "1" *-- "0..*" Sample : cropped into
    LabelingProject "*" --> "1..*" Datasource : labels images of
    SuperDataset "*" o-- "1..*" DataAsset : combines
    SampleFile "*" o-- "1..*" Sample : lists
```

Figure 1. Draft concept model of the data catalog. Top: the data asset, the abstract parent of
every kind the catalog indexes, with the four things every asset can have: copies, computed
attributes, relations and a status history. Bottom: the asset kinds and the structural links
between them. `<|--` = is a kind of; `*--` = is made of (the part does not exist without the
whole); `o--` = holds (the part can be in several); `-->` = refers to. Labeling tasks, labelings
and polygons stay in the label tables and are not drawn (question Q3).

Why one parent class (the user's point): every kind gets the same identifier scheme, copies, status
history and relations, so a new kind (a video, a model prediction set, a report) needs a new row
kind, not a new system.

## 3. Attributes of each kind

Attributes are of two sorts:

- **given attributes**: stated by the source or by us once (URL, licence, keywords, title, the
  source's own image id or split);
- **computed attributes**: the result of a method on the asset (a fingerprint, the Qwen ultrasound
  verdict, a B-mode box, an embedding). Each row names the method and its version, and the run or
  task that made it. A new method or a new version adds rows; old rows stay. This is what keeps the
  catalog open to new needs without a schema change.

Table 2. Draft attributes per asset kind. Column names are not decided (step 2, the data model).

| Kind | Given attributes | Computed attributes (examples) |
|---|---|---|
| Every asset | catalog URI, kind, title, privacy zone, status, created, notes | - |
| Datasource | origin (site, Roboflow, public repository), origin URL and external ref (Universe `workspace/project`, DOI), keywords, licence, attribution, stated image count, body region or organs, label kinds, patient ids given (yes or no), how it was found (search query or suggestion) | indexed image count, ultrasound sample encounter rate (epic 2 term), pointer to its partial image index |
| Partial image index | which datasource, how drawn (shortlist or full, seed; [DEC-131](../decisions/DEC-131-epic2-partial-image-index-50-then-all.md), epic 2 index of 50 then all) | the image rows it holds |
| Image | width, height, format | `np_md5_c3`, `np_md5_c3_current`, dHash, embedding (model, version), Qwen ultrasound verdict, B-mode box (Qwen or the B-mode box detector) |
| Image membership (an image in a datasource) | path or external image id, split given by the source, patient or study id given by the source | - |
| Sample | image, crop box | quality verdict (DEC-044 Qwen quality filter) |
| Dataset version | version, styles built, build date | counts |
| Labeling project | own `project_id` or external ref, annotation format (Label Studio, COCO, YOLO, masks), tag list, tag to label map | counts of labeling tasks |
| Sample file, super-dataset | version, member list, filters, split spec | counts per split |
| Asset copy | place, style or format, path or URL, bytes, checksum | last verified (date, result) |

The partial image index of DEC-131 fits as it is: a set of image memberships plus computed
attributes, drawn by a named rule. "Partial" becomes an attribute of the membership set (how it was
drawn), not a separate structure.

## 4. Relation types

A relation is a row: subject asset, relation type, object asset, evidence (method, version, score),
asserted by (run, task or person), date, and a review state (asserted, confirmed, rejected).
Relations are kept between any two assets of any kind, so a new kind needs no new relation table.

Table 3. Proposed relation types, in five families. Names are draft code names (DEC-073 point 5,
code identifiers are not terms). "Leak" says whether the relation must keep the two sides on the
same side of a split and out of each other's test data.

| Family | Relation | Meaning | Example | Leak |
|---|---|---|---|---|
| Structure | `part_of` | The subject is a part of the object | an image membership is part of a datasource; a sample part of an image | - |
| Structure | `member_of` | The subject is listed by a set it does not depend on | a datasource in a dataset version; a sample in a sample file | - |
| Lineage | `derived_from` | Made from the object by a named transform (crop, resize, re-encode, augment, format change, relabel) | a Roboflow export copy from an uploaded original (epic 2 term) | yes |
| Lineage | `revision_of` | A later version of the same asset | the next dataset version; version 3 of a public set | yes |
| Lineage | `republished_from` | Re-hosts the object's images, whole or in part | a Roboflow project that uploads a public set | yes |
| Lineage | `compiled_from` | Assembled from several sources | a public set that merges two older sets | yes |
| Identity | `same_as` | One asset known under two identifiers | a datasource under its Universe ref and its later `datasource_id` | yes |
| Identity | `near_duplicate_of` | Different bytes, same picture: dHash distance or embedding similarity past a threshold | a re-encoded or resized copy | yes |
| Identity | (exact duplicate) | Same `np_md5_c3`: not a row, because both are the same image asset with two memberships | the same file in two datasources | yes |
| Affinity | `same_patient`, `same_study` | Images of one patient or one exam, from the source's metadata | a public set's patient spreadsheet | yes |
| Affinity | `similar_to` | Alike in content, device or protocol, not the same picture | two datasources from the same scanner model | no (information only) |
| Labeling | `annotates` | A labeling project labels the images of a datasource or a sample file | labeling project 7 labels part of 261023; a COCO file labels a public set | - |
| Labeling | `tag_maps_to` | A tag (own or external) means a project label | external class "fatty" to `hepatic_steatosis` | - |

From the relations, two things are computed, not stored by hand:

- **Overlap** between two collections (datasources, dataset versions): the images they share, as a
  count and as a share of each side. Computed from memberships and near-duplicate rows.
- **The split and grouping unit**: the connected parts of the graph made by the relations marked
  "leak". This is a wider rule for the **datasource group** of DEC-044 (today: datasources joined by
  a shared image hash inside one project dataset). Proposal: keep the term and widen its rule later,
  in its own DEC, because it changes how splits are made (step 4).

## 5. Status and the link to board tasks

- Each asset and each copy has a **status** with a fixed list of values per kind. Draft for a
  datasource: discovered, indexed (partial image index done), screened (ultrasound check done),
  eligible or rejected, deduped (kept or dropped), stored, imported (in a dataset version, with a
  `datasource_id`), labeled. Draft for a copy: planned, present, verified, missing, deleted.
- A status is never edited. Each change is a **catalog event**: asset, old and new status, date,
  who (member handle, agent name or run), and the board task or record it serves (`TASK-NNN`). The
  current status is the last event. This keeps the history, fits the table preservation rule of
  [DEC-053](../decisions/DEC-053-table-naming-and-preservation.md) (a written table is not changed),
  and links data work to the board: "which datasources are stored but not imported" becomes a query,
  and its answer can become board tasks.
- The board stays the place for tasks; the catalog does not hold tasks.

## 6. Catalog URI (draft)

`sonoai:<kind>/<local id>`. Draft local ids:

| Kind | Local id | Note |
|---|---|---|
| image | `np_md5_c3` | content-addressed: the same picture gets the same URI wherever it is found |
| sample | `np_md5_c3` plus crop box | as DEC-044 rule 1 |
| datasource | a number from one series for all origins | one id for life, also before import (question for step 2) |
| dataset version | `261023` | the version; the style is a copy |
| labeling project | own `project_id`, or the external ref | |
| copy, relation, event | row numbers inside the catalog | not assets themselves |

URIs of project images are identifiers: they stay in project-zone tables and never go into
committed text (CLAUDE.md patient-data rules). Open for step 2: which of the two image hashes
(`np_md5_c3` or `np_md5_c3_current`, plain.md) is the key.

## 7. Scenarios the design must serve

Table 4. Scenarios used to test each design step. "Uses" names the parts of the model each needs.

| # | Scenario | Uses |
|---|---|---|
| S1 | Epic 2 discovers a Roboflow project: register it, index 50 images, record the ultrasound check | datasource, membership, computed attributes, status |
| S2 | Dedup a scraped datasource against 261023 and against other sources | images by hash, near duplicates, overlap, privacy zones |
| S3 | Import a stored datasource into the next dataset version | status, `same_as` or a lifelong id, dataset version membership |
| S4 | Build a labeling project from several datasources, without samples already labeled for the same label | annotates, `tag_maps_to`, datasource groups |
| S5 | Make a split for a super-dataset of 261023 plus public sets, with no leak across sources | relations marked leak, datasource groups |
| S6 | Read image X on this machine (plain on machine01, enc1 in memory on the GPU box) | copies, places, privacy zones, data access layer |
| S7 | Report: public sets downloaded but not fingerprinted or not deduped | status, events |
| S8 | Find that a public set is a re-upload of another | `republished_from`, overlap |
| S9 | A copy is lost (bucket cleanup, disk loss) | copy status; the asset stays |
| S10 | Licence audit of the data behind one training run | sample file to sample to image to datasource, licence |
| S11 | Group images by patient from a public set's metadata | `same_patient` |
| S12 | A new fingerprint or embedding method is added | computed attributes with method version |

## 8. Where the catalog lives and how it is read (first answer; decided in step 3)

Table 5. Storage options for the catalog tables. Each privacy zone has its own store in all options.

| Option | For | Against |
|---|---|---|
| **A. Append-only parquet files per zone, read through DuckDB (an in-process SQL engine, no server)** (recommended) | Same file form as the epic 2 index tables; rows are only added, never edited, which fits DEC-053; each writer adds its own files, so two members writing over the SMB mount do not lock each other; SQL queries from Python | The current state is a view to compute (last event per asset); small files need a periodic merge into a new file |
| B. One SQLite file per zone | Simple edits and transactions | Edits in place go against DEC-053; SQLite over a network share is known to be fragile (unverified, from memory) |
| C. A database server (Postgres) on machine01-host | Many writers, strong queries | A service to run and back up; more than the current scale needs |

Places: project zone under the data root on machine01-host (beside the datasets); scraped zone under
the scraping root, mirrored to the scrape bucket (DEC-082 already allows the epic 2 index tables
there); public zone beside the public data root on the common box. The catalog spec (kinds,
attributes, relations, write rules) and the code (`sonoai.catalog`, the data access layer) are in
git; catalog rows never are.

## 9. Steps of the epic (proposed in DEC-147, epic 8 mission)

1. Concepts and terms (this record).
2. Data model: tables, keys, URI form, value lists for status and relation types.
3. Storage and access: file form, places per zone, the query and data access layer interface.
4. Protocol: which step writes which rows, when, with which checks; the widened datasource group rule.
5. First fill from what exists: 261023 tables, the epic 2 index tables, the epic 4 public set records.
6. Move the data tasks (dedup, split, labeling project builders) to read the catalog.

## Open questions

For the user in step 1 (all answered on 2026-12-02, see Conclusion):

- **Q1. Names.** Data asset (for "data item"), data catalog (the system), data access layer (for
  "DAI"), catalog URI, asset copy, privacy zone. Default: accept all six.
- **Q2. Datasource widened.** Every origin (own site, Roboflow project, public set) is a datasource
  from registration on; "public image collection" (DEC-074) keeps meaning a set used as it is
  (MedNIST) and is not indexed. This changes DEC-074 point 1 (a new DEC). Default: yes.
- **Q3. Depth of the catalog.** Index down to sample and labeling project; labeling tasks,
  labelings and polygons stay in the label tables and are reached through them, not copied. Default:
  yes.

For later steps: the image key (`np_md5_c3` or `np_md5_c3_current`); one datasource id for life
versus re-keying at import (DEC-081 point 3, what one Roboflow datasource is, keys by Universe ref
until import); the widened datasource group rule; the merge rhythm of the parquet files.

## 10. Dedup as computed identity and similarity (user's point, 2026-12-02)

The user proposed to redefine dedup as computing the similarity and identity between datasources.
Proposal for step 2 (data model), not yet decided:

1. **The computation belongs to the catalog; the action belongs to each use.** The catalog computes
   and records duplicate and overlap relations once, for everyone (Table 3 relations
   `near_duplicate_of` and the leak-marked lineage and identity rows). What to do about them differs
   per use, so it stays with the step that uses them, and its choice is a catalog event with a
   reason:
   - store step (epic 2, epic 4): skip bytes the project already holds (drop);
   - import into a dataset version: do not count one image twice (drop or link);
   - split and labeling project building: keep related sources together (group, never drop).

   Today's dedup of point 6 of DEC-081 (epic 2 dedup, with its `dedup_unit` parameter) does both in
   one step; it would split into the catalog computation and a store-step decision.
2. **Computed at image level, then summed up to datasources.** Datasource relations are inferred
   from image-level identity (same `np_md5_c3`), near duplicates (dHash, embedding) and metadata
   (dates, URLs). For two datasources A and B, let the containment of A in B be the share of A's
   images found in B. Draft inference rules, thresholds to be set:

   | Containment of A in B | Containment of B in A | Inferred relation (asserted until a person confirms) |
   |---|---|---|
   | about 1 | about 1 | `same_as` (same origin) or `republished_from` (the newer from the older) |
   | about 1 | below 1 | B holds all of A: `revision_of` (same origin, later version) or `compiled_from` (B also holds other sources) |
   | between 0 and 1 | between 0 and 1 | partial overlap: the count and shares only; marked leak |
   | 0 | 0, but near duplicates or similar embeddings | `similar_to` (information only) |

   Table 6. Draft rules that turn image-level overlap into datasource relations.
3. **What a partial image index can show.** A 50-image shortlist (DEC-131, epic 2 index of 50
   images, then all) gives the containment with a 95% CI of about plus or minus 14 points at a
   share of 50% (normal approximation, 1.96 x sqrt(0.25/50) = 0.139; computed here). That is enough
   to find large overlaps (re-uploads, compilations), not small ones; a small overlap needs the full
   image index of the pair.

## Conclusion

Step 1 (concepts and terms) is done. The user agreed on 2026-12-02:

- Q1 to Q3 ("ok" to all defaults):
  [DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md) (six global
  data catalog terms, every origin is a datasource, catalog depth down to sample and labeling
  project). Filed in the global glossary, section "Data catalog".
- The epic 8 mission: [DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md), accepted.
- The direction of section 10 (dedup as identity and similarity computed per image by the catalog,
  summed up to datasources; the drop-or-group choice stays with each use). It is written into the
  step 2 DEC (data model) with its thresholds; until then point 6 of DEC-081 (epic 2 dedup) holds.
- The other new terms, as epic 8 terms (`docs/glossary/epic8-data-catalog.md`): catalog spec,
  given attribute, computed attribute, catalog event, image membership, external labeling project,
  datasource containment, datasource overlap. Relation type names are code names, not terms.

Next: step 2 (data model), in a new consult session: tables and keys, the catalog URI form, the
image key, when a datasource gets its `datasource_id`, value lists for status and relation types,
the thresholds of Table 6.
