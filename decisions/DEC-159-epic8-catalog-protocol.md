---
id: DEC-159
title: Epic 8 catalog protocol - project-zone catalog folder as the one place outside derived/, writers and write rules, epic 2 through an adapter, splitting left to the training epics
status: accepted
area: [datasets, data-security]
created: 2026-12-02
from: [DIS-092]
related: [DEC-147, DEC-154, DEC-156, DEC-044, DEC-053, DEC-081, DEC-082]
superseded_by:
---
# DEC-159: Epic 8 catalog protocol

## Context

Step 4 (protocol) of epic 8, the data catalog epic
([DEC-147](DEC-147-epic8-mission-data-catalog.md), mission;
[DEC-154](DEC-154-epic8-data-model.md), data model;
[DEC-156](DEC-156-epic8-storage-and-access.md), storage and access). The draft, the writers table
and the conflict with the `derived/` rule of CLAUDE.md are in
[DIS-092](../discussions/DIS-092-epic8-catalog-protocol.md) (epic 8 protocol discussion).

## Decision

The user accepted this on 2026-12-02 (consult session, DIS-092: "ok" to questions Q1 and Q2, the
writers, the write rules and the tasks; question Q3 changed by the user, point 5 below).

1. **Project-zone catalog place.** `$SONOAI_DATA_FILES_ROOT/catalog/` is the one place outside a
   dataset's `derived/` folder where tables derived from a project dataset may be written, and only
   catalog tables written through `sonoai.catalog`. CLAUDE.md (patient-data rules) gets this
   exception, approved by the user. This confirms point 2 of DEC-156 (places per privacy zone). All
   other rules stay: machine01 only, no plain copy off machine01 ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md)), never in git.
2. **Writers.** Each source step writes its own rows through `sonoai-catalog` commands, as DIS-092
   Table 1: `ingest-dataset` (dataset versions, own datasources, images, memberships, copies),
   `ingest-roboflow` (epic 2), `ingest-public` (epic 4, from `configs/catalog/public_sources.yaml`,
   public metadata in git), `ingest-sample-file` (frozen sample files and splits), `relate` (the
   relation views), `review` (a person confirms or rejects a relation, or overrides a status).
3. **Write rules** (DIS-092 section 2): through the code only, with spec and zone checks;
   repeatable (an ingest writes only what changed); traceable (writer and board task or record on
   every event and computed attribute); status by events only; the scraper instance writes
   scraped-zone parts to the scrape bucket only and machine01 pulls them; `sonoai-catalog check`
   after every ingest, its result logged; a new value-list entry is a spec commit, a change of
   meaning is a DEC of epic 8.
4. **Epic 2 feeds the catalog through an adapter.** `ingest-roboflow` reads epic 2's own index and
   dedup tables after each run; epic 2 code is unchanged until it is changed anyway (step 6, when
   its dedup reads the catalog views).
5. **Splitting is not epic 8's concern** (the user, 2026-12-02). Each training epic or task decides
   its split. The catalog offers its datasource groups (DEC-154 point 8 rule 4: datasources joined
   by an exact or near image match or a leak-flagged relation) as a view any split may use.
   **Recommendation, not a rule:** a split that mixes datasources from several origins, or that
   should guard against re-encoded copies, should consider the catalog's groups as its test unit
   instead of the exact-hash groups of rule 2 of
   [DEC-044](DEC-044-cirrhosis-sample-set-quality-filter-and-split.md) (cirrhosis sample set). The
   first fill report gives the counts that help a training epic choose.

   This amends point 2 of DEC-147 (what the catalog serves: splits now read "offers datasource
   groups to the training epics") and its outcome D4 (now: "dedup and labeling project building
   read the catalog; the datasource groups view is offered to the training epics"), and the first
   consequence of DEC-154 (no step of epic 8 switches splits to the catalog).

## Consequences

- Board: a method task for the ingest commands (after [TASK-370](../../backlog/tasks/task-370%20-%20Epic-8-data-catalog-core-catalog-spec-YAML-and-doc-append-only-part-file-writer-with-spec-and-privacy-zone-checks-current-state-and-history-views-compact-with-lock-check-and-report-commands-synthetic-tests-DEC-156.md), epic 8 catalog core, and [TASK-371](../../backlog/tasks/task-371%20-%20Epic-8-data-catalog-relation-views-exact-and-near-image-matches-datasource-containment-with-Wilson-interval-overlap-and-datasource-groups-synthetic-tests-DEC-154-point-8.md),
  relation views) and a data task for the first fill on machine01, whose table list the user
  approved with this DEC. No task to switch splits.
- CLAUDE.md gets the point 1 exception (consult branch, merged with the user's go-ahead in the same
  session). Rule D1 of the command policy ("copies data outside its dataset's derived/ folder") is
  about copies of data, not catalog tables; whether its text should name the exception is the
  user's call (only the user changes the policy).
