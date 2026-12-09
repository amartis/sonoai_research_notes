---
id: DIS-098
title: Epic 9 proposals - the questions for the labelers, the model task definition and disease scope, and the seven research questions of the first data tasks
status: concluded
created: 2026-12-03
outcomes: [DEC-171, DEC-172]
related: [DIS-096, DEC-168, DEC-066, DEC-112, DEC-149, DIS-094, DEC-053, DEC-108]
---
# DIS-098: Epic 9 proposals - questions for the labelers, task definition, research questions

Written by a research assistant session (`/assist`, theory mode, scope: epic 9) on 2026-12-03, for the
user to decide. **Nothing here is decided.** Every proposal carries a recommendation; the task
definition is also written out as [DEC-171](../decisions/DEC-171-epic9-model-task-definition-disease-scope.md)
(epic 9 model task definition and disease scope), status proposed. Counts and aggregates only.

## Question

Three things the user asked for, after the first data tasks of epic 9 (breast ultrasound diagnosis;
mission [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md)) were merged:

1. A proposal for [TASK-403](../../backlog/tasks/task-403%20-%20Decide-epic-9-questions-for-the-labelers-of-the-breast-labeling-project-what-tumor-covered-cysts-whether-the-source-class-was-visible-the-samples-where-source-and-labelers-disagree-DEC-168.md)
   (decide: the questions for the labelers of the breast labeling project).
2. A proposal for [TASK-404](../../backlog/tasks/task-404%20-%20Decide-epic-9-model-task-definition-and-disease-scope-outline-and-malignancy-score-in-one-model-or-two-stages-abscess-and-normal-as-side-classes-lesion-types-beyond-benign-and-malignant-DEC-168.md)
   (decide: the model task definition and disease scope).
3. The seven research questions that the data tasks returned, each placed in the Decide task it
   belongs to, with a recommendation.

## Facts checked

Sources: the breast count record of dataset version 261023 ([breast_e9_counts](../datasets/261023/breast_e9_counts.md)),
the inventory of the public breast sets ([breast_e9_inventory](../datasets/public/breast_e9_inventory.md)),
the human-reader line record ([breast_e9_busbra_reader_line](../datasets/public/breast_e9_busbra_reader_line.md)),
the two epic 9 literature studies, the code and configs of the repo, and one new count by a read-only
agent on 2026-12-03 (in memory, on the taskcrops table, the sample-label index v2 and the strict_v1
presence table of `261023_plain`; its totals equal Table 9 of the count record). Datasource groups
are the anonymous ranks 1 to 8 of the count record (rank 1 is the largest).

**G1. What the label config of the breast labeling project offered** (`configs/data/label_projects.yaml`,
`configs/data/label_taxonomy.yaml`). Two outline labels: tumor and abscess. Two per-image choices:
"no breast disease" and a bad-image-quality skip. A free-text note. A cyst label was **not** offered
in this labeling project (it exists in the taxonomy and in three other labeling projects, with 0
uses). The only written guideline is one line per label ("the tumour only", "the abscess only",
`docs/label-guide.md`). Nothing on cysts, lymph nodes, the armpit, or tumor against abscess.

**G2. What the tables can and cannot say.** The sample box equals the whole image for all 2,958
breast samples, so "no lesion visible in the crop" cannot explain a disagreement. The three tables
hold no labeler field and no date field: who labeled, how many labelers and when is not in the
data. What the labeler saw on screen (a file or folder name with the class word) is not in the repo:
the labeling tool's view for this labeling project is not kept here.

**G3. Where the 142 disagreements between the source class and the labelers lie** (source class: the
class benign, malignant or normal that the datasource of an image states; epic 9 term).

| Datasource group (rank, samples) | Source class benign or malignant, labelers answered "no breast disease" | Share of that group's benign and malignant samples | Source class normal, with a tumor outline | Task skips |
|---|---|---|---|---|
| 2 (722) | 89 | 15.1% of 589 | 8 | 17 |
| 4 (261) | 20 | 7.7% of 261 | 0 | 6 |
| 5 (250) | 12 | 4.8% of 250 | 0 | <5 |
| 7 (159) | 6 | 3.8% of 159 | 0 | 0 |
| 8 (57) | 7 | 12.3% of 57 | 0 | <5 |
| all five | 134 | 10.2% of 1,316 | 8 | 28 |

