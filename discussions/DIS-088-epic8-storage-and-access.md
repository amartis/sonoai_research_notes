---
id: DIS-088
title: Epic 8 step 3 - storage and access of the data catalog
status: concluded
created: 2026-12-02
outcomes: [DEC-156]
related: [DEC-147, DEC-148, DEC-154, DIS-082, DIS-083, DEC-024, DEC-053, DEC-064, DEC-082, DEC-141, DEC-142, DEC-145]
---
# DIS-088: Epic 8 step 3, storage and access of the data catalog

Step 3 of epic 8 (the data catalog epic; mission
[DEC-147](../decisions/DEC-147-epic8-mission-data-catalog.md), concepts
[DEC-148](../decisions/DEC-148-epic8-concept-terms-wider-datasource-catalog-depth.md), data model
[DEC-154](../decisions/DEC-154-epic8-data-model.md)). To settle: the file form, where the catalog
tables of each privacy zone (global term: the places a catalog row may be stored under the data
rules) live, how several members write without clashing, how the append-only files are merged, and
the interface of the catalog code and of the data access layer (global term: code that reads a data
asset by catalog URI from the best copy allowed on the machine). Step 1's first answer was Table 5
of [DIS-082](DIS-082-epic8-data-catalog-concepts.md) (append-only parquet per zone, read through
DuckDB).

## What exists today (read for this record)

- **Roots** (`sonoai.paths`): data root `SONOAI_DATA_FILES_ROOT` (on machine01-host, shared to
  machine01-senior over encrypted SMB 3.1.1, [docs/team.md](../../docs/team.md)); scraping root
  `SONOAI_SCRAPING_ROOT` (default under the data root); public data root `SONOAI_PUBLIC_DATA_ROOT`
  (the common box public folder where epic 4 puts its sets, [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) and [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), epic 4 fatty-liver
  and disease-label sets).
- **Packages**: `pyarrow` 22.0.0 is pinned in both requirement files; DuckDB is not installed.
- **enc1 store** ([enc1.md](../../docs/datasets/styles/enc1.md)): one encrypted blob per logical
  path, read in memory on the GPU box and RunPod; it already holds `images/taskcrops_df.pkl`, so an
  image hash can be turned into a logical image path there without any catalog row. A derived table
  can be shipped by writing the same bytes into the store at its derived path, as the enc1 copy of
  the B-mode detector sample file does (point 4 of
  [DEC-064](../decisions/DEC-064-bmode-det-v2-split-enc-copy-and-run-config.md), bmode_det v2).
- **Epic 2 index tables**: versioned parquet under the scraping root, which
  [DEC-082](../decisions/DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) (scraped
  Universe data stored plain in named places) lets go plain to the scrape bucket and the scraper
  instance, not to the GPU box or RunPod.

## 1. File form

Table 1. Ways to store and query the catalog tables. All keep one store per privacy zone.

| Option | For | Against |
|---|---|---|
| **A. Append-only parquet part files, queried with DuckDB on machine01; the data access layer needs only pyarrow** (recommended) | Same file form as the epic 2 index; a write adds a file and never edits one ([DEC-053](../decisions/DEC-053-table-naming-and-preservation.md), a written table is never changed); SQL joins over many part files without loading them all, which the overlap and containment views need; DuckDB is an in-process library, no server | One new dependency on machine01; the current state is a view (latest row per key) |
| B. Parquet with pyarrow and pandas only | No new dependency | The joins of the overlap views load whole tables into memory; more hand-written code |
| C. SQLite file per zone | Transactions, simple updates | Edits in place go against DEC-053; locking over the SMB share is a known weak point of SQLite (unverified, from memory) |
| D. Postgres on machine01-host | Many writers, strong queries | A server to run and back up; more than the current scale needs |

## 2. Places per privacy zone

Table 2. Where each zone's catalog tables live and which machines may read them.

| Zone | Primary place | Other places allowed | Not allowed |
|---|---|---|---|
| Project zone (project datasets, and every row that names a project image or sample) | `$SONOAI_DATA_FILES_ROOT/catalog/` on machine01-host (machine01-senior through the share) | An encrypted extract inside a dataset version's enc1 store, for the GPU box and RunPod (point 4) | Any plain copy off machine01 ([DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md)) |
| Scraped zone (Roboflow Universe datasources, memberships, fingerprints, relations among them) | `$SONOAI_SCRAPING_ROOT/catalog/` | The scrape bucket and the scraper instance, as epic 2 index tables (question Q3) | GPU box, RunPod (DEC-082; [DEC-145](../decisions/DEC-145-epic2-qwen-check-on-gpu-box-local-server.md) lets the GPU box see images in memory for the Qwen check only) |
| Public zone (epic 4 public sets) | `$SONOAI_PUBLIC_DATA_ROOT/catalog/` (common box) | Any machine that may read the common box public folder | - |

A row that names assets of two zones goes to the stricter one (project, then scraped, then
public). The writer refuses a row whose zone does not match its folder.

## 3. Several writers, merges

