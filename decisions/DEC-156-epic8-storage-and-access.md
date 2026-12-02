---
id: DEC-156
title: Epic 8 storage and access - append-only parquet parts per privacy zone, DuckDB on machine01, data access layer through plain or enc1 copies, scraped-zone rows count as epic 2 index tables
status: accepted
area: [datasets, data-security]
created: 2026-12-02
from: [DIS-088]
related: [DEC-147, DEC-148, DEC-154, DEC-024, DEC-053, DEC-064, DEC-082, DEC-145]
superseded_by:
---
# DEC-156: Epic 8 storage and access

## Context

Step 3 (storage and access) of epic 8, the data catalog epic
([DEC-147](DEC-147-epic8-mission-data-catalog.md), mission;
[DEC-154](DEC-154-epic8-data-model.md), data model). The options, places and interfaces are in
[DIS-088](../discussions/DIS-088-epic8-storage-and-access.md) (epic 8 storage and access discussion).

## Decision

The user accepted this on 2026-12-02 (consult session, DIS-088: "ok" to questions Q1 to Q3, to the
places, writing and merge rules, interfaces and the three code tasks).

1. **File form.** Catalog tables are append-only parquet part files, one folder per table, in one
   store per privacy zone. Queries use DuckDB (pinned, machine01 only); the data access layer uses
   pyarrow only.
2. **Places** (DIS-088 Table 2):
   - project zone: `$SONOAI_DATA_FILES_ROOT/catalog/`, machine01 only in plain form
     ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain data
     never leaves machine01);
   - scraped zone: `$SONOAI_SCRAPING_ROOT/catalog/`;
   - public zone: `$SONOAI_PUBLIC_DATA_ROOT/catalog/` (common box public folder).

   A row that names assets of two zones goes to the stricter one (project, then scraped, then
   public); the writer refuses a row whose zone does not match its folder.
3. **Scraped zone off machine01.** The scraped-zone catalog tables count as epic 2 index tables in
   the sense of [DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md) (scraped
   Universe data stored plain in named places): they may be stored plain in the scrape bucket and on
   the scraper instance, and nowhere else off machine01 (not the GPU box, not RunPod). Nothing from
   the project zone goes there. This is the user's reading of DEC-082; the rule text in CLAUDE.md
   and the command policy is unchanged.
4. **Several writers.** Each write adds one part file per table, named
   `part-<UTC time>-<member handle>-<random>.parquet`; no lock for writes.
5. **Merge.** `sonoai-catalog compact <zone>` writes one merged file per table with a new version in
   its name and moves the merged parts to `obsolete/`
   ([DEC-053](DEC-053-table-naming-and-preservation.md), a written table is never changed), under a
   lock file so only one merge runs at a time. Run by hand at about 500 parts per table or weekly
   while the catalog is filled (Claude's choice; reversible). Readers read the merged file plus newer
   parts.
6. **Catalog code** `sonoai.catalog` (machine01): read, write, views and the CLI `sonoai-catalog`
   (`report` with counts only, `compact`, `check`) as DIS-088 section 4 point 1. Every write checks
   the catalog spec and the zone.
7. **Catalog spec**: `configs/catalog/spec.yaml` (kinds, columns, value lists, leak flags), explained
   in `docs/catalog/spec.md`; in git. Catalog rows never go into git.
8. **Data access layer** `sonoai.catalog.access`: `open_image(uri)` and `open_bytes(uri)`; on
   machine01 from the plain copy; on the GPU box and RunPod through the enc1 store's own taskcrops
   table, in memory; public sets from the common box. It never writes decoded bytes to disk and never
   fetches from an origin site.
9. **Training machines.** The GPU box and RunPod hold no catalog store. When a run needs catalog
   rows, `sonoai-catalog export-enc <version>` writes the needed project-zone views as a derived table
   into that version's enc1 store, as point 4 of
   [DEC-064](DEC-064-bmode-det-v2-split-enc-copy-and-run-config.md) (bmode_det v2, enc1 copy of the
   sample file) does. Not built until a run needs it.

## Consequences

- Three method tasks (synthetic data only, board label `epic8`): catalog spec and core; relation
  views; data access layer. The encrypted extract (point 9) and the first fill wait for step 4
  (protocol).
- Adding DuckDB to `requirements-labeling.txt` and `pyproject.toml` (an optional extra) is part of
  the core task; the install goes through the command reviewer (command approvals in CLAUDE.md).
- If the CLAUDE.md patient-data section should name the scraped-zone catalog tables beside the epic
  2 index tables, that is a rule edit for the user (changes to the guards wait for the user, [DEC-032](DEC-032-agent-roster-consult-and-lead-skills.md)).
