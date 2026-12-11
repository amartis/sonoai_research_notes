---
id: DEC-202
title: Epic 10 benchmark - an independent report; URI-CAD sealed whole with a fixed mapping of its findings to the five labels and a bar for hydronephrosis and any finding; the two labeling projects as the first human line and a blinded second reading proposed; the kidney outline scored on Open Kidney
status: accepted
area: [training, datasets, labeling]
created: 2026-12-11
from: [DIS-115]
related: [DEC-170, DEC-194, DEC-195, DEC-197, DEC-200, DEC-201, DEC-203, DEC-150, DEC-176]
superseded_by:
---
# DEC-202: Epic 10 - benchmark: the URI-CAD mapping, the human line, Open Kidney

**Status: accepted** by the user on 2026-12-11 ("ok to all three"). Drafted in a research assistant session (`/assist`, theory mode) on 2026-12-11
for [TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md)
(decide the benchmark of epic 10, kidney disease ultrasound diagnosis). The discussion is
[DIS-115](../discussions/DIS-115-epic10-benchmark-and-metrics-topics.md) (epic 10 benchmark and
metrics topics); its Table 1 holds the facts cited here as B1 to B8 and H1 to H4. An independent
second opinion was taken the same day and its points are worked in (section "Second opinion" of
DIS-115). Lines marked "Assumption" go beyond the records.

## Context

The mission ([DEC-170](DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), the epic 10 mission,
accepted 2026-12-04) seals one credited public set whole, URI-CAD, maps its findings to the five
labels before any bar applies there (rule 6), and asks for a benchmark that is an independent report
with three comparisons: published results, open-weight models, and a human line (rule 11). The user
chose on 2026-12-10 that a bar applies on URI-CAD only to a finding with at least 100 positive images
after the mapping. [DEC-197](DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md)
(label layers, accepted 2026-12-11) left the mapping to this topic (its rule 10).
[DEC-201](DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md) (dataset
preparation, accepted 2026-12-11) keeps Open Kidney (the sealed public kidney outline set) usable as
a test set (its rule 2). How a score, its interval and a verdict are computed is in
[DEC-203](DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10 metrics,
accepted 2026-12-11).

## Decision

1. **The benchmark is an independent report**, as rule 1 of
   [DEC-150](DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (epic 7
   benchmark): it adds no bar beyond those of the mission and of this decision.
2. **URI-CAD stays sealed whole.** No part of it opens for training, validation, tuning or a new
   type. It is scored in one scoring event, after the recipe is fixed on the folds, and only on the
   user's go-ahead.
3. **The mapping is fixed now** (Table 1), before any model exists, and is not changed after a result.

| Label of 261023 (reported name) | URI-CAD finding counted as positive | Positive images | Bar on URI-CAD |
|---|---|---|---|
| `hydronephrosis` | hydronephrosis | 469 | yes |
| `renal_calculus` (stone) | lithiasis | 87 | no: under 100; reported with its 95% confidence interval |
| `nephrocystosis` (cyst) | simple cyst | 595 | no bar in stage 1 |
| `renal_carcinoma` (renal mass) | complicated cyst, angiomyolipoma or solid renal mass | 123 | no bar in stage 1 |
| `nephritis` (diffuse parenchymal change) | poor corticomedullary differentiation or hyper-echoic cortex | 709 | no bar (rule 3 of [DEC-195](DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md), reported meaning of the five labels) |
| any finding (derived, without `nephritis`) | any of the six local findings above | 1,146 | yes |

   Table 1. The mapping of the URI-CAD findings to the five labels of 261023 (n = 1,985 images, one
   per case; counts from the label files, facts B2 and B4 of DIS-115). Pyramid (161 images), cortex
   thinning (102) and cortex eschar (38) map to no label.

4. **Negatives.** For one finding, every image without its mapped findings is a negative, other
   pathologies included; the result against the 450 healthy images alone is given beside it. For
   "any finding", the negatives are the 534 images with none of the six local findings and no global
   finding: the 450 healthy images and the 84 images that carry only a pyramid, a cortex thinning or
   a cortex eschar. The 305 images whose only mapped finding is a global finding are left out, as the
   crops whose only finding is `nephritis` are in 261023 (rule 8 of DEC-170). The result against the
   450 healthy images alone is given beside it. The variant with `nephritis` has 1,451 positives and
   the same 534 negatives, and leaves out nothing.
5. **The numbering of the findings is confirmed before the sealed run.** The authors state the names
   of the nine local findings but not their numbers; the project's code table is inferred (fact B3).
   It is confirmed from the authors' code, or by a question to the authors (the user's step). If the
   code of hydronephrosis cannot be confirmed, no bar is judged on URI-CAD.
6. **Two second readings of the mapping are fixed now and reported beside the first**: renal mass
   without the complicated cyst (44 images), because a complicated cyst is defined by its texture
   and not by solid parts; and cyst with the complicated cyst (637 images), which is the authors' own
   cyst class.
