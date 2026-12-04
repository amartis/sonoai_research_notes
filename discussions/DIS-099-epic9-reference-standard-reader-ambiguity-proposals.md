---
id: DIS-099
title: Epic 9 proposals - reference standard and reader ambiguity - what each label layer is the reference for, results by reference type, the 28 skipped tasks, BI-RADS and an uncertain band as reporting tools
status: concluded
created: 2026-12-04
outcomes: [DEC-173]
related: [DIS-096, DIS-098, DEC-168, DEC-171, DEC-172, DEC-066]
---
# DIS-099: Epic 9 proposals - reference standard and reader ambiguity

Written by a research assistant session (`/assist`, theory mode, scope: epic 9) on 2026-12-04, for the
user to decide. Every proposal carries a recommendation. **The user answered on 2026-12-04 (see
Conclusion)**; the rules are in [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9
reference standard and reader ambiguity; accepted).

## Question

[TASK-410](../../backlog/tasks/task-410%20-%20Decide-epic-9-reference-standard-and-reader-ambiguity-what-each-label-layer-is-worth-samples-where-source-and-labelers-disagree-BI-RADS-as-an-ordered-side-target-candidate-sets-an-uncertain-band-DEC-168.md)
(decide: epic 9 reference standard and reader ambiguity) is the first of the six topic sessions of
epic 9 (breast ultrasound diagnosis; mission
[DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), rule 8: each topic is
settled in its own session). What is left for it after the user's two decisions of 2026-12-03 and
2026-12-04:

1. What each of the three label layers of rule 2 of DEC-168 (the labels of dataset version 261023,
   the source class, the BI-RADS category) is the reference for.
2. A source class with no stated reference standard, and results by reference type.
3. The 28 skipped tasks of 261023.
4. The BI-RADS category as an ordered side target.
5. Candidate-set targets for diseases that B-mode cannot separate.
6. An "uncertain" output band.

Already decided and not reopened here: the 142 samples where the source class and the labeler
disagree and the 2 samples with a tumor outline and "no breast disease" are unknown for both
outputs (rule 2 of [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md),
epic 9: no questions to the labeler, disagreements unknown); the form of the model is one per-pixel
softmax with no image-level output (rule 1 of
[DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md), epic 9 model task
definition); no lesion type and no BI-RADS category is an output in stage 1 (rule 8 of DEC-171).

## Facts checked

Sources: the epic 9 dataset records and literature study, read by the session on 2026-12-04. No
table and no image was read for this record. Terms: source class (the class benign, malignant or
normal that the datasource of an image states) and human reader are epic 9 terms
(`docs/glossary/epic9-breast-ultrasound-diagnosis.md`); datasource group is the global glossary's.

**H1. Where a benign or malignant class comes from, and what stands behind it.**

| Where | Images with a class benign or malignant | Reference standard, as stated | BI-RADS category |
|---|---|---|---|
| 261023, the five datasource groups with a source class | 1,316 samples (834 benign, 482 malignant) | not stated in the project's tables; the source class is read from the path. One of the five copies the public set BUSI by a naming sign | none |
| 261023, the three datasource groups with no source class | 0 (1,365 tumor outlines with no class, over all of 261023) | none | none |
| Public set BUS-BRA | 1,875 (1,268 benign, 607 malignant) | biopsy, every case | one human reader: 562 / 463 / 693 / 157 in categories 2 / 3 / 4 / 5; category 4 is not subdivided |
| Public set BUSI_WHU | 927 (560, 367) | not stated in its files | none |
| Public set BUSI, Kaggle copy | 647 (437, 210), and 133 normal | not stated in its files | none |
| Public set BUS-CoT, before the copies are dropped | 9,370 of 11,439 (4,856, 4,514) | a histopathology field, per the set's paper (unverified); 22 images are marked follow-up | per lesion report: 7,036 of 10,019 lesions, with 4A, 4B and 4C; readers not known |
| Public set BrEaST (the sealed external test set) | 252 (154, 98), and 4 normal | biopsy or follow-up (the collection page) | stated by the set's description; not read (sealed) |

