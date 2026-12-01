---
id: DIS-077
title: Epic 5 - liver hepatitis - mission, label meaning, output, epic page per topic
status: concluded
created: 2026-12-01
outcomes: [DEC-139, DEC-140]
related: [DEC-065, DEC-100, DEC-101, DEC-103, DEC-123, DIS-056]
---
# DIS-077: Epic 5 - liver hepatitis

## Question

The user (2026-12-01) wants a fifth research epic that diagnoses diffuse liver diseases, with
[epic 1](../epics/epic1-upper-abdomen-anatomy.md) (upper-abdomen anatomy) and
[epic 3](../epics/epic3-spot-liver-diseases.md) (spot liver diseases) as references for the
questions to ask and their answers. Its records and tasks are to be organised in five topics:
model task definition, dataset preparation and splitting, metrics, training model choice,
optimisation; the epic status page gets one status section per topic. This session settles the
mission (which disease, what the model gives, what the label means) and the page layout.

## Facts checked

Aggregates from committed dataset records only; no table was read in this session.

| Fact about `hepatitis` in dataset 261023 | Value | Source |
|---|---|---|
| Crops with a hepatitis polygon / a hepatitis per-image choice | 501 / 1,117 | [labels-261023](../../docs/labels-261023.md) |
| Labeling projects: polygon pass / choice pass | 7, 14, 36, 52 / 35, 49 | same |
| strict_v1 (presence policy, index v1): positive / negative / unknown samples | 336 / 13,883 / 11,176 | [sample_label_presence](../datasets/261023/sample_label_presence.md) Table 4 |
| Contested positives (passes disagree), unknown in strict_v1 and loose_v1, positive in posrich_v1 | 441 (posrich_v1 positives 777) | same, per-label trade-off table |
| Choice pass against polygon pass on the same regions: both, choice only, polygon only; Cohen's kappa | 37, 335, 108; 0.055, the lowest of all labels | [labeling_qa_measures](../datasets/261023/labeling_qa_measures.md) |
| Choice regions where the polygon pass drew hepatitis or another diffuse disease (cirrhosis, precirrhosis, steatosis) | 368 of 376 | [choice_polygon_check](../datasets/261023/choice_polygon_check.md) |

Table 1. What the records say about the hepatitis label. The index v2 counts (sample-label index
v2, [DEC-101](../decisions/DEC-101-group-skip-and-sample-label-index-v2.md)) and the counts per
datasource group are not in any record yet.

The other diffuse liver labels were offered first (strict_v1 positives, index v1): steatosis grade
0/1/2/3 5,954/7,053/1,426/99, cirrhosis 673, precirrhosis 205. Earlier cirrhosis work generalised
badly: validation Dice 0.70, test Dice 0.05 ([EXP-003](../experiments/EXP-003-transunet-r50-b16-from-scratch-512-and-224-lseg-cirrhosis-v4.md), TransUNet on the cirrhosis task).

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-01) |
|---|---|---|---|
| 1 | Which diffuse diseases | Steatosis grades and cirrhosis | **Hepatitis only**; the epic is named "epic 5 - liver hepatitis" |
| 2 | Output and claim | Image-level score per image, bar per image; outline chosen in the model task topic | **Image-level score, bar per image** (as recommended) |
| 3 | Meaning of the `hepatitis` label | Unknown: count first and ask the labeling lead | **The reader saw hepatitis signs on the image.** Samples whose hepatitis choice and hepatitis polygon disagree are discarded; polygons of other diseases are not looked at |
| 4 | A side class scored beside hepatitis (e.g. cirrhosis, as ascites in epic 3) | Cirrhosis as a reported side class | **Decided later** (model task definition topic) |
| 5 | Status sections per topic on the epic page | One generated task table per topic, from a topic board label | **As recommended** |

Table 2. The questions as put and answered.

Said once by the analyst: hepatitis alone is the riskiest choice among the diffuse diseases. It has
the fewest positives (336 under strict_v1), more contested positives (441) than given ones, and the
lowest agreement between the two labeling passes in the data (kappa 0.055). With the discard rule, the
positives left may be too few for a per-image bar on test groups; the first data task counts this.