7. **Differences of definition go beside every URI-CAD result**, with the reference type tag
   "readers in consensus" (rule 1 of DEC-197): the authors' stone casts a shadow, and the stone label
   of 261023 includes a bright focus with no shadow; the hydronephrosis label of 261023 includes a
   slight dilation, and the authors give no threshold; adults of one hospital on one device, 93%
   transverse views (facts B1 and B5).
8. **Published numbers are context**, in one table headed "trained and tested inside URI-CAD by
   5-fold cross-validation, folds not published" (fact B6). The epic 10 numbers nearest to them are
   named in that table: "any finding" with `nephritis` against healthy; hydronephrosis; cyst with the
   complicated cyst; the `nephritis` score against each global finding.
9. **The human line.**
   - Stage 1 uses what exists: the two labeling projects of 261023 that answered the same finding on
     778 kidney crops, each read against the other as a sensitivity and a specificity (facts H1 and
     H2). The model is scored on these same crops against each project in turn, contested crops
     included, and the human points are shown beside these curves only (rule 12 of DEC-203). Shown
     beside the model's result on all test crops they would flatter the model, because that result
     leaves out every crop on which the two projects disagree (rule 2 of
     [DEC-192](DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent and contested
     answers). The report says that the two projects are not shown to be independent readings and
     lie in 4 datasource groups (fact H3).
   - **A blinded second reading is done** (the user's yes of 2026-12-11), by a person who did not
     label these crops. About 600 kidney crops from the test splits
     of the three folds: about 150 with a stone, 150 with hydronephrosis, 100 with a cyst, a renal
     mass or `nephritis`, and 200 finding-free, spread over the datasource groups; and, as a part of
     its own, about 100 of the crops that DEC-192 leaves out as contested. A person who did not label
     these crops answers present or absent for each of the five findings, with no label shown and no
     outline to draw. The reference is the kept label of 261023, and the model is scored on the same
     crops against the same reference. Sensitivity is read on the positives and specificity on the
     negatives, so the larger share of positives in the sample does not bias them; shares of correct
     calls among all calls are not reported from this sample. If only the labeler of these crops can
     read them, the result is a repeat reading after at least four weeks: it shows how stable the
     labels are and is not called a reader line. Without a second reading, the human line stays the
     first one. Assumption: the numbers are this session's proposal.
   - Published readers against CT (fact H4) go in the context table of rule 8, marked "other
     reference".
10. **No open-weight model is run in stage 1.** None is trained for a kidney finding (fact B7), and
    the weights that ship with URI-CAD were trained on its unpublished folds. An open-weight kidney
    outline model may be scored on Open Kidney after the first result, only if it did not see Open
    Kidney (as rule 4 of [DEC-176](DEC-176-epic9-benchmark.md),
    epic 9 benchmark, does for breast).
11. **Epic 10 reports a kidney outline number on Open Kidney**: the Dice of the model's kidney
    channel on all 514 distinct images, beside the two sonographers' agreement (Dice 0.928, n = 347;
    fact B8), in the scoring event of rule 2. This answers the question that point 2 of
    [DEC-194](DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed
    test set) left to this topic.
12. **The labelers' kidney outline is compared with the sonographers'** on the 464 crops of the
    datasource group that copies Open Kidney: a comparison of labels, with no model, so it does not
    wait for the scoring event. It gives this project's kidney outlines a human line of their own,
    which epic 1 (upper-abdomen anatomy) can use.

## Consequences

- One small task confirms the numbering of rule 5; one `data` task makes the comparison of rule 12
  and adds the counts of fact B4 to the URI-CAD dataset record. Both follow when this decision is
  accepted.
- The second reading of rule 9 needs a labeling project and labeler time. The user said yes on
  2026-12-11; a board task sets it up after the folds exist, and the user names the reader.
- On URI-CAD the claim of the mission is judged for hydronephrosis and "any finding" only. Stone is
  reported with 87 positives and no verdict.
- A URI-CAD result is a research result: the set is CC BY-NC 4.0.
- TASK-428 (decide the epic 10 benchmark) is in Review.

## Options not taken

- **A part of URI-CAD opened for training**: its stone, angiomyolipoma and solid renal mass counts
  (87, 33, 11) are too small to split.
- **Only the 450 healthy images as negatives of "any finding"**: an image with only a pyramid, a
  cortex thinning or a cortex eschar is a negative for each of the four labels, and leaving it out
  would make the test easier than the one on the folds. **The 305 images whose only mapped finding
  is a global finding as negatives**: their readers did not call them free of findings, and the
  folds leave out the crops whose only finding is `nephritis`.
- **A mapping chosen after the first result**: every choice would then be a look at the sealed set.
- **A bar for cyst, renal mass or `nephritis` on URI-CAD** because they pass 100 images: rule 8 of
  DEC-170 gives these three no bar in stage 1.
