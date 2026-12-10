# Epic 4: public ultrasound datasets

| Header | |
|---|---|
| State | ongoing |
| Last updated | 2026-12-09, epic 4 session after epic 5's request for a public hepatitis test benchmark ([TASK-447](../../backlog/tasks/task-447%20-%20Epic-4-study-what-an-IEEE-DataPort-subscription-would-add-subscription-only-ultrasound-sets-their-labels-sizes-and-licences-and-the-liver-and-diagnosis-content-of-the-Union-Hospital-report-set-epic-5-hepatitis-test-request.md), [TASK-448](../../backlog/tasks/task-448%20-%20Epic-4-images-from-public-papers-tracking-task-for-using-figures-of-open-access-papers-as-a-source-of-public-ultrasound-images-first-use-epic-5-hepatitis-test-benchmark.md)) |
| Mission DEC | [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) (mission of epic 4) |
| Terms file | none yet |
| Board label | `epic4` |

## Goal and bar

Download public ultrasound datasets that can support epic 1 (upper-abdomen anatomy segmentation), epic 3 (spot liver diseases) and later work on anatomical and pathological diagnosis. The collection is not limited to the abdomen or the liver ([DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 1).

| Stage | What it covers |
|---|---|
| 1, the first focus | list all public or published ultrasound datasets; make a download plan for each; download into a private S3 bucket (Amazon file storage), with long-lasting access to one bucket or folder considered; run the download script on EC2 (Amazon virtual machines) |
| 2, later | compare the public datasets with dataset 261023 to find duplicates; build the next dataset version from public sources; add the super-dataset, a training set that code combines at runtime from several chosen, versioned datasets |

Table: the two stages of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), points 2 and 3.

The mission records no score bar and no list of outcomes that ends the epic or a stage.

The storage rule is decided by [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md) (storage rule for public ultrasound sets): plain in the common box public folder, a private S3 bucket and the EC2 download instance; training on the GPU box and RunPod; machine01 reaches the bucket with its existing AWS sign-in. Each download still needs a set list the user accepts, and official routes only ([DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) point 4). No agent session opens or describes a public image ([DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), Consequences).

## Serves and uses

