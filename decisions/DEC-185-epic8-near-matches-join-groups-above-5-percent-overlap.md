---
id: DEC-185
title: Epic 8 near matches join datasource groups only above a 5 percent overlap - amends rule 4 of DEC-154 point 8
status: accepted
area: [datasets]
created: 2026-12-09
from: []
related: [DEC-154, DEC-044, DEC-159, DEC-147]
superseded_by:
---
# DEC-185: Epic 8 near matches join datasource groups only above a 5% overlap

Accepted by the user on 2026-12-09 in an `/assist` session (exec mode, scope epic 8), after the
counts below.

## Context

Rule 4 of point 8 of [DEC-154](DEC-154-epic8-data-model.md) (epic 8 data model, matching rules)
says one shared image, exact or near, puts two datasources in one datasource group. Near means a
64-bit dHash (difference hash of the image) within 4 bits (rule 2 of the same point).

The first fill of the data catalog ([TASK-376](../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md), epic 8 first fill;
[record](../datasets/catalog/first_fill_v1.md)) found 929,991 near pairs over 54,704 of the 99,160
images with a membership (55%). Under rule 4 the 72 datasources of dataset 261023 fall into 33
groups, one of them holding 34 datasources; by exact matches alone ([DEC-044](DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) rule 2) they form 70
groups, the largest of 3.

A read-only analysis of the catalog on 2026-12-09 (counts only, not committed elsewhere) gave:

| Near pairs join two datasources when | 0 bits | 2 bits | 4 bits |
|---|---|---|---|
| one near pair links them (rule 4 as written) | 53 groups, largest 8 | 45, largest 12 | 33, largest 34 |
| overlap lower bound at least 5% | 59, largest 8 | 56, largest 8 | 52, largest 8 |
| overlap lower bound at least 20% | 63, largest 5 | 58, largest 8 | 57, largest 8 |
| overlap lower bound at least 50% | 65, largest 4 | 64, largest 5 | 62, largest 5 |

Table 1. Datasource groups of the 72 datasources of 261023 by joining rule and dHash limit. The
overlap is k/n: k images of the smaller datasource (by image count) with an exact or near match in
the other, n its image count; "lower bound" is the lower end of the 95% Wilson interval of k/n.
Datasource pairs that share an exact image join in every row.

At 4 bits, 81 datasource pairs are linked by at least one near pair; 15 rest on one image, 14 on 2
to 4, and 38 have an overlap lower bound below 5%. About 75% of near pairs at every limit lie
inside one datasource (frames of one sweep, likely). Even at 0 bits the dHash matches 97,619 pairs,
against 96 images shared by exact hash: equal dHashes are common between different ultrasound
images, so single near pairs chain datasources.

## Decision

1. **Near matches join two datasources only when their overlap is large enough.** In the
   datasource groups of the catalog, two datasources linked only by near matches join one group
   when the lower end of the 95% Wilson interval of k/n is at least **0.05** (k and n as in Table 1:
   images of the smaller datasource with an exact or near match in the other, over its image
   count). The bar is a value of the catalog spec (`matching`), not a constant in code.
2. **Unchanged:** one shared exact image still joins two datasources (DEC-044 rule 2); a
   leak-flagged relation (DEC-154 point 7, value lists) still joins; the near image match of rule 2
   (64-bit dHash within 4 bits) and the stored `near_duplicate_of` relations stay as they are. No
   catalog row is changed or added by this decision; groups are a view over the stored relations.
3. **Why 5% and not higher.** For splits, joining too much is the safe error (a missed join can leak
   images between a test split and training). 5% joins the most of the bars tried and costs 5 groups
   against 20% (52 against 57 at 4 bits); both keep the largest group at 8.
4. **Not decided here:** whether near matches at 4 bits are good enough to drop single images as
   duplicates. That belongs to step 6 of epic 8 (data tasks read the catalog;
   [DEC-147](DEC-147-epic8-mission-data-catalog.md), epic 8 mission) and the drop-or-group choice
   per use ([DEC-159](DEC-159-epic8-catalog-protocol.md), epic 8 protocol).

## Consequences

- Rule 4 of point 8 of DEC-154 now reads: one shared exact image, a leak-flagged relation, or near
  matches above the overlap bar of point 1 put two datasources in one datasource group. DEC-154
  stays accepted for everything else.
- A method task changes `sonoai.catalog.views` (datasource groups) and `configs/catalog/spec.yaml`
  (the bar), with synthetic tests. Then the first fill record gets a version 2 table of groups (a
  new record file, not an edit of version 1).
- The groups view stays a recommendation for the training epics (DEC-159 point 5); each training
  epic chooses its split unit.
- The bar can be changed later by a new DEC; since groups are computed from stored relations, a
  change costs one spec value and a rerun of the view.
