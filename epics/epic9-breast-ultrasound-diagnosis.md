# Epic 9: breast ultrasound diagnosis

| Header | |
|---|---|
| State | planned; mission accepted 2026-12-03; task definition accepted 2026-12-04; the labeler is not asked (the user's decision); four data tasks merged and in Review, the fingerprint match is merged (2026-12-04); proposals for dataset preparation and for the benchmark wait for the user; the reference standard and reader ambiguity topic decided 2026-12-04; four topics open |
| Last updated | 2026-12-04, consult session: the user accepted [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation and splitting) and [DEC-176](../decisions/DEC-176-epic9-benchmark.md) (epic 9 benchmark) with every recommendation of DIS-101; follow-on tasks [TASK-435](../../backlog/tasks/task-435%20-%20Epic-9-sample-table-one-row-per-breast-sample-of-261023-and-per-admitted-public-image-with-datasource-group-source-class-reference-type-label-state-left-out-reason-duplicate-group-and-marks-dataset-record-DEC-175-rule-12.md) to [TASK-440](../../backlog/tasks/task-440%20-%20Epic-9-fold-1-file-run-the-fold-maker-on-the-epic-9-sample-table-with-BUS-BRA-as-the-test-split-and-BUSI_WHU-as-the-validation-split-counts-per-role-class-and-datasource-group-DEC-175-rules-9-10-13.md) created; before that, a research assistant session (`/assist`, theory mode) wrote the proposals, [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (epic 9 proposals: dataset preparation and splitting, benchmark) with [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) and [DEC-176](../decisions/DEC-176-epic9-benchmark.md) (then proposed); before that: [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard and reader ambiguity) accepted by the user, from [DIS-099](../discussions/DIS-099-epic9-reference-standard-reader-ambiguity-proposals.md) (its proposals), with the follow-on data task [TASK-432](../../backlog/tasks/task-432%20-%20Epic-9-outline-agreement-the-labelers-tumor-outline-of-261023-against-the-masks-of-the-public-set-BUSI-on-the-copied-images-overlap-per-image-by-class-and-lesion-size-dataset-record-DEC-173-rule-1.md) (the labeler's outline against the masks of the public set BUSI on the copied images); earlier on that day: [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) accepted; [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (no questions to the labeler, disagreements unknown, answers to the seven research questions) accepted on 2026-12-03; both from [DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md) (epic 9 proposals); follow-on tasks for the task kind and for the lesion type count created |
| Mission DEC | [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (mission of epic 9), **accepted** 2026-12-03 |
| Terms file | `docs/glossary/epic9-breast-ultrasound-diagnosis.md` (two terms: source class, human reader) |
| Board label | `epic9`; topic labels `topic-task`, `topic-data`, `topic-metrics`, `topic-model`, `topic-optim`, `topic-bench` ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic) and the new `topic-ambig` (reference standard and reader ambiguity, DEC-168 rule 8) |

## Goal and bar

Everything in this section is from [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission), accepted 2026-12-03; its bar is provisional.

A 2D B-mode model that, for a breast ultrasound image, outlines the lesion and gives one malignancy score (benign against malignant), as an aid to the human reader (the physician who interprets the examination). Two claims: the score separates biopsy-referenced benign from malignant lesions on whole datasource groups not seen in training, and the outline agrees with the human-drawn outlines on whole datasource groups not seen in training. Not "diagnoses breast cancer" (DEC-168 rule 1).

| Label layer | What it is | Where it exists |
|---|---|---|
| Labels of dataset version 261023 | this project's labelers' reading: tumor outline (2,512 samples), abscess outline (140), "no breast disease" (283) | 2,958 breast samples, one labeling project, 8 datasource groups |
| Source class | benign, malignant or normal, as the datasource of an image states it; reference standard recorded per datasource | 1,449 samples of 261023 (5 of 8 datasource groups); every public set |
| BI-RADS category | a human reader's graded judgement (Breast Imaging Reporting and Data System) | BUS-BRA, BUS-CoT, BrEaST |

Table: the three label layers of epic 9, kept apart (DEC-168 rule 2). Counts: strict_v1 presence policy on sample-label index v2 ([DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md), epic 9 mission discussion, facts F1 and F2).

Training data: the breast samples of 261023 and public breast sets admitted one by one, a departure from "training uses 261023 only" of epics 5 to 7, for this epic only (DEC-168 rule 3). Before any split, run or benchmark, public images are matched to 261023 and to each other by fingerprint (rule 4). The test unit is the datasource group, patients stay together, and one biopsy-referenced public set is sealed (rules 5 and 6).

Provisional bar (accepted as provisional; the metrics topic sets the final bar): on each held-out datasource group and on the sealed external test set, an AUC (area under the receiver operating characteristic curve) of the malignancy score of at least 0.85 with a 95% interval, and specificity reported at the threshold that gives 0.95 sensitivity on validation. Abscess and "lesion present against normal" are reported with no bar (DEC-168 rule 7).

## Serves and uses

- **Uses [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): the five downloaded breast sets (BUS-BRA, BUSI Kaggle copy, BUSI_WHU, BUS-CoT, the breast part of the Chinese report set; [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), disease-label sets in the common box public folder). A further download (BrEaST is proposed as the sealed set) follows epic 4's rules and the user's ok.
- **Uses [epic 8](epic8-data-catalog.md)** (data catalog): match relations and joined datasource groups ([DEC-159](../decisions/DEC-159-epic8-catalog-protocol.md), catalog protocol); epic 9's match table is fed into the catalog.
- **Uses [epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases) and **[epic 7](epic7-gallbladder-diseases.md)** (gallbladder diseases): their methods and code for an outline with an image score. Epic 9 does not depend on their verdicts.
- **[Epic 2](epic2-roboflow-universe-scraping.md)** (Roboflow Universe scraping) has breast queries in its query list and has run none of them; its index holds 6 breast datasources found by other queries (10,417 stated images, no outlines, 3 with benign and malignant classes; fact F3 of DIS-096, the epic 9 mission discussion). Scraped data is not part of the proposed mission; a later DEC may add it (DEC-168 rule 3).

## Topics

Seven topics (DEC-168 rule 8), each settled in its own session after the three data tasks. Questions, the answers of other epics and a starting recommendation per topic are in Table 4 of [DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md) (epic 9 mission discussion).

| Topic | State | Records |
|---|---|---|
| Model task definition and disease scope | decided 2026-12-04; follow-on tasks on the board | [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (task definition, accepted), [DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md) (epic 9 proposals), [TASK-404](../../backlog/tasks/task-404%20-%20Decide-epic-9-model-task-definition-and-disease-scope-outline-and-malignancy-score-in-one-model-or-two-stages-abscess-and-normal-as-side-classes-lesion-types-beyond-benign-and-malignant-DEC-168.md) (decide task definition and disease scope) |
| Dataset preparation and splitting | decided 2026-12-04; follow-on tasks on the board | [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (dataset preparation and splitting, accepted), [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (its proposals), [TASK-400](../../backlog/tasks/task-400%20-%20Epic-9-breast-count-on-261023-index-v2-tumor-abscess-and-no-disease-per-policy-datasource-group-and-image-size-the-source-class-read-from-the-path-against-the-labelers-answers-dataset-record-DEC-168.md) (breast count record), [TASK-401](../../backlog/tasks/task-401%20-%20Epic-9-inventory-of-the-downloaded-public-breast-sets-images-patients-classes-BI-RADS-masks-and-reference-standard-from-each-sets-own-metadata-files-BUS-BRA-id-per-patient-or-per-image-BUS-CoT-categories-after-unpacking-DEC-168.md) (public breast sets inventory), [TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md) (fingerprint match), [TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md) (decide preparation and splitting) |
| Metrics | open | [TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md) (decide metrics) |
| Training model choice | open | [TASK-407](../../backlog/tasks/task-407%20-%20Decide-epic-9-training-model-choice-backbone-and-decoder-a-classification-head-on-the-lesion-start-from-the-pretrained-backbone-or-an-ultrasound-model-that-has-seen-the-public-sets-DEC-168.md) (decide model) |
| Optimisation | open | [TASK-408](../../backlog/tasks/task-408%20-%20Decide-epic-9-optimisation-balancing-across-sources-of-different-size-loss-weights-of-outline-and-malignancy-augmentation-for-small-images-run-length-machine-seeds-number-of-leave-one-source-out-runs-DEC-168.md) (decide optimisation) |
| Benchmark | decided 2026-12-04; its follow-on tasks come after the first held-out result | [DEC-176](../decisions/DEC-176-epic9-benchmark.md) (benchmark, accepted), [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (its proposals), [TASK-409](../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md) (decide benchmark) |
| Reference standard and reader ambiguity | decided 2026-12-04; one follow-on data task after the fingerprint match; the labeler is not asked (the user's decision) | [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (reference standard and reader ambiguity, accepted), [DIS-099](../discussions/DIS-099-epic9-reference-standard-reader-ambiguity-proposals.md) (its proposals), [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (no questions to the labeler, disagreements unknown), [DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md) (epic 9 proposals, Proposal 1), [TASK-403](../../backlog/tasks/task-403%20-%20Decide-epic-9-questions-for-the-labelers-of-the-breast-labeling-project-what-tumor-covered-cysts-whether-the-source-class-was-visible-the-samples-where-source-and-labelers-disagree-DEC-168.md) (questions for the labelers), [TASK-410](../../backlog/tasks/task-410%20-%20Decide-epic-9-reference-standard-and-reader-ambiguity-what-each-label-layer-is-worth-samples-where-source-and-labelers-disagree-BI-RADS-as-an-ordered-side-target-candidate-sets-an-uncertain-band-DEC-168.md) (decide reference standard and ambiguity) |

Table: state of the seven epic 9 topics.

### Model task definition and disease scope

State: decided. [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) is accepted (2026-12-04): one per-pixel softmax with the classes benign lesion, malignant lesion and abscess and allowed-class sets, a malignancy score pooled over the predicted lesion, and a second stage on lesion crops as the named fallback; the samples where the label layers disagree are not trained and not scored ([DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md), epic 9 no questions to the labeler, rule 2). Also: the malignancy score is tested on lesions only (normal images are not its negatives), abscess is its own class with no bar, the scored unit is the image, and no lesion type or BI-RADS output now. Stage 1 is the lesion outline and benign against malignant; lesion types (cyst, fibroadenoma, carcinoma types) and a BI-RADS category output are a later stage, opened after the BUS-CoT categories are counted (DEC-168 rule 9). Background: [clinical study](../literature/epic9-breast-ultrasound-clinical-study.md), section A (diseases and label sets).

<!-- epic-status:topic-task:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-404 (Decide: epic 9 model task definition and disease scope - outline and malignancy score in one model or two stages, abscess and normal as side classes, lesion types beyond benign and malignant (DEC-168)) | Review | the user's review |
| TASK-430 (Epic 9 task kind: softmax over background, benign lesion, malignant lesion and abscess with allowed-class sets; a tumor outline with no source class leaves the class open; synthetic tests (DEC-171)) | Review | the user's review |
| TASK-431 (Epic 9 count per datasource inside the public set BUS-CoT: usable images with mask and class after dropping the copies, lesion types against the 100-lesion gate (DEC-172 rule 4, DEC-171 rule 8)) | Review | the user's review |

*Table: the 3 board tasks with labels epic9 and topic-task, 3 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-task:end -->

### Dataset preparation and splitting

State: decided 2026-12-04, [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (epic 9 dataset preparation and splitting, accepted) from [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (epic 9 proposals: dataset preparation and splitting, benchmark). Decided: train on 261023, BUS-BRA, BUSI_WHU and the TFUSL and TUHD datasources inside BUS-CoT (2,397 and 677 usable images; the two small clinical datasources inside BUS-CoT give none); web and paper figures later as one paired run; near matches join a datasource group; leave one datasource group out with BUS-BRA as fold 1, at least 50 benign and 50 malignant images for a test split; validation on the whole of BUSI_WHU; one new sample table. Follow-on tasks: TASK-435 (sample table), [TASK-436](../../backlog/tasks/task-436%20-%20Epic-9-fold-maker-leave-one-datasource-group-out-validation-on-a-whole-named-datasource-group-duplicate-groups-kept-whole-a-minimum-per-class-for-a-test-split-synthetic-tests-DEC-175-rules-8-to-11-13.md) (fold maker), [TASK-437](../../backlog/tasks/task-437%20-%20Epic-9-segmentation-path-reads-public-images-and-masks-from-the-public-root-next-to-project-images-by-the-sample-tables-read-from-column-synthetic-tests-DEC-175-rule-14.md) (segmentation path reads public images and masks), [TASK-438](../../backlog/tasks/task-438%20-%20Epic-9-unpack-the-stage-1-members-of-the-public-set-BUS-CoT-in-the-common-box-public-folder-keeping-10-GB-free-update-its-public-set-record-DEC-175-rule-14.md) (unpack BUS-CoT), [TASK-439](../../backlog/tasks/task-439%20-%20Epic-9-reference-standard-of-UDIAT-and-of-the-TFUSL-and-TUHD-datasources-inside-BUS-CoT-from-their-papers-with-DOI-and-quoted-sentence-record-DIS-101-open-question-3-DEC-173-rule-4.md) (reference standards of UDIAT, TFUSL and TUHD), TASK-440 (fold 1 file). Proposal text kept below for reference. The fingerprint match is merged: two datasource groups of 261023 are exact copies of the public set BUSI (779 samples), one of the UDIAT datasource inside the public set BUS-CoT (159), one is near to the TUHD datasource inside BUS-CoT; BUS-BRA, BUSI_WHU and BrEaST match no sample. Proposed: BUS-BRA, BUSI_WHU and the clinical datasources inside BUS-CoT are admitted for training, the web and paper-figure datasources not in the first runs; leave one datasource group out with BUS-BRA as the first fold; validation on one whole datasource group (BUSI_WHU); one new sample table. Earlier notes: First the count record of 261023 (TASK-400), the inventory of the downloaded public breast sets (TASK-401) and the fingerprint match (TASK-402). Known so far: one breast group of 261023 is a copy of BUSI by a clear naming sign; BUSI as published has 19% copied images and no patient id; whether the BUS-BRA id is per patient is open (DIS-096, the epic 9 mission discussion, facts F2 and F3). Background: [public sets and benchmark study](../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md), sections A and B.

<!-- epic-status:topic-data:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-400 (Epic 9 breast count on 261023 index v2: tumor, abscess and no-disease per policy, datasource group and image size, the source class read from the path against the labelers' answers; dataset record (DEC-168)) | Review | the user's review |
| TASK-401 (Epic 9 inventory of the downloaded public breast sets: images, patients, classes, BI-RADS, masks and reference standard from each set's own metadata files; BUS-BRA id per patient or per image; BUS-CoT categories after unpacking (DEC-168)) | Review | the user's review |
| TASK-405 (Decide: epic 9 dataset preparation and splitting - public sets admitted for training, the source class of 261023 as a table, joined sources, leave-one-source-out and patient grouping, duplicates, where the mixed pool is stored (DEC-168)) | Review | the user's review |
| TASK-431 (Epic 9 count per datasource inside the public set BUS-CoT: usable images with mask and class after dropping the copies, lesion types against the 100-lesion gate (DEC-172 rule 4, DEC-171 rule 8)) | Review | the user's review |
| TASK-437 (Epic 9 segmentation path reads public images and masks from the public root next to project images, by the sample table's read-from column; synthetic tests (DEC-175 rule 14)) | Review | the user's review |
| TASK-438 (Epic 9: unpack the stage 1 members of the public set BUS-CoT in the common box public folder, keeping 10 GB free; update its public set record (DEC-175 rule 14)) | Review | the user's review |
| TASK-439 (Epic 9: reference standard of UDIAT and of the TFUSL and TUHD datasources inside BUS-CoT, from their papers, with DOI and quoted sentence; record (DIS-101 open question 3, DEC-173 rule 4)) | Review | the user's review |
| TASK-456 (Epic 9 training sample file: fold table command and the join of sample table and fold table for the segmentation reader (found in TASK-440)) | Triage | triage; no touches: line |
| TASK-402 (Epic 9 fingerprint match: breast images of 261023 against the downloaded public breast sets and the public sets among themselves, exact and near; match table in derived/ for the epic 8 catalog; origin of each breast group as counts (DEC-168 rule 4)) | Done | - |
| TASK-432 (Epic 9 outline agreement: the labeler's tumor outline of 261023 against the masks of the public set BUSI on the copied images, overlap per image by class and lesion size; dataset record (DEC-173 rule 1)) | Done | - |
| TASK-435 (Epic 9 sample table: one row per breast sample of 261023 and per admitted public image, with datasource group, source class, reference type, label state, left-out reason, duplicate group and marks; dataset record (DEC-175 rule 12)) | Done | - |
| TASK-436 (Epic 9 fold maker: leave one datasource group out, validation on a whole named datasource group, duplicate groups kept whole, a minimum per class for a test split; synthetic tests (DEC-175 rules 8 to 11, 13)) | Done | - |
| TASK-440 (Epic 9 fold 1 file: run the fold maker on the epic 9 sample table with BUS-BRA as the test split and BUSI_WHU as the validation split; counts per role, class and datasource group (DEC-175 rules 9, 10, 13)) | Done | - |

*Table: the 13 board tasks with labels epic9 and topic-data, 8 open and 5 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-data:end -->

### Metrics

State: open. Proposal: AUC per held-out source with a 95% interval, and specificity at 0.95 sensitivity; the bar from reader numbers (15 readers reached an AUC of 0.83 alone on 900 lesions, Mango 2020, DOI 10.2214/ajr.19.21872), not from epic 3.

<!-- epic-status:topic-metrics:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-406 (Decide: epic 9 metrics - malignancy score and final bar, the high-sensitivity operating point, intervals over patients and sources, outline score, results per reference type (DEC-168)) | Parked | a decision to unpark it; dependency TASK-404 is Review; dependency TASK-405 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374 |

*Table: the 1 board tasks with labels epic9 and topic-metrics, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-metrics:end -->

### Training model choice

State: open. The open ultrasound models were all pre-trained on BUSI, most also on BUS-BRA or UDIAT, so none is a clean start (public sets and benchmark study, section D).

<!-- epic-status:topic-model:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-407 (Decide: epic 9 training model choice - backbone and decoder, a classification head on the lesion, start from the pretrained backbone or an ultrasound model that has seen the public sets (DEC-168)) | Parked | a decision to unpark it; dependency TASK-404 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374 |

*Table: the 1 board tasks with labels epic9 and topic-model, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-model:end -->

### Optimisation

State: open. The four epic 3 runs missed their specificity bar where lesions lie in few datasource groups ([DIS-094](../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md), what the four epic 3 runs show); breast has 8 groups in 261023.

<!-- epic-status:topic-optim:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-408 (Decide: epic 9 optimisation - balancing across sources of different size, loss weights of outline and malignancy, augmentation for small images, run length, machine, seeds, number of leave-one-source-out runs (DEC-168)) | Parked | a decision to unpark it; dependency TASK-407 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374 |

*Table: the 1 board tasks with labels epic9 and topic-optim, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-optim:end -->

### Benchmark

State: decided 2026-12-04, [DEC-176](../decisions/DEC-176-epic9-benchmark.md) (epic 9 benchmark, accepted) from [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md) (epic 9 proposals: dataset preparation and splitting, benchmark). Decided, as proposed: BrEaST is the sealed external test set (the match clears it); stage 1 compares held-out results with published cross-set numbers and the human-reader line; an open-weight outline comparator and the report on the copies inside BUSI come after the first held-out result. Earlier notes: Three comparisons as an independent report (DEC-168 rule 10): published results under matching, duplicate-free splits; open-weight models on machine01; a reader line, the BI-RADS category of a set's own reader scored against the same biopsy results. No active public leaderboard was found; one 2026 benchmark reports a mean AUC of 0.801 inside a set against 0.719 across sets (DOI 10.3390/diagnostics16101537).

<!-- epic-status:topic-bench:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-409 (Decide: epic 9 benchmark - the sealed external set and its download, published results under matching splits, open-weight models on machine01, the reader line from BI-RADS against biopsy, the BUSI leak report (DEC-168)) | Review | the user's review |
| TASK-412 (Epic 9 human-reader line on BUS-BRA: the BI-RADS category of the set's own human reader against the biopsy result (AUC, sensitivity and specificity per category threshold, 95% intervals); dataset record (DEC-168 rule 10)) | Review | the user's review |

*Table: the 2 board tasks with labels epic9 and topic-bench, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-bench:end -->

### Reference standard and reader ambiguity

State: decided by the user on 2026-12-04: [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference standard and reader ambiguity, accepted), from [DIS-099](../discussions/DIS-099-epic9-reference-standard-reader-ambiguity-proposals.md) (its proposals). Decided: the source class is the only reference of the malignancy score, and a BI-RADS category is a human reader's opinion, never a reference (rules 1 to 3); every result line carries a reference type tag (biopsy; biopsy or follow-up; pathology field of the public set; not stated) and the bar stays on every held-out datasource group (rules 4 and 5); the 28 skipped tasks are unknown as the disagreements, so 172 samples of 261023 are left out (rule 6); no BI-RADS target, no further candidate set and no "uncertain" output in stage 1, the reports read the score in three zones and cut results by the human reader's category (rules 7 to 9); one check line in every report scores the left-out samples that have a source class, outside the main score (rule 10). Follow-on data task, after the fingerprint match: TASK-432 (epic 9 outline agreement), the labeler's tumor outline against the masks of the public set BUSI on the copied images. Background: The source class and the labelers of 261023 disagree on 142 samples (Table 2 of DIS-096, the epic 9 mission discussion). Readers agree only moderately on the BI-RADS category (kappa 0.28 to 0.61 in four studies), and the split of category 4 into 4A to 4C is not reproducible ([clinical study](../literature/epic9-breast-ultrasound-clinical-study.md), section C). Decided by the user on 2026-12-03 ([DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md), epic 9 no questions to the labeler, rules 1 to 3): the labeler is not asked and the disagreeing samples are not read again; the 142 disagreements and the 2 samples with a tumor outline and "no breast disease" are unknown for both outputs (not trained, not scored, counted apart); the 28 skipped tasks stay with this topic. The breast labels come from one labeler whose main field is abdominal ultrasound, with long experience, so what "tumor" and "no breast disease" meant stays unknown, every outline result on 261023 states that limit, and reader repeatability cannot be measured on 261023. Found on 2026-12-03: a cyst label was not offered in the breast labeling project; the sample box is the whole image for every breast sample; 89 of the 134 samples that the source class calls benign or malignant and the labelers answered "no breast disease" lie in the datasource group that copies BUSI; the tables hold no labeler and no date.

<!-- epic-status:topic-ambig:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-403 (Decide: epic 9 questions for the labelers of the breast labeling project - what tumor covered, cysts, whether the source class was visible, the samples where source and labelers disagree (DEC-168)) | Review | the user's review |
| TASK-410 (Decide: epic 9 reference standard and reader ambiguity - what each label layer is worth, samples where source and labelers disagree, BI-RADS as an ordered side target, candidate sets, an uncertain band (DEC-168)) | Review | the user's review |
| TASK-432 (Epic 9 outline agreement: the labeler's tumor outline of 261023 against the masks of the public set BUSI on the copied images, overlap per image by class and lesion size; dataset record (DEC-173 rule 1)) | Done | - |

*Table: the 3 board tasks with labels epic9 and topic-ambig, 2 open and 1 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-ambig:end -->

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-414 (Epic 9: add BrEaST (public breast set, sealed external test set) to the catalog's list of public sources, after TASK-392 (epic 4 hepatitis public sets)) | Triage | triage; no touches: line |
| TASK-413 (Epic 9: download the public set BrEaST (breast lesions, The Cancer Imaging Archive) to the common box public folder as the sealed external test set, with its dataset record (DEC-168 rule 5, DEC-141, DEC-142)) | Done | - |

*Table: the 2 board tasks with the label epic9 and no topic label of a topic block on this page, 1 open and 1 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-400 (Epic 9 breast count on 261023 index v2: tumor, abscess and no-disease per policy, datasource group and image size, the source class read from the path against the labelers' answers; dataset record (DEC-168)) | @data | claude/dev02/data-t400-breast-counts | 2026-12-04 01:54 | yes, not local | no next step in the last note; it begins: [dev02/data-t400-breast-counts] Review fixes done: record (no file names, DIS-096 and DEC-168 reminders, table 3 caption... |
| TASK-401 (Epic 9 inventory of the downloaded public breast sets: images, patients, classes, BI-RADS, masks and reference standard from each set's own metadata files; BUS-BRA id per patient or per image; BUS-CoT categories after unpacking (DEC-168)) | @data | claude/dev02/data-t401-breast-inventory | 2026-12-04 01:53 | yes, not local | no next step in the last note; it begins: [dev02/data-t401-breast-inventory] Step 4: done. scripts/check.sh passed on commit 876ca75. Next step: review. |
| TASK-403 (Decide: epic 9 questions for the labelers of the breast labeling project - what tumor covered, cysts, whether the source class was visible, the samples where source and labelers disagree (DEC-168)) | - | none found | - | - | - |
| TASK-404 (Decide: epic 9 model task definition and disease scope - outline and malignancy score in one model or two stages, abscess and normal as side classes, lesion types beyond benign and malignant (DEC-168)) | - | none found | - | - | - |
| TASK-405 (Decide: epic 9 dataset preparation and splitting - public sets admitted for training, the source class of 261023 as a table, joined sources, leave-one-source-out and patient grouping, duplicates, where the mixed pool is stored (DEC-168)) | - | none found | - | - | - |
| TASK-409 (Decide: epic 9 benchmark - the sealed external set and its download, published results under matching splits, open-weight models on machine01, the reader line from BI-RADS against biopsy, the BUSI leak report (DEC-168)) | - | none found | - | - | - |
| TASK-410 (Decide: epic 9 reference standard and reader ambiguity - what each label layer is worth, samples where source and labelers disagree, BI-RADS as an ordered side target, candidate sets, an uncertain band (DEC-168)) | - | none found | - | - | - |
| TASK-412 (Epic 9 human-reader line on BUS-BRA: the BI-RADS category of the set's own human reader against the biopsy result (AUC, sensitivity and specificity per category threshold, 95% intervals); dataset record (DEC-168 rule 10)) | @data | claude/dev02/data-t412-busbra-reader-line | 2026-12-04 02:20 | yes, not local | no next step in the last note; it begins: [dev02/data-t412-busbra-reader-line] Step 2: done. Review fixes: wording, <5 masking, notebook bootstrap vectorised (9 s... |
| TASK-430 (Epic 9 task kind: softmax over background, benign lesion, malignant lesion and abscess with allowed-class sets; a tumor outline with no source class leaves the class open; synthetic tests (DEC-171)) | - | claude/dev02/method-t430-seg-breast | 2026-12-04 08:09 | yes, not local | no next step in the last note; it begins: [dev02/method-t430-seg-breast] Step 3: done. scripts/check.sh passed in full mode on d4c3e63 (3067 passed, 3 skipped). A... |
| TASK-431 (Epic 9 count per datasource inside the public set BUS-CoT: usable images with mask and class after dropping the copies, lesion types against the 100-lesion gate (DEC-172 rule 4, DEC-171 rule 8)) | - | claude/dev02/data-t431-buscot-counts | 2026-12-04 08:03 | yes, not local | no next step in the last note; it begins: [dev02/data-t431-buscot-counts] Step 1: done. Record research_notes/datasets/public/breast_e9_buscot_datasources.md (res... |
| TASK-437 (Epic 9 segmentation path reads public images and masks from the public root next to project images, by the sample table's read-from column; synthetic tests (DEC-175 rule 14)) | - | claude/dev02/method-t437-public-masks | 2026-12-04 09:07 | yes, not local | no next step in the last note; it begins: [dev02/method-t437-public-masks] Step 4: done. Committed and pushed; scripts/check.sh full mode passed (3,096 passed, 3 ... |
| TASK-438 (Epic 9: unpack the stage 1 members of the public set BUS-CoT in the common box public folder, keeping 10 GB free; update its public set record (DEC-175 rule 14)) | @infra | claude/dev02/infra-t438-buscot-unpack | 2026-12-04 09:05 | yes, not local | no next step in the last note; it begins: [dev02/infra-t438-buscot-unpack] Whole archive unpacked (space allowed): 47,273 files, 7.17 GB; count and sizes equal th... |
| TASK-439 (Epic 9: reference standard of UDIAT and of the TFUSL and TUHD datasources inside BUS-CoT, from their papers, with DOI and quoted sentence; record (DIS-101 open question 3, DEC-173 rule 4)) | @data | claude/dev02/data-t439-reference-standards | 2026-12-04 09:10 | yes, not local | no next step in the last note; it begins: [dev02/data-t439-reference-standards] Step 1: done. Record research_notes/datasets/public/breast_e9_reference_standards.... |

*Table: work in progress on epic 9, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. Both proposals of [DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md) (epic 9 proposals) are answered: [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (epic 9 task definition) is accepted, and the labeler is not asked ([DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md), epic 9 no questions to the labeler). Ready for an agent: the method task for the epic 9 task kind (the softmax target, including a tumor outline with no source class) and the data task that counts usable images and lesion types per datasource inside the public set BUS-CoT.
2. Merged and in Review (only the user moves them to Done): TASK-400 (breast count record), TASK-401 (public breast sets inventory), [TASK-412](../../backlog/tasks/task-412%20-%20Epic-9-human-reader-line-on-BUS-BRA-the-BI-RADS-category-of-the-sets-own-human-reader-against-the-biopsy-result-AUC-sensitivity-and-specificity-per-category-threshold-95-intervals-dataset-record-DEC-168-rule-10.md) (human-reader line on BUS-BRA: AUC 0.889, 95% CI 0.871 to 0.907), [TASK-413](../../backlog/tasks/task-413%20-%20Epic-9-download-the-public-set-BrEaST-breast-lesions-The-Cancer-Imaging-Archive-to-the-common-box-public-folder-as-the-sealed-external-test-set-with-its-dataset-record-DEC-168-rule-5-DEC-141-DEC-142.md) (BrEaST download, the sealed external test set).
3. [TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md) (fingerprint match) is merged (2026-12-04) and in Review. Rule 4 of DEC-168 (the epic 9 mission: match before anything else) is met.
4. The topic sessions, in this order: reference standard and ambiguity (decided on 2026-12-04, [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md), epic 9 reference standard and reader ambiguity), dataset preparation and benchmark (decided on 2026-12-04, [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) and [DEC-176](../decisions/DEC-176-epic9-benchmark.md), from [DIS-101](../discussions/DIS-101-epic9-dataset-preparation-splitting-benchmark-proposals.md)), then metrics (TASK-406, now unblocked by TASK-405), model, optimisation. Ready for `/lead`: TASK-435 (sample table), TASK-436 (fold maker), TASK-437 (public images in the segmentation path), TASK-438 (unpack BUS-CoT), TASK-439 (reference standards); TASK-440 (fold 1 file) after TASK-435 and TASK-436. The user accepted the recommendations for the seven research questions of the data tasks on 2026-12-03; they are rules 2 and 4 to 10 of [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (epic 9 answers to the seven research questions) and inputs of TASK-405 (dataset preparation), TASK-406 (metrics), TASK-409 (benchmark) and TASK-410 (reference standard and ambiguity).
5. The user's directions of 2026-12-03: the epic goes on to train its own model; the effect of the copied images of BUSI on a random split is a separate, later analysis, noted on TASK-409 (benchmark decision).

## Open issues

- The diagnosis label of the 261023 breast samples is the source's, for 44% of them, and of unknown reference standard per source (DIS-096, the epic 9 mission discussion, fact F2).
- True breast normals are 283 in 261023, 76% in one datasource group; abscess is 140, 77% in one group whose images are all 128 by 128 pixels (fact F1).
- Commercial use of the public sets is open (point 4 of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission), so a model trained on them is a research model for now.
- The breast market is crowded: 7 companies with a US clearance in "breast and thyroid" ([market study, version 2](../literature/market-strategy-ultrasound-ai-study-v2.md) and its notes). What the project adds is not decided.
- The priority of epic 9 against epics 3, 5, 6 and 7 was not given.

## Scope map

Read in this order.

1. Mission: [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (accepted 2026-12-03); discussion [DIS-096](../discussions/DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md).
2. Accepted decisions of the epic: DEC-168 (epic 9 mission), [DEC-175](../decisions/DEC-175-epic9-dataset-preparation-splitting.md) (dataset preparation and splitting), [DEC-176](../decisions/DEC-176-epic9-benchmark.md) (benchmark), [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (reference standard and reader ambiguity), [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md) (no questions to the labeler, disagreements unknown, answers to the seven research questions), [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md) (task definition). Discussion: [DIS-098](../discussions/DIS-098-epic9-labeler-questions-task-definition-research-questions.md) (epic 9 proposals). Page layout: [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md).
3. Literature: [clinical study](../literature/epic9-breast-ultrasound-clinical-study.md) (diseases, BI-RADS, reader agreement, human performance); [public sets and benchmark study](../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md) (public sets, data problems, benchmarks, open models, cleared products).
4. Dataset records: [breast count record](../datasets/261023/breast_e9_counts.md), [public breast sets inventory](../datasets/public/breast_e9_inventory.md), [human-reader line on BUS-BRA](../datasets/public/breast_e9_busbra_reader_line.md), [sample-label presence](../datasets/261023/sample_label_presence.md), [sample-label index v2](../datasets/261023/sample_label_index_v2.md); public set records in `docs/datasets/public/` (bus-bra, busi-breast-kaggle, busi-whu, bus-cot, chinese-us-reports-li2024).
5. Terms: `docs/glossary/epic9-breast-ultrasound-diagnosis.md`.
6. Code and configs: none yet; epic 3's and epic 7's are the starting point (their pages, Scope map point 5).
