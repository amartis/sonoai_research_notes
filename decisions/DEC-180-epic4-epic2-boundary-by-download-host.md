---
id: DEC-180
title: Boundary between epic 4 and epic 2 by download host - Roboflow Universe is epic 2, every other host is epic 4; for a set on both, epic 4 downloads the original
status: accepted
area: [datasets, data-security]
created: 2026-12-09
from: [DIS-102]
related: [DEC-081, DEC-082, DEC-117, DEC-156, DEC-179]
superseded_by:
---
# DEC-180: Boundary between epic 4 and epic 2 by download host

## Context

[DEC-117](DEC-117-epic4-mission-public-ultrasound-datasets.md) (mission of epic 4) point 4 left the
boundary with epic 2 ([DEC-081](DEC-081-epic2-mission-roboflow-universe-ultrasound-scraper.md),
Roboflow Universe scraper) open; the stage 1 study left Roboflow-hosted datasets to epic 2. Both
epic status pages list it under Open issues. The two epics store their data under different rules:
scraped Universe data under [DEC-082](DEC-082-scraped-universe-images-plain-in-a-private-s3-bucket.md)
(no RunPod, no storage on the GPU box), public ultrasound sets under
[DEC-179](DEC-179-epic4-public-ultrasound-sets-storage-rule.md) (training on the GPU box and RunPod).

## Decision

The user accepted this on 2026-12-09 ("ok" to the default of [DIS-102](../discussions/DIS-102-epic4-storage-rule-and-epic2-boundary.md), question 2).

1. **By download host.** Epic 2 owns everything downloaded from Roboflow Universe; it stays in the
   scraped zone under DEC-082. Epic 4 owns everything downloaded from any other host (for example
   Zenodo, figshare, Mendeley Data, Kaggle, TCIA, Hugging Face, GitHub, journal pages); it is in the
   public zone under DEC-179.
2. **A set on both.** Epic 4 downloads the original from its publisher. The Roboflow copy stays an
   epic 2 datasource in the scraped zone and is linked as a duplicate in the data catalog (epic 8,
   [DEC-156](DEC-156-epic8-storage-and-access.md) privacy zones) when dedup finds it. Training uses
   the original. A Roboflow copy is never moved into the public zone.
3. **Original not reachable.** Epic 4 may use a third-party copy outside Roboflow (as for BEHSOF on
   Kaggle, [DEC-141](DEC-141-epic4-fatty-liver-public-sets-common-box.md)), recorded as a re-upload.
4. **Search.** Epic 2 searches only Roboflow Universe; epic 4 does not scrape Roboflow Universe.

## Consequences

- The epic 2 and epic 4 status pages drop the boundary from Open issues and state it under Serves
  and uses.
- No new catalog code: the duplicate link uses the catalog's dedup across datasources as it is.
- Best alternative not taken: by origin (a Roboflow copy of a published set counts as epic 4). It
  would win if Roboflow copies often carry labels the originals lack, or if originals are often
  unreachable. Cost to reverse: low while the epics share few sets.
