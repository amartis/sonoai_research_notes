# Epic 7: gallbladder diseases

| Header | |
|---|---|
| State | active; first round of three runs done (validation only so far); the test estimate and the spot loss wait for the user |
| Last updated | 2026-12-10, assist session: first round of runs |
| Mission DEC | [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) (mission of epic 7), accepted 2026-12-01 |
| Terms file | `docs/glossary/epic7-gallbladder-diseases.md` (no terms yet) |
| Board label | `epic7`; topic labels `topic-task`, `topic-data`, `topic-metrics`, `topic-model`, `topic-optim` ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic) and the new `topic-bench` (benchmark, [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 7) |

## Goal and bar

2D B-mode models on dataset 261023 that outline gallbladder diseases and score each per image, as a reader's aid. The claim is agreement with readers on datasource groups not seen in training, not diagnosis ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 1).

| Kind | Class | Output |
|---|---|---|
| spot | `gallbladder_polyp`, `gallbladder_stone`, `gallbladder_tumor` | outline and image score per class |
| diffuse | `cholecystitis` | image score; outline reported (Dice), no bar |

Table: the four epic 7 classes and their output ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rules 2 and 5).

Three models share one split and one set of metrics: spot-only, diffuse-only, and a joint model with two prediction layers (spot and diffuse). The joint model is kept only if it is no worse than the single models on each class ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 3).

Provisional bar, per image on test groups, threshold fixed on validation, for "any spot class" and for cholecystitis: sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10; per-class results and AUC with a 95% interval reported. Epic 3's numbers, the analyst's choice, not from literature. The epic succeeds if, for each of the two, some model meets the bar ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rules 5 and 6). The metrics topic sets the final bar.

## Serves and uses

- **Uses [epic 1](epic1-upper-abdomen-anatomy.md)** (upper-abdomen anatomy, which outlines the gallbladder organ) and **[epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases): their questions and answers are the references of each topic ([DIS-079](../discussions/DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md) Table 4), and their code and methods may be reused. Epic 7 does not depend on their verdicts.
- **[Epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets) downloads UIdataGB, a public gallbladder disease set with image-level classes ([DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), epic 4 disease-label sets). Its use in epic 7 is a benchmark topic question; training uses 261023 only ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 8).

## Topics

Six topics ([DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) rule 7), each settled in its own consult session after a first count of the four labels on index v2. The discussion points of each are in [DIS-079](../discussions/DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md) Table 4.

