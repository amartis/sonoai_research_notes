---
id: DIS-115
title: Epic 10 - the benchmark topic and the metrics topic - the mapping of the URI-CAD findings, the human line, the score over three folds with an interval over datasource groups, the verdict, the operating point; one epic term renamed
status: concluded
created: 2026-12-11
outcomes: [DEC-202, DEC-203]
related: [DIS-097, DIS-108, DIS-114, DIS-094, DEC-170, DEC-192, DEC-195, DEC-197, DEC-200, DEC-201, DEC-194, DEC-186, DEC-176, DEC-112]
---
# DIS-115: Epic 10 - the benchmark topic and the metrics topic

## Question

Epic 10 (kidney disease ultrasound diagnosis; mission
[DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), accepted 2026-12-04)
has decided its reference standard, its task definition and its dataset preparation
([DEC-197](../decisions/DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md), label
layers; [DEC-200](../decisions/DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md),
task definition; [DEC-201](../decisions/DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md),
dataset preparation; all accepted 2026-12-11). This record takes the next two topics, in a research
assistant session (`/assist`, theory mode) of 2026-12-11:

- **Benchmark** ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md),
  decide the benchmark): which findings of URI-CAD (the sealed external test set) map to the five
  labels; whether a part of it opens for training; which published numbers are comparable; open-weight
  models; the human line; whether epic 10 reports a number on Open Kidney (the sealed public kidney
  outline set).
- **Metrics** ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md),
  decide metrics): the main score and the final bar per finding; the operating point; "any finding"
  with and without `nephritis`; the 95% confidence interval; what "near chance" means for
  `nephritis`; the outline score; what is reported with no bar.

Both are drafted as proposed decisions for the user. Lines marked "Assumption" go beyond the records.

## Term decided

One epic 10 term was renamed on the user's word of 2026-12-11 ("accept new term"): **finding-to-kidney
area ratio**, the new name of "area ratio" (row T429-3 of `docs/glossary/proposals.md`; proposed in
another session for [TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md),
decide reference standard and reader ambiguity). Same meaning: the area of a kidney finding's outline
over the area of the kidney outline on the same crop; a measured quantity, not a grade. "area ratio"
and "hydronephrosis area ratio" are its other names, so the records written before today stay
correct. The name considered and not taken was "lesion-organ area ratio" (a lesion is an outline type
in the global glossary, and the hydronephrosis outline is of the type fluid). Outcome: filed in the
terms file of epic 10.

## Facts

