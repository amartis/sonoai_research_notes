---
id: DIS-096
title: Epic 9 - breast ultrasound diagnosis - mission, data sources, reference standard, benchmark, topics
status: concluded
created: 2026-12-03
outcomes: [DEC-168]
related: [DEC-053, DEC-063, DEC-066, DEC-100, DEC-108, DEC-112, DEC-117, DEC-140, DEC-141, DEC-142, DEC-143, DEC-144, DEC-147, DEC-150, DEC-159, DEC-161, DIS-093, DIS-094]
---
# DIS-096: Epic 9 - breast ultrasound diagnosis

## Question

The user (2026-12-03) opened a ninth research epic: "the whole point of epic 9 is breast ultrasound
diagnosis". The request to the research assistant session: think of problems to dig into, research
them, write the epic page, the decisions and the board tasks, and report the important choices. The
user named five topics of interest, and noted that they are related:

1. what other diseases there are (beyond what dataset version 261023 labels);
2. how to make the most of 261023 and of public datasources, downloaded and to be downloaded
   (epic 2, the Roboflow Universe scraper; epic 4, public ultrasound datasets; epic 8, the data
   catalog);
3. how to handle the ambiguity of ultrasound diagnosis, if there is any in this epic (as the
   [epic 5 literature study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md)
   on liver disease as a continuum did);
4. benchmarking: against other datasets, a public leaderboard, and human performance;
5. what is unique about this epic against the other training epics, and the strategy.

What has to be settled now: the mission (what the model outputs, what is claimed, which data may
be used for what) and the list of topics. The answers inside each topic are for later sessions.

This record was written by a research assistant session (`/assist`, theory mode). The mission in
[DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md) (epic 9 mission) is
**proposed**: the user has not yet said yes.

## Facts checked

How the facts were found, on 2026-12-03: five agents (Sonnet) worked for this session. One counted
the breast labels of 261023 from its tables, through code, in the plain style on machine01 (tables
only; no image was opened). Two read the committed records. Two wrote literature studies, with
every source checked against an index record:
[clinical study](../literature/epic9-breast-ultrasound-clinical-study.md) (breast diseases on
ultrasound, reader agreement, human performance; about 63 sources, abstracts read) and
[public sets and benchmark study](../literature/epic9-breast-ultrasound-public-sets-benchmark-study.md)
(public breast sets, their known data problems, benchmarks, open models, cleared products; 30
sources). Numbers from papers are as the source states them; none was reproduced.

### F1. What 261023 holds for breast

All counts are samples on sample-label index v2
([DEC-101](../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), labeling-group skip),
presence policy strict_v1 ([DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md),
first presence policies of 261023), n = 2,958 breast samples, one sample per image. All come from
one labeling project (project 29, "Breast Diseases") and lie in 8 datasource groups (sizes 781,
722, 500, 261, 250, 228, 159, 57).

| Class | Meaning of the label | Positives | Groups with positives | Share in the largest group | Positives in a 15% whole-group test part: median (5th to 95th percentile) |
|---|---|---|---|---|---|
| `breast_tumor` | an outline of a breast lesion mass; not split into benign and malignant | 2,512 (2,509 with an outline) | 9 | 31% | 575 (392 to 1,002) |
| `breast_abscess` | an outline of an abscess | 140 | 5 | 77% | 13 (0 to 120); under 10 in 43% of draws |
| `breast_disease_no` | the labeler's answer "no breast disease" | 283 (281 clean negatives) | 7 | 76% | 25 (0 to 233); under 10 in 16% of draws |

*Table 1. The three breast classes of 261023 that hold samples, strict_v1, index v2. The last
column is a simulation by the counting agent: 2,000 random draws of whole datasource groups up to
at least 15% of the 2,958 samples, seed 0. `breast_cyst` exists as a label name and was never
given (0 samples).*

- **No diagnosis label from the labelers.** 261023 has no benign or malignant label, no BI-RADS
  category (Breast Imaging Reporting and Data System, the standard graded report category for
  breast imaging), no lesion type other than tumor and abscess, and no breast organ label.