## References from epics 1 and 3, per topic

For each topic, the questions epics 1 and 3 had to answer, and their answers. Epic 5 asks the same
question in the topic's own consult session; the epic 3 answer is the analyst's starting proposal
unless the row says otherwise.

| Topic | Question | Epic 1 answer | Epic 3 answer |
|---|---|---|---|
| Model task definition | Output form and target | one softmax over 4 organs, per-pixel allowed-class set ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md)) | one softmax over background, 4 spot classes and ascites, allowed-class sets ([DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md)); sigmoid comparison later |
| Model task definition | Positives without a polygon | left out ([DEC-069](../decisions/DEC-069-epic1-data-preparation.md)) | image-level target only ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 3) |
| Model task definition | Side classes | none | ascites, low weight, no bar ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 2) |
| Dataset preparation and splitting | Label policy | strict_v1 only | strict_v1, then loose_v1; truth for validation and test is strict_v1 ([DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 3) |
| Dataset preparation and splitting | Which negatives, contested labels | closed negatives only | every known negative, reported in four parts by diffuse disease; contested labels unknown ([DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md)) |
| Dataset preparation and splitting | Input size, resize | 224 x 224, shorter side at least 224 px ([DEC-069](../decisions/DEC-069-epic1-data-preparation.md)) | 512 x 512, no minimum side, stretch and fit-scale compared ([DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md)) |
| Dataset preparation and splitting | Split | test by datasource group, validation at random ([DEC-071](../decisions/DEC-071-epic1-splitting-parameterised-split-method.md), [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md)) | test 15% and validation 15% by whole datasource groups ([DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md)) |
| Dataset preparation and splitting | More data | none | 261023 only ([DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md)) |
| Metrics | Score, bar, intervals | Dice and no-phantom score, cluster bootstrap over groups ([DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md)) | top-50 image score, threshold on validation, own cirrhosis specificity bar ([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md)); confusion matrices ([DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md)) |
| Metrics | Checkpoint selection | best validation score ([DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md)) | two groups, assessors by image-level AUC ([DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md)) |
| Training model choice | Backbone and recipes | six recipes; succeeds if any meets the bar ([DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md)) | DINOv3 ConvNeXt-B with U-Net-style decoder ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md)) |
| Optimisation | Balancing, loss, optimiser, augmentation, length | per-family optimiser, leaf-Dice loss, us_bright_v1 ([DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md), [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md)) | repeat-factor sampling, epic 1 loss and optimiser, bf16, 20 epochs, 48 GB RunPod card ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md)) |

Table 3. Reference questions and answers per epic 5 topic. Epic 1 decided its points in the order
model task, data preparation, splitting, metrics, model choice, optimisation
([DEC-065](../decisions/DEC-065-mission-upper-abdomen-anatomy-segmentation.md), epic 1 mission);
epic 5 follows the user's order of topics, after a first count of the data.

## Conclusion

Accepted by the user on 2026-12-01, with the table list of [TASK-331](../../backlog/tasks/task-331%20-%20Epic-5-hepatitis-count-on-261023-positives-negatives-and-left-out-samples-the-two-labeling-passes-disagree-per-datasource-group-labeling-project-and-policy-co-labels-with-other-diffuse-diseases-dataset-record-DEC-139.md) (epic 5 hepatitis count):
[DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) (epic 5 mission: liver hepatitis)
and [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md) (epic status page
sections per topic). Draft page: [epic 5](../epics/epic5-liver-hepatitis.md). Board tasks: a first
count of the hepatitis data, the script change for the page, and one decision task per topic (listed
on the page).

## Open questions

- Question 4 above (a side class beside hepatitis): in the model task definition topic.
- Whether [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets) also
  serves epic 5: not named by any record.
- Whether the "discarded" samples (choice and polygon disagree) are the same samples as the 441
  contested positives of strict_v1: assumption, checked by the first data task.
