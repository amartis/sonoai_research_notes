---
id: DIS-114
title: Epic 10 - the model task definition topic and the dataset preparation and splitting topic - scores from image-level heads, outline channels, three folds, the copy of Open Kidney as a fixed hold-out, public sets in training
status: concluded
created: 2026-12-10
outcomes: [DEC-200, DEC-201]
related: [DIS-097, DIS-108, DIS-112, DIS-094, DEC-170, DEC-192, DEC-194, DEC-195, DEC-196, DEC-197, DEC-108, DEC-175]
---
# DIS-114: Epic 10 - the task definition topic and the dataset preparation and splitting topic

## Question

Epic 10 (kidney disease ultrasound diagnosis; mission
[DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md), accepted 2026-12-04)
settles seven topics, each in its own session. The reference standard topic is drafted to its end
([DEC-197](../decisions/DEC-197-epic10-label-layers-no-severity-grade-no-candidate-sets.md), label
layers, no severity grade and no candidate sets in stage 1). This record takes the next two,
in a research assistant session (`/assist`, theory mode) of 2026-12-10, from the committed records
only; no table was read:

- **Task definition** ([TASK-423](../../backlog/tasks/task-423%20-%20Decide-epic-10-model-task-definition-and-disease-scope-one-score-per-finding-outlines-for-a-tiny-and-a-diffuse-finding-the-kidney-outline-the-area-ratio-which-types-stage-2-adds-DEC-170.md),
  decide the model task definition and disease scope): how the five finding scores and "any finding"
  are produced; how a small finding (stone) and a diffuse one (`nephritis`) are outlined; the kidney
  outline as input or target; the area ratio; which types stage 2 opens.
- **Dataset preparation and splitting** ([TASK-424](../../backlog/tasks/task-424%20-%20Decide-epic-10-dataset-preparation-and-splitting-public-sets-admitted-for-training-folds-over-whole-datasource-groups-the-largest-stone-group-open-and-closed-negatives-where-a-mixed-pool-is-stored-DEC-170.md),
  decide dataset preparation and splitting): which public kidney sets enter training; how many folds
  and how datasource groups are assigned; the datasource group that holds half of the stone crops; the
  validation split of a fold; where a pool of 261023 and public images is stored. New since
  2026-12-10: Open Kidney (the public kidney outline set) is inside 261023.

Both are drafted as proposed decisions for the user. Lines marked "Assumption" go beyond the records.

## Facts

The dataset records are the four of the epic: [kidney counts](../datasets/261023/kidney_e10_counts.md)
(record of [TASK-416](../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md)), [kidney counts after DEC-196](../datasets/261023/kidney_e10_counts_after_dec196.md)
(record of [TASK-485](../../backlog/tasks/task-485%20-%20Epic-10-kidney-count-after-DEC-192-and-DEC-196-findings-closed-negatives-and-crops-with-an-unknown-finding-per-datasource-group-findings-alone-whole-group-folds-again-dataset-record.md), counts under the rules on absent, contested and skipped answers),
[kidney outline geometry](../datasets/261023/kidney_e10_outline_geometry.md) (record of [TASK-417](../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md)) and
[public kidney match](../datasets/261023/kidney_e10_public_match.md) (record of [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md), the
fingerprint match of the four public kidney sets against 261023).

