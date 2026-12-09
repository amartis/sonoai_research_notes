# Epic 6: hepatic steatosis

| Header | |
|---|---|
| State | active; mission accepted; first count, public match and first Byra plot done (in Review); grading variability proposed (DEC-181, epic 6 grading variability, not accepted), three questions with the user |
| Last updated | 2026-12-09, assist session on grading variability (DIS-103, the epic 6 grading variability discussion; DEC-181 proposed); before that 2026-12-02, consult session on the epic 6 mission, DEC-161 accepted the same day ([DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md)) |
| Mission DEC | [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) (mission of epic 6), accepted 2026-12-02 |
| Terms file | `docs/glossary/epic6-hepatic-steatosis.md` (none yet) |
| Board label | `epic6`; topic labels `topic-task`, `topic-data`, `topic-metrics`, `topic-model`, `topic-optim` ([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic), `topic-bench` (benchmark, as in epic 7) and the new `topic-gradevar` (grading variability, [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 7) |

## Goal and bar

A 2D B-mode model on dataset 261023 that gives one steatosis grade score per image (grades 0 to 3), as a reader's aid. Two claims: it agrees with readers on datasource groups not seen in training, and its score separates the biopsy classes of the Byra set, a public set held out as an external test set ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rules 1 and 4).

Before any benchmark result, the four public fatty liver sets are matched to the 261023 images by fingerprint (`np_md5_c3` exact, dHash near); 261023 samples that match Byra or BEHSOF never enter training or validation. The match table is saved in `derived/` of `261023_plain` and fed into the epic 8 data catalog later ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 6).

The grade is the reader's judgement from the image, not a biopsy. Two gradings of one sample can differ (point B, grading variability); the steatosis grade rules of [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) (first presence policies, section 3: grade gap) hold until the grading variability topic decides otherwise.

No bar yet. The metrics topic sets the 261023 bar, with epic 3's numbers as the starting proposal (sensitivity at least 0.80, specificity at least 0.90, validation minus test at most 0.10; the analyst's, not from literature). The benchmark topic says what is reported on Byra (55 patients, so any bar has a wide interval).

## Serves and uses

- **Uses [epic 1](epic1-upper-abdomen-anatomy.md)** (upper-abdomen anatomy) and **[epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases): their questions and answers are the references of each topic ([DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md) Table 4); their code and methods may be reused. Epic 6 does not depend on their verdicts.
- **Serves [epic 8](epic8-data-catalog.md)** (data catalog): the public match table of [TASK-380](../../backlog/tasks/task-380%20-%20Epic-6-fingerprint-match-of-the-four-epic-4-fatty-liver-public-sets-to-the-261023-images-and-datasources-np_md5_c3-exact-and-dHash-near-match-table-in-derived-for-the-epic-8-catalog-counts-record-DEC-161-rule-6.md) (epic 6 public match) is fed into the catalog by [TASK-382](../../backlog/tasks/task-382%20-%20Epic-8-feed-the-epic-6-public-image-match-table-into-the-data-catalog-as-image-match-relations-and-compare-it-with-the-catalogs-own-exact-and-near-matches-DEC-161-rule-6-DEC-159.md) (epic 8 catalog feed), after the catalog's ingest commands and first fill ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 6).
- **Uses [epic 4](epic4-public-ultrasound-datasets.md)** (public ultrasound datasets): the four fatty liver sets of [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) (fatty liver sets in the common box public folder). Byra and BEHSOF are external test sets; training uses 261023 only ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rules 4 and 5).

## Topics