*Table 1. The class benign or malignant per place, with the reference standard that the place
states. n as in each row. Sources: [breast count record](../datasets/261023/breast_e9_counts.md)
of 261023, [inventory of the public breast sets](../datasets/public/breast_e9_inventory.md) (its
Table 1 and the BUS-CoT section), the [BrEaST dataset record](../../docs/datasets/public/breast-lesions-usg.md).
The BUS-CoT row counts all 11,439 images; 2,818 of them are copies that rule 4 of DEC-172 drops,
and the count after dropping is the open data task for the datasources inside BUS-CoT.*

**H2. The labels of 261023 come from one labeler**, whose main field is abdominal ultrasound, with
long experience (the user, 2026-12-03, in DEC-172). The labeler drew tumor and abscess outlines and
answered "no breast disease"; the labeler gave no class benign or malignant.

**H3. A human reader's BI-RADS category is an opinion, close to the biopsy result and not equal to
it.** On BUS-BRA the reader's category gives AUC 0.889 (95% CI 0.871 to 0.907; n = 1,875 images,
1,064 cases). The malignant share is 1.8% in category 2 (10 of 562), 6.7% in category 3 (31 of
463), 59.6% in category 4 (413 of 693) and nearly all of category 5. So category 4 is the reader's
own uncertain band: 693 of 1,875 images (37.0%), 40.4% of them benign
([human-reader line record](../datasets/public/breast_e9_busbra_reader_line.md), Tables 1 and 2).

**H4. Human readers agree only moderately on the category.** Kappa for the final category was 0.28
to 0.61 in four studies of 63 to 267 lesions, and the subdivision of category 4 is not reproducible:
the malignant share of 4A was 6% in one study and 26% in another
([clinical study](../literature/epic9-breast-ultrasound-clinical-study.md), section C.1, its
sources 28 to 30 and 32). BUS-BRA holds plain 4 and BUS-CoT holds 4A to 4C, so the two scales are
not the same.

**H5. Training tools for these ambiguities are thin in breast ultrasound.** Three papers train on
BI-RADS categories or descriptors and none tests an ordered loss; one paper builds benign and
malignant labels from BI-RADS categories and treats them as noisy labels; no paper on abstaining
("refer to a reader") was found (clinical study, section C.5, Table 7; "not found" means not found
in its searches).

**H6. Biopsy is not perfect either, and benign often rests on follow-up.** 25.9% (95% CI 22.5 to
29.5) of 7,350 cases called ductal carcinoma in situ at core biopsy held invasive cancer at
excision; benign calls often rest on 2 years of follow-up (clinical study, section C.3, Table 6).
This changes the type of a malignant lesion, rarely its class malignant.

**H7. The samples left out are not a random draw.** By rule 2 of DEC-172 and with the 28 skipped
tasks, 162 samples with a source class benign or malignant are out: 80 of 482 malignant samples
(16.6%: 61 answered "no breast disease", 19 skipped) and 82 of 834 benign samples (9.8%: 73 and 9)
(Table 1 of [DIS-098](DIS-098-epic9-labeler-questions-task-definition-research-questions.md), the
earlier epic 9 proposals). The malignant samples that stay are those in which a labeler from
another field drew a tumor.

**H8. One datasource group of 261023 copies BUSI, which has its own masks.** That group has 722
samples, 589 of them with a source class benign or malignant; 89 of these were answered "no breast
disease" and 17 were skipped, so about 480 samples would have both the labeler's tumor outline and
the public set's mask, once [TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md) (epic 9 fingerprint match of the breast images, running on
2026-12-04) confirms the copy image by image. That is a second reader for the outline, at no
labeling cost.

## Proposal 1: what each label layer is the reference for

No option list: this follows from H1 to H3 and from the accepted rules.

- **The outline** has the labeler's outline as its reference on 261023, and the public set's own
  mask on a public set. An outline result on 261023 is "against one reader from outside breast
  imaging" (DEC-172 already asks for this line in every report).
- **The malignancy score** has the source class as its only reference. The labeler's answers never
  make a class benign or malignant, and neither does a BI-RADS category (the noisy-label route of
  H5 is not taken: every admitted set has a class of its own).
- **The BI-RADS category** is a human reader's opinion. It is the human-reader line (rule 10 of
  DEC-172) and a way to cut results (Proposal 4), never a reference standard.
- **Lesion-present** (normal against lesion) has the labeler's "no breast disease" and a public
  set's normal class as its reference; it has no bar (rule 2 of DEC-171).

