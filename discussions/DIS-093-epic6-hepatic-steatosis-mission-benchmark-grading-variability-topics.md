---
id: DIS-093
title: Epic 6 - hepatic steatosis - mission, benchmark on public sets, grading variability, topics
status: concluded
created: 2026-12-02
outcomes: [DEC-161]
related: [DEC-053, DEC-159, DEC-060, DEC-100, DEC-101, DEC-139, DEC-140, DEC-141, DEC-143, DEC-144, DEC-150, DIS-077, DIS-079]
---
# DIS-093: Epic 6 - hepatic steatosis

## Question

The user (2026-12-02) opened epic 6: training a hepatic steatosis (fatty liver) diagnosis model.
[Epic 1](../epics/epic1-upper-abdomen-anatomy.md) (upper-abdomen anatomy) and
[epic 3](../epics/epic3-spot-liver-diseases.md) (spot liver diseases) are the references. The page has
one section per topic (metrics, model task, and so on), as for [epic 5](../epics/epic5-liver-hepatitis.md)
and [epic 7](../epics/epic7-gallbladder-diseases.md) ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md),
page sections per topic), plus a benchmark topic: comparing our model with other solutions and on public
datasets. The user named two points of special interest:

- **Point A, benchmark: performance and generalisation.** The four fatty liver sets downloaded by epic 4
  ([DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md), fatty liver sets in the
  common box public folder) can serve as benchmark. The Byra set has biopsy-based labels, so it is the
  gold standard and can be held out as the test set of the research version. First, the user wants
  plots of correlation with the Byra set (the request was cut off; see Open questions).
- **Point B, grading variability.** Steatosis grades of dataset 261023 are a reader's judgement. The
  same sample graded twice, in two tasks of one project or in two projects, may get different grades,
  and between projects the difference can be larger. The user expects some consistency overall, to be
  checked against public sets such as Byra. This needs its own training style. The user discusses point
  B in a later session.

This session settles the mission, the page and the discussion points of each topic.

## Facts checked

Aggregates from committed records only; no table, image or public file was read in this session.

| Fact about steatosis grades in dataset 261023 | Value | Source |
|---|---|---|
| Labels | `hepatic_steatosis__0` to `__3`, as polygons and as per-image choices; also `__unknown` and polygon `__ignore` | [labels-261023](../../docs/labels-261023.md) |
| Labeling projects: polygon pass / choice pass | 3, 7, 14, 36, 52 / 1, 7, 35, 49 | same |
| strict_v1 (presence policy, index v1) positive samples, grade 0 / 1 / 2 / 3 | 5,954 / 7,053 / 1,426 / 99 | [sample_label_presence](../datasets/261023/sample_label_presence.md) Table 4 |
| Samples with a `positive_grade_mismatch` pair (two gradings differ by one grade, [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) section 3) | 406 samples, 810 pairs | same, Tables 1 and 3 |
| Inside one task: chosen grade equals the highest drawn grade (project 7) | 3,572 of 3,596 tasks (99.3%, 95% CI 99.0 to 99.6) | [labeling_qa_measures](../datasets/261023/labeling_qa_measures.md) |
| Two projects on the same region (choice in project 35, polygon in project 36, n = 995 regions): same grade; within one grade | 57.9% (95% CI 54.8 to 60.9); 96.9% (95.6 to 97.8) | same, Table 7 |
| Same comparison: polygon grade higher / lower; mean difference; quadratic weighted kappa | 396 / 23; +0.41 grade; 0.624 (0.588 to 0.658) | same, Table 7 |

Table 1. What the records say about the steatosis grades of 261023. Index v2 counts and counts per
datasource group are in no record yet.

Table 1 already shows point B: inside one task the grading is consistent, between two projects only 58%
of regions get the same grade, almost all (97%) are within one grade, and one project grades higher
than the other (a shift, not only noise).

| Public set (epic 4) | Label | Size | Trust (record) | Proposed role |
|---|---|---|---|---|
| [Byra](../../docs/datasets/public/byra-fatty-liver.md) | biopsy-based class 0/1 and a fat value per patient | 55 patients (17 / 38), 550 images | high | external test set, held out |
| [BEHSOF](../../docs/datasets/public/behsof-kaggle.md) (Kaggle copy) | clinical NAFLD / non-NAFLD per image | 1,669 images (1,517 / 152), people not counted | medium | second external test set |
| [Bangladesh NAFLD](../../docs/datasets/public/nafld-severity-bangladesh.md) | normal / benign / malignant, not fat grades | 87 images | low | not a steatosis benchmark unless its labels are explained |
| [Kaggle normal, mild, severe](../../docs/datasets/public/kaggle-liver-normal-mild-severe.md) | normal / mild / severe, source unknown | 687 images | low | report only, marked low trust, if at all |

