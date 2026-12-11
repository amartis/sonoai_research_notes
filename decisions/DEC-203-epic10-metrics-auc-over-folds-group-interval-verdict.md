---
id: DEC-203
title: Epic 10 metrics - AUC of the head's score as the mean over three folds with a 95% confidence interval over datasource groups, final bar 0.85 with a three-way verdict that must also hold without the largest stone group, the operating point at a validation specificity of 0.90, outline scores with no bar
status: proposed
area: [training]
created: 2026-12-11
from: [DIS-115]
related: [DEC-170, DEC-195, DEC-196, DEC-197, DEC-200, DEC-201, DEC-202, DEC-112, DEC-186, DEC-155]
superseded_by:
---
# DEC-203: Epic 10 - metrics: AUC over the folds, an interval over datasource groups, the verdict

**Status: proposed.** Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md)
(decide the metrics of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-115](../discussions/DIS-115-epic10-benchmark-and-metrics-topics.md) (epic 10 benchmark and
metrics topics); its Table 1 holds the facts cited here as M1 to M4 and H1 to H4. Lines marked
"Assumption" go beyond the records.

## Context

Rule 8 of the mission ([DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10
mission, accepted 2026-12-04) gave a provisional bar: an AUC (area under the receiver operating
characteristic curve) of at least 0.85 as the mean over the folds, with a 95% interval, for
hydronephrosis, stone and "any finding", and left the final bar to this topic. Since then:
[DEC-200](DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md) (task
definition) makes the image-level head's score the score that counts;
[DEC-201](DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md) (dataset
preparation) fixes three folds and holds one datasource group out;
[DEC-197](DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md) (label layers) and
[DEC-195](DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (reported meaning of
the five labels) add cuts of every result; and
[DEC-202](DEC-202-epic10-benchmark-uri-cad-mapping-human-line-open-kidney.md) (epic 10 benchmark,
proposed) fixes what is scored on URI-CAD (the sealed external test set).

## Decision (proposed)

1. **The main score of a finding** is the AUC of its head's score (rule 1 of DEC-200) on the test
   split of a fold, over the crops whose state for that finding is positive or closed negative. The
   estimate is the mean of the three folds' AUC values (rule 8 of DEC-170).
2. **95% confidence interval over datasource groups.** Percentile bootstrap, 2,000 replicates,
   seed 0: in each replicate the datasource groups of each fold's test split are drawn again with
   replacement, the three AUC values and their mean are computed again; a replicate in which a fold
   has no positive or no negative is drawn again. A report marks an interval as unreliable when a
   fold has fewer than 5 datasource groups with a positive. On URI-CAD and on the held-out copy of
   Open Kidney, which have no datasource groups, images are drawn again.
3. **Final bar: 0.85**, for hydronephrosis, stone and "any finding" (rule 5), on the folds; and on
   URI-CAD for hydronephrosis and "any finding" (Table 1 of DEC-202). The number stays weakly sourced
   (fact M1 of DIS-115); it is the bar the user accepted with the mission, and no better source was
   found. Cyst, renal mass and `nephritis` are scored the same way and have no bar.
4. **Three-way verdict**, as rule 2 of [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics): **met**
   when the AUC is at least 0.85 and the lower end of its 95% confidence interval is at least 0.80;
   **missed** when the upper end is below 0.85; otherwise **not settled**. For stone and "any finding" on the folds, the same
   verdict is also taken with the largest stone group left out of the test splits, and the verdict
   of the finding is the worse of the two. Assumption: this goes beyond rule 7 of DEC-170, which only
   asks for that result to be reported.
5. **"Any finding" for the bar** is the highest of the four head scores without `nephritis` (rule 4
   of DEC-200), scored on the crops whose state is known for all four: positive when one of the four
   is positive (2,916 crops today), negative when all four are closed negatives. A crop whose only
   positive finding is `nephritis` is left out (631 crops; rule 8 of DEC-170). A crop with
   `nephritis` unknown and the four known stays (rule 1 of
   [DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md), a skipped task
   leaves out that finding only), though it is no finding-free kidney (rule 3 of DEC-196); the result
   without these crops is given beside it. The variant
   with `nephritis` as a fifth score is reported with no bar.
6. **The operating point.** For each fold and finding, the threshold is the lowest score at which
   the specificity on the fold's validation split is at least 0.90. Reported: sensitivity and
   specificity on the test split at that threshold, as the mean over the folds with the interval of
   rule 2; and the sensitivity at a specificity of 0.95 and the specificity at a sensitivity of 0.95
   read from the test curve.
7. **The operating-point condition** (the validation-minus-test check of rule 4 of
   [DEC-112](DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics): for
   the three findings with a bar, the specificity on test is at least 0.80, and sensitivity and
   specificity on test are each at most 0.10 below their validation values. It is a result of its
   own, beside the verdict of rule 4. **No bar on the sensitivity in stage 1**: the two labeling
   projects of 261023 reach a sensitivity of 0.47 to 0.87 against each other for stone (fact H2), so
   no human level is known. The two human points are shown beside the sensitivity; a bar can be set
   by a new decision after a blinded second reading (rule 9 of DEC-202).
8. **Every result table has these lines** (rule 7 of DEC-170; rules 1, 4, 6 and 8 of DEC-197; rule 4
   of DEC-195; rule 2 of DEC-200): the reference type tag; per datasource group; inside datasource
   groups (the mean of the AUC values of the groups that hold at least 10 positives and 10 closed
   negatives of the finding); with the largest stone group left out; each finding on the crops where
   it is the only positive finding; hydronephrosis sensitivity below and above the median
   finding-to-kidney area ratio of its datasource group; the `nephritis` score on crops with no
   hydronephrosis and no renal mass; the table of cross-finding alarms; and, beside the head's
   score, the two scores read from pixels. When the AUC inside datasource groups is more than 0.05
   below the AUC over the folds, the report says that the score partly measures the datasource.
9. **"Near chance" for `nephritis`** (rule 5 of DEC-195): the upper end of the 95% confidence
   interval of its AUC on crops with no hydronephrosis and no renal mass is below 0.65. Then dropping
   it as an output is put to the user.
10. **The held-out copy of Open Kidney and the sealed sets** are scored with the mean of the three
    fold models' scores per image. The held-out group's finding results are on a line of their own
    and are never pooled with the folds (rule 2 of DEC-201). The sensitivity and specificity there
    are given per fold model at its own threshold, as mean and range.
11. **Outline scores, no bar.** For each of the four finding channels and the kidney channel: Dice
    per crop that has a reference outline (mean, median, share under 0.5); for stone also the share
    of reference outlines that the predicted area touches; on closed negatives the share of crops
    with a predicted area above 0.1% of the image. The kidney channel on Open Kidney is scored
    against the two sonographers (rule 11 of DEC-202).
12. **Score zones, reported only** (rule 9 of DEC-197 left this here): below the threshold at a
    validation sensitivity of 0.95, above the threshold at a validation specificity of 0.95, and
    between; the report gives the share of test crops and the share of positives in each. The model
    has no "uncertain" output.
13. **A comparison run is better** (rule 9 of DEC-201, the public kidney stone set) when the stone
    AUC inside datasource groups rises by at least 0.02 and the stone specificity of rule 6 does not
    fall by more than 0.02, on the same folds and seed.
14. **Looks at the test splits.** A recipe is changed on validation results only. A report lists
    every scoring of the folds' test splits. URI-CAD and Open Kidney are scored in one scoring event
    (rule 2 of DEC-202).
15. **Seeds.** The verdict is given on the runs that were planned before the first result. No run
    and no seed is added to change a verdict (as rule 2 of DEC-186, epic 9 metrics). When several
    seeds are planned, their scores are averaged per crop before scoring. How many seeds are planned
    is for the optimisation topic
    ([TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md),
    decide optimisation).

## Consequences

- One `method` task follows when this decision is accepted: the per-crop score record and the report
  of epic 10 (the scores, the interval of rule 2, the verdict, the lines of rule 8), tested on
  synthetic data.
- Stone can end as "not settled": without the largest stone group, 924 stone positives are left in
  22 datasource groups.
- No claim on sensitivity is made in stage 1.
- TASK-425 goes to Review when the user accepts this decision.

## Options not taken

- **All test scores pooled into one AUC**: the three models' scores are on different scales.
- **An interval over crops**: crops of one datasource group are not independent, and the test unit
  is the datasource group (rule 7 of DEC-170).
- **Epic 3's bar on sensitivity (0.80) and specificity (0.90)**: no human level is known for these
  labels.
- **A higher or lower AUC bar**: no source supports another number.
- **The result without the largest stone group as a reported line only**: a bar carried by one
  datasource group is not the claim of the mission. It would win if the user wants the verdict
  exactly as rule 8 of DEC-170 words it.