**Follow-on, recommended:** measure the labeler's outline against the masks of BUSI on the copied
images (H8): overlap per image and its distribution, per class and lesion size. It answers what the
outlines of 261023 are worth with a number, which DEC-172 could only state as a limit. The metrics
topic then decides whether an outline result on 261023 counts toward any outline level.

## Proposal 2: a source class with no stated reference standard, and results by reference type

| Option | What it means | For | Against |
|---|---|---|---|
| A. Tag every result with its reference type; the bar stays on every held-out datasource group | Four tags: biopsy; biopsy or follow-up; pathology field of the set; not stated. No change to DEC-168 | Loses no data and no test unit; every reader of a report sees what stands behind each number; the sealed external test set and BUS-BRA already give the lines against tissue | A pass on a "not stated" datasource group is worth less than it looks, unless the report says so |
| B. The bar counts only where a tissue reference is stated | "Not stated" datasource groups (the five of 261023, BUSI, BUSI_WHU) are reported with no bar | Every pass is against biopsy or pathology | Changes rule 7 of DEC-168 (the bar on every held-out datasource group); leaves BUS-BRA, the datasources inside BUS-CoT and BrEaST as the only places with a bar |
| C. Train and test only on data with a stated tissue reference | The 1,316 class samples of 261023, BUSI and BUSI_WHU give no class | Cleanest reference | Loses every class of the project's own data for the malignancy score; 261023 would only train outlines |

*Table 2. Options for a source class whose reference standard is not stated.*

**Recommendation: A**, with two additions. (1) A datasource group of 261023 that TASK-402 (epic 9
fingerprint match) shows to be a copy of a public set takes that set's tag. (2) The sentence "meets
the bar against a tissue reference" is written only from lines tagged biopsy, biopsy or follow-up,
or pathology field; a report says in words which lines those are. **Why:** the unstated classes are
most likely pathology results too, but nobody wrote it down, so the honest form is a tag and not a
guess in either direction; B and C cost test units that the leave-one-group-out design needs.
**Best alternative: B**; it wins if the user wants no pass that could rest on an unknown reference.
**Cost to reverse:** low, a column and a filter; no retraining.

On BrEaST the reference is biopsy or follow-up. The final test reports the two apart if the set's
clinical sheet tells them apart; the sheet is not read before the final test.

## Proposal 3: the 28 skipped tasks

Facts: 28 samples (0.9% of 2,958), 19 malignant and 9 benign by the source class; no outline and no
answer of the labeler.

| Option | What it means | For | Against |
|---|---|---|---|
| A. Unknown for both outputs, as the disagreements | Not trained, not scored, counted apart; one left-out pool of 172 samples (142 disagreements, 2 contradicting answers, 28 skips) | One rule for every unclear sample; no outline exists, so they cannot enter the softmax target anyway | 19 malignant samples leave the test; H7 |
| B. Not trained, but scored for malignancy where held out | The source class is a reference, and the model gives a score to any image | Keeps 28 test samples | Two rules for unclear samples; a skip may mean the image shows no lesion (an armpit view, a normal view), and then the score is tested on an image with no lesion, against rule 4 of DEC-171 |

*Table 3. Options for the 28 skipped tasks.*

**Recommendation: A.** **Why:** nothing says what a skip meant, and the labeler is not asked; a
second rule for 0.9% of the samples is not worth its exceptions. **Best alternative: B**; it wins
if the check proposed under "Suggestion" below shows the left-out samples are harder. **Cost to
reverse:** low, a filter.

## Proposal 4: the BI-RADS category, candidate sets and an "uncertain" band

**4a. The BI-RADS category as an ordered side target.**

| Option | For | Against |
|---|---|---|
| A. No BI-RADS target in stage 1; the category cuts the results | Fits the accepted form (no image-level output, rule 1 of DEC-171); shows where the model adds to the human reader: inside category 4 (H3) | The ordered information in the categories of BUS-BRA (1,875 images) and BUS-CoT (7,036 lesions, before the copies are dropped) is not used for training |
| B. An ordered side target on the sets that hold it | Uses the information; three papers do something like it (H5) | Needs an image-level output, against rule 1 of DEC-171; two scales (plain 4 against 4A to 4C, H4); readers of BUS-CoT not known; absent whenever BUS-BRA is the held-out datasource group; no evidence on data like ours |
| C. The category as a soft malignancy label | More labels | Puts a reader's opinion into the reference (H3: 6.7% of category 3 is malignant) |

*Table 4. Options for the BI-RADS category.*