| # | Fact | Where |
|---|---|---|
| B1 | URI-CAD: 1,985 images, one per clinical case, 450 healthy and 1,535 pathological; adults, one hospital, one device, 2009 to 2018; 93% transverse views; read by two nephrologists (25 and 10 years of experience) independently, blinded to the patient record, consensus by discussion; no agreement statistic; CC BY-NC 4.0. | `docs/datasets/public/uri-cad-kidney.md`; the paper, DOI 10.1007/s10278-024-01055-4 (Methods), read on 2026-12-11 |
| B2 | Images per local finding: stone 87, simple cyst 595, complicated cyst 79, pyramid 161, angiomyolipoma 33, solid renal mass 11, hydronephrosis 469, cortex thinning 102, cortex eschar 38. Global findings: poor corticomedullary differentiation 595, hyper-echoic cortex 509, either 709. | `docs/datasets/public/uri-cad-kidney.md`, Counts; counted again from the label files in this session, same numbers |
| B3 | **The numbering of the nine local findings is not stated by the authors** in the paper or the readme of the download; the names of the nine findings are. The record's code table is inferred from the authors' loader, and this session could not read the loader's lines again. | the paper (Methods, Table 1); the readme; session check of 2026-12-11 |
| B4 | Findings together (images, counted from the label files in this session): no image has two of complicated cyst, angiomyolipoma and solid renal mass, so the three cover 123 images; simple and complicated cyst together on 37; hydronephrosis is the only one of the mapped findings on 311 of its 469 images, stone on 36 of 87. Any of stone, simple cyst, complicated cyst, angiomyolipoma, solid renal mass, hydronephrosis: 1,146 images; 389 pathological images have none of them (212 with a global finding only, 177 with only pyramid, cortex thinning or cortex eschar). With the global findings added: 1,451, and 84 have none. No healthy image carries a finding. All 87 stone images are transverse views. | session count of 2026-12-11 (label files only; no image opened; the script is not kept) |
| B5 | The authors define lithiasis as a bright area "that shades a part of the image"; hydronephrosis with no grade or threshold; a complicated cyst as a cyst with "a less uniform texture". | the paper, Table 1 |
| B6 | The paper's results are from 5-fold cross-validation inside URI-CAD: AUC (area under the receiver operating characteristic curve) 0.874 for healthy against pathological. Per class, from the authors' code page (not checked against the paper's tables): hydronephrosis 0.930, cyst 0.796, poor corticomedullary differentiation 0.787, hyper-echoic cortex 0.842; stone has no row of its own. The fold lists are not published. | the paper, abstract; the authors' code page, read on 2026-12-11 |
| B7 | No open-weight model is trained for a kidney finding. Of six open-weight ultrasound models with kidney outlines, three saw Open Kidney. | [public sets, benchmark and products study](../literature/epic10-kidney-ultrasound-public-sets-benchmark-products-study.md), Table 4 |
| B8 | Open Kidney: 514 distinct images, kidney outlines by two sonographers (capsule Dice 0.928 between them, n = 347 images). The datasource group of 261023 that copies it is held out of all epic 10 training (rule 2 of DEC-201). 464 of its crops also carry this project's kidney outline. | `docs/datasets/public/open-kidney.md`; [public kidney match](../datasets/261023/kidney_e10_public_match.md) (record of [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md)), Table 3 |
| H1 | Two labeling projects of 261023 answered the same finding on 778 kidney crops (the multi-finding outline project and the choice check project; 4 datasource groups, the largest holds 46%). Both positive, outline project only, choice check only, both absent: stone 46, 53, 7, 672; hydronephrosis 15, 16, 5, 742; `nephritis` 107, 310, 6, 355. | session analysis of 2026-12-11 on the tables of 261023 (aggregates only; the script is not kept); it reproduces Table 10 of [kidney counts](../datasets/261023/kidney_e10_counts.md) (record of [TASK-416](../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md)) |
| H2 | Read as one project against the other (95% confidence interval, Wilson over crops, which ignores the datasource groups). With the choice check as the reference, the outline project has for stone a sensitivity of 0.87 (0.75 to 0.94) and a specificity of 0.93 (0.91 to 0.94); for hydronephrosis 0.75 (0.53 to 0.89) and 0.98 (0.97 to 0.99). With the outline project as the reference, the choice check has for stone 0.47 (0.37 to 0.56) and 0.99; for hydronephrosis 0.48 (0.32 to 0.65) and 0.99. | the same session analysis |
| H3 | Whether the two projects are independent readings is not known: the tables do not say whether the choice check showed the other project's result, nor whether one person did both. | the same session analysis; open question of [DIS-108](DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md) (a labeler's answers) |
| H4 | Published readers against CT: stone, pooled sensitivity 70.2% and specificity 75.4% over 5 studies (DOI 10.1111/acem.13388); hydronephrosis at the bedside, sensitivity 75.8% and specificity 55.2%, n = 303 (DOI 10.18295/squmj.9.2021.130). Seven readers agree on the hydronephrosis grade with a Fleiss kappa of 0.344 (DOI 10.1097/ju.0000000000000026). | [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md) (from abstracts) |
| M1 | Rule 8 of DEC-170 (provisional): the mean over the folds of each fold's AUC of at least 0.85, with a 95% interval, for hydronephrosis, stone and "any finding" without the crops whose only finding is `nephritis`; sensitivity and specificity at the validation threshold with the validation-minus-test check of epic 3. The number 0.85 is weakly sourced. | DEC-170 rule 8 |
| M2 | Epics 3 and 7 resample datasource groups for a 95% confidence interval (2,000 replicates, seed 0; unreliable under 5 groups). Epic 9 gives a three-way verdict: met, missed, or not settled by the interval. | [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics); [DEC-186](../decisions/DEC-186-epic9-metrics.md) (epic 9 metrics), rules 2 and 9 |
| M3 | Epic 3's check: on the test split at the validation threshold, sensitivity at least 0.80 and specificity at least 0.90, and validation minus test at most 0.10 for each. Its four runs had an AUC of 0.82 to 0.89 beside a specificity of 0.44 to 0.67. | DEC-112 rule 4; [DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (what the four epic 3 runs show) |
| M4 | "Any finding" on the 10,521 kept crops: 2,916 positive for one of the four findings without `nephritis`; 631 crops have `nephritis` as their only finding. The largest stone group holds 952 of the 1,876 stone positives. | [kidney counts after DEC-196](../datasets/261023/kidney_e10_counts_after_dec196.md) (record of [TASK-485](../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md)), Tables 3 to 5 |

