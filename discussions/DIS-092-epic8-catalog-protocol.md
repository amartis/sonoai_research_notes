---
id: DIS-092
title: Epic 8 step 4 - protocol of the data catalog (who writes which rows, when; how data tasks read it)
status: concluded
created: 2026-12-02
outcomes: [DEC-159]
related: [DEC-147, DEC-154, DEC-156, DIS-082, DIS-083, DIS-088, DEC-044, DEC-053, DEC-081, DEC-082]
---
# DIS-092: Epic 8 step 4, protocol of the data catalog

Step 4 of epic 8 (the data catalog epic; mission
[DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md), data model
[DEC-154](../decisions/DEC-154-epic8-data-model.md), storage and access
[DEC-156](../decisions/DEC-156-epic8-storage-and-access.md)). To settle: which step writes which
catalog rows and when, the rules every write follows, how status changes are made, how the data
tasks (epic 2 dedup, splits) come to read the catalog, and the board tasks of step 5 (first fill).
The catalog code itself is [TASK-370](../../backlog/tasks/task-370%20-%20Epic-8-data-catalog-core-catalog-spec-YAML-and-doc-append-only-part-file-writer-with-spec-and-privacy-zone-checks-current-state-and-history-views-compact-with-lock-check-and-report-commands-synthetic-tests-DEC-156.md) (epic 8 catalog core), [TASK-371](../../backlog/tasks/task-371%20-%20Epic-8-data-catalog-relation-views-exact-and-near-image-matches-datasource-containment-with-Wilson-interval-overlap-and-datasource-groups-synthetic-tests-DEC-154-point-8.md) (relation views) and [TASK-372](../../backlog/tasks/task-372%20-%20Epic-8-data-access-layer-open_image-and-open_bytes-by-catalog-URI-from-the-plain-copy-on-machine01-or-the-enc1-store-in-memory-synthetic-tests-DEC-156-point-8.md)
(data access layer).

## A conflict found in step 3

CLAUDE.md (patient-data rules) says: "Tables derived from a dataset go inside its folder, under
`derived/`. Never write copies of data anywhere else." Point 2 of DEC-156 (places per privacy zone)
puts the project-zone catalog at `$SONOAI_DATA_FILES_ROOT/catalog/`, which is outside every dataset
folder. Its rows are derived from dataset 261023 (image hashes, memberships), so the two disagree. I
missed this in step 3. Options (question Q1):

| Option | For | Against |
|---|---|---|
| **A. A rule exception: `$SONOAI_DATA_FILES_ROOT/catalog/` is the one place outside `derived/` where catalog tables may be written** (recommended) | One project-zone store across dataset versions and sources, as DEC-156 decided; same machine, same share, same protection as the datasets | A rule change: a new DEC, then a CLAUDE.md line and the hook's message (rule edits wait for the user, [DEC-032](../decisions/DEC-032-agent-roster-consult-and-lead-skills.md)) |
| B. Project-zone catalog inside the newest dataset version, `<version>_plain/derived/catalog/` | Fits the rule as written | Rows about other versions and other sources live inside one version's folder; the store moves at each new version |

## 1. Who writes which rows, and when

Table 1. Writers of the catalog. "Command" is a `sonoai-catalog` subcommand to be built in step 5
unless the step already exists.

| Source step | Rows it writes | Zone | Command |
|---|---|---|---|
| Building or registering a project dataset version (261023 now, the next version when built) | dataset version; own datasources (`own/dsidNNNN`); images (registration hash = `np_md5_c3_current`); image memberships; asset copies (plain, enc1, submit1 styles; S3 enc1 copy); events (built, verified) | project | `ingest-dataset <codename>` |
| Epic 2 steps: discover, index, ultrasound check, dedup, store | datasources (`roboflow/...`); memberships with how drawn; images; computed attributes (dHashes, `np_md5_c3`, embedding, Qwen verdict); events (discovered, indexed, screened, eligible or rejected, kept or dropped with reason, stored); asset copies (scrape bucket, local) | scraped (rows naming project images: project) | `ingest-roboflow`, an adapter that reads epic 2's own index and dedup tables after each run (question Q2) |
| Epic 4 downloads | datasources (`public/...`) with licence, DOI, attribution, URL; asset copies (archive and extracted folder in the common box, the origin URL); images and memberships (hash each image file in memory); computed attributes (dHashes) | public | `ingest-public`, from a list of public sources in git (`configs/catalog/public_sources.yaml`, public metadata only), filled from the epic 4 dataset records |
| Freezing a sample file or a split (`sonoai-data sample-set freeze`, `split freeze`) | sample file; samples; `member_of` rows; event (frozen) | project | `ingest-sample-file` |
| Labeling projects (own: `configs/data/label_projects.yaml`; external: with each import) | labeling projects; `annotates` rows; `tag_maps_to` rows | project or the source's zone | part of `ingest-dataset` and of each import |
| Relation views (TASK-371) | `near_duplicate_of` rows and inferred datasource relations, review state asserted | stricter zone of the two sides | `relate` (run after each ingest) |
| A person's review | review state confirmed or rejected; status overrides | as the row | `review` |

