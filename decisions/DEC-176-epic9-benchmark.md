---
id: DEC-176
title: Epic 9 benchmark - BrEaST is the sealed external test set, stage 1 compares held-out results with published cross-set numbers and the human-reader line, an open-weight outline comparator and the BUSI copies report come after the first result
status: accepted
area: [training, datasets]
created: 2026-12-04
from: [DIS-101]
related: [DEC-168, DEC-172, DEC-173, DEC-175, DEC-150, DIS-096]
superseded_by:
---
# DEC-176: Epic 9 benchmark

**Status: accepted** by the user on 2026-12-04 (consult session), as written. Drafted by a research assistant session (`/assist`, theory mode) on
2026-12-04 for
[TASK-409](../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md)
(decide: epic 9 benchmark).

## Context

Rule 5 of [DEC-168](DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission, breast
ultrasound diagnosis) asks for a sealed external test set, chosen after the fingerprint match, and
its rule 10 for three comparisons in an independent report: published results, open-weight models
run on machine01, and a human-reader line. The match shows that the public set BrEaST shares no
image with 261023, BUS-BRA, BUSI or BUSI_WHU; fewer than 5 of its images are near to 28 images of
the public set BUS-CoT. No open-weight model gives a validated malignancy score, and the open
segmentation models have seen part of the public sets (fact J7 of
[DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md), epic 9
proposals: dataset preparation and splitting, benchmark).

## Decision

1. **BrEaST is the sealed external test set.** It is in no training, validation or tuning step; the
   28 BUS-CoT images near to it are out of every split (rule 5 of [DEC-175](DEC-175-epic9-dataset-preparation-splitting.md), epic 9 dataset
   preparation). It is scored once, in the form of rule 9 of
   [DEC-172](DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (epic 9
   answers to the seven research questions). Its clinical sheet is not read before that.
2. **Stage 1 compares external results only.** The model's results on held-out datasource groups and
   on the sealed set stand next to published cross-set results, quoted as reported with each
   number's split and whether copies were handled. No training inside one public set and no run of
   another group's model in stage 1.
3. **Human-reader line.** On BUS-BRA as recorded (AUC 0.889, 95% CI 0.871 to 0.907); when BUS-BRA is
   held out, the model is also scored on each shipped test fold next to the reader. On BrEaST the
   set's own BI-RADS category gives a second line at the final test. Both follow rule 10 of DEC-172
   and rule 7 of [DEC-173](DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference
   standard and reader ambiguity).
4. **Open-weight comparison: outline only, after the first held-out result.** A model is scored only
   on public sets it has not seen, with no prompt taken from the reference mask. Its task is created
   then.
5. **The report on the copies inside BUSI** is its own experiment after stage 1: the stage 1 recipe
   trained on the BUSI family alone, 5 folds by image against 5 folds by duplicate group, with the
   counts of rule 8 of DEC-172. It never counts toward the bar.
6. **Numbers of products and reader studies are context**, in one table marked "private test set".
7. **The benchmark is an independent report**, as rule 1 of
   [DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (epic 7
   benchmark).

## Consequences

- Training on BUS-CoT datasources keeps the seal only through the dropped near images; the sample
  table task lists them from the match table.
- A within-set number (BUS-BRA's own 5 folds) is not produced; it can be added as 5 runs if a paper
  needs it.
- Follow-on tasks come later: the open-weight outline comparator and the BUSI copies experiment,
  each after the first held-out result.
