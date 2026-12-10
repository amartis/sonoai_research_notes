---
id: DEC-191
title: Epic 7 test estimate - the split stays, three more runs, scores pooled over three parts of whole datasource groups
status: proposed
area: [datasets, training]
created: 2026-12-10
from: [DIS-110]
related: [DEC-153, DEC-155, DEC-144, DEC-158]
superseded_by:
---
# DEC-191: Epic 7 test estimate pooled over three parts

**Status: proposed.** Drafted by an `/assist` session (scope: epic 7) on 2026-12-10. It is accepted only when
the user says so.

## Context

[DIS-110](../discussions/DIS-110-epic7-test-estimate-over-three-parts.md) (epic 7 test estimate) has the counts. In the split of [DEC-153](DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md) (epic 7 split) the test split holds 4
datasource groups, with all 15 tumor positives in one. A second round of three runs, with other groups held
out, lets each class be tested on 13 or more groups.

## Decision

1. **The split of DEC-153 stays** for [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (epic 7 first round). Its results are kept.
2. **Three parts of whole datasource groups.** Part 1 is the current test split, part 2 the current validation
   split. Part 3 is cut from the current training split: whole groups, 12% to 22% of the 15,257 samples, with
   every minimum of DEC-153 rule 4 (minimum counts) and tumor positives from at least 2 groups. A feasible
   part 3 has 9 groups and 19.2% of the samples.
3. **Three more runs** (spot-only, diffuse-only, joint; seed 0; the recipes of [DEC-158](DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md), epic 7 optimisation).
   They train on every sample outside parts 2 and 3. **This includes part 1, the current test split**, so these
   models are never scored on part 1.
4. **Scoring.** Part 1 is scored with the first-round models, as [DEC-155](DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (epic 7 metrics) says. Part 2 is scored
   with the new models, checkpoint and thresholds chosen on part 3; part 3 the same, chosen on part 2.
5. **Pooling.** Sensitivity, specificity and Dice are pooled over the three parts, each sample at its own part's
   threshold. AUC is given per part and as the mean of the three, because scores of different models are not on
   one scale. Intervals: the bootstrap over datasource groups of DEC-155 rule 3 (the bar), over all groups of
   the three parts.
6. **The bar.** The bar values of DEC-155 rule 3 do not change. They are judged on the pooled figures, with the
   part 1 figures beside them.
7. **Order.** This decision is accepted or rejected before anyone reads a test result of TASK-374. Its
   training-time validation scores may be read.

## Consequences

- Limits to state in the report: part 2 chooses the first-round checkpoints and informs the model choice before
  it is tested, so the pooled figures are slightly optimistic; the datasource group with 79 of the 133 tumor
  positives is never tested and is about 77% of the tumor training positives.
- Work when accepted: code and a new versioned table for part 3 and the pooled report (the table needs the
  user's ok), then the three runs, which need a new spending approval (estimate $5 to $7, not measured).
- Reversal before the runs costs nothing; after them, the first round still stands on its own.