## 2. Rules for every write

1. **Through the code only.** Rows are written by `sonoai.catalog`, which checks the catalog spec
   and the privacy zone (DEC-156 point 6); no hand edits of part files.
2. **Repeatable.** An ingest compares with the current state and writes only what changed, so a
   rerun after a crash or a second run on the same source adds no duplicate rows.
3. **Traceable.** Every event and computed attribute names who wrote it (member handle, agent name
   or run) and the board task or record it serves; a status change by a person also names the DEC
   or reason.
4. **Status by events only.** Each step writes the events of its own stage (Table 1); a person's
   decision (a threshold, a keep or drop override) is an event too. The current status is the last
   event (DEC-154 point 6, append-only).
5. **Scraper instance.** It writes scraped-zone part files to the scrape bucket only
   (DEC-156 point 3); machine01 pulls them into the scraping root; merges run on machine01 only.
6. **Check after each ingest.** `sonoai-catalog check` runs at the end of every ingest and its
   result is logged; `scripts/check.sh` does not run it (it uses synthetic data only).
7. **Spec changes.** A new value in a value list is a commit to the spec; a change of meaning (a
   column, a key, a rule) needs a DEC of epic 8.

## 3. How the data tasks come to read the catalog (step 6, prepared here)

1. **Splits.** Today a sample file's test unit is the datasource group from
   `sonoai.data.sample_sets.datasource_groups`: datasources that share an exact image hash, inside
   one project dataset (rule 2 of [DEC-044](../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md),
   cirrhosis sample set). The catalog's datasource groups (DEC-154 point 8 rule 4) also join
   datasources by near matches and by leak-flagged relations. Proposal (question Q3): the first fill
   report shows, in counts only, how the groups of 261023 would change; the user then decides
   whether new sample files take their test unit from the catalog. Frozen sample files never change.
2. **Epic 2 dedup.** After the first fill, epic 2's dedup step (point 6 of
   [DEC-081](../decisions/DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md), epic 2
   dedup) reads exact and near matches and containment from the catalog views, and keeps only its
   decision (what to store); a task of step 6.
3. **Training machines.** No change until a run needs catalog rows there (DEC-156 point 9,
   encrypted extract).

## 4. Board tasks proposed (created when the user agrees)

Table 2. Tasks of step 5 (first fill). Milestone: none fits; left out.

| Task | Scope | Touches or tables | Depends on |
|---|---|---|---|
| Ingest commands: `ingest-dataset`, `ingest-roboflow` (adapter), `ingest-public` with `configs/catalog/public_sources.yaml` filled from the epic 4 records, `ingest-sample-file`, `relate`, `review`; repeatable writes; synthetic tests | method | `src/sonoai/catalog/`, `configs/catalog/`, `docs/catalog/`, `tests/catalog/` | TASK-370 (catalog core), TASK-371 (relation views) |
| First fill on machine01: run the ingests over 261023, the epic 2 index and dedup tables, the epic 4 public sets; `check`; a report in counts only (rows per kind, zone and status; datasource groups of 261023 by the DEC-044 rule and by the catalog rule) | data | tables: `261023_plain/images/taskcrops_df.pkl` (read), the newest `261023_plain/derived/project_fingerprints_*` table (read), the epic 2 index and dedup tables under the scraping root (read), the catalog under the place chosen in Q1 (write) | the ingest task; Q1 |
| Decide whether new sample files take their test unit from the catalog's datasource groups, after the first fill report | Parked, needs-decision | - | the first fill |

## Open questions

For the user in step 4 (all answered on 2026-12-02, see Conclusion):

- **Q1. Project-zone place.** Option A above: allow `$SONOAI_DATA_FILES_ROOT/catalog/` as the one
  place outside `derived/` for catalog tables (a DEC now, and a CLAUDE.md line you approve). Default:
  yes.
- **Q2. How epic 2 feeds the catalog.** An adapter (`ingest-roboflow`) reads epic 2's own tables
  after each run; epic 2 code stays as it is for now, and writes to the catalog directly only when it
  is changed anyway (step 6). Default: yes.
- **Q3. Splits.** New sample files switch to the catalog's datasource groups only after you have
  seen the first fill report (counts of how the 261023 groups change). Default: yes.

Also proposed with the defaults: the writers of Table 1, the write rules of section 2, and the
tasks of Table 2 (the table list of the first fill task is your table approval, [DEC-052](../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md)).

## Conclusion

The user answered on 2026-12-02: "ok" to Q1 (the catalog folder under the data root as the one
place outside `derived/`), Q2 (epic 2 through an adapter), the writers, the write rules and the
tasks. On Q3 the user said splitting is not this epic's concern: each training epic or task decides
its split; epic 8 may give a recommendation note, not an always-follow rule. So the Parked task of
Table 2 (decide the split switch) is not created, and section 3 point 1 becomes a recommendation.
Recorded in [DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md) (epic 8 catalog protocol,
accepted), which also amends point 2 and outcome D4 of DEC-147 (epic 8 mission). Next: step 5 (first
fill) through the board tasks.