Seven topics ([DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 7), each settled in its own consult session after a first count of the steatosis grades on index v2. The discussion points of each are in [DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md) Table 4.

| Topic | State | Records |
|---|---|---|
| Model task definition | open | decision task [TASK-383](../../backlog/tasks/task-383%20-%20Decide-epic-6-model-task-definition-ordered-grade-score-four-class-softmax-or-binary-heads-at-grade-1-and-grade-2-image-level-head-or-pixel-target-read-as-an-image-score-side-classes-DEC-161.md) |
| Dataset preparation and splitting | open; first count ([TASK-379](../../backlog/tasks/task-379%20-%20Epic-6-steatosis-grade-count-on-261023-index-v2-grades-0-to-3-per-policy-datasource-group-and-labeling-project-grade-gaps-between-gradings-co-labels-with-other-diffuse-diseases-dataset-record-DEC-161.md)) and public match (TASK-380) to do | decision task [TASK-384](../../backlog/tasks/task-384%20-%20Decide-epic-6-dataset-preparation-and-splitting-label-policy-and-grade-rules-grade-0-as-negative-split-by-whole-datasource-groups-with-grade-2-and-3-in-test-public-matches-kept-out-input-size-and-intensity-normalisation-DEC-161.md) |
| Metrics | open | decision task [TASK-385](../../backlog/tasks/task-385%20-%20Decide-epic-6-metrics-score-and-bar-per-cut-off-grade-agreement-weighted-kappa-model-against-readers-checkpoint-selection-intervals-over-groups-DEC-161.md) |
| Training model choice | open | decision task [TASK-386](../../backlog/tasks/task-386%20-%20Decide-epic-6-training-model-choice-backbone-and-head-start-from-an-epic-3-checkpoint-or-from-the-pretrained-backbone-DEC-161.md) |
| Optimisation | open | decision task [TASK-387](../../backlog/tasks/task-387%20-%20Decide-epic-6-optimisation-balancing-of-rare-grades-loss-augmentation-without-grade-changing-brightness-precision-run-length-machine-seeds-DEC-161.md) |
| Benchmark (point A) | open; the user's first interest; first Byra plot ([TASK-381](../../backlog/tasks/task-381%20-%20Epic-6-first-Byra-plot-fat-value-per-patient-against-the-class-0-1-and-what-the-class-and-the-fat-value-mean-from-the-Byra-paper-DEC-161.md)) to do | decision task [TASK-388](../../backlog/tasks/task-388%20-%20Decide-epic-6-benchmark-Byra-and-BEHSOF-report-form-per-patient-score-cut-off-mapping-to-Byra-classes-the-Kaggle-upload-report-other-solutions-DEC-161.md) |
| Grading variability (point B) | open; proposal [DEC-181](../decisions/DEC-181-epic6-grading-variability-level-shift-reference-grading.md) (epic 6 grading variability, proposed 2026-12-09) waits for the user's three answers; facts in [DIS-103](../discussions/DIS-103-epic6-grading-variability-level-shift.md) (epic 6 grading variability discussion) | decision task [TASK-389](../../backlog/tasks/task-389%20-%20Decide-epic-6-grading-variability-its-name-how-to-measure-it-within-and-between-labeling-projects-agreement-with-Byra-the-training-style-for-gradings-that-differ-DEC-161.md) |

Table: state of the seven epic 6 topics.

### Model task definition

State: open. To decide: ordered grade score, four-class softmax or binary heads at "any steatosis" (grade 1 or more) and "moderate or severe" (grade 2 or more); image-level head or a pixel target read as an image score; side classes (cirrhosis, hepatitis, the steatosis signs). References: [DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md) (epic 1 task), [DEC-110](../decisions/DEC-110-epic3-task-form-allowed-class-sets-stone-takes-the-overlap.md) (epic 3 task form). Records: none yet.

<!-- epic-status:topic-task:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-383 (Decide: epic 6 model task definition - ordered grade score, four-class softmax or binary heads at grade 1 and grade 2, image-level head or pixel target read as an image score, side classes (DEC-161)) | Parked | a decision to unpark it; dependency TASK-379 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic6 and topic-task, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-task:end -->

### Dataset preparation and splitting

State: open; the first count comes first. To decide: label policy and grade rules; grade 0 as the negative; split by whole datasource groups with minimum grade 2 and 3 counts in test; input size, resize mode and intensity normalisation. References: [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) (grade gap), [DEC-103](../decisions/DEC-103-epic3-negatives-and-contested-labels.md) (epic 3 negatives), [DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md) (epic 3 split), [DEC-109](../decisions/DEC-109-epic3-input-512-no-minimum-side-two-resize-modes.md) (epic 3 input). Records: none yet.

| Item (strict_v1, index v1; index v2 to be counted) | Value |
|---|---|
| Positive samples, grade 0 / 1 / 2 / 3 | 5,954 / 7,053 / 1,426 / 99 |
| Samples whose two gradings differ by one grade (`positive_grade_mismatch`) | 406 |
| Two projects on the same region (n = 995): same grade / within one grade | 57.9% / 96.9% |
| Same comparison: quadratic weighted kappa (95% CI) | 0.624 (0.588 to 0.658) |

Table: what the records say about the steatosis grades of 261023 before the epic 6 count; sources in [DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md) Table 1.

<!-- epic-status:topic-data:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-379 (Epic 6 steatosis grade count on 261023 index v2: grades 0 to 3 per policy, datasource group and labeling project, grade gaps between gradings, co-labels with other diffuse diseases; dataset record (DEC-161)) | Review | the user's review |
| TASK-384 (Decide: epic 6 dataset preparation and splitting - label policy and grade rules, grade 0 as negative, split by whole datasource groups with grade 2 and 3 in test, public matches kept out, input size and intensity normalisation (DEC-161)) | Parked | a decision to unpark it; dependency TASK-379 is Review; dependency TASK-380 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 2 board tasks with labels epic6 and topic-data, 2 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-data:end -->

### Metrics

State: open. To decide: score and bar per cut-off; grade agreement (quadratic weighted kappa), model against readers next to reader against reader; checkpoint selection; confusion matrices by grade; intervals over datasource groups. References: [DEC-076](../decisions/DEC-076-epic1-metrics-label-set-score-selection-ci-and-pass-rule.md) (epic 1 metrics), [DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md) (epic 3 metrics), [DEC-114](../decisions/DEC-114-checkpoint-selection-in-two-groups-assessors-and-drawers.md) (checkpoint selection), [DEC-126](../decisions/DEC-126-confusion-matrix-layout-rows-ground-truth-plots-transposed.md) (confusion matrices). Records: none yet.

<!-- epic-status:topic-metrics:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-385 (Decide: epic 6 metrics - score and bar per cut-off, grade agreement (weighted kappa) model against readers, checkpoint selection, intervals over groups (DEC-161)) | Parked | a decision to unpark it; dependency TASK-383 is Parked; dependency TASK-384 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic6 and topic-metrics, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-metrics:end -->

### Training model choice

State: open. To decide: backbone and head; start from an epic 3 checkpoint or from the pretrained backbone. References: [DEC-077](../decisions/DEC-077-epic1-model-choice-six-recipes.md) (epic 1 six recipes), [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation), [DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md) (epic 7 model). Records: none yet.

<!-- epic-status:topic-model:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-386 (Decide: epic 6 training model choice - backbone and head, start from an epic 3 checkpoint or from the pretrained backbone (DEC-161)) | Parked | a decision to unpark it; dependency TASK-383 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic6 and topic-model, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-model:end -->

### Optimisation

State: open. To decide: balancing of rare grades; loss (ordinal or class); augmentation without brightness changes that alter the grade; precision, run length, machine, seeds. References: [DEC-080](../decisions/DEC-080-epic1-optimisation-strategy.md) (epic 1 optimisation), [DEC-079](../decisions/DEC-079-epic1-brightness-robustness-augmentation-percentile-norm-shift-test.md) (epic 1 brightness), [DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md) (epic 3 model and optimisation). Records: none yet.

<!-- epic-status:topic-optim:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-387 (Decide: epic 6 optimisation - balancing of rare grades, loss, augmentation without grade-changing brightness, precision, run length, machine, seeds (DEC-161)) | Parked | a decision to unpark it; dependency TASK-386 is Parked; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic6 and topic-optim, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-optim:end -->

### Benchmark

State: open (point A, the user's first interest). Performance and generalisation on the public fatty liver sets, and comparison with other solutions. First plot (TASK-381, first Byra plot): Byra fat value per patient against its class 0/1. Public match first (TASK-380). To decide: per-patient score from Byra's 10 frames; how our grade cut-offs map to Byra's classes and fat value; BEHSOF as a second external test; whether the two low-trust sets (Bangladesh, Kaggle upload) are used at all; other solutions (published Byra results for context, a hepatorenal index baseline, open-weight models on machine01). Reference: [DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md) (epic 7 benchmark). Records: none yet.

| Public set | Label | Size | Proposed role |
|---|---|---|---|
| [Byra](../../docs/datasets/public/byra-fatty-liver.md) | biopsy-based class 0/1 and a fat value per patient | 55 patients, 550 images | external test set, held out |
| [BEHSOF](../../docs/datasets/public/behsof-kaggle.md) | clinical NAFLD / non-NAFLD | 1,669 images | second external test set |
| [Bangladesh NAFLD](../../docs/datasets/public/nafld-severity-bangladesh.md) | normal / benign / malignant | 87 images | not a steatosis benchmark (DEC-161 rule 5) |
| [Kaggle normal, mild, severe](../../docs/datasets/public/kaggle-liver-normal-mild-severe.md) | normal / mild / severe, source unknown | 687 images | report only, marked low trust (DEC-161 rule 5) |

Table: the four fatty liver sets of [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) (epic 4) and the role [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) rule 5 gives each. All four are matched to 261023 by TASK-380 (epic 6 public match).

<!-- epic-status:topic-bench:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-380 (Epic 6 fingerprint match of the four epic 4 fatty liver public sets to the 261023 images and datasources: np_md5_c3 exact and dHash near, match table in derived/ for the epic 8 catalog, counts record (DEC-161 rule 6)) | Review | the user's review |
| TASK-381 (Epic 6 first Byra plot: fat value per patient against the class 0/1, and what the class and the fat value mean, from the Byra paper (DEC-161)) | Review | the user's review |
| TASK-388 (Decide: epic 6 benchmark - Byra and BEHSOF report form, per-patient score, cut-off mapping to Byra classes, the Kaggle upload report, other solutions (DEC-161)) | Parked | a decision to unpark it; dependency TASK-380 is Review; dependency TASK-381 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 3 board tasks with labels epic6 and topic-bench, 3 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-bench:end -->

### Grading variability

State: open (point B); discussed on 2026-12-09 in [DIS-103](../discussions/DIS-103-epic6-grading-variability-level-shift.md) (epic 6 grading variability discussion), proposal [DEC-181](../decisions/DEC-181-epic6-grading-variability-level-shift-reference-grading.md) (not accepted). Measured there: the polygon pass (project 36) calls "grade 2 or more" on 33.2% and the choice pass (project 35) on 10.8% of the same 995 samples; projects 7 and 14, which give the training labels, share no sample once the copies of public sets are out. Proposed: results per cut-off and per labeling project, no remapping of grades, the four datasource groups of the two passes as a reader variability test, a bridge set of about 600 images graded by one reader. Steatosis grades are a reader's judgement, so two gradings of one sample can differ, more between labeling projects. Inside one task gradings agree (99.3%); between two projects 57.9% of regions get the same grade and 96.9% are within one grade, and one project grades higher ([labeling_qa_measures](../datasets/261023/labeling_qa_measures.md) Table 7). To decide: its name (proposed "grading variability"); how to measure it within and between projects; whether 261023 grades line up with Byra's biopsy classes; the training style (soft labels from several gradings, a per-project shift, an ordinal loss, binary cut-offs only, or leaving out samples with a grade gap). Reference: [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) section 3 (grade gap). Records: none yet.

<!-- epic-status:topic-gradevar:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-389 (Decide: epic 6 grading variability - its name, how to measure it within and between labeling projects, agreement with Byra, the training style for gradings that differ (DEC-161)) | Parked | a decision to unpark it; dependency TASK-379 is Review; label needs-decision; touches overlap In Progress TASK-032; touches overlap In Progress TASK-211; touches overlap In Progress TASK-319; touches overlap In Progress TASK-356; touches overlap In Progress TASK-362; touches overlap In Progress TASK-374; touches overlap In Progress TASK-376; touches overlap In Progress TASK-435 |

*Table: the 1 board tasks with labels epic6 and topic-gradevar, 1 open and 0 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:topic-gradevar:end -->

## Tasks

<!-- epic-status:tasks:begin -->
No board task has the label epic6 and no topic label of a topic block on this page.
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-379 (Epic 6 steatosis grade count on 261023 index v2: grades 0 to 3 per policy, datasource group and labeling project, grade gaps between gradings, co-labels with other diffuse diseases; dataset record (DEC-161)) | @data | claude/dev02/data-t379-steatosis-counts | 2026-12-09 07:22 | yes, not local | no next step in the last note; it begins: [dev02/data-t379-steatosis-counts] Docs review fixes done (notes b61d16c, wording only, no number changed). DEC-177 (sma... |
| TASK-380 (Epic 6 fingerprint match of the four epic 4 fatty liver public sets to the 261023 images and datasources: np_md5_c3 exact and dHash near, match table in derived/ for the epic 8 catalog, counts record (DEC-161 rule 6)) | @data | claude/dev02/data-t380-public-match | 2026-12-04 02:55 | yes, not local | no next step in the last note; it begins: [dev02/data-t380-public-match] Step 1: done. Project fingerprint table written (29,468 files, 0 unreadable, 660 s). Step... |
| TASK-381 (Epic 6 first Byra plot: fat value per patient against the class 0/1, and what the class and the fat value mean, from the Byra paper (DEC-161)) | @data | claude/dev02/data-t381-byra-plot | 2026-12-09 07:24 | yes | no next step in the last note; it begins: [dev02/data-t381-byra-plot] Step 2: done. Review fixes 1-8 committed (02e6cc8) and pushed; scripts/check.sh passed. Next... |
| TASK-381 (Epic 6 first Byra plot: fat value per patient against the class 0/1, and what the class and the fat value mean, from the Byra paper (DEC-161)) | @data | claude/dev02/infra-t381-board-repair | 2026-12-09 07:26 | no | no next step in the last note; it begins: [dev02/data-t381-byra-plot] Step 2: done. Review fixes 1-8 committed (02e6cc8) and pushed; scripts/check.sh passed. Next... |

*Table: work in progress on epic 6, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

1. Agent work, To Do now, after the user's ok on their table lists: TASK-379 (first steatosis grade count), TASK-380 (fingerprint match of the four public sets, writes two new tables in `derived/`), TASK-381 (first Byra plot).
2. Consult sessions on the topics once their inputs are in: grading variability first (DEC-181, epic 6 grading variability, proposed 2026-12-09, waits for the user's three answers), because the model task, the split and the metrics depend on it; then benchmark (the user's interest), model task definition and dataset preparation.
3. TASK-382 (epic 8 catalog feed of the match table) after [TASK-375](../../backlog/tasks/task-375%20-%20Epic-8-catalog-ingest-commands-ingest-dataset-ingest-roboflow-adapter-ingest-public-with-a-public-sources-list-ingest-sample-file-relate-and-review-repeatable-writes-synthetic-tests-DEC-159.md) and [TASK-376](../../backlog/tasks/task-376%20-%20Epic-8-first-fill-of-the-data-catalog-on-machine01-ingest-dataset-261023-the-epic-2-index-and-dedup-tables-and-the-epic-4-public-sets-check-and-a-counts-only-report-including-datasource-groups-by-both-rules-DEC-159.md) (catalog ingest commands and first fill).

## Open issues

- The user's request for plots was cut off; the first plot is the default (TASK-381), and a second "correlation" the user named is not known.
- Byra's class 1 is fatty liver, above 5% of hepatocytes with fat on biopsy (abstract and full text of the Byra paper, DOI 10.1007/s11548-018-1843-2); in the file class 1 starts at a fat value of 5, a small mismatch with "above 5%"; the field names of the file are not documented ([Byra record](../../docs/datasets/public/byra-fatty-liver.md), TASK-381, the first Byra plot).
- All 550 Byra images and 1,580 of 1,669 BEHSOF images are exact copies of 261023 images (TASK-380, the epic 6 public match): 2,014 graded samples leave training and validation, 2,013 of them graded by project 7.
- Grade 3 has 99 strict_v1 positives (index v1): a per-grade result on grade 3 may not be possible.
- The Bangladesh set's classes do not fit steatosis grades ([its record](../../docs/datasets/public/nafld-severity-bangladesh.md)).

## Scope map

Read in this order.

1. Mission: [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md); discussion [DIS-093](../discussions/DIS-093-epic6-hepatic-steatosis-mission-benchmark-grading-variability-topics.md).
2. Accepted decisions of the epic: [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md) (mission). Page layout: [DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md). Grade rules: [DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md) section 3. Public sets: [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md), [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md).
3. Dataset records: [sample-label presence](../datasets/261023/sample_label_presence.md), [sample-label index v2](../datasets/261023/sample_label_index_v2.md), [labeling QA measures](../datasets/261023/labeling_qa_measures.md); the four public set records linked in the Benchmark section.
4. Terms: `docs/glossary/epic6-hepatic-steatosis.md` (none yet).
5. Code and configs: none yet; epic 3's are the starting point (its page, Scope map point 5).