- **True breast normals are 283.** The loose_v1 policy gives thousands more negatives (4,320 for
  tumor), but 3,899 of them are images of other organs checked in another labeling project.
- **No overlap and no second reading.** No sample has both a tumor and an abscess outline, and
  the breast project shares no sample with any other labeling project. So 261023 holds no
  two-reader measure for breast, unlike the liver labels.
- **Abscess is tied to its source.** 108 of the 140 abscess samples lie in one group, in which
  every image is 128 by 128 pixels (the group also holds 392 tumor samples of that size).
- **No patient, exam or device column.** The datasource group is the only stand-in for source.
- **No exact duplicate.** The 2,958 samples have 2,958 distinct pixel hashes (`np_md5_c3_current`),
  across and inside groups. Re-saved or resized copies would not show in this check.

### F2. The breast groups of 261023 are partly copies of public sets, and carry the source's class

From the path columns of the sample table (aggregates only; no name is repeated here):

- In 5 of the 8 groups the path of a sample holds the class the source gave it: 1,449 samples
  (benign 834, malignant 482, normal 133). The other 3 groups (1,509 samples) carry no class word.
- One group (722 samples) is, by a clear naming sign, a copy of BUSI (the public Breast Ultrasound
  Images set, 780 images). Two more groups have weak signs of a public origin. The largest group
  (781 samples) and two others show no sign.
- The source's class and the labelers of 261023 do not always agree (Table 2).

| Class word of the source, in the path | n | tumor outline | abscess outline | "no breast disease" | other (both, skipped, unknown) |
|---|---|---|---|---|---|
| benign | 834 | 734 | 17 | 73 | 10 |
| malignant | 482 | 400 | <5 | 61 | 20 |
| normal | 133 | 8 | 0 | 125 | 0 |
| none | 1,509 | 1,365 | 122 | 22 | 0 |

*Table 2. The class the source gives a 261023 breast sample (read from its path) against the
label state the 261023 labelers gave it (strict_v1, index v2), n = 2,958. 134 samples that the
source calls benign or malignant were labelled "no breast disease", and 8 that the source calls
normal carry a tumor outline.*

Reading: a benign or malignant class exists for 1,316 of the 2,958 samples (44%), but it is the
source's class, of unknown reference standard per source, not a label of this project. Which
public set each group comes from is not settled by names; a fingerprint match settles it.

### F3. Public breast sets the project has, and candidates

| Set | Images / patients | Labels | Reference standard | State |
|---|---|---|---|---|
| BUS-BRA ([record](../../docs/datasets/public/bus-bra.md)) | 1,875 / 1,064 | benign 1,268, malignant 607; BI-RADS 2, 3, 4, 5 = 562, 463, 693, 157; lesion masks; 5-fold and 10-fold lists | biopsy | downloaded, extracted; licence CC BY 4.0 |
| BUSI, Kaggle copy ([record](../../docs/datasets/public/busi-breast-kaggle.md)) | 780 / stated 600 | normal 133, benign 437, malignant 210; masks | not stated | downloaded, extracted; a re-upload; also inside 261023 (F2) |
| BUSI_WHU ([record](../../docs/datasets/public/busi-whu.md)) | 927 / 816 (study) | benign, malignant; masks | not stated | downloaded, extracted; class counts not yet read |
| BUS-CoT ([record](../../docs/datasets/public/bus-cot.md)) | stated 11,439 / 4,838 | 99 histopathology categories, BI-RADS, reasoning text | histopathology | downloaded, not extracted; the archive holds 47,266 image files, which does not match the stated count |
| Chinese report set, breast part ([record](../../docs/datasets/public/chinese-us-reports-li2024.md)) | 8,086 / 4,035 report numbers | free report text, no class | the report | downloaded, not extracted; agents may not read the report text |
| BrEaST (not downloaded) | 256 patients, 5 scanners | benign, malignant, BI-RADS category and descriptors, 33 histology types, masks | biopsy or follow-up for every case | open on TCIA (The Cancer Imaging Archive), CC BY 4.0 |
| BUS-UCLM (not downloaded) | 683 / 38 | normal, benign, malignant; masks | not stated | open, CC BY 4.0; only 38 patients |
| UDIAT "Dataset B" (not downloaded) | 163 | benign, malignant; masks | not stated | licence agreement on request |