*Table 1. The 142 disagreements (134 and 8) and the 28 skipped tasks per datasource group of dataset
version 261023 (samples, strict_v1 presence policy, sample-label index v2; agent count of
2026-12-03). The three datasource groups with no source class (ranks 1, 3 and 6) have none. Of the
134, 73 are benign and 61 malignant by the source class: 8.8% of the 834 benign and 12.7% of the 482
malignant samples. Of the 28 skips, 19 are on samples the source class calls malignant, 9 benign.
The two samples with both a tumor outline and the answer "no breast disease" are in rank 2. Image
size does not differ between the 134 and the rest of their datasource group.*

Rank 2 holds 89 of the 134 and all 8 of the second kind. Rank 2 is the datasource group that
[DIS-096](DIS-096-epic9-breast-ultrasound-diagnosis-mission-data-sources-reference-standard-benchmark-topics.md) (the epic 9 mission discussion, fact F2) found to be a copy of the public set BUSI. The
public audit list of BUSI (inventory record, Table 5) marks 70 armpit images (27 of them in the
normal folder, so 43 in the benign and malignant folders), 19 images that sit in two class folders,
and 7 needle images. So a part of rank 2's disagreements may be images that the public audit already
calls wrong, not a labeler opinion. Only the fingerprint match
([TASK-402](../../backlog/tasks/task-402%20-%20Epic-9-fingerprint-match-breast-images-of-261023-against-the-downloaded-public-breast-sets-and-the-public-sets-among-themselves-exact-and-near-match-table-in-derived-for-the-epic-8-catalog-origin-of-each-breast-group-as-counts-DEC-168-rule-4.md),
fingerprint match of the 261023 breast images against the public breast sets) can count that.

**G4. Label states of the 2,958 breast samples, by what a training target needs** (count record, Table 9).

| Label state of the sample | Samples | Datasource groups |
|---|---|---|
| Tumor outline and a source class benign or malignant | 1,134 (benign 734, malignant 400) | ranks 2, 4, 5, 7, 8 |
| Tumor outline, no source class | 1,365 | ranks 1, 3, 6 |
| "No breast disease", source class normal or none | 147 (125 and 22) | 7 groups, 216 of all 283 answers in rank 2 |
| Abscess outline | 140 (source class: benign 17, malignant <5, none 122) | 108 in rank 3 |
| Disagreement of the layers (Table 1) | 142 | ranks 2, 4, 5, 7, 8 |
| Skipped task, or tumor outline together with "no breast disease" | 30 (28 and 2) | ranks 2, 4, 5, 8 |

*Table 2. The 2,958 breast samples of dataset version 261023 by label state (strict_v1 presence
policy, sample-label index v2). Each sample is in one row; the rows sum to 2,958.*

**G5. What the public breast sets give** (inventory record). Every public set with a class also has
lesion masks: BUS-BRA 1,875 images (benign 1,268, malignant 607, biopsy, BI-RADS category),
BUSI_WHU 927 (560 and 367), BUS-CoT 11,439, of which 8,621 are left when its copies of BUS-BRA, BUSI
and UDIAT are dropped (about benign 3,042 and malignant 3,643 by subtraction), BrEaST 256 (sealed).
So samples with a class and no outline are rare (the 134 of Table 1), and samples with an outline
and no class are many (1,365). Normal images are few: 147 in 261023, 133 in BUSI (27 of them armpit
images by the audit list), 4 in BrEaST.