Table 2. The four fatty liver sets of [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md)
(fatty liver sets in the common box public folder) and the role proposed for each. Counts from the
dataset records. Unchecked: the meaning of Byra's class 0 and 1 (probably a fat cut-off from biopsy;
the paper, Int J CARS 2018, DOI 10.1007/s11548-018-1843-2, was not read) and the unit of its fat value.

Said once by the analyst: the Bangladesh set is not a fatty liver benchmark as downloaded. Its grade
column reads normal, benign, malignant ([its record](../../docs/datasets/public/nafld-severity-bangladesh.md)),
which does not map to steatosis grades.

## Options considered

| # | Question | Analyst's recommendation | Best alternative and when it would win |
|---|---|---|---|
| 1 | Output | One grade score per image (0 to 3 as an ordered score), read at cut-offs "any steatosis" (grade 1 or more) and "moderate or severe" (grade 2 or more) | Binary only (steatosis yes / no): wins if grade 3 and grade 2 are too few after the count, or if the grading variability topic finds grades not usable |
| 2 | Role of Byra | External test set of the research version: never trained on, never used to pick a checkpoint or a threshold | Fine-tune on part of Byra: wins only for a later product version, by a new DEC |
| 3 | Bar | None in the mission; the metrics topic sets the 261023 bar (epic 3's numbers as the start), the benchmark topic says what is reported on Byra | A bar on Byra now: wins if Byra is the main claim; with 55 patients its interval is wide |
| 4 | Grading variability | Its own topic (`topic-gradevar`), discussed later with the user; DEC-060 grade rules hold until then | Folded into dataset preparation: wins if it turns out to be only a label policy choice |

Table 3. Questions settled by DEC-161 (epic 6 mission). The user accepted every recommendation on
2026-12-02.

## Discussion points per topic

For each topic, the questions epic 6 has to answer, with the epic 1 and epic 3 answers as references
(the full reference table is [DIS-077](DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)
Table 3, epic 5 mission discussion). Each topic is settled in its own consult session.

| Topic | Question for epic 6 | Reference (epic 1 / epic 3 / others) |
|---|---|---|
| Model task definition | Output form: ordered grade score (regression or ordinal head), four-class softmax, or binary heads at the two cut-offs; image-level head, or a pixel target read as an image score as in epic 3 | [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) / [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) |
| Model task definition | Pixel target, if any: a grade polygon marks a diffuse disease, and in a third of steatosis crops (those with no liver outline) the disease layer has no background pixel; whether an image label is enough | [diffuse_organ_check](../datasets/261023/diffuse_organ_check.md); [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) (epic 5 mission) |
| Model task definition | Side classes: cirrhosis, hepatitis (reported, no bar?); the steatosis signs (attenuation, hepatorenal contrast, diaphragm and vessel blur) as extra targets | [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 2 (ascites as side class) |
| Dataset preparation and splitting | Label policy and grade rules (DEC-060 grade gap), which negatives count (grade 0 as the negative), images where the hepatorenal contrast cannot be judged | [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives), [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) |
| Dataset preparation and splitting | Split by whole datasource groups; minimum grade 2 and grade 3 counts in test; epic 3 and epic 5 test groups kept out of epic 6 training or not | [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) / [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md) |
| Dataset preparation and splitting | Input size and resize mode; brightness and gain matter for steatosis (echogenicity), so intensity normalisation needs care | [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md), [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md) (epic 1 brightness) |
| Metrics | Score and bar per cut-off; agreement measures on grades (quadratic weighted kappa, as Table 1 uses for readers); model against readers compared with reader against reader | [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) / [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) |
| Metrics | Checkpoint selection; confusion matrices by grade; per-sample records; intervals over datasource groups | [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md), [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) |
| Training model choice | Backbone and head (epic 3 and epic 7: DINOv3 ConvNeXt-B); start from an epic 3 checkpoint or from the pretrained backbone | [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) / [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md) |
| Optimisation | Balancing of rare grades, loss (ordinal or class), augmentation (no brightness change that alters the grade), precision, run length, machine, seeds | [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) / [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md) |
| Benchmark (point A) | First plots with Byra (what to correlate: Open questions); per-patient score from 10 frames (mean or median); how our grade cut-offs map to Byra's classes (fat value against our score); report form (AUC with 95% interval, plot of score against fat value) | [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (epic 7 benchmark: independent report) |
| Benchmark (point A) | Other solutions: published results on Byra (listed for context, marked as different protocols); a classical baseline such as the hepatorenal index (liver to kidney brightness ratio) on 261023 test groups; open-weight models run on machine01 only | DEC-150 point 4 and 5 |
| Benchmark (point A) | BEHSOF as a second external test; whether the two low-trust sets are used at all | [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) point 5, [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (no licence stated = usable) |
| Grading variability (point B) | A name for it (proposed: "grading variability"; other name considered: "reader-dependent grading"; the existing measure is the grade gap of DEC-060); how to measure it within a project and between projects; whether 261023 grades line up with Byra's biopsy classes | Table 1; [labeling_qa_measures](../datasets/261023/labeling_qa_measures.md) Table 7 |
| Grading variability (point B) | Training style: soft labels from several gradings, a per-project shift term, ordinal loss that punishes a one-grade miss less, training on binary cut-offs only, or leaving out samples with a grade gap | none yet; the user's later session |

Table 4. Discussion points of epic 6 per topic, with the reference records. Training styles in the last
row are the analyst's list of options, not checked against literature.

## Conclusion

The user answered on 2026-12-02 ("ok" to the three questions put):

| Question put | Answer |
|---|---|
| Accept DEC-161 (epic 6 mission) as proposed | yes |
| First plot with Byra (the request was cut off) | the default: Byra fat value per patient against its class 0/1; our model's score against the fat value later |
| Bangladesh set and Kaggle upload | the default: the Bangladesh set is not a steatosis benchmark; the Kaggle upload is reported only, marked low trust |

Table 5. The user's answers of 2026-12-02.

The user added: match the public sets to the 261023 datasources with `np_md5_c3`-style fingerprints,
save the match result, and feed it into the epic 8 data catalog later. This is rule 6 of
[DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) (epic 6 mission), accepted the same
day. The analyst added the dHash near match (as epic 2's dedup does) beside the exact hash, because
public copies are often re-encoded or resized and then no longer match exactly.

Board, all labelled `epic6` except the catalog feed (`epic8`):

| Task | What | Status |
|---|---|---|
| [TASK-379](../../backlog/tasks/task-379%20-%20Epic-6-steatosis-grade-count-on-261023-index-v2-grades-0-to-3-per-policy-datasource-group-and-labeling-project-grade-gaps-between-gradings-co-labels-with-other-diffuse-diseases-dataset-record-DEC-161.md) | first count of the steatosis grades on index v2, with grade gaps | To Do |
| [TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) | fingerprint match of the four fatty liver sets to the 261023 images; match table in `derived/` | To Do |
| [TASK-381](../../backlog/tasks/task-381%20-%20Epic-6-first-Byra-plot-fat-value-per-patient-against-the-class-0-1-and-what-the-class-and-the-fat-value-mean-from-the-Byra-paper-DEC-161.md) | first Byra plot: fat value against class; class meaning from the paper | To Do |
| [TASK-382](../../backlog/tasks/task-382%20-%20Epic-8-feed-the-epic-6-public-image-match-table-into-the-data-catalog-as-image-match-relations-and-compare-it-with-the-catalogs-own-exact-and-near-matches-DEC-161-rule-6-DEC-159.md) | epic 8: feed the match table into the catalog (after [TASK-375](../../backlog/tasks/task-375%20-%20Epic-8-catalog-ingest-commands-ingest-dataset-ingest-roboflow-adapter-ingest-public-with-a-public-sources-list-ingest-sample-file-relate-and-review-repeatable-writes-synthetic-tests-DEC-159.md) and [TASK-376](../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md), catalog ingest and first fill) | To Do |
| [TASK-383](../../backlog/tasks/task-383%20-%20Decide-epic-6-model-task-definition-ordered-grade-score-four-class-softmax-or-binary-heads-at-grade-1-and-grade-2-image-level-head-or-pixel-target-read-as-an-image-score-side-classes-DEC-161.md) to [TASK-389](../../backlog/tasks/task-389%20-%20Decide-epic-6-grading-variability-its-name-how-to-measure-it-within-and-between-labeling-projects-agreement-with-Byra-the-training-style-for-gradings-that-differ-DEC-161.md) | one Parked decision task per topic: model task, data, metrics, model choice, optimisation, benchmark, grading variability | Parked |

Table 6. Board tasks from this discussion.

Page: [epic 6](../epics/epic6-hepatic-steatosis.md). Point B (grading variability) is discussed with
the user in its own session (TASK-389).

## Open questions

- The user's cut-off request for plots may have meant more than the first plot (TASK-381); the
  second "correlation" the user named is not known.
- The meaning of Byra's class 0 and 1 and the unit of its fat value (read the paper).
- Whether [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets) should
  fetch more fatty liver sets (the Saudi NAFLD set waits for the user's signed agreement, DEC-141).
- The name of point B is a proposed epic term, settled in the grading variability session.
- Whether a 261023 sample that matches Byra or BEHSOF takes its whole datasource group out of
  training: the dataset preparation topic, from the TASK-380 counts.