- **Serves [epic 1](epic1-upper-abdomen-anatomy.md)** (upper-abdomen anatomy segmentation): [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 1 says the downloaded datasets can support it.
- **Serves [epic 3](epic3-spot-liver-diseases.md)** (spot liver diseases): the same point. [DEC-111](../decisions/DEC-111-epic3-more-data-261023-only.md) (epic 3 data: 261023 only) postpones public liver sets, possibly to epic 4; each would need its record under [DEC-063](../decisions/DEC-063-public-non-patient-datasets-root.md) (public non-patient datasets).
- [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) also names later research focuses on anatomical and pathological diagnosis across organs. It gives them no epic number.
- **Serves [epic 5](epic5-liver-hepatitis.md)** (liver hepatitis): no DEC names it. The user made the public hepatitis search an epic 4 task (TASK-392, 2026-12-03), and on 2026-12-09 took up epic 5's request for a public test benchmark of liver B-mode images with a hepatitis or no-hepatitis indication (about 250 to 300 positives and as many negatives) as epic 4's next priority.
- No accepted decision states that this epic draws on another epic.
- **Boundary with [epic 2](epic2-roboflow-universe-scraping.md)** (Roboflow Universe scraping), [DEC-180](../decisions/DEC-180-epic4-epic2-boundary-by-download-host.md): epic 2 owns what is downloaded from Roboflow Universe; epic 4 owns every other host. For a set on both, epic 4 downloads the original and the Roboflow copy is linked as a duplicate in the data catalog (epic 8).

## Points

| Point | State | Record |
|---|---|---|
| Mission and the two stages | decided | [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) |
| Census of datasets, download plan and AWS design for stage 1 | studied; the study decides nothing | [stage 1 study](../literature/epic4-public-ultrasound-datasets-study.md) |
| Storage rule for public ultrasound sets, with the credential for machine01 | decided | [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md) |
| Commercial or non-commercial use, which decides the usable licences | open | [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4; study Section 7, question 2 |
| Long-lived credential for machine01 | decided: the existing AWS sign-in, no new key | [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md) point 7 |
| Boundary with epic 2 (Roboflow Universe scraping): by download host | decided | [DEC-180](../decisions/DEC-180-epic4-epic2-boundary-by-download-host.md) |
| Fatty liver sets (Byra, BEHSOF, a Bangladesh set, a Kaggle upload) go to the common box public folder ahead of the full storage rule; the Saudi NAFLD set waits for the user's signed agreement | decided | [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) |
| Sets matching the disease labels of dataset 261023 (liver lesions, fibrosis, gallbladder, kidney, ascites, breast, thyroid, uterus and ovary) go to the same folder; sets behind an agreement or larger than the free space are left out | decided | [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) |
| A published set with no licence stated, or one that could not be checked, is usable; stated licences still bind | decided | [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) |
| Retrieval rules: how datasets may be downloaded | open | [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4; study Section 5 proposes rules |

Table: points of epic 4. The study gives a proposed default for each of its three questions, and [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md) point 4 keeps the defaults as proposals only.

| Item | Value |
|---|---|
| Rows in the census tables, five organ groups | 271 |
| Rows that look downloadable by script with no login (the study's tally) | about 143 |
| First proposed download group (no login): stated size, with / without the 480 GB EchoXFlow heart set | about 1,246 / 766 GB |
| Real public images with upper-abdomen organ masks (plus simulated images) | about 1,300 (plus 926) |
| Upper-abdomen public images that need no signed agreement, before duplicate removal: with / without LUS-7Seg, a set of unconfirmed origin | about 48,300 / 37,800 |

Table: key numbers from the [stage 1 study](../literature/epic4-public-ultrasound-datasets-study.md) (Sections 0, 2 and 5), as of 2026-11-26. They come from web pages, papers and host metadata; no dataset was downloaded. The census rows are not a count of distinct datasets: the study leaves rows in two groups and datasets with two names to be resolved.

## Tasks

<!-- epic-status:tasks:begin -->
| Task | Status | Waits for |
| --- | --- | --- |
| TASK-392 (Epic 4: public hepatitis ultrasound dataset search and follow-up, with its journal: records of the nearest liver sets, Kaggle liver fibrosis severity upload, F0-F4 dedup, Chinese report set (DEC-142)) | In Progress | its work |
| TASK-447 (Epic 4: study what an IEEE DataPort subscription would add - subscription-only ultrasound sets, their labels, sizes and licences, and the liver and diagnosis content of the Union Hospital report set (epic 5 hepatitis test request)) | Review | the user's review |
| TASK-448.01 (Epic 4: count liver ultrasound figures with a hepatitis or a normal-liver indication in open-access papers, from legend text only, with each article's licence (epic 5 hepatitis test request)) | Review | the user's review |
| TASK-434 (Epic 10: download Open Kidney (kidney compartment outlines, Vancouver) after the user's registration, to the common box public folder under its strictest licence reading, with its dataset record (DEC-174)) | To Do | claimed by dev01 (ID ledger) |
| TASK-448 (Epic 4: images from public papers - tracking task for using figures of open-access papers as a source of public ultrasound images (first use: epic 5 hepatitis test benchmark)) | To Do | nothing (ready) |
| TASK-414 (Epic 9: add BrEaST (public breast set, sealed external test set) to the catalog's list of public sources, after TASK-392 (epic 4 hepatitis public sets)) | Triage | triage; no touches: line |
| TASK-347 (Later epic 4 downloads: public ultrasound sets skipped or behind an agreement in TASK-338 and TASK-339 (DEC-142)) | Parked | a decision to unpark it; label needs-decision; touches overlap In Progress TASK-392 |
| TASK-307 (Epic status page for epic 4 (public ultrasound datasets) from DEC-117 and the epic 4 records; links from the epic 1 and epic 3 pages (DEC-123)) | Done | - |
| TASK-338 (Download the four epic 4 fatty liver public ultrasound sets to the common box public folder, with one record each (DEC-141)) | Done | - |
| TASK-339 (Download the epic 4 disease-label public ultrasound sets to the common box public folder, with one record each (DEC-142)) | Done | - |
| TASK-413 (Epic 9: download the public set BrEaST (breast lesions, The Cancer Imaging Archive) to the common box public folder as the sealed external test set, with its dataset record (DEC-168 rule 5, DEC-141, DEC-142)) | Done | - |
| TASK-419 (Epic 10: download the public set URI-CAD (kidney findings, Madrid) to the common box public folder as the sealed external test set, with its dataset record (DEC-170 rule 6)) | Done | - |
| TASK-421 (Decide: epic 10 further public kidney sets for training - the Dhaka abdominal organ set (download) and Open Kidney (needs a registration in the user's name) (DEC-170 rule 4)) | Done | - |
| TASK-433 (Epic 10: download the Dhaka abdominal organ set to the common box public folder and count its kidney images from its own label files, with its dataset record (DEC-174)) | Done | - |
| TASK-441 (Private S3 bucket for public ultrasound sets by CloudFormation: Block Public Access, server-side encryption, TLS only, versioning and Object Lock governance 365 days, deletes denied, access for claude-agent only (DEC-179)) | Done | - |
| TASK-442 (Rule and guard texts for DEC-179: public ultrasound sets stored plain in the common box, the public-set bucket and the EC2 download instance (CLAUDE.md plain-data rule, command-policy D1, services.md)) | Done | - |

*Table: the 16 board tasks labelled epic4, 7 open and 9 Done; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:tasks:end -->

## Active work

<!-- epic-status:active:begin -->
| Task | Member | Branch | Last commit (UTC) | On Gogs | Next step (last note on the branch) |
| --- | --- | --- | --- | --- | --- |
| TASK-392 (Epic 4: public hepatitis ultrasound dataset search and follow-up, with its journal: records of the nearest liver sets, Kaggle liver fibrosis severity upload, F0-F4 dedup, Chinese report set (DEC-142)) | dev02 | claude/dev02/infra-t392-hepatitis-sets | 2026-12-03 16:54 | yes | step 10 (one file per distinct content of the F0-F4 copy), after the user's answer on how to do it (alone, or through the catalog fill of TASK-376, epic 8 first fill of the data catalog); the merge of |
| TASK-447 (Epic 4: study what an IEEE DataPort subscription would add - subscription-only ultrasound sets, their labels, sizes and licences, and the liver and diagnosis content of the Union Hospital report set (epic 5 hepatitis test request)) | @infra | claude/dev01/infra-t447-ieee-dataport | 2026-12-09 10:40 | yes, not local | no next step in the last note; it begins: [dev01/infra-t447-ieee-dataport] Review fixes: done. 4 findings fixed in the note (research_notes commit 467053a): censu... |
| TASK-448.01 (Epic 4: count liver ultrasound figures with a hepatitis or a normal-liver indication in open-access papers, from legend text only, with each article's licence (epic 5 hepatitis test request)) | @infra | none found | - | - | - |
| TASK-434 (Epic 10: download Open Kidney (kidney compartment outlines, Vancouver) after the user's registration, to the common box public folder under its strictest licence reading, with its dataset record (DEC-174)) | dev01 | none found | - | - | - |

*Table: work in progress on epic 4, one row per branch of a task that is In Progress, in Review or claimed in the ID ledger; written by scripts/epic_status.py, do not edit.*
<!-- epic-status:active:end -->

## Next

The order is from Table 3 of the [relay note of 2026-11-26](../journal/2026/2026-11-26-epic4-relay-claude.md). Steps 1 and 2 do not wait for each other.

0. [TASK-338](../../backlog/tasks/task-338%20-%20Download-the-four-epic-4-fatty-liver-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-141.md) (download the four fatty liver sets of [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md), one record each). The Saudi NAFLD set follows once the user files the request on OSF and signs its agreement.
0. [TASK-339](../../backlog/tasks/task-339%20-%20Download-the-epic-4-disease-label-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-142.md) (download the disease-label sets of [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), one record each).
0. [TASK-347](../../backlog/tasks/task-347%20-%20Later-epic-4-downloads-public-ultrasound-sets-skipped-or-behind-an-agreement-in-TASK-338-and-TASK-339-DEC-142.md) (later epic 4 downloads, Parked): sets skipped in TASK-339 (M2-US, TN3K, Karim and Ball, the Chinese report sets, B-mode-and-CEUS-Liver) and sets behind an agreement (Saudi NAFLD and six others); decide per set in the next download round.
1. Done in part by [DIS-102](../discussions/DIS-102-epic4-storage-rule-and-epic2-boundary.md): storage rule and boundary decided. Follow-up tasks: [TASK-441](../../backlog/tasks/task-441%20-%20Private-S3-bucket-for-public-ultrasound-sets-by-CloudFormation-Block-Public-Access-server-side-encryption-TLS-only-versioning-and-Object-Lock-governance-365-days-deletes-denied-access-for-claude-agent-only-DEC-179.md) (public-set bucket, aws), [TASK-442](../../backlog/tasks/task-442%20-%20Rule-and-guard-texts-for-DEC-179-public-ultrasound-sets-stored-plain-in-the-common-box-the-public-set-bucket-and-the-EC2-download-instance-CLAUDE.md-plain-data-rule-command-policy-D1-services.md.md) (rule texts for DEC-179), [TASK-443](../../backlog/tasks/task-443%20-%20AWS-security-findings-of-the-epic-4-stage-1-study-the-agents-EC2-rights-cover-every-instance-and-the-SSM-tag-guard-is-weak-because-ec2-CreateTags-is-allowed-on-every-resource.md) (AWS security findings of the study, Triage). Still open: commercial or non-commercial use, and the retrieval rules.
2. Research round 2 (study, Section 12): a draft of the download plan file, checks of the high-priority abdomen and liver items, skipped sources, terms of use and AWS prices.
3. After steps 1 and 2, a consult session that creates the board tasks: plan file, bucket stack, downloader stack, host tests, first download run.
4. A lead session for those tasks.
5. After them, or earlier if budget allows, research rounds 3 (preparation of stage 2) and 4 (census by disease and organ for the later focuses).

## Images from public papers

Figures in open-access papers are a possible source of public ultrasound images, asked for by the user on 2026-12-09. The first use is epic 5's hepatitis test benchmark: Europe PMC lists 556 open-access articles whose figure legends hold "hepatitis" and an ultrasound word (an upper bound, counted per article; [journal of TASK-392](../journal/2026/2026-12-02-hepatitis-ultrasound-public-search-claude.md), Table 2 row 6).

- Tracking task: TASK-448 (images from public papers). It lists the points to decide before any figure is collected: the storage rule (figures are not a public ultrasound set under [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md), the storage rule, which covers datasets from a download host), the licences allowed, how panels are cut and matched to legends with no agent opening an image, and how results on hand-picked figures are reported.
- First subtask: [TASK-448.01](../../backlog/tasks/task-448.01%20-%20Epic-4-count-liver-ultrasound-figures-with-a-hepatitis-or-a-normal-liver-indication-in-open-access-papers-from-legend-text-only-with-each-articles-licence-epic-5-hepatitis-test-request.md) (count liver figures with a hepatitis or normal-liver indication, from legend text only, with each article's licence).
- Related lead for the same request: TASK-447 (what an IEEE DataPort subscription would add, including the Union Hospital Wuhan report set).

## Open issues

- No record says when stage 1 or the epic is done.
- No epic 4 terms file exists in `docs/glossary/`. This page's file name follows the study's name; a terms file made later takes the same name ([DEC-123](../decisions/DEC-123-epic-status-pages-scope-rule-and-hand-over.md) point 1, one status page per epic).
- The study has stated limits (Sections 9 and 11): no download was tried from AWS, some datasets and prices are unverified, and some of its research notes may miss their last self-checks.
- The [relay note of 2026-11-26](../journal/2026/2026-11-26-epic4-relay-claude.md) says the epic 4 files are not committed. They are committed now; the note is a dated log and its text is not corrected.
- The two AWS security findings of the study (Table 9, row 17) concern today's AWS setup, not only epic 4; filed as TASK-443 (Triage) on 2026-12-09.

## Scope map

Read in this order.

1. Mission: [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md).
2. Accepted decisions of epic 4: [DEC-141](../decisions/DEC-141-epic4-fatty-liver-public-sets-common-box.md) (fatty liver sets in the common box public folder), [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md) (disease-label sets in the same folder), [DEC-143](../decisions/DEC-143-public-sets-no-licence-usable.md) (sets with no licence stated are usable), [DEC-179](../decisions/DEC-179-epic4-public-ultrasound-sets-storage-rule.md) (storage rule for public ultrasound sets), [DEC-180](../decisions/DEC-180-epic4-epic2-boundary-by-download-host.md) (boundary with epic 2). Rules that still hold: [DEC-063](../decisions/DEC-063-public-non-patient-datasets-root.md), [DEC-024](../decisions/DEC-024-plain-never-leaves-machine01-ec2-label-studio-decrypts-in-ram.md), [DEC-052](../decisions/DEC-052-privacy-covers-images-tables-readable-after-asking.md).
3. Dataset records: the fatty liver set records in `docs/datasets/public/`, once [TASK-338](../../backlog/tasks/task-338%20-%20Download-the-four-epic-4-fatty-liver-public-ultrasound-sets-to-the-common-box-public-folder-with-one-record-each-DEC-141.md) (fatty liver download) writes them.
4. Terms: no epic 4 terms file yet. The study defines its own labels at its top.
5. Code and configs: none yet.

Background: the [relay note of 2026-11-26](../journal/2026/2026-11-26-epic4-relay-claude.md), then the [stage 1 study](../literature/epic4-public-ultrasound-datasets-study.md) and its [eight research notes](../literature/epic4-public-ultrasound-datasets-notes/).