Table 1. Facts for the two topics (B: benchmark, H: human line, M: metrics). The rows marked "session
count" and "session analysis" were computed in this session by throw-away code that printed
aggregates only; the board tasks that follow the decisions redo them in kept code.

## Options considered

### 1. The mapping of the URI-CAD findings

Five mappings follow from the labeler's answers (proposal F of DIS-108) and from the names: stone to
`renal_calculus`, hydronephrosis to `hydronephrosis`, simple cyst to `nephrocystosis`, the three mass
types to `renal_carcinoma` (reported as renal mass), either global finding to `nephritis` (reported
as diffuse parenchymal change). Two are uncertain and get a second reading that is fixed now, so that
no mapping is chosen after a result: a complicated cyst is defined by its texture, not by solid parts
(B5), so renal mass is also scored without it; and the authors' own cyst class joins simple and
complicated cysts. Pyramid, cortex thinning and cortex eschar map to nothing.

The definitions differ in ways no mapping removes (B5): the authors' stone casts a shadow, while the
stone label of 261023 includes a bright focus with no shadow; the hydronephrosis label of 261023
includes a slight dilation, and the authors give no threshold. These go beside every result.

One thing must be settled before the sealed run: the numbering (B3). The counts fit the names, but
the bar on hydronephrosis hangs on one code.

### 2. "Any finding" on URI-CAD

- Positive: any of the six local findings that map to the four labels (1,146 images).
- Negative: the images with none of the six and no global finding: the 450 healthy images and the 84
  images that carry only a pyramid, a cortex thinning or a cortex eschar (534). Such an image is a
  negative for each of the four labels, and a kidney crop of 261023 with only such a change would
  be finding-free.
- Left out: the 305 images whose only mapped finding is a global finding (212 with nothing else, 93
  with a pyramid, a cortex thinning or a cortex eschar beside it), as the crops whose only finding is
  `nephritis` are left out in 261023 (rule 8 of DEC-170).
- The first draft took the 450 healthy images as the only negatives. The second opinion showed that
  this makes the test easier than the one on the folds.

### 3. Opening a part of URI-CAD

Not taken. Its stone, angiomyolipoma and solid mass counts (87, 33, 11) are too small to split, and a
sealed whole set is the mission's rule 6.

### 4. The human line

- **The two labeling projects** (H1, H2) are the only data today. They show that the reading is not
  sharp: the outline project marks about twice as many stones and hydronephroses as the choice check
  confirms. They are not shown to be independent (H3) and lie in 4 datasource groups.
- **A blinded second reading of a sample** is the stronger line: a person reads crops of the test
  splits with no label shown, and the model is scored on the same crops. It costs labeler time and
  needs the user's people (rule 11 of DEC-170).
- **Published readers against CT** (H4) have another reference and are context.

Taken: the first as the line of stage 1, with its limits written beside it and the model scored on
the same crops; the second proposed to the user; the third in a context table.

### 5. The main score over three folds

- **The mean of the three folds' AUC values** is the estimate of rule 8 of DEC-170. Three values give
  no interval by themselves.
- **All test scores pooled into one AUC** mixes the scores of three models, whose scales differ.
- **The mean of the folds' AUC values, with the datasource groups resampled inside each fold** keeps
  the estimate of the mission and gives an interval over datasource groups, the unit of the test
  (rule 7 of DEC-170), as epics 3 and 7 do (M2).

Taken: the third.

### 6. The verdict and the largest stone group

A score across datasource groups can measure the datasource (finding 2 of DIS-094). One group holds
half of the stone positives (M4). Rule 7 of DEC-170 asks for the result without it. Options: report
it only; or let the verdict need both results. Taken: the verdict needs both, since a bar that one
datasource group carries is not the claim of the mission. Assumption: this goes beyond rule 7, and
the user can strike it.

