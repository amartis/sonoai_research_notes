---
id: DIS-097
title: Epic 10 - kidney disease ultrasound diagnosis - mission, data, reference standard, benchmark, topics
status: concluded
created: 2026-12-03
outcomes: [DEC-170]
related: [DEC-034, DEC-053, DEC-060, DEC-063, DEC-101, DEC-108, DEC-112, DEC-117, DEC-140, DEC-141, DEC-142, DEC-143, DEC-149, DEC-150, DEC-157, DEC-159, DEC-161, DEC-168, DIS-001, DIS-049, DIS-093, DIS-094, DIS-096, EXP-005]
---
# DIS-097: Epic 10 - kidney disease ultrasound diagnosis

## Question

The user (2026-12-03) opened a tenth research epic: "the whole point of epic 10 is kidney disease
ultrasound diagnosis". The request to the research assistant session (`/assist`): think of problems
to dig into, research them, write the epic page, the decisions and the board tasks, and report the
important choices. The user named six topics of interest, and noted that they are related:

1. what other diseases or gradings can be used, and which products have more market value ("this
   is a research project, so I'm interested in increasing the diagnosis types, not decreasing");
2. how to make the most of dataset version 261023 and of public datasources, downloaded and to be
   downloaded (epic 2, the Roboflow Universe scraper; epic 4, public ultrasound datasets; epic 8,
   the data catalog; epic 9, breast ultrasound diagnosis);
3. credited public datasources as a benchmark, others for training and validation;
4. how to handle the ambiguity of ultrasound diagnosis, if there is any in this epic (as the
   [epic 5 literature study](../literature/epic5-liver-disease-continuum-label-ambiguity-study.md)
   on liver disease as a continuum did);
5. benchmarking: against other datasets, a public leaderboard, and human performance;
6. what is unique about this epic against the other training epics, and the strategy.

What has to be settled now: the mission (what the model outputs, what is claimed, which data may be
used for what) and the list of topics. The answers inside each topic are for later sessions.

This record was written by a research assistant session (`/assist`, theory mode). The mission in
[DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (epic 10 mission)
is **proposed**: the user has not yet said yes.

## Facts checked

How the facts were found, on 2026-12-03: seven agents (Sonnet) worked for this session. One counted
the kidney labels of 261023 from its tables, through code, in the plain style on machine01 (tables
only; no image was opened). One read the committed records. Three looked up the literature, the
public sets and the products, with every source fetched from an index or the source's own page; two
wrote the literature studies from those findings. Abstracts were read, not full papers.

### F1. What 261023 holds for the kidney

Counts use the loose_v1 presence policy on sample-label index v2
([DEC-060](../decisions/DEC-060-first-presence-policies-of-261023.md), first presence policies;
[DEC-101](../decisions/DEC-101-group-skip-and-sample-label-index-v2.md), index v2). A crop is one
image with one box; a datasource group is the unit a split keeps whole.

| Kidney finding label | Crops | Datasource groups | Largest group | Largest three groups | Contested crops |
|---|---|---|---|---|---|
| `renal_calculus` (stone) | 1,903 | 23 | 50.0% | 87.1% | 62 |
| `nephritis` (named "diffuse" in the label set) | 1,507 | 34 | 20.6% | 46.3% | 319 |
| `hydronephrosis` | 1,268 | 25 | 39.4% | 75.0% | 21 |
| `nephrocystosis` (cyst) | 354 | 24 | 38.4% | 69.8% | 9 |
| `renal_carcinoma` | 144 | 16 | 30.6% | 71.5% | 9 |
| at least one of the five | 3,606 | 40 | 37.0% | 66.3% | |

*Table 1. The five kidney finding labels of dataset version 261023: positive crops, datasource
groups with positives, the share of the largest group and of the largest three, and crops where
another labeling task of the same crop disagrees ("contested", posrich_v1 presence policy). Loose_v1
on index v2, 2026-12-03.*

- Each label is an **outline of the finding** drawn by this project's labelers, in five labeling
  projects, one finding each. Stone, cyst and carcinoma outline the lesion; nephritis and
  hydronephrosis outline "the affected area inside the kidney" (label guide, Table 4). No written
  instructions to the labelers survive, so what `nephritis` meant to them is not known.
- **Finding-free kidneys:** 6,214 crops in 42 datasource groups (largest group 19.2%) have a kidney
  outline and all five findings negative. 74 to 77% of these negatives rest on a closed answer (an
  "absent" choice such as `hydronephrosis_absent`); the rest are open (a visited task that left the
  label empty). A crop is negative for a finding only where that finding's labeling project visited
  it.
- **Nothing is graded.** There is no hydronephrosis grade, no echogenicity grade, no stone size, no
  cyst type; no side, view or age; and no patient or examination key in any table.
- Common in practice but not labeled (the project's
  [disease coverage study](../literature/disease-coverage-books-practice-261023-study.md)):
  angiomyolipoma, cyst with solid parts, polycystic kidney, small or deformed kidney.

### F2. Several findings on one image, and the kidney outline is there

- 1,112 of the 3,606 finding crops (31%) carry two or more findings, 375 carry three or more. The
  pairs: hydronephrosis with nephritis 741 (58% of the hydronephrosis crops), hydronephrosis with
  stone 480, nephritis with stone 430, cyst with stone 145, nephritis with carcinoma 86.
- A **kidney organ outline from another labeling project** sits on 3,593 of the 3,606 finding crops
  (99.6%). Inside the finding projects only 175 crops (4.9%) have one. Whether the two outlines
  agree in space was not checked. This changes the starting point of
  [DIS-001](DIS-001-deferred-disease-task-questions.md) (deferred disease-task questions, question
  2) and of board task [TASK-056](../../backlog/tasks/task-056%20-%20Disease-tasks-for-crops-whose-organ-is-not-outlined-kidney-disease-projects.md) (disease tasks for crops whose organ is not outlined), which
  assumed the organ evidence was missing.
- A liver label sits on the same crop for 39 to 58% of the stone, nephritis, hydronephrosis and
  carcinoma crops (15% for cyst).
- **No split fits.** The only split that covers kidney crops is the anatomy split of epic 1
  (upper-abdomen anatomy). Its test split holds 41 hydronephrosis, 82 nephritis, 13 cyst, 40 stone
  and 20 carcinoma crops: too few for a bar.

### F3. Public kidney ultrasound sets

| Public set | Size | Labels | Reference standard | Licence and access | In the project |
|---|---|---|---|---|---|
| URI-CAD (Madrid, 2024; DOI 10.21950/0e0ctf) | 1,985 images, one per case | kidney mask; 2 global and 9 local findings (cyst, hydronephrosis, lithiasis, angiomyolipoma and others), boxes | two nephrologists reading the image, consensus | CC BY-NC 4.0, open | no |
| Open Kidney (Singla and others; arXiv 2206.06657) | 514 images, 514 patients | kidney capsule and three compartments by two sonographers; view; native or transplant | sonographer outlines; no disease label | registration; licence stated differently in the README and the paper | no (left out by [DEC-142](../decisions/DEC-142-epic4-disease-label-public-sets-common-box.md), registration needed) |
| Kidney "stone" and "no stone" (Mendeley, DOI 10.17632/h6jc4xm4py.1) | 9,416 processed images | stone, normal | not stated | CC BY 4.0, open | yes, downloaded 2026-12-01 |
| Abdominal organ set, Dhaka (DOI 10.54718/LZXF6315) | 5,468 images, 563 patients, all organs | organ class; normal or abnormal | two radiologists, separate batches | CC BY 4.0 (a Kaggle copy states another licence) | no |

*Table 2. Public kidney ultrasound sets that could serve epic 10, from the
[public sets, benchmark and products study](../literature/epic10-kidney-ultrasound-public-sets-benchmark-products-study.md).
Sets judged not usable (3D, synthetic, CT, no disease label) are in the study.*

- **No public set has a reference outside the image** (CT, biopsy or a laboratory value), and none
  ships the disease labels of several independent human readers.
- **Gaps:** no public set was found for graded hydronephrosis (Society for Fetal Urology grade),
  chronic kidney disease with a laboratory or biopsy reference, kidney transplant function, kidney
  tumour, or polycystic kidney.
- Epic 2 (Roboflow Universe scraping) has kidney queries in all eight languages
  ([DEC-163](../decisions/DEC-163-epic2-other-organs-four-languages.md), rule 2); no record says the
  kidney part has run, and no kidney datasource count exists yet.

### F4. Clinical facts (abstracts read; sources in the [clinical study](../literature/epic10-kidney-ultrasound-clinical-study.md))

- **Hydronephrosis grade is a reader's judgement, and readers disagree in the middle.** Seven
  readers on 243 infants: kappa 0.34 for the Society for Fetal Urology grade and 0.42 for the
  Urinary Tract Dilation system (DOI 10.1097/ju.0000000000000026). Models reach 51 to 82% exact
  grade and 94 to 98% within one grade (DOI 10.3389/fped.2020.00001; DOI
  10.1016/j.jpurol.2023.05.014).
- **An area index orders the grades.** The hydronephrosis index (100 times the kidney area minus
  the dilated area, over the kidney area) had a mean of 89.3, 83.9, 73.0 and 54.6 for Society for
  Fetal Urology grades I to IV in 1,207 kidneys (DOI 10.1155/2009/960490). So an area ratio from
  two outlines has published support as an ordered severity; it was not shown on outlines drawn
  for another purpose.
- **"Diffuse" parenchymal change is not a diagnosis.** The sonographic appearance did not match
  the disease type in 109 biopsies (DOI 10.1148/radiology.144.1.7089245), and echogenicity grade
  scales differ between papers. No reader agreement figure for cortical echogenicity was found.
- **Stone on ultrasound is weaker than CT.** Pooled sensitivity 70.2% and specificity 75.4% for
  bedside ultrasound against CT in adults (DOI 10.1111/acem.13388). A held-out model result: 73.2%
  and 94.3% on 339 images (DOI 10.3389/fmed.2026.1977903).
- **Chronic kidney disease is defined outside the image** (estimated glomerular filtration rate, or
  biopsy). Echogenicity correlates only weakly with biopsy (r 0.28 to 0.35, DOI
  10.1111/j.1523-1755.2005.00230.x). One model called a filtration rate below 60 with 85.6% accuracy
  against 60 to 80% for nephrologists (DOI 10.1038/s41746-019-0104-2), on one centre's data.
- **Cyst type and mass type need more than B-mode.** The Bosniak classification of cystic masses
  rests on contrast imaging (DOI 10.1148/radiol.2019182646). Small fat-poor angiomyolipoma against
  renal cell carcinoma: test AUC (area under the receiver operating characteristic curve) 0.85 in
  194 patients (DOI 10.1016/j.ultrasmedbio.2022.10.009).
- A 2026 meta-analysis of 31 deep learning studies on kidney ultrasound gives a pooled sensitivity
  of 0.89 and specificity of 0.85, with external validation uncommon (DOI
  10.1080/20565623.2026.2730711).

### F5. Benchmarks and products

- **No challenge or leaderboard with a kidney disease task was found.** The kidney tasks in public
  benchmarks are outline tasks on Open Kidney (capsule Dice about 0.82 to 0.85). The URI-CAD paper
  reports an AUC of 0.874 for healthy against pathological and 0.819 for several pathologies, by
  5-fold cross-validation inside the set, with no fixed test split.
- **Human readers on a public kidney set:** only outline agreement is published (Open Kidney: Dice
  0.93 for the capsule, 0.48 for the cortex between two sonographers).
- **No product with a US clearance diagnoses a kidney disease from ultrasound.** Cleared functions
  are kidney length measurement (GE, K231966), kidney view recognition (GE, K251985) and bladder
  volume (Exo, Clarius, Butterfly). Databases outside the US could not be reached. The project's
  [market study, version 2](../literature/market-strategy-ultrasound-ai-study-v2.md) already rates
  kidney finding flags as a second step with no competitor found.
- **Product value, the lookup agent's ranking (a judgement):** a combined normal-or-abnormal screen
  first, hydronephrosis at the point of care second, graded hydronephrosis follow-up in children
  third, stone detection fourth; cyst and mass triage, chronic kidney disease scoring and kidney
  length last (laboratory tests are cheaper; GE has the measurement).

### F6. What the other epics show

- Epic 1 (upper-abdomen anatomy) outlines the kidney with a Dice of 0.912 on 11 datasource groups
  not seen in training ([EXP-005](../experiments/EXP-005-epic1-six-recipes-seed0.md), six recipes at
  seed 0). Its models were trained on the anatomy split, so they have seen most kidney finding
  crops.
- The four runs of epic 3 (spot liver diseases) missed their specificity bar where lesions lie in
  few datasource groups ([DIS-094](DIS-094-epic3-runs-r1-r4-what-the-scores-show-and-how-to-improve.md),
  what the four epic 3 runs show). Stone has half of its crops in one datasource group (Table 1).
- Epic 6 (hepatic steatosis) uses the brightness of the liver against the kidney. A kidney with
  raised brightness makes that comparison unreliable; no record names this relation yet.

## What is unique about this epic

1. **Several findings on one image.** 31% of the finding crops carry two or more findings, and the
   pairs follow the disease (a stone blocks, the kidney dilates). Epics 3, 7 and 9 give one class or
   one score per image; here each finding needs its own score.
2. **Closed negatives per finding.** Five labeling projects each answered "absent" for their
   finding, so the negatives are strong (about 6,200 finding-free kidneys), unlike breast.
3. **Two outlines on one crop.** The finding outline and the kidney outline come from different
   labeling projects on 99.6% of the finding crops. Their area ratio is a measured quantity, where
   the labels give no grade.
4. **No grade and no patient key.** The grading that the literature studies most (hydronephrosis)
   cannot be trained from 261023, and only the whole-datasource-group split keeps a patient out of
   two splits.
5. **One label of unknown meaning.** `nephritis` has no direct counterpart among ultrasound
   findings, 21% of its crops are contested, and it sits on 58% of the hydronephrosis crops.
6. **Every reference is an image reader.** No label of 261023 and no public set has a CT, biopsy or
   laboratory reference. A claim can only be "agrees with image readers".
7. **A thin public field and an empty product field.** One credited public set with finding labels,
   no leaderboard, no cleared product for a kidney disease. A sound benchmark across datasources
   would itself be new.

## Options considered

- **A. One softmax per image with allowed-class sets**, the task form of epics 3 and 7
  ([DEC-149](../decisions/DEC-149-epic7-task-form-spot-softmax-allowed-sets-cholecystitis-sigmoid-joint.md),
  epic 7 task form). Pros: code exists. Cons: it gives one class per pixel and image; 31% of the
  finding crops carry several findings (F2).
- **B. A normal-or-abnormal screen only.** Pros: first in the product ranking (F5); the simplest
  claim. Cons: it reduces the diagnosis types, against the user's direction, and it hides the
  `nephritis` question inside "abnormal".
- **C. One score per finding, several per image, with outlines; types added in stages (proposed).**
  Pros: fits the labels (F1, F2); "any finding" comes for free as a derived score; a new type is a
  new score, so public sets can add types. Cons: a new task form; rare findings (cyst 354,
  carcinoma 144 crops) cannot hold a bar yet.
- **D. A hydronephrosis grading model** (Society for Fetal Urology grade). Pros: the best-studied
  kidney task. Cons: 261023 has no grade and no public graded set was found (F3). Kept as a research
  question inside option C: the area ratio of the hydronephrosis outline to the kidney outline as an
  ordered measure.
- **E. A chronic kidney disease model.** Pros: the largest disease burden. Cons: its reference is a
  laboratory value or a biopsy, which no table and no public set has; `nephritis` is not that label.
  Out of the mission; named as a gap.

## Second opinion

One Opus agent read the draft of DEC-170 (the epic 10 mission) and the evidence, without this
session's reasoning. It kept the shape (one score per finding, the match first, a sealed external
test set, label layers kept apart) and found six problems. All six changed the draft:

| What it found | Change in DEC-170 |
|---|---|
| URI-CAD holds too few stones for a bar (its paper merged stone and four other rare findings into one "others" class), and its "pathological" covers findings outside the five | rule 6: findings counted from the set's label file and mapped first; a bar on the sealed set only for findings with enough positives; the whole set stays sealed, since its rare types could not be trained from anyway |
| The bar of 0.85 has no direct source, and "any finding" let `nephritis` into a bar | rule 8: the weak sourcing is stated; "any finding" for the bar leaves out nephritis-only crops; mean of per-fold AUC; the validation-minus-test check of epic 3 is kept |
| Folds over whole datasource groups can measure the datasource, not the finding (half of the stone crops in one datasource group) | rule 7: results per datasource group, inside datasource groups and with the largest stone group left out; validation from the training groups; the match before the folds |
| Labeler agreement measured on contested crops is near zero by definition | rule 11: the base is all crops that two labeling tasks answered for the same finding |
| The area ratio cannot be validated: the outlines were not drawn to grade, and no grade exists | rule 10: measured, but an output only after a check against grades by human readers on a sample |
| Stage 2 added almost no trainable disease type, against the user's direction to add types | rules 4 and 10: the two real routes are named (new labels on 261023 crops; scraped Roboflow Universe kidney datasources), and the second is asked of the user |

*Table 4. The six findings of the independent second opinion on the draft of DEC-170 and the change
each one caused, 2026-12-03.*

It also noted that a labeler's kidney outline must not be a model input at test time, or claim (a)
holds only where a human outline exists (rule 7 now says so).

## Discussion points per topic

Seven topics, each for its own session, as epic 9 (breast ultrasound diagnosis) does
([DEC-140](../decisions/DEC-140-epic-status-page-sections-per-topic.md), page sections per topic).
The last column is this session's starting recommendation, not a decision.

| Topic (board label) | Questions | Reference answers of other epics | Starting recommendation for epic 10 |
|---|---|---|---|
| Model task definition and disease scope (`topic-task`) | One score per finding and how outlines are produced for a tiny finding (stone, 0.4% of the crop) and a diffuse one (nephritis, 9.5%); the kidney outline as input, as output, or both; the area ratio as an ordered output; which types stage 2 adds | One softmax with allowed-class sets (DEC-149, epic 7 task form) | Five scores and a derived "any finding" score; finding outlines as a second output; the image alone as input at test time; the kidney outline as a training target, or from a model that has not seen the fold's test groups |
| Dataset preparation and splitting (`topic-data`) | Which public sets are admitted for training; the fingerprint match; rotating whole-group folds; how the half of the stone crops in one datasource group is handled; open against closed negatives; where a mixed pool is stored | Whole datasource groups, about 15% test and validation ([DEC-108](../decisions/DEC-108-epic3-split-test-and-validation-by-whole-groups.md), epic 3 split); match public sets first (rule 6 of [DEC-161](../decisions/DEC-161-epic6-mission-hepatic-steatosis.md), the epic 6 mission) | Folds over whole datasource groups so that every group with findings is tested once; strict negatives for the bar, loose for training |
| Metrics (`topic-metrics`) | Main score and bar per finding; "any finding" with and without nephritis-only crops; intervals over datasource groups; results per datasource group next to the pooled result | Sensitivity at least 0.80 and specificity at least 0.90 ([DEC-112](../decisions/DEC-112-epic3-metrics-image-score-stone-scoring-cirrhosis-bar.md), epic 3 metrics); AUC of at least 0.85 (rule 7 of [DEC-168](../decisions/DEC-168-epic9-mission-breast-lesion-diagnosis.md), the epic 9 mission) | AUC per finding with a 95% interval as the mean over the folds, per datasource group and inside datasource groups; a bar for hydronephrosis, stone and "any finding" only; sensitivity and specificity with the validation-minus-test check of epic 3 |
| Training model choice (`topic-model`) | Backbone and decoder; one head per finding; a start from the pretrained backbone or from an epic 1 checkpoint | DINOv3 ConvNeXt-B with a U-Net-style decoder ([DEC-157](../decisions/DEC-157-epic7-model-dinov3-convnext-b-unet-decoder-pretrained-start.md), epic 7 model) | The same model with one image-level head per finding; no start from an epic 1 checkpoint unless it was trained without the fold's test groups |
| Optimisation (`topic-optim`) | Balancing across datasource groups of very different size and across findings of very different count; loss weights; number of folds and seeds | Epic 3 recipe ([DEC-115](../decisions/DEC-115-epic3-model-balancing-loss-augmentation-precision-length.md), epic 3 model and recipe) | Epic 3 recipe with sampling balanced per datasource group; one seed per fold first |
| Benchmark (`topic-bench`) | The sealed external test set and its download; whether a fixed part of it is opened for training new types; published numbers that are comparable; open-weight models on machine01; a human-reader line when no public set has several readers | An independent report with no bar ([DEC-150](../decisions/DEC-150-epic7-benchmark-independent-report-uidatagb-unmapped-local-models.md), epic 7 benchmark) | URI-CAD sealed whole; its findings counted and mapped to the five labels first; its paper's numbers as context (they are inside-set numbers); labeler agreement over all crops that two labeling tasks answered as the first human line |
| Reference standard and reader ambiguity (`topic-ambig`) | What `nephritis` meant; what each label layer is worth; the four kinds of "between" of the epic 5 study for kidney (ordered severity, several findings, pairs B-mode cannot separate, contested votes); how findings of another set's readers map to the five labels | Allowed-class sets ([DEC-066](../decisions/DEC-066-epic1-model-task-label-set-softmax.md), epic 1 task definition); epic 9's label layers (rule 2 of DEC-168, the epic 9 mission) | Ask the labelers first; keep `nephritis` under its own name with no bar; treat hydronephrosis severity as ordered, never as exact grades |

*Table 3. The seven proposed topics of epic 10, their questions, the answers other epics gave, and
this session's starting recommendation. Nothing in the last column is decided.*

How the user's six topics map: "other diseases or gradings" and "market value" are in the task
definition topic and in rule 10 of DEC-170 (the epic 10 mission: disease scope in stages); "max use
of the dataset and public datasources" and "credited sets as benchmark, others for training" are
the dataset preparation topic, the benchmark topic and rules 4 to 6 of DEC-170; "ambiguity" is its
own topic; "benchmarking" is its own topic; "unique aspect and strategy" is the section above.

## Conclusion

Accepted by the user on 2026-12-04: option C, as
[DEC-170](../decisions/DEC-170-epic10-mission-kidney-findings-on-ultrasound.md) (epic 10 mission).
The epic page is [epic10-kidney-ultrasound-diagnosis.md](../epics/epic10-kidney-ultrasound-diagnosis.md).

Board tasks created with this record (label `epic10`, milestone m-1; the IDs are on the epic page):
three data tasks that every option needs (the kidney count record on 261023, the geometry of the
finding outlines against the kidney outlines, the inventory of the downloaded public kidney set);
the fingerprint match and the URI-CAD download (the user's ok for both came on 2026-12-04) and a decision on further public sets, which waits for the user; one task with questions
for the labelers of the five kidney finding projects; and one "Decide" task per topic of Table 3.

## Open questions

- What `nephritis` meant to the labelers, and why it sits on 58% of the hydronephrosis crops.
- Whether the largest stone datasource group (half of the stone crops) is a copy of a public set.
  The fingerprint match answers it.
- Whether the finding outlines lie inside the kidney outlines of the other labeling project, and
  whether the area ratio orders hydronephrosis by severity. The geometry task answers the first and
  measures the second.
- How many positives per finding URI-CAD holds, and how its findings map to the five finding
  labels. Its label file answers it after the download.
- Whether the user's labelers can give new labels (a hydronephrosis grade on a sample, new types, a
  second read); the user decides after the labelers have answered the labeler task. The other route
  to more diagnosis types is settled: on 2026-12-04 the user admitted scraped Roboflow Universe
  kidney datasources for training, never for testing.
- The relation to epic 6 (hepatic steatosis): a kidney finding score could flag images where the
  liver-against-kidney comparison is unreliable. No page names this relation; it is not acted on.
- Whether the images carry a pixel size, which a kidney length or cortical thickness output needs.
- Commercial use of the public sets is open (point 4 of
  [DEC-117](../decisions/DEC-117-epic4-mission-public-ultrasound-datasets.md), the epic 4 mission);
  URI-CAD is CC BY-NC.
- The priority of epic 10 against the other training epics was not given.