| Topic | State | Records |
|---|---|---|
| Model task definition | decided 2026-12-02 | [DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md) (task form) |
| Dataset preparation and splitting | decided 2026-12-02 | [DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md) (split) |
| Metrics | decided 2026-12-02 | [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (metrics) |
| Training model choice | decided 2026-12-02 | [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md) (model) |
| Optimisation | decided 2026-12-02 | [DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md) (recipe and first round) |
| Benchmark | decided 2026-12-02 (the user put it before splitting) | [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (independent report) |

Table: state of the six epic 7 topics.

### Model task definition

State: decided 2026-12-02 ([DIS-084](../discussions/DIS-084-epic7-model-task-definition-spot-softmax-polyp-tumor-overlap.md), [DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md)). Spot classes in one softmax with allowed-class sets; where a polyp and a tumor outline share pixels, either class is right (46 of the 50 samples positive for both overlap by more than half: one lesion named differently by two labelings), and tumor is reported with and without these samples; a stone takes its overlap; cholecystitis is its own sigmoid layer with its outline as target; the joint model has both layers; no side classes. Code: [TASK-357](../../backlog/tasks/task-357%20-%20Epic-7-task-seg_gb_v1-spot-softmax-with-allowed-class-sets-polyp-and-tumor-shared-stone-takes-its-overlap-cholecystitis-sigmoid-layer-joint-model-with-both-layers-synthetic-tests-DEC-149.md).

<!-- epic-status:topic-task:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-341 (Decide: epic 7 model task definition - spot layer form and the pixel two spot labels share, cholecystitis pixel target and image score, the joint model's two layers and loss weights, side classes, targets of positives without a polygon (DEC-144)) | Done | - |
| TASK-357 (Epic 7 task seg_gb_v1: spot softmax with allowed-class sets (polyp and tumor shared, stone takes its overlap), cholecystitis sigmoid layer, joint model with both layers; synthetic tests (DEC-149)) | Done | - |

*Table: the 2 board tasks with labels epic7 and topic-task, 0 open and 2 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-task:end -->

### Dataset preparation and splitting

State: decided 2026-12-02 ([DIS-087](../discussions/DIS-087-epic7-splitting-gallbladder-visible-negatives-searched-group-split.md), [DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md)). One searched split by whole datasource groups for the three models: test and validation each 12% to 22% of the 15,257 samples, each with at least 25 polyp, 25 stone, 15 tumor and 50 cholecystitis positives and enough gallbladder-visible negatives; the split leaving the most tumor in training. The bar's specificity uses negatives with the gallbladder visible. strict_v1; input 512 as epic 3. Tasks: [TASK-366](../../backlog/tasks/task-366%20-%20Epic-7-split-code-candidate-table-of-the-four-gallbladder-labels-and-a-whole-group-split-search-with-minimum-counts-that-keeps-the-most-tumor-in-training-synthetic-tests-DEC-153.md) (code), [TASK-367](../../backlog/tasks/task-367%20-%20Epic-7-split-on-261023-build-the-candidate-table-run-the-searched-whole-group-split-freeze-the-sample-file-and-its-enc1-copy-dataset-record-per-part-and-class-DEC-153.md) (run). Counts: [gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md).

<!-- epic-status:topic-data:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-453 (Decide: epic 7 test estimate beyond one datasource group for tumor and stone - a second split version with at least 2 test groups per spot class, or grouped cross-validation as epic 5 (DEC-153)) | Triage | triage; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362 |
| TASK-466 (Epic 7 second round: three runs with parts 2 and 3 held out, scores pooled over three parts of whole datasource groups (DEC-191)) | Parked | a decision to unpark it; dependency TASK-374 is Review; label needs-decision; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-359; touches overlap In Progress TASK-362; touches overlap In Progress TASK-483; touches overlap In Progress TASK-491 |
| TASK-340 (Epic 7 gallbladder count on 261023: polyp, stone, tumor and cholecystitis positives and negatives per policy, datasource group and labeling project, overlaps of the four, negatives with the gallbladder visible; dataset record (DEC-144)) | Done | - |
| TASK-342 (Decide: epic 7 dataset preparation and splitting - policies, negatives, split by whole groups with enough tumor in test, input size (DEC-144)) | Done | - |
| TASK-366 (Epic 7 split code: candidate table of the four gallbladder labels and a whole-group split search with minimum counts that keeps the most tumor in training; synthetic tests (DEC-153)) | Done | - |
| TASK-367 (Epic 7 split on 261023: build the candidate table, run the searched whole-group split, freeze the sample file and its enc1 copy, dataset record per part and class (DEC-153)) | Done | - |

*Table: the 6 board tasks with labels epic7 and topic-data, 2 open and 4 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-data:end -->

### Metrics

State: decided 2026-12-02 ([DIS-089](../discussions/DIS-089-epic7-metrics-epic3-scores-and-bar-joint-no-worse-on-validation.md), [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md)). Epic 3's image and pixel scores and pass rule; the bar is final for any spot class and cholecystitis; the joint model is kept if, on validation, its AUC is at most 0.02 and its Dice at most 0.05 below the single model per class; tumor reported on all positives, without the 50 doubly outlined regions, and by size relative to the gallbladder. Task: [TASK-369](../../backlog/tasks/task-369%20-%20Epic-7-metrics-report-image-scores-bar-verdicts-joint-model-no-worse-verdict-tumor-three-ways-intervals-over-groups-from-per-sample-records-synthetic-tests-DEC-155.md) (report code).

<!-- epic-status:topic-metrics:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-449 (Epic 7 evaluation writes the per-sample records (one integer matrix per sample, DEC-155 rule 8) of the three epic 7 tasks in each run) | To Do | touches overlap In Progress TASK-359; touches overlap In Progress TASK-392 |
| TASK-486 (Epic 7 spot loss and score where polyp and tumor are unknown: the spot-only model predicts tumor over large areas there; decide the training and scoring rule, and check whether epic 3 has the same (EXP-006)) | Triage | triage; label needs-decision; no touches: line |
| TASK-343 (Decide: epic 7 metrics - image score, final bar, intervals, no worse for the joint model, checkpoint selection (DEC-144)) | Done | - |
| TASK-369 (Epic 7 metrics report: image scores, bar verdicts, joint model no-worse verdict, tumor three ways, intervals over groups, from per-sample records; synthetic tests (DEC-155)) | Done | - |
| TASK-450 (Epic 7 checkpoint-selection scores: per-class validation AUC for the spot classes (spot score classes as a task parameter) and a top-50 cholecystitis AUC, for the spot-only, diffuse-only and joint task kinds; synthetic tests (DEC-155 rule 7, DEC-114)) | Done | - |

*Table: the 5 board tasks with labels epic7 and topic-metrics, 2 open and 3 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-metrics:end -->

### Training model choice

State: decided 2026-12-02 ([DIS-090](../discussions/DIS-090-epic7-training-model-choice-epic3-model-from-pretrained-backbone.md), [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md)). Epic 3's DINOv3 ConvNeXt-B with the U-Net-style decoder for all three models, from the pretrained backbone; no epic 1 or epic 3 checkpoint (their training images may be in epic 7 test).

<!-- epic-status:topic-model:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-344 (Decide: epic 7 training model choice - backbone and decoder, the same for the three models or not, start from an epic 1 or epic 3 checkpoint or from the pretrained backbone (DEC-144)) | Done | - |

*Table: the 1 board tasks with labels epic7 and topic-model, 0 open and 1 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-model:end -->

### Optimisation

State: decided 2026-12-02 ([DIS-091](../discussions/DIS-091-epic7-optimisation-epic3-recipe-three-seed0-runs-on-runpod.md), [DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md)). Epic 3's recipe; sampler over polyp, stone, tumor and cholecystitis; joint losses summed 1 and 1. First round: three seed-0 runs (spot-only, diffuse-only, joint) on one RunPod 48 GB card, each approved by the user, resize mode from epic 3's comparison. Tasks: [TASK-373](../../backlog/tasks/task-373%20-%20Epic-7-recipes-spot-only-diffuse-only-and-joint-configs-on-epic-3s-model-and-recipe-sampler-over-the-four-classes-joint-loss-weights-1-and-1-DEC-157-DEC-158.md) (recipes), [TASK-374](../../backlog/tasks/task-374%20-%20Epic-7-first-round-on-RunPod-spot-only-diffuse-only-and-joint-seed-0-strict_v1-one-48-GB-card-each-run-approved-by-the-user-EXP-records-and-the-joint-model-verdict-DEC-158.md) (first round).

<!-- epic-status:topic-optim:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-374 (Epic 7 first round on RunPod: spot-only, diffuse-only and joint, seed 0, strict_v1, one 48 GB card, each run approved by the user; EXP records and the joint model verdict (DEC-158)) | Review | the user's review |
| TASK-345 (Decide: epic 7 optimisation - balancing, loss, optimiser, augmentation, precision, run length, machine, seeds (DEC-144)) | Done | - |
| TASK-373 (Epic 7 recipes: spot-only, diffuse-only and joint configs on epic 3's model and recipe, sampler over the four classes, joint loss weights 1 and 1 (DEC-157, DEC-158)) | Done | - |
| TASK-377 (Epic 7 joint model training: two-layer loss (spot label-set loss on channels 0 to 3, cholecystitis BCE and soft Dice on channel 4, masked), its target form in build_loss, and its evaluation split into the two layers; synthetic tests (DEC-149, DEC-158)) | Done | - |

*Table: the 4 board tasks with labels epic7 and topic-optim, 1 open and 3 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-optim:end -->

### Benchmark

State: decided 2026-12-02 ([DIS-085](../discussions/DIS-085-epic7-benchmark-independent-uidatagb-local-models.md), [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md)). An independent report with no bar that does not shape the split, metrics or bar. UIdataGB runs unmapped (folder names unused); a table of folder against predicted class follows, and the user relates folders to classes after it. One or two open-weight models run on our test groups on machine01 only; published UIdataGB results listed for context. Tasks: [TASK-358](../../backlog/tasks/task-358%20-%20Epic-7-benchmark-candidates-open-weight-models-for-gallbladder-lesions-that-run-on-machine01-and-published-UIdataGB-results-DEC-150.md) (candidates), [TASK-359](../../backlog/tasks/task-359%20-%20Epic-7-UIdataGB-independent-test-each-epic-7-model-on-all-images-unmapped-then-folder-against-predicted-class-table-and-score-spread-per-folder-DEC-150.md) (UIdataGB test).

<!-- epic-status:topic-bench:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-359 (Epic 7 UIdataGB independent test: each epic 7 model on all images unmapped, then folder against predicted class table and score spread per folder (DEC-150)) | In Progress | its work |
| TASK-346 (Decide: epic 7 benchmark - public sets and class mapping, other solutions on our test groups, report form (DEC-144)) | Done | - |
| TASK-358 (Epic 7 benchmark candidates: open-weight models for gallbladder lesions that run on machine01, and published UIdataGB results (DEC-150)) | Done | - |

*Table: the 3 board tasks with labels epic7 and topic-bench, 1 open and 2 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-bench:end -->

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-493 (Epic 7 spot-only model: the stone probability is capped at the softmax of the head bias (0.27 at epoch 8, 0.35 at epoch 13): the last ReLU of the decoder gives all zeros there; find the cause and check the epic 3 runs) | In Progress | its work |
| TASK-492 (load_run fails on the epic 7 runs: recipe_from_dict does not rebuild Data.sampler (TypeError), so a finished run cannot be reloaded for scoring) | Triage | triage; no touches: line |
| TASK-517 (Epic 7 spot-only model with the leaky last decoder activation: retrain to lift the stone probability cap of TASK-493, or keep the current model (user's choice)) | Triage | triage; dependency TASK-508 is To Do; dependency TASK-493 is In Progress |

*Table: the 3 board tasks with the label epic7 and no topic label of a topic block on this page, 3 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-359 (Epic 7 UIdataGB independent test: each epic 7 model on all images unmapped, then folder against predicted class table and score spread per folder (DEC-150)) | dev02 | claude/dev02/exp-t359-chole-bench | 2026-12-10 12:53 | yes | eval_gb_public.py report <folder> --threshold <validation threshold, all digits>, then EXP-011. |
| TASK-493 (Epic 7 spot-only model: the stone probability is capped at the softmax of the head bias (0.27 at epoch 8, 0.35 at epoch 13): the last ReLU of the decoder gives all zeros there; find the cause and check the epic 3 runs) | dev02 | claude/dev02/assist-t493-fix | 2026-12-11 06:57 | no | no next step in the last note; it begins: [dev02/assist] Fix decided 2026-12-11 (assist session, exec epic 10). 1) The code fix is the leaky last decoder activati... |
| TASK-374 (Epic 7 first round on RunPod: spot-only, diffuse-only and joint, seed 0, strict_v1, one 48 GB card, each run approved by the user; EXP records and the joint model verdict (DEC-158)) | @exp | claude/dev02/exp-t374-gb-first-round | 2026-12-10 10:04 | yes, differs from local | no next step in the last note; it begins: [dev02/exp-t374-records] Step 7: done. gogs/master merged without conflict; scripts/check.sh all passed (3425 passed, 3 ... |
| TASK-340 (Epic 7 gallbladder count on 261023: polyp, stone, tumor and cholecystitis positives and negatives per policy, datasource group and labeling project, overlaps of the four, negatives with the gallbladder visible; dataset record (DEC-144)) | dev02 | claude/dev02/data-t340-gallbladder-counts | 2026-12-02 13:54 | yes, not local | no next step in the last note; it begins: [dev02/lead-epic7] The user, 2026-12-02: keep the code of Tables 7 and 8 (outline overlap, lesion size as a share of the... |

*Table: work in progress on epic 7, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. The user accepts or rejects [DEC-191](../decisions/DEC-191-epic7-test-estimate-pooled-over-three-parts.md) (epic 7 test estimate pooled over three parts, proposed). Until then nobody reads a test result of TASK-374 (epic 7 first round).
2. The user decides [TASK-486](../../backlog/tasks/task-486%20-%20Epic-7-spot-loss-and-score-where-polyp-and-tumor-are-unknown-the-spot-only-model-predicts-tumor-over-large-areas-there-decide-the-training-and-scoring-rule-and-check-whether-epic-3-has-the-same-EXP-006.md) (spot loss and score where polyp and tumor are unknown), best before more runs are paid for.
3. Then [TASK-466](../../backlog/tasks/task-466%20-%20Epic-7-second-round-three-runs-with-parts-2-and-3-held-out-scores-pooled-over-three-parts-of-whole-datasource-groups-DEC-191.md) (epic 7 second round, only if DEC-191 is accepted) and TASK-359 (UIdataGB test).

## Open issues

- First round, validation, one seed: the joint model is not kept, worse than the single models on at least 5 of 9 criteria ([EXP-008](../experiments/EXP-008-epic7-joint-seed0-verdict.md), joint model and verdict). The spot-only model predicts tumor over large areas on samples with unknown polyp and tumor states ([EXP-006](../experiments/EXP-006-epic7-spot-only-seed0.md), spot-only model; TASK-486).
- `gallbladder_tumor` is the weakest class: 133 strict_v1 positives on index v2, 87% from one labeling project, 59% in one datasource group; a random 15% test part by whole groups holds a median of 11 ([gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md)). 50 of its positives are also outlined as polyp.
- Polyp per-image choices are confirmed by a polyp polygon in only 65.4% of regions (95% interval 51.8 to 76.8), against 87.4% for cholecystitis and 94.1% for stone ([choice_polygon_check](../datasets/261023/choice_polygon_check.md)).
- Cholecystitis negatives sit in few datasource groups: a random test part can hold almost none ([gallbladder_e7_counts](../datasets/261023/gallbladder_e7_counts.md) Table 6).

## Scope map

Read in this order.

1. Mission: [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md); discussion [DIS-079](../discussions/DIS-079-epic7-gallbladder-diseases-mission-output-models-topics.md).
2. Accepted decisions of the epic: [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md) (mission), [DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md) (task form), [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (benchmark), [DEC-153](../decisions/DEC-153-epic7-split-searched-whole-group-split-gallbladder-visible-negatives.md) (split), [DEC-155](../decisions/DEC-155-epic7-metrics-scores-bar-joint-no-worse-margins-tumor-reports.md) (metrics), [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md) (model), [DEC-158](../decisions/DEC-158-epic7-optimisation-epic3-recipe-three-seed0-runpod-runs.md) (optimisation). Page layout: [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md).
3. Dataset records: [sample-label presence](../datasets/261023/sample_label_presence.md), [sample-label index v2](../datasets/261023/sample_label_index_v2.md), [choice against polygon check](../datasets/261023/choice_polygon_check.md).
4. Terms: `docs/glossary/epic7-gallbladder-diseases.md` (none yet).
5. Code and configs: none yet; epic 3's are the starting point (its page, Scope map point 5).