**G6. What the code supports today** (`src/sonoai/`). The task form of epics 3 and 7: one per-pixel
softmax with allowed-class sets and a marginalized loss ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md),
epic 1 task definition; [DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md),
epic 7 task form), with the image score as the mean of the 50 highest pixel probabilities
([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3
metrics). Not in the code: an image-level classification head (the model file says "no auxiliary
head"; the task type for classification is declared and has no trainer), a classifier on a lesion
crop, and a target for an outline whose class is unknown (the target builder draws outlines only for
positive classes).

**G7. What the epic 3 runs say about the image score.** In the four epic 3 runs
([DIS-094](../discussions/DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md), what
the four epic 3 runs show) the 50-pixel score found lesions (sensitivity 0.889 to 0.905, n = 440
positives) and failed on specificity (0.440 to 0.671, n = 1,765 negatives, bar 0.90): 88 to 93% of
the false alarms had under 1% of the image predicted. A score made from a few pixels reacts to small
false blobs.

**G8. Literature** (as cited in the public sets and benchmark study; not re-read here). No
head-to-head comparison of one network against two stages was found. Across public sets,
classification from lesion crops transferred better (AUC 0.905, BUS-BRA to BUSI) than from whole
images (0.513, another pair of sets), in one benchmark (DOI 10.3390/diagnostics16101537; different
set pairs, so not conclusive). The cleared product Koios classifies a region the user marks, a
second-stage form. Neither study holds a non-inferiority margin against human readers. None of 95
simple or complicated cysts was malignant in one series (DOI 10.7863/jum.2007.26.1.47).

**G9. How precise the sealed external test set is.** BrEaST has 98 malignant and 154 benign images
(one image per patient). By the Hanley and McNeil formula (DOI 10.1148/radiology.143.1.7063747) the
95% interval of an AUC near 0.85 is plus or minus 0.052, and near 0.90 plus or minus 0.043. Check of
the formula: on BUS-BRA (607 and 1,268 images) it gives plus or minus 0.018 at 0.889, and the case
bootstrap of the human-reader line gave 0.871 to 0.907. The four normal images change nothing.

## Proposal 1: the questions for the labelers (TASK-403)

**Options considered**

- **A. Send the seven questions of TASK-403 as written.** Cheap. But one is answered by the config
  (G1: cyst was not offered), one names a reason the data rules out (G2: the crop), and the question
  on the 142 disagreements asks for a general reason that nobody can give from memory.
- **B. A revised sheet of nine short questions now, and a blind second reading of the disagreeing
  samples later.** The sheet asks only what config and tables cannot answer. The second reading
  shows the labelers the disagreeing samples again, mixed with the same number of samples where the
  layers agree, without the source class and without their first answer. It gives a reason per
  sample and, as a by-product, how often a labeler repeats the first answer (a number the reference
  standard and reader ambiguity topic needs).
- **C. Skip the labelers and treat every disagreement as unknown.** No labeler time. The meaning of
  "tumor" and of "no breast disease" stays unknown, and with it what the outline claim of DEC-168
  (epic 9 mission, claim b) is measured against.

**Recommendation: B**, with the second reading after the fingerprint match of TASK-402, so that
samples the public BUSI audit list already explains (armpit, two class folders) are counted first
and the labelers see only the rest. Best alternative: the second reading now, on all 144 samples;
it wins if the labelers are available only now. Cost to reverse: none for the sheet; the second
reading costs labeler time for about 290 images and one small labeling project on machine01-host.

**The sheet (to be passed on by the user; one line or one choice per answer)**

1. What did you outline as "tumor": any mass you could see (also a simple cyst, also a typical
   fibroadenoma), only solid masses, or only masses that looked suspicious?
2. A simple cyst (black, round, thin sharp wall): tumor outline, "no breast disease", or skipped?
   (There was no cyst label in this labeling project.)
3. What did "no breast disease" mean when you chose it: normal breast tissue; or no lesion that you
   could outline in this image; or the image is not breast tissue?
4. While you labeled, could you see the file name or folder name of the image? In some datasource
   groups it holds the word benign, malignant or normal. If yes, did you use it?
5. Images of the armpit or of a lymph node: tumor outline, "no breast disease", or skipped?
6. What made a lesion an abscess and not a tumor: signs in the image (which ones), or something
   outside the image?
7. When one image showed several lesions, did you outline all of them or the main one? Where did
   the outline run: on the edge of the dark lesion, or around the bright rim and the shadow too?
8. When did you skip a task? (28 tasks were skipped, 19 of them on images that the datasource calls
   malignant.)
9. Could you give a level of suspicion (as a BI-RADS category does, 2 to 5) in a later labeling
   pass? What is your training in breast ultrasound?

*Changes against the seven questions of TASK-403: its question 2 (was a cyst label offered) is
answered by the config and became sheet question 2; its question 4 (the reason for the 142
disagreements) became sheet question 3 and the second reading; sheet questions 7 and 8 and the
second half of 9 are new, from the count record and the new count.*

**Two questions only the user can answer** (not for the labelers): how many labelers gave the breast
labels and with what training; and when. The tables do not hold it (G2).

## Proposal 2: the model task definition and disease scope (TASK-404)

Written out as rules in DEC-171 (epic 9 model task definition and disease scope, proposed). The
choices, with the options behind each:

**2a. The form of the model.**

- **A. One model, one per-pixel softmax with the classes background, benign lesion, malignant lesion
  and abscess, and allowed-class sets** (the form of epics 3 and 7, G6). The outline is every pixel
  that is not background. The malignancy score is pooled over the predicted lesion (the share of
  malignant probability in it), not the mean of the 50 highest pixels. New code: a target for an
  outline with unknown class (inside the outline the allowed set is benign or malignant) and the
  pooled score. Small.
- **B. One model with two heads:** a lesion outline with no class, and a malignancy head that pools
  the backbone's features under the lesion mask. New code: the head, its loss, a trainer, the
  scoring. Medium; nothing of it exists (G6).
- **C. Two stages:** an outline model with no class, then a separate classifier on the lesion crop.
  New code: a crop dataset, a classification trainer, the chain of the two. Largest; two models to
  tune; an error of the first stage goes into the second. It is the form with the best transfer
  evidence (G8) and the form of the cleared product Koios.

**Recommendation: A first, C as the named fallback, B not built.** Reasons: (1) A uses all the
labels with the least new code: the 1,365 outlines with no source class train the outline and leave
the class open, which is what allowed-class sets are for; (2) in A the class is decided on the
lesion's own pixels, so it is close to a crop classifier and far from a whole-image classifier, the
form that transferred worst (G8); the pooled score avoids the failure of the 50-pixel score (G7);
(3) B costs more code than A and has no evidence that A lacks. Fallback rule, fixed before any run:
if the outline of A meets its level and the malignancy AUC misses the bar on the held-out datasource
groups, the next step is C on the outlines of A, not a change of A. Best alternative: C from the
start; it wins if the user wants numbers that are directly comparable with published crop
classifiers and cleared products from the first run. Cost to reverse: low; the datasets, splits and
outline training are the same for A and C.

This departs from one starting recommendation of DIS-096 (the epic 9 mission discussion, Table 4,
training model row: "the same model with an added image-level head"). That row belongs to
[TASK-407](../../backlog/tasks/task-407%20-%20Decide-epic-9-training-model-choice-backbone-and-decoder-a-classification-head-on-the-lesion-start-from-the-pretrained-backbone-or-an-ultrasound-model-that-has-seen-the-public-sets-DEC-168.md)
(decide: training model choice), which keeps the backbone and decoder question.

**2b. The training target per label state** (Table 2 gives the counts).

| Label state | Outline target | Malignancy target | Scored for malignancy |
|---|---|---|---|
| Tumor outline and source class benign or malignant (1,134, and the public sets) | inside the outline: that class | that class | yes |
| Tumor outline, no source class (1,365) | inside the outline: benign or malignant allowed | open | no |
| "No breast disease", source class normal or none (147), normal images of public sets | all background | none (no lesion) | no; scored for "lesion present" |
| Abscess outline (140) | inside the outline: abscess | none; the source class of these samples is not used | no |
| Disagreement of the layers (142), skipped (28), contradicting answers (2) | not trained | not trained | no; counted apart |

*Table 3. Proposed training target per label state of a sample (rule 3 of DEC-171, the proposed
epic 9 task definition). "Open" means the loss accepts either class.*

Options for the 142 disagreements: train them as the source class says (a class with no outline),
train them as the labelers say (normal), or leave them out. **Recommendation: leave them out of
training and of every score until the reference standard and reader ambiguity topic
([TASK-410](../../backlog/tasks/task-410%20-%20Decide-epic-9-reference-standard-and-reader-ambiguity-what-each-label-layer-is-worth-samples-where-source-and-labelers-disagree-BI-RADS-as-an-ordered-side-target-candidate-sets-an-uncertain-band-DEC-168.md),
decide: reference standard and ambiguity) decides**; they are 4.8% of the samples, and either use
writes one layer over the other, which rule 2 of DEC-168 (three label layers, kept apart) forbids.

**2c. Normal images are not negatives of the malignancy score.** The malignancy score is tested on
lesions only (benign against malignant, claim a of DEC-168). A normal image tests "lesion present",
which is reported with no bar. Reason: normal images are few and tied to one datasource group
(G5), and counting them as easy negatives would raise the AUC without showing anything about
lesions.

**2d. Abscess.** Options: its own class in the softmax, trained and reported with no bar; or merged
into one lesion class; or left out. **Recommendation: its own class**, since rule 7 of DEC-168
(output and provisional bar) reports abscess with no bar, a fourth channel costs nothing in form A,
and merging it would teach the model that an abscess is a tumor. Every abscess result is reported
with the warning of the count record: 108 of 140 abscess samples are in the one datasource group
whose images are all 128 by 128 pixels, so image size is a shortcut.

**2e. The scored unit is the image.** One malignancy score per image. In an image with several
outlines, every outline takes the image's class; such images (17 in BUSI, 410 in BUS-CoT, at most 10
in BrEaST) are counted and reported apart. The exact scores and the formula of the pooled score
belong to [TASK-406](../../backlog/tasks/task-406%20-%20Decide-epic-9-metrics-malignancy-score-and-final-bar-the-high-sensitivity-operating-point-intervals-over-patients-and-sources-outline-score-results-per-reference-type-DEC-168.md)
(decide: epic 9 metrics).

**2f. Lesion types and a BI-RADS output: not opened now.** Only three type counts exist: in BUS-CoT
fibroadenoma 1,047 images, invasive breast carcinoma of no special type 896, cyst 387; 62 of its 108
type names have fewer than 50 images; 261023 has no type label and its labelers were offered no
cyst label (G1). All typed lesions come from one public set that is itself a mixture. **Recommendation:
keep stage 1 (rule 9 of DEC-168, disease scope in stages) and open a later stage only when two
conditions hold: stage 1 has a result on held-out datasource groups, and a count shows a type with at
least 100 lesions in each of at least two datasource groups** (Assumption: the two numbers are this session's). The count is a small data task on the
BUS-CoT type field per datasource inside BUS-CoT. A BI-RADS category as an output is not part of
stage 1; its use as an ordered side target is a question of TASK-410 (decide: reference standard and
ambiguity).

## Proposal 3: the seven research questions, by Decide task

The numbers are those of the question list the data tasks returned (not committed). Each is now a
note on its Decide task, as a proposal for that topic's session.

| No. | Question | Decide task | Recommendation |
|---|---|---|---|
| 1 | BUS-CoT (public set, 11,439 images from 11 datasources) holds copies of BUS-BRA, BUSI and UDIAT (2,818 images): drop them, or keep BUS-CoT whole as one datasource group? | [TASK-405](../../backlog/tasks/task-405%20-%20Decide-epic-9-dataset-preparation-and-splitting-public-sets-admitted-for-training-the-source-class-of-261023-as-a-table-joined-sources-leave-one-source-out-and-patient-grouping-duplicates-where-the-mixed-pool-is-stored-DEC-168.md) (decide: dataset preparation and splitting) | Drop the three copies, and go one step further: treat each remaining datasource inside BUS-CoT as its own datasource. Kept whole, rule 4 of DEC-168 (datasources that share an image form one datasource group) would join BUS-CoT, BUS-BRA, BUSI, UDIAT and rank 2 of 261023 into one datasource group that holds all 11,439 BUS-CoT images, and BUS-BRA could never be held out alone. The datasources made of web and paper figures (5,121 images) are training-only at most |
| 2 | BUS-BRA: its shipped test folds (by case) with validation made by case, or its shipped validation flags (by image; 201 to 245 cases on both sides)? | TASK-405 | By case, never the shipped flags. In epic 9's own runs BUS-BRA is one datasource group, wholly in or wholly out; the shipped test folds are needed only for the comparison with published numbers ([TASK-409](../../backlog/tasks/task-409%20-%20Decide-epic-9-benchmark-the-sealed-external-set-and-its-download-published-results-under-matching-splits-open-weight-models-on-machine01-the-reader-line-from-BI-RADS-against-biopsy-the-BUSI-leak-report-DEC-168.md), decide: benchmark) |
| 3 | Two samples of 261023 carry both a tumor outline and "no breast disease" | TASK-410 (decide: reference standard and ambiguity) | Unknown for both outputs: not trained, not scored (Table 3); they go into the second reading of Proposal 1 |
| 4 | BUSI copies: the audit list gives 153 duplicate groups holding 346 images (193 beyond the first of each); the literature study says 155 copies. Which number, and the later analysis of what copies do to a random split | TASK-409 (decide: benchmark); the preparation part to TASK-405 | Work with the list, not a count: the 153 duplicate groups are the unit (a group never in two splits; one image per group in training). Report 153 groups, 346 images, 193 removable as our own count; quote "155 (19%)" only as published and not reproduced. Run the leak analysis once the stage 1 pipeline exists; it is a few short runs on 780 images |
| 5 | BUS-CoT: 10,019 lesion boxes against a stated 11,850; 108 type names against a stated 99 | TASK-405 | Not a blocker for stage 1, which uses the masks (9,855) and the benign or malignant field, not the lesion count or the type names. Count what is used: images with a mask and a class, after dropping the copies and the frames that are not B-mode (Doppler 528, not breast 331, elastography 44). The type names matter only for a later stage (2f) |
| 6 | BrEaST as the sealed external test set: are the 4 normal images scored; per image or per lesion; is 98 malignant precise enough | TASK-406 (decide: metrics) and TASK-409 | Normals out of the malignancy test (2c). Per image: one image per patient, the class is per case. Precision (G9): plus or minus 0.05, so BrEaST can tell 0.85 from 0.80 and not 0.85 from 0.88. State the sealed-set criterion as "AUC at least the bar, and the lower end of the 95% interval at least the bar minus 0.05" |
| 7 | The bar against the human reader of BUS-BRA (AUC 0.889, 95% CI 0.871 to 0.907): a non-inferiority test, or a fixed number; compare at the reader's operating point? | TASK-406 and TASK-409 | Keep the fixed number as the bar on every held-out datasource group, and add the paired comparison with the set's own human reader as a second, reported line, not a pass rule, where a BI-RADS category exists. Report specificity at the reader's sensitivity (93.2% on BUS-BRA) next to the 0.95 point |

*Table 4. The seven research questions of the first epic 9 data tasks, the Decide task each belongs
to, and this session's recommendation. Nothing is decided; each topic session decides.*

Why question 7 gets "reported, not a pass rule": the human reader of BUS-BRA saw the examination,
not one image; the set holds only biopsied cases, and the category is part of why a case was
biopsied; a category has four steps, so its AUC is coarse; and no margin is in the literature
studies (G8), so a margin would be this project's own choice (0.05 is a starting assumption). On
BUS-BRA as a held-out datasource group (1,064 cases) a paired difference is narrow enough to test
such a margin; on BrEaST it is not (G9).

## Conclusion

The user answered on 2026-12-03, after reading this record, and on 2026-12-04 for the part left open.

- **Proposal 1 (questions for the labelers): option C.** No sheet and no second reading; every
  disagreement is unknown. Recorded as rules 1 to 3 of
  [DEC-172](../decisions/DEC-172-epic9-no-labeler-questions-disagreements-unknown-research-answers.md)
  (epic 9: no questions to the labeler, disagreements unknown, answers to the seven research
  questions; accepted). This is not the session's recommendation (option B); what it costs is in
  the consequences of DEC-172.
- **The two questions only the user could answer.** One labeler gave the breast labels of 261023;
  the labeler's main field is abdominal ultrasound, with long experience. The date is not recorded.
  The user asked whether it matters: not for any decision here. It would matter for the methods
  text of a report (the labeling period) and if the label guide had changed during the labeling.
- **Proposal 2, 2a (form of the model): the recommendation is accepted.** One model with one
  per-pixel softmax and allowed-class sets, the malignancy score pooled over the predicted lesion,
  the two-stage form as the fallback, no model with an added classification head (rules 1, 2 and 7
  of DEC-171, the epic 9 task definition).
- **Proposal 2, 2b (training target per label state).** The user's remark: some cases no longer
  apply, because the disagreeing samples are skipped. Read by the session as: the last row of
  Table 3 and the three options under it are settled (left out, by rule 2 of DEC-172, and no longer
  waiting for the reference standard and reader ambiguity topic); the other four rows stand. Rule
  3 of DEC-171 is reworded to match. The 28 skipped tasks stay with that topic.
- **Proposal 2, 2c to 2f** (normal images are not negatives of the malignancy score; abscess as its
  own class with no bar; the image as the scored unit; lesion types and a BI-RADS output not opened
  now): accepted by the user on 2026-12-04, as written. DEC-171 is accepted with that.
- **Proposal 3 (the seven research questions): all seven recommendations are accepted**, recorded
  as rules 2 and 4 to 10 of DEC-172. One recommendation changes with option C: the 2 samples of
  question 3 are unknown and are not read again.

## Open questions

- Answered 2026-12-03: who labeled the breast samples (Conclusion).
- Whether rank 2 of 261023 is BUSI image by image, and how many of its 97 disagreements are on the
  audit list (after TASK-402, the fingerprint match). With option C this no longer feeds a second
  reading; it would only describe the 97 samples that rule 2 of DEC-172 leaves out.
- Answered 2026-12-04: Proposal 2, 2c to 2f (Conclusion).
- The exact formula of the pooled malignancy score, and the level the outline must meet for the
  fallback rule of 2a (TASK-406, decide: metrics).
- Cysts are benign and easy: a benign class rich in simple cysts raises the AUC. Whether the
  malignancy AUC is also reported without cysts, where the type is known (TASK-406).
- Not counted: the BrEaST lesion types and BI-RADS categories, the BUS-CoT type counts beyond the
  three largest, images with several lesions in BUS-BRA and BUSI_WHU.
