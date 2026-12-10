# Epic 10: kidney disease ultrasound diagnosis

| Header | |
|---|---|
| State | planned; mission accepted 2026-12-04; the three data records wait for the user's review; the four public kidney sets are downloaded (the stone set, URI-CAD, the Dhaka abdominal organ set, Open Kidney); the fingerprint match is next; seven topics open, the reference standard topic decided in part (DEC-192, absent and contested answers; DEC-195, reported meaning of the labels and use of `nephritis`; DEC-196, skipped tasks) |
| Last updated | 2026-12-10, research assistant session (`/assist`, theory mode): the labeler's answers to all nine questions are recorded ([DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md), a labeler's answers on the kidney finding labels); the answers on absent, contested and skipped crops are decided ([DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent and contested answers and the relabeling list, accepted 2026-12-10); Open Kidney is downloaded with its dataset record and is a sealed kidney outline test set, not training data ([DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), accepted 2026-12-10); the reported meaning of the five labels and the use of `nephritis` are decided ([DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md), accepted 2026-12-10). Before: on 2026-12-09 the labeler's answers to questions 1 to 7; on 2026-12-04 the user accepted the mission and answered its three questions; on 2026-12-03 the session gathered the facts, drafted the mission, wrote two literature studies and created the tasks |
| Mission DEC | [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (mission of epic 10), **accepted** 2026-12-04 |
| Terms file | `docs/glossary/epic10-kidney-ultrasound-diagnosis.md` (seven terms: kidney finding, finding-free kidney, any finding, area ratio, human reader, diffuse parenchymal change, renal mass) |
| Board label | `epic10`; topic labels `topic-task`, `topic-data`, `topic-metrics`, `topic-model`, `topic-optim`, `topic-bench`, `topic-ambig` ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic) |

## Goal and bar

Everything in this section is the proposal of [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (epic 10 mission), accepted by the user on 2026-12-04; the bar stays provisional until the metrics topic sets it.

A 2D B-mode model that, for an image that shows a kidney, gives one score for each kidney finding (an abnormality seen on the image and marked by a reader of the image) and an outline of each finding it reports, as an aid to the human reader. An image may carry several findings. Three claims: each finding score separates images with the finding from images without it on whole datasource groups not seen in training; the same on a sealed public set read by other human readers, for the findings that set holds in sufficient number; the outlines agree with human-drawn outlines. Not "diagnoses kidney disease": no label has a CT, biopsy or laboratory reference (DEC-170 rule 1).

| Kidney finding label of 261023 | Positive crops | Datasource groups | Largest group | Bar in stage 1 |
|---|---|---|---|---|
| `renal_calculus` (a bright focus read as a stone, with or without a shadow) | 1,903 | 23 | 50.0% | yes (provisional) |
| `nephritis` (diffuse parenchymal change, as the labeler saw it; not a disease) | 1,507 | 34 | 20.6% | no, reported |
| `hydronephrosis` (any dilation of the renal pelvis or calyces, a slight one included) | 1,268 | 25 | 39.4% | yes (provisional) |
| `nephrocystosis` (cyst, polycystic kidneys included) | 354 | 24 | 38.4% | no, reported |
| `renal_carcinoma` (renal mass: solid, or a cyst with solid parts; angiomyolipoma included) | 144 | 16 | 30.6% | no, reported |
| any finding (derived) | 3,606 | 40 | 37.0% | yes (provisional) |

Table: the five kidney finding labels of dataset version 261023 and the derived "any finding", with the stage 1 bar of DEC-170 rule 8 and the reported meaning of each label (Table 1 of DEC-195, reported meaning of the five labels). Counts: loose_v1 presence policy on sample-label index v2, 2026-12-03 ([DIS-097](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md), epic 10 mission discussion, fact F1). About 6,200 further crops are finding-free kidneys. By DEC-192 (absent and contested answers, accepted 2026-12-10) epic 10 counts closed negatives only and leaves the 459 crops that are contested or have a finding left blank out whole; the positives lost are 27 of 1,903 for stone, 18 of 1,507 for `nephritis`, 10 of 1,268 for hydronephrosis, 2 of 354 for cyst and 1 of 144 for carcinoma. A crop with a skipped finding task (806 crops) stays, with that finding unknown ([DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md), a skipped task leaves out that finding only, accepted 2026-12-10). The counts after these rules are not in this table yet.

Label layers are kept apart: the finding outlines and "absent" answers of 261023 (this project's labelers), the findings a public set states (its own human readers), and grades (none exist today). The label `nephritis` keeps its name until the labelers say what it meant (rule 3); one labeler has, and since 2026-12-10 it is reported as a diffuse parenchymal change (DEC-195). Training data: the kidney samples of 261023 and public kidney sets admitted one by one, a departure from "training uses 261023 only" of epics 5 to 7 (rule 4). Before any split, run or benchmark, public images are matched to 261023 and to each other by fingerprint (rule 5). One credited public set is sealed whole, proposed URI-CAD; its findings are counted and mapped to the five labels before any bar applies there (rule 6). The test unit is the datasource group and every datasource group with findings is tested once, in folds; results are also given per datasource group, inside datasource groups and with the largest stone group left out; at test time the model sees the image alone (rule 7).

Provisional bar (the metrics topic sets the final bar; the number is weakly sourced, as rule 8 says): on the held-out datasource groups, as the mean over the folds, an AUC (area under the receiver operating characteristic curve) of at least 0.85 with a 95% interval for hydronephrosis, stone and "any finding" (without crops whose only finding is `nephritis`); sensitivity and specificity at the validation threshold with the validation-minus-test check of epic 3 (rule 8).

Diagnosis types grow in stages (rule 10). Stage 1: the five findings and "any finding". Stage 2: new disease types by the two routes that can add them (the kidney compartments of Open Kidney left stage 2 on 2026-12-10, [DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), Open Kidney is a sealed test set): new labels on crops of 261023 (angiomyolipoma, cyst with solid parts, polycystic kidney, a hydronephrosis grade on a sample) and scraped Roboflow Universe kidney datasources, if the user admits them. The public sets found add no trainable disease type. The area ratio (hydronephrosis outline area over kidney outline area) is measured, and becomes an output only after a check against grades by human readers. Stage 3 needs data the project does not have: chronic kidney disease with a laboratory reference, transplant kidney.

## Serves and uses

- **Uses [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): the downloaded kidney stone set ([DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), disease-label sets in the common box public folder). Further downloads follow epic 4's rules: URI-CAD as the sealed set (user's ok 2026-12-04); the Dhaka abdominal organ set for training and Open Kidney, first planned for training and since 2026-12-10 a sealed kidney outline test set (DEC-194, Open Kidney is a sealed test set) ([DEC-174](../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md), accepted 2026-12-04: the Dhaka set is downloaded and inventoried; the user registers for Open Kidney, whose strictest licence reading binds: non-commercial, research only, never redistributed). All three are downloaded, Open Kidney on 2026-12-10 (records `docs/datasets/public/uri-cad-kidney.md`, `docs/datasets/public/dhaka-abdominal-organs.md` and `docs/datasets/public/open-kidney.md`).
- **Uses [epic 8](epic8-data-catalog.md)** (data catalog): match relations and joined datasource groups ([DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md), catalog protocol); epic 10's match table is fed into the catalog.
- **Uses [epic 1](epic1-upper-abdomen-anatomy.md)** (upper-abdomen anatomy): the kidney outline (Dice 0.912 on datasource groups not seen in training, [EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md)) and the model family. An epic 1 model is reused only if it was not trained on a fold's test groups (DEC-170 rule 7).
- **Uses [epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases), **[epic 7](epic7-gallbladder-diseases.md)** (gallbladder diseases) and **[epic 9](epic9-breast-ultrasound-diagnosis.md)** (breast ultrasound diagnosis): their code for an outline, and epic 9's design of label layers, matching and a sealed external test set. Epic 10 does not depend on their verdicts.
- **[Epic 2](epic2-roboflow-universe-scraping.md)** (Roboflow Universe scraping) has kidney queries in eight languages in its query list ([DEC-163](../decisions/DEC-163-epic2-other-organs-four-languages.md), rule 2); no record says they have run. Whether scraped kidney datasources may be admitted for training (never for testing) is asked of the user as its own question (DEC-170 rule 4); without a yes they are not part of the mission.
- **Open question, not acted on:** [epic 6](epic6-hepatic-steatosis.md) (hepatic steatosis) compares the liver with the kidney; a kidney finding score could flag images where that comparison is unreliable. No page names this relation yet.

## Topics

Seven topics (DEC-170 rule 9), each settled in its own session after the data tasks. Questions, the answers of other epics and a starting recommendation per topic are in Table 3 of [DIS-097](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md) (epic 10 mission discussion).

| Topic | State | Records |
|---|---|---|
| Model task definition and disease scope | open | [TASK-417](../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md) (outline geometry record), [TASK-423](../../backlog/tasks/task-423%20-%20Decide-epic-10-model-task-definition-and-disease-scope-one-score-per-finding-outlines-for-a-tiny-and-a-diffuse-finding-the-kidney-outline-the-area-ratio-which-types-stage-2-adds-DEC-170.md) (decide task definition and disease scope) |
| Dataset preparation and splitting | open; data tasks first | [TASK-416](../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md) (kidney count record), [TASK-418](../../backlog/tasks/task-418%20-%20Epic-10-inventory-of-the-downloaded-public-kidney-stone-set-images-per-class-image-size-copies-inside-the-set-what-its-own-description-states-DEC-170.md) (public kidney stone set inventory), [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md) (fingerprint match; the user's ok for its one new table came on 2026-12-04; it follows the inventory and the download), [TASK-421](../../backlog/tasks/task-421%20-%20Decide-epic-10-further-public-kidney-sets-for-training-the-Dhaka-abdominal-organ-set-download-and-Open-Kidney-needs-a-registration-in-the-users-name-DEC-170-rule-4.md) (decide further public sets), [TASK-424](../../backlog/tasks/task-424%20-%20Decide-epic-10-dataset-preparation-and-splitting-public-sets-admitted-for-training-folds-over-whole-datasource-groups-the-largest-stone-group-open-and-closed-negatives-where-a-mixed-pool-is-stored-DEC-170.md) (decide preparation and splitting) |
| Metrics | open | [TASK-425](../../backlog/tasks/task-425%20-%20Decide-epic-10-metrics-score-and-final-bar-per-finding-any-finding-with-and-without-nephritis-intervals-over-datasource-groups-outline-score-DEC-170.md) (decide metrics) |
| Training model choice | open | [TASK-426](../../backlog/tasks/task-426%20-%20Decide-epic-10-training-model-choice-backbone-and-decoder-one-head-per-finding-the-pretrained-start-DEC-170.md) (decide model) |
| Optimisation | open | [TASK-427](../../backlog/tasks/task-427%20-%20Decide-epic-10-optimisation-balancing-across-datasource-groups-and-findings-loss-weights-augmentation-folds-and-seeds-the-machine-DEC-170.md) (decide optimisation) |
| Benchmark | open | [TASK-419](../../backlog/tasks/task-419%20-%20Epic-10-download-the-public-set-URI-CAD-kidney-findings-Madrid-to-the-common-box-public-folder-as-the-sealed-external-test-set-with-its-dataset-record-DEC-170-rule-6.md) (URI-CAD download; Done), [TASK-428](../../backlog/tasks/task-428%20-%20Decide-epic-10-benchmark-the-sealed-external-test-set-whether-a-part-of-it-opens-for-new-types-comparable-published-numbers-open-weight-models-the-human-line-DEC-170.md) (decide benchmark) |
| Reference standard and reader ambiguity | open; decided in part ([DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent and contested answers and the relabeling list) | [TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md) (questions for the labelers), [TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md) (decide reference standard and ambiguity) |

Table: state of the seven epic 10 topics.

### Model task definition and disease scope

State: open. Proposal: five finding scores, a derived "any finding" score and finding outlines; types added in stages (DEC-170 rules 2 and 10). Open: how a tiny finding (stone, 0.4% of the crop) and a diffuse one (`nephritis`, 9.5%) are outlined and scored; whether the area ratio orders hydronephrosis by severity. Background: [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md); product ranking in the [public sets, benchmark and products study](../literature/epic10-kidney-ultrasound-public-sets-benchmark-products-study.md).

<!-- epic-status:topic-task:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-417 (Epic 10 geometry of the kidney finding outlines against the kidney outlines: share inside, area ratio, stone size, nephritis against hydronephrosis; dataset record (DEC-170)) | Review | the user's review |
| TASK-423 (Decide: epic 10 model task definition and disease scope - one score per finding, outlines for a tiny and a diffuse finding, the kidney outline, the area ratio, which types stage 2 adds (DEC-170)) | Parked | a decision to unpark it; dependency TASK-416 is Review; dependency TASK-417 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |

*Table: the 2 board tasks with labels epic10 and topic-task, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-task:end -->

### Dataset preparation and splitting

State: open. First the count record of 261023, the inventory of the downloaded public kidney stone set, and (after the user's ok) the fingerprint match. Known so far: the largest three datasource groups hold 66% of the finding crops and one holds half of the stone crops; the anatomy split of epic 1 has only 13 to 82 finding crops per finding in its test split; 261023 has no patient key (DIS-097, the epic 10 mission discussion, facts F1 and F2).

<!-- epic-status:topic-data:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-416 (Epic 10 kidney count on 261023 index v2: five findings and finding-free kidneys per policy and datasource group, pairs of findings, whole-group folds; dataset record (DEC-170)) | Review | the user's review |
| TASK-418 (Epic 10 inventory of the downloaded public kidney stone set: images per class, image size, copies inside the set, what its own description states (DEC-170)) | Review | the user's review |
| TASK-420 (Epic 10 fingerprint match: kidney images of 261023 against the public kidney sets and the public sets among themselves, exact and near; match table in derived/ (DEC-170 rule 5)) | To Do | dependency TASK-380 is Review; dependency TASK-418 is Review |
| TASK-424 (Decide: epic 10 dataset preparation and splitting - public sets admitted for training, folds over whole datasource groups, the largest stone group, open and closed negatives, where a mixed pool is stored (DEC-170)) | Parked | a decision to unpark it; dependency TASK-416 is Review; dependency TASK-418 is Review; dependency TASK-420 is To Do; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |
| TASK-421 (Decide: epic 10 further public kidney sets for training - the Dhaka abdominal organ set (download) and Open Kidney (needs a registration in the user's name) (DEC-170 rule 4)) | Done | - |
| TASK-433 (Epic 10: download the Dhaka abdominal organ set to the common box public folder and count its kidney images from its own label files, with its dataset record (DEC-174)) | Done | - |
| TASK-434 (Epic 10: download Open Kidney (kidney compartment outlines, Vancouver) after the user's registration, to the common box public folder under its strictest licence reading, with its dataset record (DEC-174)) | Done | - |

*Table: the 7 board tasks with labels epic10 and topic-data, 4 open and 3 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-data:end -->

### Metrics

State: open. Proposal: AUC per finding with a 95% interval, pooled over the folds and per datasource group; a bar for hydronephrosis, stone and "any finding" only. Open: "any finding" with and without crops whose only finding is `nephritis`.

<!-- epic-status:topic-metrics:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-425 (Decide: epic 10 metrics - score and final bar per finding, any finding with and without nephritis, intervals over datasource groups, outline score (DEC-170)) | Parked | a decision to unpark it; dependency TASK-423 is Parked; dependency TASK-424 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |

*Table: the 1 board tasks with labels epic10 and topic-metrics, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-metrics:end -->

### Training model choice

State: open. Starting point: the model of epic 7 (DINOv3 ConvNeXt-B with a U-Net-style decoder) with one image-level head per finding. Three open-weight ultrasound models have seen Open Kidney (public sets, benchmark and products study, section on open-weight models).

<!-- epic-status:topic-model:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-426 (Decide: epic 10 training model choice - backbone and decoder, one head per finding, the pretrained start (DEC-170)) | Parked | a decision to unpark it; dependency TASK-423 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |

*Table: the 1 board tasks with labels epic10 and topic-model, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-model:end -->

### Optimisation

State: open. Findings differ 13-fold in count (stone 1,903 against carcinoma 144 crops) and datasource groups differ widely in size; the four epic 3 runs missed their specificity bar where lesions lie in few datasource groups ([DIS-094](../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md), what the four epic 3 runs show).

<!-- epic-status:topic-optim:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-427 (Decide: epic 10 optimisation - balancing across datasource groups and findings, loss weights, augmentation, folds and seeds, the machine (DEC-170)) | Parked | a decision to unpark it; dependency TASK-426 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |

*Table: the 1 board tasks with labels epic10 and topic-optim, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-optim:end -->

### Benchmark

State: open. No leaderboard with a kidney disease task was found. The sealed external test set is URI-CAD, downloaded and counted (record `docs/datasets/public/uri-cad-kidney.md`): 1,985 images, one per case, findings read by two nephrologists in consensus, CC BY-NC 4.0; 450 images are healthy; hydronephrosis is on 469 images, simple cyst on 595, stone on 87, complicated cyst on 79, angiomyolipoma on 33, solid renal mass on 11; the two global findings, poor corticomedullary differentiation and hyper-echoic cortex, are on 595 and 509 images. Its paper reports an AUC of 0.874 for healthy against pathological by cross-validation inside the set, so that number is context only. The plan (DEC-170 rules 6 and 11): the whole set stays sealed; its findings are mapped to the five labels, and a bar applies there only to a finding with enough positives (the user's choice of 2026-12-10, to be written into the benchmark decision: at least 100 positive images after the mapping and the fingerprint match, which today gives hydronephrosis a bar and leaves stone, with 87 images, reported with its 95% confidence interval and no bar; mapping candidates for `nephritis` and `renal_carcinoma` are proposal F of DIS-108, a labeler's answers on the kidney finding labels); the benchmark is an independent report with three comparisons: published results with the split difference stated, open-weight models run on machine01 only, and a human line. No public kidney set ships the finding labels of several human readers, so the first human line is the labelers' agreement over all crops of 261023 that two labeling tasks answered for the same finding; a blinded second read of a sample is the stronger line. Open before the topic session: the fingerprint match (TASK-420); how the human line is shown beside a model score that leaves the contested crops out (DEC-192, absent and contested answers); and whether epic 10 reports a number of its own on Open Kidney, which has no disease label but kidney outlines by two sonographers (capsule Dice 0.928 between them, n = 347 images; record `docs/datasets/public/open-kidney.md`); it is a sealed kidney outline test set ([DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), accepted 2026-12-10).

<!-- epic-status:topic-bench:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-428 (Decide: epic 10 benchmark - the sealed external test set, whether a part of it opens for new types, comparable published numbers, open-weight models, the human line (DEC-170)) | Parked | a decision to unpark it; dependency TASK-418 is Review; dependency TASK-420 is To Do; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |
| TASK-419 (Epic 10: download the public set URI-CAD (kidney findings, Madrid) to the common box public folder as the sealed external test set, with its dataset record (DEC-170 rule 6)) | Done | - |

*Table: the 2 board tasks with labels epic10 and topic-bench, 1 open and 1 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-bench:end -->

### Reference standard and reader ambiguity

State: open, decided in part. The labeler lbld01 answered all nine questions, 1 to 7 on 2026-12-09 and 8 and 9 on 2026-12-10 ([DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md), a labeler's answers on the kidney finding labels). Decided ([DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), accepted 2026-12-10): only clicked absent answers count as no (closed negatives, as the presence policy `strict_v1`); a crop contested for any finding and a kidney crop with a finding left blank and no clicked answer are left out whole; a kidney crop with a skipped finding task stays, with that finding unknown ([DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md), accepted 2026-12-10, which replaces rule 3 of DEC-192); all of them are kept on a relabeling list (1,643 pairs of crop and finding on 1,265 crops); a trained model later labels the listed crops for comparison, never as a label. Also decided ([DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md), accepted 2026-12-10; proposals A, B and E of DIS-108): the reported meaning of each label, `nephritis` as a trained output with a score per image and no bar or outline, and its score reported apart from hydronephrosis and renal mass. Not decided: the mapping of the URI-CAD findings (proposal F, with the benchmark topic), ordered severity and the pairs B-mode cannot separate. By the answers, `nephritis` is an appearance of the whole kidney seen by the labeler (brighter parenchyma, a lost border between cortex and medulla, swelling or a small kidney), drawn as an outline of the whole kidney; `renal_carcinoma` holds any renal mass judged from the image, with angiomyolipoma and cysts with solid parts; stone includes bright foci with no shadow; hydronephrosis includes a slightly open renal pelvis; no report was seen. From the tables: `nephritis` is 18 times more likely (odds, inside datasource groups) on a crop with hydronephrosis, and 310 of its 319 contested crops are an outline in one labeling project against a tag not ticked in another. Published readers agree only weakly on the hydronephrosis grade (kappa 0.34 between seven readers, DOI 10.1097/ju.0000000000000026), and ultrasound finds about 70% of the stones that CT finds (DOI 10.1111/acem.13388). Next step: the session of TASK-429 (decide reference standard and ambiguity).

<!-- epic-status:topic-ambig:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-422 (Decide: epic 10 questions for the labelers of the five kidney finding projects - what nephritis meant, how hydronephrosis, stone, cyst and carcinoma were judged, what an absent answer means (DEC-170)) | Review | the user's review |
| TASK-429 (Decide: epic 10 reference standard and reader ambiguity - what nephritis is, the label layers, ordered severity, pairs B-mode cannot separate, contested crops (DEC-170)) | Parked | a decision to unpark it; dependency TASK-416 is Review; dependency TASK-417 is Review; dependency TASK-422 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-474 |

*Table: the 2 board tasks with labels epic10 and topic-ambig, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-ambig:end -->

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-056 (Disease tasks for crops whose organ is not outlined (kidney disease projects)) | Triage | triage; touches overlap In Progress TASK-475 |

*Table: the 1 board tasks with the label epic10 and no topic label of a topic block on this page, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-416 (Epic 10 kidney count on 261023 index v2: five findings and finding-free kidneys per policy and datasource group, pairs of findings, whole-group folds; dataset record (DEC-170)) | @data | claude/dev02/data-t416-kidney-counts | 2026-12-04 08:00 | yes, not local | no next step in the last note; it begins: [dev02/data-t416-kidney-counts] Correction: the glossary rows are T416-5 to T416-8 (T416-1 was already taken by another ... |
| TASK-417 (Epic 10 geometry of the kidney finding outlines against the kidney outlines: share inside, area ratio, stone size, nephritis against hydronephrosis; dataset record (DEC-170)) | @data | claude/dev02/data-t417-outline-geometry | 2026-12-04 07:50 | yes, not local | no next step in the last note; it begins: [dev02/data-t417-outline-geometry] Steps 2 and 3: done. Record committed on research_notes main (abfd1e0, not pushed: th... |
| TASK-418 (Epic 10 inventory of the downloaded public kidney stone set: images per class, image size, copies inside the set, what its own description states (DEC-170)) | @data | claude/dev02/data-t418-public-kidney-inventory | 2026-12-04 07:45 | yes, not local | no next step in the last note; it begins: [dev02/data-t418-public-kidney-inventory] Review fixes done. Correction to the earlier note: the 2 link-check errors com... |
| TASK-422 (Decide: epic 10 questions for the labelers of the five kidney finding projects - what nephritis meant, how hydronephrosis, stone, cyst and carcinoma were judged, what an absent answer means (DEC-170)) | - | none found | - | - | - |

*Table: work in progress on epic 10, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. Decided on 2026-12-04: the user accepted DEC-170 (the epic 10 mission); admitted scraped Roboflow Universe kidney datasources for training, never for testing (rule 4 of DEC-170); and will decide on new labels by the user's labelers after the labelers have answered the questions of item 4.
2. Agent work done. Waiting for the user's review: [TASK-416](../../backlog/tasks/task-416%20-%20Epic-10-kidney-count-on-261023-index-v2-five-findings-and-finding-free-kidneys-per-policy-and-datasource-group-pairs-of-findings-whole-group-folds-dataset-record-DEC-170.md) (kidney count record), [TASK-417](../../backlog/tasks/task-417%20-%20Epic-10-geometry-of-the-kidney-finding-outlines-against-the-kidney-outlines-share-inside-area-ratio-stone-size-nephritis-against-hydronephrosis-dataset-record-DEC-170.md) (outline geometry record) and [TASK-418](../../backlog/tasks/task-418%20-%20Epic-10-inventory-of-the-downloaded-public-kidney-stone-set-images-per-class-image-size-copies-inside-the-set-what-its-own-description-states-DEC-170.md) (public kidney stone set inventory). Done: [TASK-419](../../backlog/tasks/task-419%20-%20Epic-10-download-the-public-set-URI-CAD-kidney-findings-Madrid-to-the-common-box-public-folder-as-the-sealed-external-test-set-with-its-dataset-record-DEC-170-rule-6.md) (the URI-CAD download), [TASK-433](../../backlog/tasks/task-433%20-%20Epic-10-download-the-Dhaka-abdominal-organ-set-to-the-common-box-public-folder-and-count-its-kidney-images-from-its-own-label-files-with-its-dataset-record-DEC-174.md) (the Dhaka abdominal organ set download) and [TASK-434](../../backlog/tasks/task-434%20-%20Epic-10-download-Open-Kidney-kidney-compartment-outlines-Vancouver-after-the-users-registration-to-the-common-box-public-folder-under-its-strictest-licence-reading-with-its-dataset-record-DEC-174.md) (the Open Kidney download, 2026-12-10).
3. Next agent work: [TASK-420](../../backlog/tasks/task-420%20-%20Epic-10-fingerprint-match-kidney-images-of-261023-against-the-public-kidney-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-DEC-170-rule-5.md) (fingerprint match over all four public kidney sets: it writes one new match table in `derived/` of `261023_plain` and changes no existing table; the user's ok for that table came on 2026-12-04). It waits for the user's review of [TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) (epic 6 fingerprint match, whose code and fingerprint table it reuses) and of TASK-418 (stone set inventory).
4. Answered on 2026-12-09 and 2026-12-10 ([DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md), a labeler's answers on the kidney finding labels): the questions for the labelers of the five kidney finding projects ([TASK-422](../../backlog/tasks/task-422%20-%20Decide-epic-10-questions-for-the-labelers-of-the-five-kidney-finding-projects-what-nephritis-meant-how-hydronephrosis-stone-cyst-and-carcinoma-were-judged-what-an-absent-answer-means-DEC-170.md), in Review). The answers on absent, contested and skipped crops are decided ([DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md), absent and contested answers and the relabeling list). Four follow-up questions for the labeler are listed in DIS-108 (its section Open questions); the user has not said whether to ask them.
5. Decided on 2026-12-04 (DEC-174, the two further public kidney sets) and done: the Dhaka abdominal organ set and Open Kidney are downloaded and join the fingerprint match of TASK-420. Open Kidney is a sealed test set (DEC-194).
6. Then the seven topic sessions, in this order: reference standard and ambiguity ([TASK-429](../../backlog/tasks/task-429%20-%20Decide-epic-10-reference-standard-and-reader-ambiguity-what-nephritis-is-the-label-layers-ordered-severity-pairs-B-mode-cannot-separate-contested-crops-DEC-170.md); next, it needs no further data task), task definition, dataset preparation, benchmark, metrics, model, optimisation.

## Open issues

- What `nephritis` meant is answered by one labeler (an appearance of the whole kidney, not a disease; [DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md), a labeler's answers on the kidney finding labels); it is a trained output with a score per image, no bar and no outline, reported as a diffuse parenchymal change and also scored apart from hydronephrosis and renal mass (DEC-195, reported meaning of the five labels and use of `nephritis`). Whether other labelers worked on the kidney labeling projects is not known.
- Decided on 2026-12-10 ([DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md), Open Kidney is a sealed test set): Open Kidney is a sealed kidney outline test set and is not used for training, so stage 2 has no kidney compartment output until training outlines come from another source. Its binding licence reading keeps every run with it on machine01.
- Decided on 2026-12-10 ([DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md), a skipped task leaves out that finding only): a kidney crop with a skipped finding task stays in epic 10 with that finding unknown, so the 53 cyst positives that rule 3 of DEC-192 had left out are kept. The training and scoring code must handle a crop that is unknown for one finding. Why the `nephritis` task was skipped more often on crops with a cyst is not known (DIS-108, its section on rule 3).
- Half of the stone crops lie in one datasource group; whether it is a copy of a public set is not known until the fingerprint match.
- No grade, no patient key, no side, view or age in 261023; no public set with a hydronephrosis grade or a reference outside the image was found.
- The public sets found add no trainable disease type, so more diagnosis types need new labels on 261023 crops or scraped datasources (DEC-170 rule 10).
- URI-CAD is CC BY-NC, and commercial use of the public sets is open (point 4 of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission), so a model trained or tested on them is a research model for now.
- Board task [TASK-056](../../backlog/tasks/task-056%20-%20Disease-tasks-for-crops-whose-organ-is-not-outlined-kidney-disease-projects.md) (disease tasks for crops whose organ is not outlined; Triage) assumed the kidney finding crops have no kidney outline; an outline from another labeling project exists on 99.6% of them (DIS-097 fact F2). It is labelled `epic10` and waits for triage.
- The priority of epic 10 against the other training epics was not given.

## Scope map

Read in this order.

1. Mission: [DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (accepted 2026-12-04); discussion [DIS-097](../discussions/DIS-097-epic10-kidney-ultrasound-diagnosis-mission-data-reference-standard-benchmark-topics.md); the labeler's answers on the five labels: [DIS-108](../discussions/DIS-108-epic10-labeler-answers-five-kidney-finding-labels.md).
2. Accepted decisions of the epic: [DEC-174](../decisions/DEC-174-epic10-dhaka-download-open-kidney-registration.md) (download the Dhaka abdominal organ set, use Open Kidney after a registration); [DEC-192](../decisions/DEC-192-epic10-absent-and-contested-answers-relabeling-list.md) (only clicked absent answers count as no, contested and skipped kidney crops are left out and listed for relabeling); [DEC-194](../decisions/DEC-194-epic10-open-kidney-sealed-test-set-not-training.md) (Open Kidney is a sealed kidney outline test set, not training data); [DEC-195](../decisions/DEC-195-epic10-reported-meaning-of-kidney-labels-use-of-nephritis.md) (reported meaning of the five labels, use of `nephritis`); [DEC-196](../decisions/DEC-196-epic10-skipped-finding-task-leaves-out-that-finding-only.md) (a skipped kidney finding task leaves out that finding only). Page layout: [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md).
3. Literature: [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md) (findings, gradings, reader agreement, human performance, the four kinds of "between" for the kidney); [public sets, benchmark and products study](../literature/epic10-kidney-ultrasound-public-sets-benchmark-products-study.md) (public sets, data problems, benchmarks, open-weight models, cleared products, product ranking).
4. Dataset records: [sample-label presence](../datasets/261023/sample_label_presence.md), [sample-label index v2](../datasets/261023/sample_label_index_v2.md); [kidney counts](../datasets/261023/kidney_e10_counts.md), [kidney outline geometry](../datasets/261023/kidney_e10_outline_geometry.md); public set records `docs/datasets/public/kidney-stone-no-stone.md`, `docs/datasets/public/uri-cad-kidney.md`, `docs/datasets/public/dhaka-abdominal-organs.md` and `docs/datasets/public/open-kidney.md`.
5. Terms: `docs/glossary/epic10-kidney-ultrasound-diagnosis.md`.
6. Code and configs: none yet; epic 7's and epic 9's are the starting point (their pages, Scope map).
