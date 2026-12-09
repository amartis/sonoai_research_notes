# Data catalog, first fill (v2): datasource groups under the overlap bar

Version 2 of the first fill record, as a new file (version 1: [first_fill_v1.md](first_fill_v1.md), the counts of the first fill of the data catalog on 2026-12-09, board task [TASK-376](../../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md)). Board task: [TASK-455](../../../backlog/tasks/task-455%20-%20Epic-8-first-fill-record-version-2-datasource-groups-under-the-DEC-185-overlap-bar-counts-only.md) (epic 8, first fill record version 2). Rule: [DEC-185](../../decisions/DEC-185-epic8-near-matches-join-groups-above-5-percent-overlap.md) (epic 8: near matches join datasource groups only above a 5 percent overlap), which changes rule 4 of [DEC-154](../../decisions/DEC-154-epic8-data-model.md) point 8 (matching rules). Counts only: no table rows, file names, datasource keys or identifiers. All numbers are counts of datasources or datasource pairs, so there is no sampling and no confidence interval; n is given in each row. The catalog was only read (no relate, compact or ingest); it is the state of 2026-12-09 and the near matches are the ones written by version 1's relate step.

## Rule used

Two datasources are in one datasource group when they share one exact image (same registration hash), or have a leak-flagged relation other than a near match (`revision_of`, `compiled_from`, `same_as`: one link joins), or are linked only by near matches (dHash, 64-bit difference hash, within 4 bits) and the lower end of the Wilson 95% interval of k / n is at least 0.05 (the datasource group overlap bar, the spec value; "bar" below means it). k: images of the smaller datasource (by image count) with an exact or near match in the other; n: its image count. Code: `RelationViews.groups` and `near_group_links` ([TASK-454](../../../backlog/tasks/task-454%20-%20Epic-8-datasource-groups-join-near-matched-datasources-only-above-an-overlap-bar-DEC-185.md), epic 8: groups join near-matched datasources only above an overlap bar).

## Table 1. Datasource groups, version 2 next to version 1

n = datasources (72 for 261023; 401 over all three zones: project 72, scraped 308, public 21).

| Scope | Rule | Groups | Size distribution (datasources per group: groups) | Largest |
|---|---|---|---|---|
| 261023 | exact hash (v1, [DEC-044](../../decisions/DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2) | 70 | 1: 69; 3: 1 | 3 |
| 261023 | old single-link rule (v1) | 33 | 1: 27; 2: 4; 3: 1; 34: 1 | 34 |
| 261023 | DEC-185, bar 0.05 (v2) | 51 | 1: 43; 2: 5; 4: 1; 7: 1; 8: 1 | 8 |
| all zones | exact hash (v1) | 388 | not recomputed | 9 |
| all zones | old single-link rule (v1) | 336 | 331 of 1; 3 of 2; 1 of 3; 1 of 61 | 61 |
| all zones | DEC-185, bar 0.05 (v2) | 369 | 1: 359; 2: 5; 3: 1; 4: 2; 8: 1; 13: 1 | 13 |

The 261023 row is built over the 72 datasources of the dataset and their image memberships only, as in version 1. The all-zone row uses all memberships and datasources of the three zones; the group of 13 holds 261023 datasources and public-set datasources joined through the images that 261023 shares with public sets.

Check against the DEC-185 analysis (52 groups, largest 8 expected for 261023): the largest group matches. The group count is 51, one fewer. With the leak-flagged relations other than near matches left out (20 relations: 10 `revision_of`, 6 `compiled_from`, 4 `same_as`) the same code gives 52 groups, largest 8, so the one group fewer comes from those relations joining one more pair of groups. The DEC-185 analysis most likely did not count them; I did not check its code. Without near matches the rule gives 70 groups, largest 3, as in version 1.

## Table 2. Near-linked datasource pairs by Wilson lower end

Datasource pairs linked by near matches but by no exact shared image (n = pairs; the lower end is that of k / n above). Further pairs share an exact image (2 in 261023, 20 over all zones); they join whatever their overlap and are not in the table, and in 261023 both also have near matches.

| Wilson lower end | 261023 pairs | All-zone pairs |
|---|---|---|
| below 0.05 (do not join) | 38 | 154 |
| 0.05 to below 0.2 | 16 | 22 |
| 0.2 to below 0.5 | 14 | 15 |
| at least 0.5 | 14 | 16 |
| all near-only pairs | 82 | 207 |
| of which join (lower end at least 0.05) | 44 | 53 |

Bands are closed at the lower end (0.05 belongs to the second row). The all-zone column counts pairs over all memberships of the three zones, so it includes pairs between 261023 datasources and public-set datasources; the 261023 column counts the 72 datasources only.

## What changed against version 1

The old rule joined 34 of the 72 datasources of 261023 into one group. Under the bar the largest group has 8: 38 of 82 near-only pairs in 261023 (46%) fall below the bar and no longer join. The 44 near-only pairs that still join have a lower end of at least 0.05; 28 of them at least 0.2.

## Not done here

No split or threshold was decided or changed (the bar 0.05 is the spec's, set by DEC-185). The near matches themselves (929,991 pairs, the open question of version 1: whether that many near matches at 4 bits mean real duplicates) were not re-examined.