### 7. The operating point

Epic 3 failed on specificity at its threshold while its AUC looked fine (M3). A threshold set on the
validation split at a specificity of 0.90 puts the false alarms first. A bar on sensitivity at that
point has no human line to stand on: the two labeling projects reach 0.47 to 0.87 against each other
for stone (H2). Taken: the threshold at a validation specificity of 0.90, a test specificity of at
least 0.80 as the condition, and the sensitivity reported with no bar in stage 1. The first draft
also judged the difference between validation and test; the second opinion showed that the
checkpoint choice on the same split makes the validation values too good.

## Second opinion

One fresh agent (Opus) read the four proposed decisions of this session (DEC-202 to [DEC-205](../decisions/DEC-205-epic10-optimisation-recipe-rounds-seeds.md)) and the
records behind them, without this session's reasoning, on 2026-12-11. It would have accepted only the
training model decision as written. Its points, all worked in:

1. The choice between recipes and the admission of the public kidney stone set had no split to be
   made on, and the measure "inside datasource groups" cannot be computed on a validation split
   (only 10 datasource groups of 261023 hold at least 10 stone positives). Now: validation splits
   only, the mean validation AUC, a margin of 0.02 (rule 15 of DEC-203, rule 4 of DEC-205). This
   changes the wording of rule 9 of DEC-201, an accepted decision.
2. If both comparisons had won, the final recipe would have had no seed 0 run. Now round 4 builds on
   the winner of round 3 (Table 1 of DEC-205).
3. The human points would have been shown beside a model result that leaves out the very crops on
   which the two labeling projects disagree. Now the model is scored on the same 778 crops (rule 12
   of DEC-203), and the second reading names its reference, has a part of contested crops and asks
   for another person (rule 9 of DEC-202).
4. The negatives of "any finding" on URI-CAD (option 2 above).
5. The interval over datasource groups can be too wide for any verdict where one group holds half of
   the positives. Now it is tried out on made-up scores before the first run (rule 3 of DEC-203),
   and groups with and without positives are drawn apart.
6. The validation-minus-test check on sensitivity is biased by the checkpoint choice on the same
   split. Now only the test specificity is a condition (rule 8 of DEC-203).
7. A Dice term over crops with an empty target pushes a rare channel towards zero. Now it is
   computed on crops with a target only (rule 2 of DEC-205).
8. Scores averaged over seeds would have made the verdict that of a group of models. Now no scores
   are averaged, and the verdict is read on the seed with the middle estimate (rules 1 and 17 of
   DEC-203).
9. A wording slip in the definition of "any finding" (rule 6 of DEC-203).

It checked 15 numbers of the four decisions against their sources and found all to match.

## Conclusion

Concluded on 2026-12-11: the user accepted
[DEC-202](../decisions/DEC-202-epic10-benchmark-uri-cad-mapping-human-line-open-kidney.md) (epic 10
benchmark: the URI-CAD mapping, the human line, Open Kidney) and
[DEC-203](../decisions/DEC-203-epic10-metrics-auc-over-folds-group-interval-verdict.md) (epic 10
metrics: AUC over the folds with an interval over datasource groups, the verdict, the operating
point), and said yes to the blinded second reading of rule 9 of DEC-202, by a person who did not
label the crops. Before accepting, the user asked why the bar is on the area under the receiver
operating characteristic curve and not on the area under the precision-recall curve. The answer: the
share of positives differs between folds, datasource groups and URI-CAD and is no clinical share, so
a precision-recall area would not mean one thing across them; and the precision-recall curve follows
from the stored scores at any share of positives. Rule 18 of DEC-203 (the per-crop score record) was
added for that, and its cost was checked.

## Open questions

1. Answered on 2026-12-11: the user accepted DEC-202 and DEC-203.
2. Answered on 2026-12-11: the blinded second reading is done, by a person who did not label the
   crops (rule 9 of DEC-202). Who that person is, the user arranges.
3. The numbering of the URI-CAD findings (B3): confirmed from the authors' code, or asked of the
   authors, before the sealed run (rule 5 of DEC-202).
4. Whether the choice check project showed the other project's result, and who labelled in each (H3):
   a question for the labeler, with the four follow-up questions of DIS-108 that are still open.
