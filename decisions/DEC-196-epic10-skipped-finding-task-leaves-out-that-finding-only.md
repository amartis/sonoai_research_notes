---
id: DEC-196
title: Epic 10 - a skipped kidney finding task leaves out that finding only, not the whole crop; rule 3 of DEC-192 changes
status: accepted
area: [labeling, datasets, training]
created: 2026-12-10
from: [DIS-108]
related: [DEC-192, DEC-060, DEC-170, DEC-195]
superseded_by:
---
# DEC-196: Epic 10 - a skipped kidney finding task leaves out that finding only

**Status: accepted** by the user on 2026-12-10 ("ok", as written). It changes rule 3 of
[DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (epic 10, kidney disease
ultrasound diagnosis: absent and contested answers and the relabeling list; accepted 2026-12-10). On
2026-12-10 the user accepted the session's recommendation to check the label tables before changing
that rule: keep it if the cyst-positive crops it leaves out look like those that stay and are spread
over the datasource groups, change it if not. The check is in
[DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's
answers on the five kidney finding labels), section "Check of rule 3 of DEC-192". They are not
spread out, so the change was put to the user, who accepted it.

## Context

Rule 3 of DEC-192 leaves a kidney crop out of epic 10 whole when the labeling task of any kidney
finding was skipped. It rests on the labeler's answer ("skip in training") and on the user's reading
that such an image was too poor for a diagnosis while the kidney outline could still be drawn.

The tables of dataset version 261023 show what that costs (presence policy `strict_v1`, sample-label
index v2; n = 806 skipped crops):

- 798 of the 806 crops were skipped in the `nephritis` task. For the four other findings nearly all
  of them have a clicked answer: stone 15 positive and 790 closed negative; cyst 53 and 751;
  hydronephrosis 2 and 793; carcinoma 0 and 802.
- The 53 cyst positives all have a cyst outline and a kidney outline drawn by a labeler, so these
  images were good enough to judge a cyst.
- 52 of the 53 carry no stone, no hydronephrosis and no renal mass. Among the 299 cyst positives that
  stay, only 120 do (40%). Rule 3 removes 30% of the crops on which a cyst is the only one of these
  findings (52 of 172).
- 87% of the 53 lie in one datasource group. Without them, the datasource groups with at least 25
  cyst positives fall from 4 to 2, and those with at least 10 from 5 to 4. The test unit of epic 10
  is the datasource group (rule 7 of
  [DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission).
- Inside a datasource group, the `nephritis` task was skipped far more often on a crop with a cyst:
  Mantel-Haenszel odds ratio 13.2 (95% confidence interval 6.6 to 26.2; 24 datasource groups;
  n = 10,876 kidney crops). So the loss is tied to the cyst and is not a random 15%.

The guess that the left-out crops are kidneys with many or large cysts is not supported: both sets
have a median of one cyst outline per crop, and the cyst area ratio is only a little higher (median
0.158 against 0.124), which may be an effect of the one datasource group.

## Decision

1. **A skipped task makes that finding unknown on that crop, and nothing more.** The crop stays in
   epic 10 for every finding with an outline or a clicked answer. This replaces rule 3 of DEC-192
   and is what the presence policy `strict_v1` of
   [DEC-060](DEC-060-first-presence-policies-of-261023.md) (the first presence policies) already
   states.
2. **Rules 1, 2, 4 and 5 of DEC-192 hold unchanged**: closed negatives only; a crop contested for
   any finding is left out whole; a kidney crop with a finding left blank and no clicked answer is
   left out whole; the relabeling list and its three priorities stay as written. The list is not
   rebuilt: no table is written.
3. **Such a crop is not a finding-free kidney.** A finding-free kidney needs all five findings
   negative by a click. Assumption: for "any finding", a crop with an unknown finding is positive
   when a known finding is positive and unknown otherwise; the metrics topic of epic 10 ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md),
   decide metrics) may change this.
4. **Reports count these crops apart**: how many crops have one finding unknown, per finding.

## What changes in numbers

| Finding | Positives kept by this change | Clicked absent answers kept |
|---|---|---|
| stone | 15 | 790 |
| cyst | 53 | 751 |
| hydronephrosis | 2 | 793 |
| carcinoma (renal mass) | 0 | 802 |
| `nephritis` (diffuse parenchymal change) | 6 | 2 |

Table 1. What "skip only the skipped finding" keeps on the 806 crops that rule 3 of DEC-192 leaves
out whole (`strict_v1`, sample-label index v2 of 261023, counted on 2026-12-10). The 798 crops with a
skipped `nephritis` task stay unknown for `nephritis` under both rules.

## What it costs

- Training and scoring must handle a crop that is known for four findings and unknown for one. The
  presence tables already hold that state; the training code of epic 10 does not exist yet.
- It departs from the labeler's words ("skip in training") for these crops. More than 700 of them carry
  no finding among the four known ones; if the skip did mean a poor image, the model trains and is
  tested on some poor images, which it will also meet in use.
- The regained cyst positives lie mostly in one datasource group, so they mainly help that group's
  fold.

## Options not taken

- **Keep rule 3 of DEC-192.** Simple: every crop kept has all five answers. It loses the numbers of
  Table 1 and leaves a cyst score tested mostly on crops that also carry a stone.
- **Keep only the positives of the skipped crops.** Every skipped crop kept would then be positive,
  so a model could learn "poor image means cyst". Not advised.

## Limits

- Why the `nephritis` task was skipped on crops with a cyst is not known; it could be asked of the
  labeler.
- The comparison of the two cyst sets is not adjusted for the datasource group; 87% of the left-out
  set is one group.