*Table 3. Public breast ultrasound sets: the five downloaded under epic 4 (public ultrasound
datasets; [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md),
disease-label sets in the common box public folder) and the three most useful candidates. Sources:
the dataset records and Table 1 of the public sets and benchmark study, which lists more.*

- No public set has been used in a training run. Every training epic so far says "training uses
  261023 only" (rule 8 of [DEC-144](../decisions/DEC-144-epic7-mission-gallbladder-diseases.md),
  the epic 7 mission; rule 5 of [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md),
  the epic 6 mission).
- **BUSI as published is unsafe as a test set.** An audit lists 155 copied images of 780 (19%), 70
  images of the armpit, at least 19 questionable labels and 8 images in both the benign and the
  malignant folder (letter in Data in Brief, PMC10293973). BUSI has no patient id. In 1,000 random
  70/15/15 splits, 32.5% of test images had a duplicate or same-patient image in training (arXiv
  2603.01295).
- **Open point on BUS-BRA.** A 2026 benchmark (DOI 10.3390/diagnostics16101537) counted 1,875
  patient ids for its 1,875 images, against 1,064 patients on the set's own page. If the id is per
  image, the shipped fold lists may not be by patient. The set's own case table settles it.
- Epic 2 (Roboflow Universe scraping) has breast queries in its query list, and none of them has
  been run: 0 of the 171 query records of its first index run (in progress, read on 2026-12-03)
  hold a breast word. Its catalog of 808 datasources stores class names with a count per class,
  the annotation type, the licence and the image count of each datasource. 6 of the 808 are
  breast datasources, found by other queries (10,417 stated images, the largest 5,492): 5 with
  image-level classes and 1 with boxes, none with outlines; 3 have a benign and a malignant
  class, 1 has BI-RADS grades 3 to 5 as classes, 1 has lesion types (cyst, abscess, tumor,
  normal); all CC BY 4.0. None states a biopsy reference or a patient id; 1 has the class sizes
  of BUSI (a likely copy). The ultrasound check, the fingerprints and the duplicate removal of
  epic 2 have not run on any datasource. So what Roboflow Universe holds for breast is not
  known yet. Epic 8 (data catalog) lists the epic 4 sets as sources and holds no counts yet.

### F4. Clinical facts (from the clinical study; abstracts read)

- **"Benign" and "malignant" are each many diseases.** In 9,087 biopsied women with a benign
  result, 67% had non-proliferative lesions, 30% proliferative lesions without atypia and 4% atypia
  (Hartmann 2005, DOI 10.1056/nejmoa044383). Cyst, fibroadenoma, phyllodes tumour, papilloma, fat
  necrosis, mastitis and abscess are benign findings; ductal carcinoma in situ and the invasive
  carcinomas are malignant (study section A).
- **BI-RADS is an ordered, graded reader label.** Readers agree only moderately on the final
  category: kappa (agreement beyond chance; 0 is chance, 1 is perfect) 0.28 to 0.61 in four
  studies of 63 to 267 lesions; the margin descriptor is weakest (0.26 to 0.40). The split of
  category 4 into 4A, 4B and 4C is not reproducible: cancers were 6% of 4A lesions in one study
  (n = 94) and 26% in another (n = 150) (study section C.1).
- **The reference standard moves too.** 25.9% (95% interval 22.5 to 29.5) of ductal carcinoma in
  situ found at core biopsy held invasive cancer at excision, over 7,350 cases (Brennan 2011, DOI
  10.1148/radiol.11102368); some benign labels rest on 2 years of follow-up, not on tissue.
