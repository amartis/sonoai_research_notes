---
id: DIS-079
title: Epic 7 - gallbladder diseases - mission, output, three models, topics, benchmark
status: concluded
created: 2026-12-01
outcomes: [DEC-144]
related: [DEC-041, DEC-065, DEC-100, DEC-103, DEC-112, DEC-117, DEC-139, DEC-140, DEC-142, DIS-077]
---
# DIS-079: Epic 7 - gallbladder diseases

## Question

The user (2026-12-01) wants a seventh research epic that diagnoses gallbladder diseases on dataset
261023. After reviewing a quick-check notebook of the gallbladder labels (Venn diagrams, overlaps,
negatives and datasource groups per label, under the presence policies strict_v1 and loose_v1 on
sample-label index v2), the user chose four labels: three spot labels (`gallbladder_polyp`,
`gallbladder_stone`, `gallbladder_tumor`) and one diffuse label (`cholecystitis`). The user plans
three models: a spot-only segmentation model, a diffuse-only segmentation model, and a joint model
with two prediction layers (one for spot, one for diffuse). [Epic 1](../epics/epic1-upper-abdomen-anatomy.md)
(upper-abdomen anatomy) and [epic 3](../epics/epic3-spot-liver-diseases.md) (spot liver diseases)
are the references. The page is laid out by topic as for [epic 5](../epics/epic5-liver-hepatitis.md)
(liver hepatitis, [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page
sections per topic), with a sixth topic: benchmark (comparing our models with other solutions and
on public datasets). This session settles the mission, the output, the page layout and the
discussion points of each topic.

No epic 6 page exists locally or on Gogs on 2026-12-01; the number 7 is the user's.

## Facts checked

Aggregates from committed records only. The analyst read no table in this session; the user's
notebook read the presence tables of index v2 and the user saw its outputs, the analyst did not.

| Label | Kind | Crops with a polygon (per-image choice) | strict_v1 positive / negative (index v1) | Source |
|---|---|---|---|---|
| `gallbladder_polyp` | spot | 287 | 244 / 2,901 | [labels-261023](../../docs/labels-261023.md); [sample_label_presence](../datasets/261023/sample_label_presence.md) Table 4 |
| `gallbladder_stone` | spot | 409 | 293 / 12,729 | same |
| `gallbladder_tumor` | spot | 140 | 126 / 2,667 | same |
| `cholecystitis` | diffuse | 1,098 (611 choices) | 808 / 982 | same |

Table 1. The four epic 7 labels in dataset 261023 (crops from the label list; samples from the
presence record of index v1, strict_v1). Index v2 counts and counts per datasource group are in no
record yet; the first data task writes them.

- Choice pass against polygon pass, per-image choice confirmed by a polygon of the same label:
  cholecystitis 87.4% (82.7 to 91.0), stone 94.1% (89.8 to 96.7), polyp 65.4% (51.8 to 76.8),
  tumor too few to say ([choice_polygon_check](../datasets/261023/choice_polygon_check.md); 95%
  intervals from that record).
- `gallbladder_tumor` comes from labeling projects 28, 32 and 38 only; `gallbladder_adenoma` and
  `gallbladder_cancer` have per-image choices only, no polygons ([labels-261023](../../docs/labels-261023.md)).
  Polyp and tumor stay two independent labels ([DEC-041](../decisions/DEC-041-label-groups-per-recipe.md),
  label groups per recipe).
- `cholecystitis` is drawn as a diffuse region of the gallbladder (outline type "diffuse"); a diffuse
  polygon may cover part of the organ only (docs/label-guide.md Q5).

## Options considered

| # | Question | Analyst's recommendation | Chosen by the user (2026-12-01) |
|---|---|---|---|
| 1 | Output and bar | As epic 3: spot classes outlined with an image score per class; cholecystitis an image score, its outline reported with no bar; provisional bar per image on test groups at a threshold fixed on validation, sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10, for "any spot class" and for cholecystitis | **As recommended** |
| 2 | Benchmark | External test on UIdataGB (public, image-level classes), published results on the same set, and one or two general models on our test groups; report only, no bar; training on 261023 only | **Later.** UIdataGB may work as a benchmark; the user asked which public sets have disease segmentation labels (answer below) |
| 3 | Page layout and the three models | The five epic 5 topics plus a sixth topic "Benchmark" (board label `topic-bench`); the three models share split and metrics, each is judged on its own classes; the epic succeeds if, for each class, some model meets the bar; the joint model is kept only if it is no worse than the single models | **As recommended** |

Table 2. The questions as put and answered.

Said once by the analyst: `gallbladder_tumor` is the weakest label of the four (126 strict_v1
positives on index v1, three labeling projects, possibly few datasource groups). A test split by
whole datasource groups may hold too few tumor positives for a per-class result; the first data task
counts this.

### Public gallbladder sets with disease segmentation labels

Answer to the user's question in option 2. **None found.** Confidence: moderate (one census and one
web search, both on the open web).

