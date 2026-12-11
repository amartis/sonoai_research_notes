---
id: DEC-203
title: Epic 10 metrics - AUC of the head's score as the mean over three folds with a 95% confidence interval over datasource groups, final bar 0.85 with a three-way verdict that must also hold without the largest stone group, the operating point at a validation specificity of 0.90, outline scores with no bar
status: accepted
area: [training]
created: 2026-12-11
from: [DIS-115]
related: [DEC-170, DEC-192, DEC-195, DEC-196, DEC-197, DEC-200, DEC-201, DEC-202, DEC-205, DEC-112, DEC-186, DEC-155]
superseded_by:
---
# DEC-203: Epic 10 - metrics: AUC over the folds, an interval over datasource groups, the verdict

**Status: accepted** by the user on 2026-12-11 ("ok to all three", on the condition that rule 18 is no burden in file size or computation, which was checked the same day (the numbers are in rule 18)). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md)
(decide the metrics of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-115](../discussions/DIS-115-epic10-benchmark-and-metrics-topics.md) (epic 10 benchmark and
metrics topics); its Table 1 holds the facts cited here as M1 to M4 and H1 to H4. An independent
second opinion was taken the same day and nine of its points are worked in (section "Second opinion"
of DIS-115). Lines marked "Assumption" go beyond the records.

**Amended on 2026-12-11** by the user ("ok" to three questions, in an `/assist` session), in
[TASK-516](../../backlog/tasks/task-516%20-%20Epic-10-report-AUC-over-three-folds-95-confidence-interval-over-datasource-groups-three-way-verdict-operating-point-the-lines-of-every-result-table-curves-and-the-trial-of-the-interval-synthetic-tests-DEC-203.md)
(epic 10 report), before any training run. No rule changes; two points are made exact:

- **The trial of rule 3 (the interval tried out on made-up scores)** is run with three sizes of a
  random score shift per datasource group: 0, 0.5 and 1 standard deviation of the scores. For each
  size the made-up scores are set so that the expected mean of the three folds' AUC is the stated
  AUC (0.80, 0.85 or 0.90). The first version of the code let the shift lower the AUC itself (0.83
  for a stated 0.90).
- **Five readings** of wordings that this decision and
  [DEC-197](DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md) (label layers) left
  open:
  1. a finding is the only positive finding of a crop (rule 9) when the other four are closed
     negatives;
  2. "no hydronephrosis and no renal mass" (rules 9 and 10) means that both are closed negatives;
  3. for "any finding" with `nephritis` as a fifth score (rule 6, no bar) a crop is negative only
     when all five findings are closed negatives;
  4. with three seeds (rule 17) the middle seed is chosen by its estimate on all datasource groups,
     not by the one without the largest stone group;
  5. on the sets scored apart (rule 11: URI-CAD and the held-out copy of Open Kidney) the bootstrap
     draws the images with a positive and the images without apart, as rule 2 does with datasource
     groups.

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
accepted 2026-12-11) fixes what is scored on URI-CAD (the sealed external test set).

## Decision

1. **The main score of a finding** is the AUC of its head's score (rule 1 of DEC-200) on the test
   split of a fold, over the crops whose state for that finding is positive or closed negative. The
   estimate is the mean of the three folds' AUC values (rule 8 of DEC-170). No scores of two models
   are averaged or pooled, on any set.
2. **95% confidence interval over datasource groups.** Percentile bootstrap, 2,000 replicates,
   seed 0: in each replicate the datasource groups of each fold's test split are drawn again with
   replacement, the groups that hold a positive of the finding and the groups that hold none drawn
   apart, so that every replicate has positives and negatives; the three AUC values and their mean
   are computed again. A report marks an interval as unreliable when a fold has fewer than 5
   datasource groups with a positive. On URI-CAD and on the held-out copy of Open Kidney, which have
   no datasource groups, images are drawn again. Limit, stated in every report: the interval holds
   the variation between datasource groups, not that between seeds or between ways to cut the folds.
3. **The interval is tried out before the first run.** On the fixed folds, with made-up scores of a
   known AUC (0.80, 0.85, 0.90), the method task computes how wide the interval of rule 2 is for
   each finding with a bar, with and without the largest stone group, and which verdict of rule 5
   follows. If "met" cannot be reached for a finding at a true AUC of 0.90, the user is told before
   any run, and rules 2 and 5 are looked at again. Reason: one datasource group holds half of the
   stone positives, so a resample of its fold either holds it or does not, and the interval can be
   too wide for any verdict.
4. **Final bar: 0.85**, for hydronephrosis, stone and "any finding" (rule 6), on the folds; and on
   URI-CAD for hydronephrosis and "any finding" (Table 1 of DEC-202). The number stays weakly sourced
   (fact M1 of DIS-115); it is the bar the user accepted with the mission, and no better source was
   found. Cyst, renal mass and `nephritis` are scored the same way and have no bar.