- **Some pairs cannot be told apart on B-mode:** fibroadenoma against phyllodes tumour, a
  benign-looking triple-negative cancer (33 of 315 cancers in one study), granulomatous mastitis
  against carcinoma (study section C.2).
- **Human performance.** Ten radiologists reached an AUC (area under the receiver operating
  characteristic curve; 0.5 is chance, 1 is perfect) of 0.924 on the reader set of Shen 2021 (DOI
  10.1038/s41467-021-26023-2); 15 readers reached 0.83 alone and 0.87 with decision support on 900
  lesions (Mango 2020, DOI 10.2214/ajr.19.21872).

### F5. Benchmarks, open models, products (from the public sets and benchmark study)

- **No active public leaderboard** for 2D breast ultrasound was found. The closest are a challenge
  with a private test set (UUSIC25; the winner's breast malignancy AUC 0.837) and BreastMNIST, which
  is BUSI at 28 pixels with a random split.
- **Published numbers fall across sets.** One 2026 benchmark over BUSI, BUS-UCLM, BUS-BRA and BrEaST
  reports a mean AUC of 0.801 inside a set against 0.719 across sets; best transfer 0.905 (BUS-BRA
  to BUSI, lesion crops), worst 0.513 (DOI 10.3390/diagnostics16101537). Papers with a random image
  split of BUSI report about 0.97.
- **Open-weight ultrasound models have seen the public sets.** UltraSam, USFM, OpenUS, SAMUS,
  UniUSNet and BUVFM were all pre-trained on BUSI, most also on BUS-BRA or UDIAT.
- **Cleared products.** Koios DS for Breast: standalone AUC 0.882, reader AUC 0.836 to 0.873 over
  15 readers and 900 cases (FDA summary K190442); a later version reports 0.945 with sensitivity
  0.976 and specificity 0.632 (K242130). BU-CAD: standalone 0.8203 (K210670). Their test sets are
  private.
- The project's market study counts 7 companies with a US clearance in "breast and thyroid" and
  calls the breast market crowded
  ([market study, version 2](../literature/market-strategy-ultrasound-ai-study-v2.md) and its notes).

### F6. What the other training epics show

- The four epic 3 runs (spot liver diseases) missed their bar on specificity: 0.44 to 0.67 against
  a bar of 0.90 for "any spot class", with a validation-minus-test gap of up to 0.31. The analysis
  in [DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md) (what the four
  epic 3 runs show) names lesions lying in very few datasource groups as a cause. Breast has 8
  groups, and 76% of its normals in one.
- Defaults a new epic inherits are listed in the per-topic table below.

## What is unique about this epic

1. **The diagnosis label is not in the project's own labels.** In every other training epic the
   labelers of 261023 gave the target. Here they gave lesion outlines; benign and malignant come
   from the sources. So the epic has to decide what a source's class is worth, per source.
2. **A stronger reference than a reader exists.** BUS-BRA, BrEaST and BUS-CoT carry biopsy or
   histopathology results. The claim can be "the score separates biopsy-proven benign from
   malignant", not only "the model agrees with readers".
3. **A human reference on the same cases is free.** BUS-BRA and BrEaST hold a reader's BI-RADS
   category next to the biopsy result. The category, read as a score against biopsy, gives a
   reader's operating points on the very cases the model is tested on.
4. **The public record is large, and unreliable.** Many papers and products report numbers, but
   the most used set has duplicates, no patient ids and leaking random splits (F3). Data hygiene
   (matching, grouping by source and patient) is a result of this epic, not only a precondition.
5. **Many small sources from many devices and countries.** The unit of generalisation is the
   whole source (a public set or a datasource group), and a test part is a whole source.
6. **Own data and public data overlap.** At least one group of 261023 is a public set (F2), so a
   public set is not an outside test until the match says so.
7. **The market is crowded** (F5). What the project would add is not decided by this record.

## Options considered

- **A. Lesion finding on 261023 only** (as epic 3 and epic 7): outline tumor and abscess, an
  image score "lesion present", trained and tested on 261023's 8 groups. Pros: keeps "training uses
  261023 only"; code exists. Cons: it is not diagnosis; 283 normals with 76% in one group make the
  specificity side as weak as epic 3's (F6); abscess cannot hold a bar.
- **B. Malignancy score on public sets only**, with 261023 left out. Pros: clean reference labels.
  Cons: wastes 2,509 outlined lesions, more than any public set's masks; the BUSI copy inside
  261023 still has to be handled.
- **C. One pool, two outputs (proposed).** Train on 261023's breast samples and on admitted public
  sets together: a lesion outline for all of them, and a malignancy score where a source gives the
  class. Test on whole sources not seen in training, with at least one biopsy-referenced public set
  sealed. Pros: uses every label; the claim is against biopsy; fits F2. Cons: the first epic that
  trains on public data (needs the user's yes); labels of mixed quality need per-source rules;
  licences of public sets bind a later product use (commercial use is still an open question of
  point 4 of [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic
  4 mission).
- **D. A BI-RADS category model** (an ordered category 2 to 5 as the main output). Pros: matches
  how radiologists report. Cons: the category is a reader's judgement with kappa 0.28 to 0.61 (F4);
  only BUS-BRA, BrEaST and BUS-CoT carry it. Kept as an auxiliary output inside option C, to be
  decided in the reference standard and ambiguity topic.

## Discussion points per topic

Seven topics, each for its own session, as epics 5 to 7 do
([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic).
The last column is this session's starting recommendation, not a decision.

| Topic (board label) | Questions | Reference answers of other epics | Starting recommendation for epic 9 |
|---|---|---|---|
| Model task definition and disease scope (`topic-task`) | Outputs: lesion outline, malignancy score, lesion-present score; one model or two stages (find the lesion, then classify the lesion crop); abscess and normal as side classes; lesion types beyond benign and malignant (cyst, fibroadenoma, carcinoma types) | Epic 3 and 7: one softmax with allowed-class sets, image score from the pixel output ([DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md), epic 7 task form) | Stage 1: outline plus benign-against-malignant. Abscess and "lesion present" reported with no bar. Lesion types only after the count of the BUS-CoT categories, as a later stage |
| Dataset preparation and splitting (`topic-data`) | Which public sets are admitted for training; the source class of 261023 as a label (a new table); fingerprint match and merged sources; split by whole source and by patient inside a source; duplicates and the BUSI audit list; burned-in callipers, text and Doppler frames; where a mixed pool is stored for training | Whole datasource groups, about 15% test and validation ([DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md), epic 3 split); match public sets first (rule 6 of DEC-161, the epic 6 mission) | Leave-one-source-out over the sources with enough lesions of both classes; one biopsy-referenced set sealed; a source's class is used only with its reference standard recorded |
| Metrics (`topic-metrics`) | Main score and bar for malignancy; the operating point (high sensitivity, as in triage); intervals over patients and over sources; outline score; what is reported per reference type | Sensitivity at least 0.80 and specificity at least 0.90 at a validation threshold ([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics) | AUC per held-out source with a 95% interval; specificity at the threshold that gives 0.95 sensitivity on validation; a bar from the reader numbers of F4, not epic 3's |
| Training model choice (`topic-model`) | Backbone and decoder; a classification head on the lesion; start from the pretrained backbone or an ultrasound model that has seen the public sets | DINOv3 ConvNeXt-B with a U-Net-style decoder, from the pretrained backbone ([DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), epic 7 model) | The same model with an added image-level head; no ultrasound-pretrained start (they have seen the test sets, F5) |
| Optimisation (`topic-optim`) | Balancing across sources of very different size; augmentation for small and resized images (128-pixel group); seeds; number of leave-one-source-out runs | Epic 3 recipe ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model and recipe), about 1.80 US dollars per 20-epoch run on RunPod | Epic 3 recipe, sampling balanced per source; one seed per held-out source first |
| Benchmark (`topic-bench`) | Which set is sealed; published results under matching splits; open-weight models run locally; the reader line (BI-RADS against biopsy on the same cases); product and reader numbers as context; a report of the leak effect on BUSI | An independent report with no bar ([DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), epic 7 benchmark) | BrEaST sealed if the match shows it is not in 261023 (it needs a download under epic 4's rules); BUS-BRA's shipped folds for the comparison with published numbers; reader line from BUS-BRA |
| Reference standard and reader ambiguity (`topic-ambig`, new) | What each label layer means (labelers' outline, source class, BI-RADS category, histology); the 142 samples where source and labelers disagree (Table 2); BI-RADS as an ordered auxiliary target and at which steps it is scored; candidate sets for pairs B-mode cannot separate; an "uncertain" output band; results by reference type | Allowed-class sets ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md), epic 1 task definition); epic 6's grading variability topic (open) | Keep the layers apart; score BI-RADS only at the steps readers reproduce (2 to 3 against 4 to 5), never 4A to 4C; ask the labelers what "tumor" covered before any rule |

*Table 4. The seven proposed topics of epic 9, their questions, the answers other epics gave, and
this session's starting recommendation. Nothing in the last column is decided.*

How the user's five topics map: "other diseases" is in the task definition topic; "max use of the
dataset and public datasources" is the dataset preparation topic plus the match and inventory
tasks; "ambiguity" is its own topic; "benchmarking" is its own topic; "unique aspect and strategy"
is the section above and the mission.

## Conclusion

Accepted by the user on 2026-12-03: option C, as [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md)
(epic 9 mission). The epic page is
[epic9-breast-ultrasound-diagnosis.md](../epics/epic9-breast-ultrasound-diagnosis.md).

Board tasks created with this record (labels `epic9`, milestone m-1; the IDs are on the epic page):
three data tasks that every option needs (the breast count record on 261023, the inventory of the
downloaded public breast sets, the fingerprint match), one task with questions for the labelers of
the breast labeling project, and one "Decide" task per topic of Table 4.

The user's answer (2026-12-03): the decisions of DEC-168 are accepted, the bar of rule 7 as
provisional; the epic goes on to train its own model; the human-reader line (rule 10: the BI-RADS
category of a public set's own human reader against its biopsy results) is wanted; the effect of the
copied images of BUSI on a random split is a separate, later analysis. Still asked of the user, since
the acceptance did not name them: the download of BrEaST (rule 5), unpacking the BUS-CoT archive, and
the table list of the fingerprint match task. The open questions below are carried by the board
tasks of the epic.

Words: this record says "source" for what the global glossary calls a datasource (one origin of
images; a public set is one datasource) or, after matching, a datasource group; "test part" for the
test split; and "reader" for a human reader (a physician who interprets the examination). DEC-168
uses the glossary's terms.

## Open questions

- Which public set each of the 8 breast groups of 261023 comes from, and how many 261023 images
  are re-saved copies of public images. The fingerprint match task answers it.
- What "tumor" meant to the labelers of the breast labeling project: were cysts and fibroadenomas
  outlined as tumor, and did the labelers see the source's class.
- Whether the BUS-BRA id is per patient (F3).
- Whether the sources of the five groups with a class word state a reference standard (biopsy,
  follow-up or none).
- Commercial use of the public sets (point 4 of DEC-117, the epic 4 mission) is still open; it
  decides whether a model trained under option C can become a product.
- The priority of epic 9 against epics 3, 5, 6 and 7 was not given. Assumed: the three data tasks
  may start now (they are cheap and use no GPU); training waits for the topics.
- Not verified by the studies: the ACR (American College of Radiology) manual's own malignancy
  ranges per BI-RADS category, a kappa for the boundary between categories 3 and 4A, and whether
  the public sets have callipers or text burned into the images.