| Set | Gallbladder content | Labels | Access | Source |
|---|---|---|---|---|
| UIdataGB | 10,692 images, gallbladder disease classes | image-level classes, no masks | Mendeley Data, CC BY 4.0; on epic 4's download list | [epic 4 study](../literature/epic4-public-ultrasound-datasets-study.md); [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (epic 4 disease-label sets) |
| GBCU | 1,255 images, normal / benign / malignant | gallbladder boxes, no masks | email link and signed agreement (the user's to sign) | same |
| GBUSV | 64 gallbladder videos | not checked | email link and signed agreement | same |
| LUS-7Seg | liver and gallbladder planes | organ masks (liver, gallbladder), no disease masks; origin unverified | Kaggle only | epic 4 study |

Table 3. Public gallbladder ultrasound sets known to the project on 2026-12-01 (epic 4 study census
of 2026-11-25 and 2026-11-26, and a web search on 2026-12-01 that found no further set with
gallbladder disease masks). A 2013 paper on gallstone segmentation says its images are public, but
no host or licence was found: unverified.

So a benchmark on public data can compare image-level results (UIdataGB classes, GBCU
normal/benign/malignant), not outlines. An outline benchmark would need a public set not yet found,
or other solutions run on our own test groups.

## Discussion points per topic

For each topic, the questions epic 7 has to answer, with the epic 1 and epic 3 answers as references
(the full reference table is [DIS-077](DIS-077-epic5-liver-hepatitis-mission-label-meaning-output-topics.md)
Table 3, epic 5 mission discussion). Each topic is settled in its own consult session.

| Topic | Question for epic 7 | Reference (epic 1 / epic 3) |
|---|---|---|
| Model task definition | Spot layer: one softmax over background, polyp, stone and tumor with allowed-class sets, or one sigmoid per class; which class takes a pixel two labels share (epic 3: stone takes the overlap) | [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) / [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) |
| Model task definition | Diffuse layer: pixel target of cholecystitis (its polygon, or the whole gallbladder) and its image score; target of positives with a choice and no polygon | [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 3 / [DEC-139](../decisions/DEC-139-epic5-mission-liver-hepatitis.md) (epic 5 mission) |
| Model task definition | Joint model: two layers on one backbone; how a pixel can be spot and diffuse at once (two separate layers allow it); loss weights of the two layers | none |
| Model task definition | Side classes: the gallbladder organ (from the epic 1 organ labels) to restrict predictions to the organ, adenoma and cancer choices (no polygons), size states and wall signs; trained, reported or left out | [DEC-100](../decisions/DEC-100-epic3-mission-spot-liver-diseases.md) rule 2 (ascites as side class) |
| Dataset preparation and splitting | Label policy (strict_v1, then loose_v1?), which negatives count (a known negative where the gallbladder is visible), contested labels | [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives) |
| Dataset preparation and splitting | One split for all three models, by whole datasource groups; minimum positives per class in test (tumor); whether epic 3's test groups stay out of epic 7 training | [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) / [DEC-075](../decisions/DEC-075-epic1-split-values-tolerance-and-minimum-counts.md) |
| Dataset preparation and splitting | Input size and resize mode: stones and polyps are small, so 512 px or larger, or a crop around the gallbladder | [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) |
| Metrics | Image score per class (epic 3: mean of the 50 highest pixel probabilities); final bar; intervals over datasource groups; "no worse" for the joint model; an own specificity bar on stone-free cholecystitis negatives or the reverse | [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) / [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) |
| Metrics | Checkpoint selection per model and per layer; confusion matrices and per-sample records | [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md), [DEC-125](../decisions/DEC-125-per-sample-confusion-records-every-train-epoch.md), [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) |
| Training model choice | Backbone and decoder (epic 3: DINOv3 ConvNeXt-B with a U-Net-style decoder); start from an epic 1 or epic 3 checkpoint or from the pretrained backbone | [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) / [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) |
| Optimisation | Balancing of rare classes (repeat-factor sampling), loss, augmentation, precision, run length, machine, seeds | [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) / [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), [DEC-134](../decisions/DEC-134-epic3-48gb-runpod-cards.md) |
| Benchmark | Which public sets (UIdataGB, GBCU after the user signs its agreement) and how their classes map to ours; which other solutions (published results, a public medical segmentation model, a vision-language model) run on our test groups; report form; never trained on | [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (epic 4 mission and disease-label sets) |

Table 4. Discussion points of epic 7 per topic, with the reference records of epics 1 and 3.

## Conclusion

Accepted by the user on 2026-12-01, with the table list of [TASK-340](../../backlog/tasks/task-340%20-%20Epic-7-gallbladder-count-on-261023-polyp-stone-tumor-and-cholecystitis-positives-and-negatives-per-policy-datasource-group-and-labeling-project-overlaps-of-the-four-negatives-with-the-gallbladder-visible-dataset-record-DEC-144.md) (epic 7 gallbladder
count): [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) (epic 7 mission:
gallbladder spot and diffuse diseases). Page: [epic 7](../epics/epic7-gallbladder-diseases.md).
Board: TASK-340 (first count of the four labels on index v2, To Do) and [TASK-341](../../backlog/tasks/task-341%20-%20Decide-epic-7-model-task-definition-spot-layer-form-and-the-pixel-two-spot-labels-share-cholecystitis-pixel-target-and-image-score-the-joint-models-two-layers-and-loss-weights-side-classes-targets-of-positives-without-a-polygon-DEC-144.md) to [TASK-346](../../backlog/tasks/task-346%20-%20Decide-epic-7-benchmark-public-sets-and-class-mapping-other-solutions-on-our-test-groups-report-form-DEC-144.md) (one
Parked decision task per topic, benchmark included), all labelled `epic7`. Terms file:
`docs/glossary/epic7-gallbladder-diseases.md` (no terms yet).

## Open questions

- The benchmark plan (option 2): later, in the benchmark topic.
- Whether [epic 4](../epics/epic4-public-ultrasound-datasets.md) (public ultrasound datasets) serves
  epic 7 beyond the UIdataGB download already decided in DEC-142.
- Whether the tumor positives in test groups are enough for a per-class result: the first data task
  counts this.