5. **Three-way verdict**, as rule 2 of [DEC-186](DEC-186-epic9-metrics.md) (epic 9 metrics): **met**
   when the AUC is at least 0.85 and the lower end of its 95% confidence interval is at least 0.80;
   **missed** when the upper end is below 0.85; otherwise **not settled**. For stone and "any
   finding" on the folds, the same verdict is also taken with the largest stone group left out of
   the test splits, and the verdict of the finding is the worse of the two. Assumption: this goes
   beyond rule 7 of DEC-170, which only asks for that result to be reported.
6. **"Any finding" for the bar** is the highest of the four head scores without `nephritis` (rule 4
   of DEC-200). A crop is positive when any of the four findings is positive (2,916 crops today) and
   negative when all four are closed negatives. A crop whose only positive finding is `nephritis` is
   left out (631 crops; rule 8 of DEC-170). A crop with `nephritis` unknown and the four closed
   negatives stays as a negative (rule 1 of
   [DEC-196](DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md), a skipped task
   leaves out that finding only), though it is no finding-free kidney (rule 3 of DEC-196); the result
   without these crops is given beside it. The variant with `nephritis` as a fifth score is reported
   with no bar.
7. **The operating point.** For each fold and finding, the threshold is the lowest score at which
   the specificity on the fold's validation split is at least 0.90. Reported: sensitivity and
   specificity on the test split at that threshold, as the mean over the folds with the interval of
   rule 2; and the sensitivity at a specificity of 0.95 and the specificity at a sensitivity of 0.95
   read from the test curve.
8. **The operating-point condition**: for the three findings with a bar, the specificity on the test
   split at the threshold of rule 7 is at least 0.80. It is a result of its own, beside the verdict
   of rule 5. The difference between validation and test is reported for sensitivity and specificity
   and is not judged: the checkpoint is chosen on the same validation split (rule 5 of
   [DEC-205](DEC-205-epic10-optimisation-recipe-rounds-seeds.md), epic 10 optimisation, accepted 2026-12-11),
   so the validation values are too good. **No bar on the sensitivity in stage 1**: the two labeling
   projects of 261023 reach a sensitivity of 0.47 to 0.87 against each other for stone (fact H2), so
   no human level is known. A bar can be set by a new decision after a blinded second reading (rule
   9 of DEC-202).
9. **Every result table has these lines** (rule 7 of DEC-170; rules 1, 4, 6 and 8 of DEC-197; rule 4
   of DEC-195; rule 2 of DEC-200): the reference type tag; per datasource group; inside datasource
   groups (the mean of the AUC values of the groups that hold at least 10 positives and 10 closed
   negatives of the finding); with the largest stone group left out; each finding on the crops where
   it is the only positive finding; hydronephrosis sensitivity below and above the median
   finding-to-kidney area ratio of its datasource group; the stone result by thirds of the stone's
   size against the kidney; the `nephritis` score on crops with no hydronephrosis and no renal mass;
   the table of cross-finding alarms; and, beside the head's score, the two scores read from pixels.
   When the AUC inside datasource groups is more than 0.05 below the AUC over the folds, the report
   says that the score partly measures the datasource.
10. **"Near chance" for `nephritis`** (rule 5 of DEC-195): the upper end of the 95% confidence
    interval of its AUC on crops with no hydronephrosis and no renal mass is below 0.65. Then
    dropping it as an output is put to the user.
11. **The held-out copy of Open Kidney and the sealed sets** are scored by each fold's model apart,
    and the estimate is the mean of the three AUC values, as on the folds; sensitivity and
    specificity are given per fold model at its own threshold, as mean and range. The held-out
    group's finding results are on a line of their own and are never pooled with the folds (rule 2
    of DEC-201).