| # | Fact | Where |
|---|---|---|
| T1 | 1,112 of 3,606 finding crops (31%) carry two or more findings. | DEC-170 rule 2 |
| T2 | Stone outlines: median longest side 101.5 px, smallest 18.1 px, none under 10 px; area against the kidney outline median 0.048 (5th to 95th percentile 0.020 to 0.169); n = 1,902 pairs. 1,889 of the 1,902 crops have one stone outline. 1,599 of the 1,902 (84%) lie in two datasource groups with the same image size. | kidney outline geometry, Tables 4, 5 and 5b |
| T3 | `nephritis` outlines are the whole kidney: area against the kidney outline median 1.016 (n = 1,495 pairs). | kidney outline geometry, Tables 2 and 4 |
| T4 | Share of finding outlines that lie inside the kidney outline (at least 0.95 of their area): hydronephrosis 98.8%, stone 93.1%, carcinoma 90.3%, cyst 59.9% (n = 5,161 pairs over all five labels). A kidney outline exists on 99.6% of the finding crops. | kidney outline geometry, Table 2; fact F2 of [DIS-097](DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md) (epic 10 mission discussion) |
| T5 | Hydronephrosis area ratio (hydronephrosis outline area over kidney outline area): median 0.154 (5th to 95th percentile 0.046 to 0.461; n = 1,268); 52.2% of its variance lies between datasource groups (95% confidence interval 48.0 to 57.0%; 10 groups, n = 1,235 pairs). No grade exists. | kidney outline geometry, Table 4 and Reading |
| T6 | Epic 3 (spot liver diseases) reads the image score from the pixel output (mean of the 50 highest class probabilities). Its four runs missed the bar: specificity 0.44 to 0.67 against 0.90 at a sensitivity of 0.89 to 0.91; 88 to 93% of the false alarms had under 1% of the image predicted. | [DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (what the four epic 3 runs show) |
| T7 | Epic 7 (gallbladder diseases) reads the image score the same way. Test: AUC (area under the receiver operating characteristic curve) for stone 0.813, tumor 0.361, any spot 0.637. On 1,817 added negatives whose polyp and tumor state was unknown the model predicted tumor on 87.7%. Its joint model was not kept: worse on validation than the single models on 5 of 9 measures, one seed. | [EXP-012](../experiments/EXP-012-epic7-spot-only-test-and-uidatagb.md), [EXP-006](../experiments/EXP-006-epic7-spot-only-seed0.md), [EXP-008](../experiments/EXP-008-epic7-joint-seed0-verdict.md) |
| T8 | Epic 9 (breast ultrasound diagnosis) pools the malignancy score over the predicted lesion, because of T6; it has no run yet. No epic has an image-level head, and no record compares a head with a score read from pixels. | [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition), [DEC-186](../decisions/DEC-186-epic9-metrics.md) (epic 9 metrics) |
| T9 | URI-CAD (the sealed external test set) holds, for the types 261023 does not separate: complicated cyst on 79 images, angiomyolipoma on 33, solid renal mass on 11; and three findings with no label in 261023: pyramid 161, cortex thinning 102, cortex eschar 38. | `docs/datasets/public/uri-cad-kidney.md`, Counts |
| D1 | After [DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (absent and contested answers) and DEC-196 (a skipped task leaves out that finding only), 10,521 of 10,980 kidney crops are kept. Positive, closed negative, unknown: stone 1,876, 8,638, 7; `nephritis` 1,489, 8,229, 803; hydronephrosis 1,258, 9,245, 18; cyst 352, 10,162, 7; carcinoma 143, 10,365, 13. Finding-free kidneys: 6,202 in 42 datasource groups. Six further crops are negative for all five and have no kidney outline. | kidney counts after DEC-196, Tables 2 and 3 |
| D2 | Datasource groups with positives: stone 23, `nephritis` 33, hydronephrosis 24, cyst 24, carcinoma 16; any finding 40. Share of the largest group: stone 0.507, hydronephrosis 0.397, cyst 0.386, carcinoma 0.308, `nephritis` 0.209. | kidney counts after DEC-196, Table 5 |
| D3 | Random whole-group folds (2,000 assignments of the 40 groups, seed 0): all five findings have at least 10 positives in every fold in 79.0% of the assignments with 3 folds, 34.3% with 4, 6.3% with 5. Carcinoma is under 10 in some fold in 20.4%, 62.6% and 91.9%. The best assignment found with 3 folds has, in its smallest fold, 138 stone, 443 `nephritis`, 248 hydronephrosis, 55 cyst and 47 carcinoma positives. | kidney counts after DEC-196, Tables 6 and 7 |
| D4 | The largest stone group (group 1 of the match record) holds 952 of the 1,876 stone positives, 500 hydronephrosis, 136 cyst, 28 carcinoma and 138 `nephritis` positives and 515 finding-free kidneys, on 1,856 kidney images. It matches none of the four public sets (0 exact, 0 near). | kidney counts, Table 6; public kidney match, Table 3 |
| D5 | One datasource group (group 7 of the match record) is a copy of Open Kidney: all its 494 images are exact copies of 494 of the 514 distinct Open Kidney images. Its labels in 261023 (presence policy loose_v1): 464 kidney outlines, 376 finding-free kidneys, stone 18, `nephritis` 36, hydronephrosis 28, cyst 8, carcinoma 4. In the sample files v3 and v4 of epic 1 (upper-abdomen anatomy), 466 of the 494 images are present, all in the test split. | public kidney match, Table 3 and Table 5 |
| D6 | Public kidney stone set: 9,416 images (8,376 distinct), classes stone (5,002) and normal (4,414), processed to 512 x 512; who labelled and by what reference is not stated; 78.8% of its images have a near neighbour inside the set (URI-CAD: 75.1%, so this alone does not show repeated patients); 0 exact and 14 near-only matches to 261023; CC BY 4.0. | `docs/datasets/public/kidney-stone-no-stone.md`; public kidney match, Tables 1, 2 and 4 |
| D7 | Dhaka abdominal organ set: 741 distinct kidney images; label organ and normal or abnormal, no finding; 31 images carry both normal and abnormal; 0 exact and 21 near-only matches to 261023. | `docs/datasets/public/dhaka-abdominal-organs.md`; public kidney match, Tables 1 and 4 |
| D8 | URI-CAD has no exact copy in 261023; 13 of its images have a near candidate there (4 kidney images of 261023). A near match is weak evidence. | public kidney match, Tables 2, 3 and 5 |
| D9 | No scraped Roboflow Universe kidney datasource exists yet: no record says the kidney queries of epic 2 (Roboflow Universe scraping) have run. | epic 2 status page |
| D10 | Epic 9 keeps a mixed pool apart: the 261023 part plain on machine01 and enc1 elsewhere, public images read from the public data root, a sample table and fold files in `derived/`. | rules 12 to 14 of [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation) |

Table 1. Facts for the two topics, copied from the records named in the last column (T: task
definition, D: dataset preparation). Counts are crops unless said otherwise.

One apparent contradiction is none. The mission discussion gives the stone as 0.4% and `nephritis` as
9.5% of the crop; the geometry record gives the stone as 4.8% of the kidney outline and says stones
are "not tiny". The base differs (the crop against the kidney outline): the kidney fills about a tenth
of the crop (Assumption: this session's arithmetic from 0.4%, 4.8% and 9.5%, not a measured number).

## Options considered

### 1. Where the image score of a finding comes from

- **A. Read from the pixel output**, as epics 3 and 7 do (mean of the 50 highest probabilities), or
  pooled over the predicted finding, as epic 9 plans. It needs no new code. It failed on specificity
  in epic 3 and on the test split of epic 7 (T6, T7), for the reason DIS-094 names: a few stray
  pixels are enough for a high score.
- **B. An image-level head per finding** (one sigmoid each), trained on the positive and closed
  negative answers. The bar of epic 10 is on image scores, and each finding has 8,229 to 10,365
  closed negatives (D1), which a head uses directly. No run of this project has tried it (T8).
- **C. Both from one model**: the head gives the score that the bar reads, and the score read from
  pixels is computed from the same model and reported beside it. It costs no extra run and gives the
  project its first comparison of the two.

Taken into DEC-200 (epic 10 task definition): C.

### 2. Outlines

- One softmax with allowed-class sets (epics 3, 7 and 9) fits lesions that exclude each other. Kidney
  findings occur together on 31% of the finding crops (T1), and a stone can lie inside a dilated
  collecting system (Assumption: how often two finding outlines overlap is not in the records).
- One sigmoid channel per finding lets outlines overlap and lets a crop be unknown for one finding
  only, as DEC-196 needs.

Taken: four sigmoid channels (stone, hydronephrosis, cyst, renal mass). `nephritis` has no outline
output ([DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md),
reported meaning of the five labels, rule 3).

### 3. The kidney outline

- **As input**: ruled out by rule 7 of DEC-170 (the model sees the image alone).
- **From an epic 1 model, to crop to the kidney first**: the kidney fills about a tenth of the crop,
  so a crop would give a stone more pixels. But rule 7 needs an epic 1 model that has not seen the
  fold's test groups, so one kidney model per fold.
- **As a training target of the same model**: the labelers' kidney outline exists on 99.6% of the
  finding crops (T4); it costs one more channel and lets the area ratio be measured from the model's
  own outputs.

Taken: a training target. The crop to the kidney stays an option for the training model topic if the
stone is too small at the model's input size.

### 4. Stage 2 types

The three renal mass types cannot be tested with a bar: URI-CAD has 79, 33 and 11 images (T9), below
the user's threshold of 100 positive images (2026-12-10), and 143 carcinoma crops split three ways
are too few to train. New labels are the user's later choice (rule 10 of DEC-170). Taken: stage 2
opens no type now.

### 5. The copy of Open Kidney inside 261023

[DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a
sealed kidney outline test set, accepted 2026-12-10) was written before the match. Its point 4 leaves a
shared image out of the score, which would leave 20 of 514 distinct images.

- **A. Group 7 stays in the folds.** Open Kidney is then no test set for epic 10 (20 images).
- **B. Group 7 is held out of every training and validation split.** No epic 10 model sees an Open
  Kidney image, so all 514 distinct images can be scored for the kidney outline against the two
  sonographers. Training loses 18 of 1,876 stone positives (1.0%), 28 of 1,258 hydronephrosis (2.2%),
  8 of 352 cyst (2.3%), 4 of 143 carcinoma (2.8%), 36 of 1,489 `nephritis` (2.4%) and 376 of 6,202
  finding-free kidneys (6.1%) (group counts under loose_v1 against totals under the decided rules, so
  the shares are approximate). The group is still tested for the findings, by every fold's model.
  Epic 1 already has these images in its test split (D5).

Taken into DEC-201 (epic 10 dataset preparation): B.

### 6. Number of folds

Three folds are the most that keep every finding testable (D3); with four, carcinoma falls under 10
positives in some fold in 62.6% of random assignments. A searched assignment does better than a
random one (47 carcinoma positives in the smallest of three folds). Each added fold is one more
training run per configuration. Taken: three folds, assigned by a seeded search.

### 7. The largest stone group

It holds half of the stone positives and also about 900 kidney images with no stone positive (D4:
1,856 kidney images, 952 stone positives), so a stone score can be computed inside it. Leaving it out of training
would halve the stone data; leaving it out of testing would hide the largest source. Taken: it is
assigned like any other group, and the stone result is given with and without it (rule 7 of DEC-170).
One check comes first: the two groups that hold 84% of the stone crops have the same image size (T2).
If they share an origin, they must be in the same fold.

### 8. Public sets in training

- **Stone set** (D6): 5,002 stone images against 1,876 stone positives of 261023, with no stated
  reference, no patient or centre key and one image format. As a part of the baseline it
  could teach the image format instead of the stone. As one extra run it can show what it adds.
- **Dhaka kidney images** (D7): no finding label. Only the "normal" images could serve, as weak
  negatives, and 261023 has 6,202 finding-free kidneys.
- **Scraped datasources**: none yet (D9).

Taken: the baseline trains on 261023 only; the stone set is one comparison run; the Dhaka set is not
admitted in stage 1.

## Conclusion

Two decisions carry the options taken:
[DEC-200](../decisions/DEC-200-epic10-task-definition-image-heads-outline-channels-kidney-target.md)
(epic 10 task definition: image-level heads, outline channels, the kidney outline as a target) and
[DEC-201](../decisions/DEC-201-epic10-dataset-preparation-three-folds-open-kidney-group-held-out.md)
(epic 10 dataset preparation: three folds, the copy of Open Kidney held out, public sets). The user accepted both, and DEC-197 (label layers, no severity grade), on 2026-12-11 ("ok").

## Open questions

1. Answered on 2026-12-11: the user accepted DEC-197 (label layers, no severity grade), DEC-200 and DEC-201.
2. Outside the scope of epic 10, for the user: rule 8 of
   [DEC-193](../decisions/DEC-193-epic1-public-hold-out-aul-group-to-test-sample-file-v4-retrain.md)
   (epic 1 public hold-out) says Open Kidney has no copy in 261023; the match shows 494 exact copies
   (D5). The record `docs/datasets/public/open-kidney.md` still says "not matched yet".
3. For the metrics topic ([TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md),
   decide metrics): the unit of the 95% confidence interval. Rule 8 of DEC-170 gives the mean of the
   folds' AUC values with an interval; three folds give no interval. Epics 3 and 7 resample datasource
   groups (2,000 replicates). Also: the labelers' agreement where two labeling tasks answered the same
   finding is a Cohen's kappa of 0.57 for stone and 0.58 for hydronephrosis (about 780 crops; kidney
   counts, Table 10), so what one more reading by a person would reach against these labels is not
   known, and a bar on sensitivity and specificity has no human line beside it yet.
4. For the benchmark topic ([TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md),
   decide the benchmark): the mapping of the URI-CAD findings. Counts in the record: hydronephrosis
   469, simple cyst 595, stone 87, the two global findings 709 together, the three renal mass types
   between 79 and 123 together (how many images carry two of them is not in the records).
5. Three counts of kidney crops are in use: 10,980 (kidney counts after DEC-196), 10,812 and 9,820
   (public kidney match). DEC-201 takes the first; the match record says the difference of 168 crops
   was not split into causes.
6. How often two finding outlines overlap on one crop is not in the records (option 2).
