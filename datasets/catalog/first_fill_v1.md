# Data catalog, first fill (v1)

First fill of the data catalog (epic 8, [DEC-147](../../decisions/DEC-147-epic8-mission-data-catalog.md) outcome D3) on machine01 on 2026-12-09, board task [TASK-376](../../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md) (first fill of the data catalog). Protocol: [DEC-159](../../decisions/DEC-159-epic8-catalog-protocol.md) (epic 8 catalog protocol); matching rules: [DEC-154](../../decisions/DEC-154-epic8-data-model.md) point 8. Counts only: no table rows, file names or identifiers. All numbers are counts of catalog rows or images, so there is no sampling and no confidence interval; n is given in each row.

## What was ingested

Three ingests, then `relate`, then `check` (`sonoai-catalog`, code of [TASK-375](../../../backlog/tasks/task-375%20-%20Epic-8-catalog-ingest-commands-ingest-dataset-ingest-roboflow-adapter-ingest-public-with-a-public-sources-list-ingest-sample-file-relate-and-review-repeatable-writes-synthetic-tests-DEC-159.md), epic 8 ingest commands):

1. `ingest-dataset` of dataset version 261023 (style plain): project zone.
2. `ingest-roboflow` of the epic 2 index tables present on 2026-12-09 (index run [TASK-211](../../../backlog/tasks/task-211%20-%20Epic-2-first-index-run-discover-image-index-and-ultrasound-check-over-Universe-aggregate-report-with-the-histogram-of-the-ultrasound-sample-encounter-rate-for-the-user-DEC-081-outcome-D1.md) was still in progress, so the dedup keep list, the ultrasound check table and fingerprints did not exist yet): scraped zone, datasources only.
3. `ingest-public` of the 21 sets of the public sources list (epic 4, the public ultrasound sets collected from other publishers, and epic 10, the sealed external test set that is never used for training): public zone. 3,194 mask files were skipped as labels; 96,701 image files were registered.

`check` passed after every step (30 part files, 1,540,990 rows at the end). A rerun of the dataset, scraped and public ingests wrote no new rows (acceptance check 2 of TASK-376: a rerun writes no new rows).

## Table 1. Rows per zone, kind and status (n = rows)

| Zone | Table | Rows | Status counts |
|---|---|---|---|
| project | datasource | 72 | imported 72 |
| project | image | 29,320 | - |
| project | image_membership | 38,228 | - |
| project | dataset_version | 1 | - |
| project | dataset_member | 72 | - |
| project | labeling_project | 38 | - |
| project | asset_copy | 97,167 | present 3, none 97,164 |
| project | computed_attribute | 58,640 | - |
| project | catalog_event | 75 | - |
| project | relation | 850,139 | asserted 850,139 |
| scraped | datasource | 308 | indexed 308 |
| scraped | asset_copy | 308 | none 308 |
| scraped | catalog_event | 616 | - |
| public | datasource | 21 | stored 21 |
| public | image | 69,840 | - |
| public | image_membership | 87,941 | - |
| public | asset_copy | 88,012 | present 51, none 87,961 |
| public | computed_attribute | 139,680 | - |
| public | catalog_event | 72 | - |
| public | relation | 80,440 | asserted 80,440 |

Scraped zone: no image, membership or near match yet (epic 2 fingerprints not written). 15,400 index rows were not written (no fingerprints, and the spec has no column for the Roboflow embedding).

The project zone holds 8,760 image memberships of public-set images (the 261023 images found again in public sets, below); the public zone holds the images no stricter zone registered.

## Images shared across datasources

Table 2. Images in the memberships of two or more datasources (exact: same registration hash), n = 99,160 images with a membership.

| Datasource origins of the image | Images |
|---|---|
| own only (project datasources) | 96 |
| own and public | 4,136 |
| public only | 5 |
| all | 4,237 (4.3%) |

Near matches (dHash, a 64-bit difference hash of the image; distance of at most 4 bits, DEC-154 point 8 rule 2; scores: median 3, mean 2.5): 929,991 pairs over 54,704 images (55% of 99,160 images). By pair: own-own 831,517 (89%), public-public 80,439, pairs with one side in both own and public or across the two: 18,035. 238,304 pairs join two images that have no datasource in common.

Concern (see "Open question" at the end): 929,991 near pairs among 54,704 images is far more than real duplicates would give (about 17 pairs per image). The dHash at 4 bits is probably too loose for many similar frames (sweeps from one study) and for flat images. The matches are asserted, not confirmed, and no review was done.

## Relations asserted, by type (relation table, n = rows)

| Type | Project zone | Public zone |
|---|---|---|
| near_duplicate_of | 849,552 | 80,439 |
| annotates | 567 | - |
| revision_of | 10 | - |
| compiled_from | 6 | 1 |
| same_as | 4 | - |

## Datasource groups of 261023 (72 datasources)

Group counts and sizes by the number of datasources per group, built over the 261023 datasources and their image memberships only.

Table 3. Groups by the exact-hash rule ([DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2, one shared exact image joins two datasources) and by the catalog rule (DEC-154 point 8 rule 4: exact shared image, or a leak-flagged relation, near matches included).

| Rule | Groups | Size distribution (datasources per group: groups) | Largest |
|---|---|---|---|
| exact hash (DEC-044 rule 2) | 70 | 1: 69; 3: 1 | 3 |
| catalog rule (DEC-154 point 8 rule 4) | 33 | 1: 27; 2: 4; 3: 1; 34: 1 | 34 |

The near matches join groups: 6 groups of the catalog rule are made of two or more exact-hash groups; together they hold 43 exact-hash groups (one group of 34 datasources, five of 2 or 3). 840,974 of the near pairs lie inside 261023.

Over all three zones (401 datasources): exact-hash rule 388 groups (largest 9), catalog rule 336 groups (largest 61; 331 of one datasource, 3 of two, 1 of three, 1 of 61).

## Disk and cost

The filesystem holding the catalog had 2,097 MB free before the public ingest and 1,961 MB after the relate step. The catalog folder grew by about 78 bytes per row at the first small ingest. Reading the 96,701 public image files took 35 minutes.

## Not done here

No split or threshold was decided. Each training epic (epic 1 upper abdomen anatomy and the others) chooses its own split unit; this record gives counts only (DEC-159 point 5, a recommendation, not a rule).

## Open question

The near-match threshold of DEC-154 point 8 rule 2 (64-bit dHash within 4 bits) gives 929,991 pairs over 54,704 images and joins 34 of the 72 datasources of 261023 into one catalog-rule group. The lead takes it to the user; no threshold was changed here.