12. **The human line on the same crops.** The crops that two labeling projects answered (778 today)
    are scored by the model of the fold that tests their datasource group, contested crops included,
    against each project's answers in turn; the two human points of rule 9 of DEC-202 are shown
    beside these curves and beside no other. This is a comparison only: a contested crop stays out
    of every other score (rule 2 of
    [DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent and contested
    answers).
13. **Outline scores, no bar.** For each of the four finding channels and the kidney channel: Dice
    per crop that has a reference outline (mean, median, share under 0.5); for stone also the share
    of reference outlines that the predicted area touches; on closed negatives the share of crops
    with a predicted area above 0.1% of the image. The kidney channel on Open Kidney is scored
    against the two sonographers (rule 11 of DEC-202).
14. **Score zones, reported only** (rule 9 of DEC-197 left this here): below the threshold at a
    validation sensitivity of 0.95, above the threshold at a validation specificity of 0.95, and
    between; the report gives the share of test crops and the share of positives in each. The model
    has no "uncertain" output.
15. **A comparison run is judged on the validation splits**, never on a test split: the mean, over
    the three folds, of the validation AUC. The public kidney stone set (rule 9 of DEC-201) is
    admitted when the stone validation AUC rises by at least 0.02 and no score with a bar falls by
    more than 0.02, on the same folds and seed. This replaces the wording of rule 9 of DEC-201 (the
    stone score "on the held-out groups", "inside datasource groups", and the specificity): a
    validation split holds too few datasource groups for a score inside groups, and its specificity
    is 0.90 by the threshold rule. The scores inside datasource groups on the test splits are
    reported for both runs afterwards and change no choice.
16. **Looks at the test splits.** A recipe is changed on validation results only. A report lists
    every scoring of the folds' test splits. URI-CAD and Open Kidney are scored in one scoring event
    (rule 2 of DEC-202).
17. **Seeds.** The verdict is given on the runs that were planned before the first result. No run
    and no seed is added to change a verdict (as rule 2 of DEC-186). With three planned seeds, each
    seed gives its own estimate and interval; all three are reported, and the verdict is read on the
    seed with the middle estimate. How many seeds are planned is for the optimisation topic
    ([TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md),
    decide optimisation).
18. **The per-crop score record.** At every evaluation, every scored split (validation, test and
    the held-out copy of Open Kidney; the sealed sets in their scoring event) is written as one
    record per crop: the head's score of each finding, the two scores read from pixels, the Dice of
    each channel, the state of each finding, the datasource group and the fold. Every number of this
    decision is computed from this record, so the receiver operating characteristic curve of any
    finding, and from it and the share of positives the precision-recall curve, can be drawn after
    training without running the model again. The report draws the receiver operating
    characteristic curve of every finding with a bar, per fold, with the operating point of rule 7
    marked. A run keeps the records of the chosen epoch and of the last epoch and deletes the
    others when it ends. The record holds crop identifiers: it stays with the run's files and out
    of committed text. Added on 2026-12-11 on the user's question whether the curve can be drawn
    after training.
    **Cost, checked on 2026-12-11.** Computation: none worth counting; the scores come from the
    evaluation pass that runs every epoch anyway, and the record is one small file per split and
    epoch. Size: about 0.8 kB per crop as JSON lines (computed on a made-up record), so at most about
    4.5 MB per epoch for at most about 5,600 crops (test split, validation split and held-out group
    of one fold; arithmetic), about 9 MB kept per run and about 135 MB for the 15 planned runs.
    Keeping every epoch would be about 90 MB per run. For comparison, the 22 earlier runs of the
    project that wrote per-sample files hold 26 MB of them per run (median; largest 415 MB).

## Consequences

- One `method` task follows when this decision is accepted: the per-crop score record of rule 18 and the report
  of epic 10 (the scores, the interval of rule 2 with its trial of rule 3, the verdict, the lines of
  rule 9), tested on synthetic data.
- Rule 15 changes the wording of rule 9 of DEC-201, an accepted decision: accepting this decision
  accepts that change.
- Rule 12 needs the crops that DEC-192 leaves out to be listed with their fold; [TASK-505](../../backlog/tasks/task-505%20-%20Epic-10-sample-table-and-three-folds-origin-check-of-the-two-stone-heavy-groups-kept-kidney-crops-with-a-state-per-finding-the-copy-of-Open-Kidney-held-out-seeded-fold-search-dataset-record-DEC-201.md) (epic 10
  sample table and three folds) holds them as marked rows of the same sample table (no second
  file), with a mark that keeps them out of training and of every other score.
- Stone can end as "not settled": without the largest stone group, 924 stone positives are left in
  22 datasource groups. Rule 3 shows this before any run.
- No claim on sensitivity is made in stage 1.
- TASK-425 (decide the epic 10 metrics) is in Review.

## Options not taken

- **All test scores pooled into one AUC**, or the scores of several models averaged per crop: the
  models' scores are on different scales, and the claim would be about a group of models.
- **An interval over crops**: crops of one datasource group are not independent, and the test unit
  is the datasource group (rule 7 of DEC-170).
- **Epic 3's bar on sensitivity (0.80) and specificity (0.90)**, and its validation-minus-test check
  as a condition: no human level is known for these labels, and the validation values are too good.
- **A higher or lower AUC bar**: no source supports another number.
- **The result without the largest stone group as a reported line only**: a bar carried by one
  datasource group is not the claim of the mission. It would win if the user wants the verdict
  exactly as rule 8 of DEC-170 words it.
