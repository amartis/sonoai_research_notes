---
id: DEC-148
title: Epic 8 concepts - six data catalog terms, every origin is a datasource, catalog depth down to sample and labeling project
status: accepted
area: [datasets]
created: 2026-12-02
from: [DIS-082]
related: [DEC-147, DEC-074, DEC-073, DEC-081, DEC-117]
superseded_by:
---
# DEC-148: Epic 8 concepts, terms, wider datasource, catalog depth

## Context

Step 1 (concepts and terms) of epic 8, the data catalog epic
([DEC-147](DEC-147-epic8-mission-data-catalog.md), mission, proposed). The draft concept model is in
[DIS-082](../discussions/DIS-082-epic8-data-catalog-concepts.md) (epic 8 data catalog concepts),
with three questions Q1 to Q3. The user answered "ok" to all three defaults on 2026-12-02.

## Decision

The user accepted this on 2026-12-02 (consult session, DIS-082).

1. **Six global terms** (DIS-082 question Q1; proposals in DIS-082 Table 1, filed in the global
   glossary):
   - **data catalog**: the project's index of every data asset, with the catalog spec (write rules)
     and the data access layer; replaces "central index", "data protocol and index";
   - **data asset**: anything the data catalog indexes and gives a catalog URI; replaces the user's
     "data item" ("item" alone breaks point 2, naming rules, of [DEC-073](DEC-073-how-new-terms-are-coined.md), how new terms are coined);
   - **asset copy**: one stored instance of a data asset in one place and one style or format;
   - **catalog URI**: the identifier of a data asset, `sonoai:<kind>/<local id>`, never reused;
     replaces "sonai.URI";
   - **privacy zone**: the set of places a catalog row may be stored under the data rules (project,
     scraped, public);
   - **data access layer**: code that reads a data asset by catalog URI from the best copy allowed
     on the machine; replaces "DAI (data access interface)".
2. **Every origin is a datasource.** An own site, a Roboflow Universe project or a public
   ultrasound set is a datasource from its registration in the data catalog on, also before it is
   brought into a project dataset. This amends point 1 of
   [DEC-074](DEC-074-project-dataset-and-public-image-collection.md) (project dataset and public image
   collection): "public image collection" keeps meaning an external set used as it is (MedNIST,
   Imagenette 320), which is not indexed. When a datasource gets its `datasource_id` (at
   registration, or at import as point 3 of [DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md), what one Roboflow datasource is, says today) is
   decided in step 2 (data model).
3. **Catalog depth.** Data assets are dataset versions, datasources, images, samples, labeling
   projects (own and external), sample files and super-datasets (point 3 of
   [DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md), epic 4 mission: a training set
   combined at runtime from several datasets). Labeling tasks, labelings and polygons stay in the
   label tables; the catalog reaches them through those tables and does not copy them.
4. **No term for "labeling set".** The annotations of a public or Roboflow set form an external
   labeling project; "all labeling about one finding" is a query over labeling projects whose tags
   map to its labels.

## Consequences

- Global glossary: six new rows (topic "data catalog"), and the Datasource and Public image
  collection rows changed (consult branch `claude/dev02/consult-epic8-catalog`).
- The epic 4 public set records (`docs/datasets/public/`) call each set "a public image collection";
  older text keeps its words ([DEC-106](DEC-106-references-carry-a-reminder-and-coined-names-pass-a-returning-reader-test.md) rule 10, existing text keeps its words) until the step 5
  first fill registers them as datasources.
- Step 2 (data model) decides the datasource id timing, the image key and the relation table.