1. **Part files.** Each write call adds one parquet file per table it touches, named
   `<table>/part-<UTC time>-<member handle>-<random>.parquet`, so two members or two runs never
   write the same file and need no lock.
2. **Merge.** A command (`sonoai-catalog compact <zone>`) reads all parts of a table, writes one
   merged file with a new version in its name, and moves the parts it merged to `obsolete/` (DEC-053).
   It takes a lock file in the zone folder, so only one merge runs at a time; writers keep adding
   parts meanwhile, and parts newer than the merge stay. Run it by hand when a table has more than
   about 500 parts, or weekly while the catalog is filled (Claude's choice; reversible).
3. **Readers** read the merged file plus all parts newer than it.

## 4. Interfaces

1. **Catalog code**, `sonoai.catalog` (machine01):
   - read: `get(uri)`, `find(kind, **filters)`, `copies(uri)`, `status(uri)`, `history(uri)`,
     `relations(uri, types)`, `members(datasource_uri)`, `sql(query)` (DuckDB over the zone
     folders this machine may read);
   - write: `register`, `add_membership`, `add_copy`, `record_attribute`, `relate`, `event`; each
     checks the catalog spec (kinds, columns, value lists) and the zone before it writes;
   - views: current state, datasource containment and overlap, datasource groups (DEC-154 point 8,
     matching rules).
   - CLI `sonoai-catalog`: `report` (counts per kind, zone and status only), `compact`, `check`
     (part files readable, keys unique in the current state, value lists respected).
2. **Catalog spec**: `configs/catalog/spec.yaml` (kinds, columns, value lists, leak flags), read by
   the code; `docs/catalog/spec.md` explains it. Both in git; no catalog rows in git.
3. **Data access layer**, `sonoai.catalog.access` (pyarrow only, no DuckDB), one call
   `open_image(uri)` returning the decoded array and `open_bytes(uri)`:
   - machine01: the plain copy under the data root, the scraping root or the public data root;
   - GPU box and RunPod: the image hash is looked up in the enc1 store's own taskcrops table and read
     in memory (`EncryptedStore.read_image`); public sets from the common box;
   - never writes decoded bytes to disk, never fetches from an origin site (that stays with the
     epic 2 and epic 4 download steps).
4. **Encrypted extract for training machines.** When a run on the GPU box or RunPod needs catalog
   rows (for example datasource groups for a split made there), `sonoai-catalog export-enc
   <version>` writes the needed project-zone views as a derived table into that version's enc1 store,
   as DEC-064 point 4 does for the B-mode detector sample file. Until a run needs it, nothing is
   exported (splits are made on machine01 and shipped as sample files, as today).

## 5. Board tasks proposed (created when the user agrees)

Table 3. Code tasks of step 3; no task reads real data. Milestone: none fits (m-4, Roboflow
scraping, is too narrow; m-0, project setup, is closed); left out.

| Task | Scope | Touches | Depends on |
|---|---|---|---|
| Catalog spec and core: spec YAML and doc, part-file writer with spec and zone checks, current-state and history views, compact with lock, `check` and `report`, DuckDB pinned on machine01; synthetic tests | method | `src/sonoai/catalog/`, `configs/catalog/`, `docs/catalog/`, `tests/catalog/`, `pyproject.toml`, `requirements-labeling.txt` | - |
| Relation views: image matches (exact, dHash within 4 bits, reusing `sonoai.scraping.roboflow.dedup`), datasource containment with Wilson interval, overlap, datasource groups; synthetic tests | method | `src/sonoai/catalog/views.py`, `tests/catalog/` | the core task |
| Data access layer: `open_image`, `open_bytes` on machine01 (plain) and on enc1 stores in memory; synthetic tests with a temporary enc1 store | method | `src/sonoai/catalog/access.py`, `tests/catalog/` | the core task |

The encrypted extract (point 4 of section 4) and the first fill wait for step 4 (protocol).

## Open questions

For the user in step 3 (all answered on 2026-12-02, see Conclusion):

- **Q1. File form.** Option A of Table 1: append-only parquet part files, DuckDB on machine01 only
  (a new pinned dependency), pyarrow only in the data access layer. Default: yes.
- **Q2. Training machines.** The GPU box and RunPod get no catalog store; the data access layer
  reads images there through the enc1 store, and a catalog extract goes inside the enc1 store only
  when a run needs one. Default: yes.
- **Q3. Scraped zone off machine01.** The scraped-zone catalog tables count as epic 2 index tables
  in the sense of DEC-082, so they may be stored plain in the scrape bucket and on the scraper
  instance. Default: yes. This is a reading of a data rule; the user decides it.

Also proposed with the defaults: the places of Table 2, the part files and merge of section 3, the
interfaces of section 4, and the three tasks of Table 3.

## Conclusion

The user answered "ok" on 2026-12-02 to Q1 to Q3 and to everything proposed with the defaults:
[DEC-156](../decisions/DEC-156-epic8-storage-and-access.md) (epic 8 storage and access, accepted).
The three tasks of Table 3 are on the board with the label `epic8`. Next: step 4 (protocol) in a
new consult session.