**Recommendation: A.** Reported cuts: the malignancy AUC of the model inside the human reader's
category 4 on BUS-BRA (693 images: 413 malignant, 280 benign), and sensitivity and specificity of
model and reader side by side at "category 4 or higher" (reader: 93.2% and 77.6%). Only the steps
that readers reproduce are used (2 to 3, 4, 5); 4A to 4C never. **Best alternative: B, as a second
stage question**, if stage 1 misses the bar and the cut by category shows the errors sit in
category 4. **Cost to reverse:** a new training run and new method code (an image-level output).

**4b. Candidate-set targets.** Stage 1 has no lesion type (rule 8 of DEC-171), so the pairs that
B-mode cannot separate (fibroadenoma against phyllodes tumour, and others in section C.2 of the
clinical study) are not outputs. The one candidate set of stage 1 is already decided: a tumor
outline with no source class is {benign lesion, malignant lesion} (rule 3 of DEC-171).
**Recommendation: nothing more now**; the question returns with the DEC that opens lesion types.

**4c. An "uncertain" band.**

| Option | For | Against |
|---|---|---|
| A. No "uncertain" output; reports read the score in three zones | No new model part; mirrors how a reader works (category 2 to 3, 4, 5); gives a direct comparison with the reader's own band (37.0% of BUS-BRA in category 4) | Two thresholds to fix, on validation data only |
| B. A trained output "refer to a reader" | A real abstain signal | No breast ultrasound source found (H5); what "uncertain" should mean has no label in any admitted set |
| C. Nothing | Simplest | The mission's clinical reading (who can skip a biopsy) cannot be shown |

*Table 5. Options for an "uncertain" band.*

**Recommendation: A.** A low threshold and a high threshold cut the malignancy score into low,
uncertain and high. Both are fixed on validation data, never on a test split. A report gives, per
held-out datasource group: the share of images in the uncertain zone, the malignant share in the
low zone, and the benign share in the high zone, next to the human reader's values where a set holds
the reader's category. The metrics topic ([TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md), decide: epic 9 metrics) sets the two thresholds
(for example the low one at the 0.95 sensitivity point of rule 10 of DEC-172). **Best alternative:
C**; it wins if the reports should stay at AUC and one operating point. **Cost to reverse:** none;
it is reporting only.

## Suggestion: a check on the left-out samples

H7 shows that leaving out the unclear samples removes 16.6% of the malignant and 9.8% of the benign
samples with a source class, and keeps the malignant images in which a general labeler saw a
tumor. The test may be easier than the datasource group really is. A cheap check: in every report,
one more line with the model's malignancy AUC on the left-out samples that have a source class
(162 over the five datasource groups), against the source class, with its interval and the warning
that some of these images may show no lesion. No training change. It needs the user's yes, because
rule 2 of DEC-172 says "not scored" and that a later use needs a new DEC. The user agreed on
2026-12-04; it is rule 10 of DEC-173.

## Conclusion

The user answered on 2026-12-04: "ok. And accept suggestion."

- **Proposal 1** (what each label layer is the reference for): rules 1 to 3 of
  [DEC-173](../decisions/DEC-173-epic9-reference-standard-reader-ambiguity.md) (epic 9 reference
  standard and reader ambiguity; accepted). The follow-on data task, the labeler's outline against
  the masks of the public set BUSI on the copied images, is on the board.
- **Proposal 2** (reference type): option A, the recommendation. Rules 4 and 5.
- **Proposal 3** (the 28 skipped tasks): option A, the recommendation. Rule 6.
- **Proposal 4** (BI-RADS, candidate sets, an uncertain band): the three recommendations. Rules 7
  to 9.
- **The suggestion** (a check line on the left-out samples): accepted. Rule 10.

## Open questions

1. For the dataset preparation topic ([TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md), decide: epic 9 dataset preparation and splitting):
   the reference type tag is a column of the source class table of 261023 and of each public set's
   image list.
2. For the metrics topic (TASK-406): the two thresholds of Proposal 4c; whether an outline result
   on 261023 counts toward an outline level, after the overlap of the labeler's outline with the
   masks of BUSI is measured.
3. Unverified, to check before a report cites it: that the histopathology field of BUS-CoT is a
   tissue result for every image with a class (the set's paper was not read in full); what the
   papers of BUSI and BUSI_WHU say about their reference standard (only their files were read).
