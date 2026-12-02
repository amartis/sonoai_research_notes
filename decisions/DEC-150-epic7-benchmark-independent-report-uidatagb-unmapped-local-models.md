---
id: DEC-150
title: Epic 7 benchmark - an independent report; UIdataGB run unmapped, folders compared after; open-weight models run on machine01
status: accepted
area: [training, datasets]
created: 2026-12-02
from: [DIS-085]
related: [DEC-144, DEC-024, DEC-142]
superseded_by:
---
# DEC-150: Epic 7 benchmark

## Context

[DIS-085](../discussions/DIS-085-epic7-benchmark-independent-uidatagb-local-models.md) (epic 7
benchmark). The user's answers of 2026-12-02. Rule 8 of
[DEC-144](DEC-144-epic7-mission-gallbladder-diseases.md) (epic 7 mission) left the plan to this topic.

## Decision

1. **Independent.** The benchmark is a report beside the epic 7 result, with no bar. It does not shape
   the epic 7 split, metrics, bar or checkpoint choice, and no public set is trained on (DEC-144 rule 8).
2. **UIdataGB, unmapped.** Each epic 7 model runs on all UIdataGB images as one pool; folder names are
   not used during the test, and no folder is mapped to an epic 7 class. Each image gets a score per
   class and a yes or no at the threshold fixed on our validation groups.
3. **Folders compared after.** Then a table of folder against predicted class (counts and shares of
   images flagged per class) and the score spread per folder show how predictions and folders relate.
   Any relation of a folder to an epic 7 class is decided by the user after that table, by a new DEC.
4. **Other solutions on our test groups.** One or two public models with open weights, run on machine01
   only ([DEC-024](DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), plain
   data never leaves machine01); no model behind an API sees our images. Which models: a follow-on task.
5. **Published results.** Published UIdataGB results are listed for context, marked as classification
   results on a set with no normal class, not compared as equals.
6. **GBCU** only after the user signs its agreement; not part of this plan.

## Consequences

- UIdataGB gives no sensitivity or specificity until the user relates folders to classes.
- The UIdataGB copy comes from epic 4's download ([DEC-142](DEC-142-epic4-disease-label-public-sets-common-box.md));
  running on it needs a trained epic 7 model.
